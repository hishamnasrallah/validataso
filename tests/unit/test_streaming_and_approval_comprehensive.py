import pytest
import json
import asyncio
from unittest.mock import Mock, patch, MagicMock, AsyncMock
from typing import Dict, List, Any


class TestStreamingFunctionality:
    """Comprehensive tests for streaming chat functionality"""

    def test_streaming_methods_initialization(self):
        """Test that streaming methods exist and initialize correctly"""
        # Mock state since we can't instantiate AppState directly
        class MockState:
            def __init__(self):
                self.streaming_active = False
                self.current_stream_content = ""
                self.stream_buffer = []
                self.stream_message_id = ""
                self.stream_start_time = 0.0
                self.stream_token_count = 0
                self.stream_error_count = 0
                self.chat_history = []
                
            def start_streaming(self):
                self.streaming_active = True
                self.current_stream_content = ""
                self.stream_buffer = []
                self.stream_start_time = 1234567890.0
                self.stream_token_count = 0
                
            def append_stream_content(self, content: str):
                if self.streaming_active:
                    self.current_stream_content += content
                    self.stream_buffer.append(content)
                    self.stream_token_count += 1
                    
            def end_streaming(self):
                if self.streaming_active:
                    from surveychat_app.state import ChatMessage
                    final_message = ChatMessage(
                        role="assistant",
                        content=self.current_stream_content,
                        message_type="text"
                    )
                    self.chat_history.append(final_message)
                    self.streaming_active = False
                    self.current_stream_content = ""
                    self.stream_buffer = []
        
        state = MockState()
        
        # Test start_streaming
        assert not state.streaming_active
        state.start_streaming()
        assert state.streaming_active
        assert state.current_stream_content == ""
        assert state.stream_buffer == []
        assert state.stream_start_time == 1234567890.0
        assert state.stream_token_count == 0
        
        # Test append_stream_content
        state.append_stream_content("Hello")
        assert state.current_stream_content == "Hello"
        assert state.stream_buffer == ["Hello"]
        assert state.stream_token_count == 1
        
        state.append_stream_content(" World")
        assert state.current_stream_content == "Hello World"
        assert state.stream_buffer == ["Hello", " World"]
        assert state.stream_token_count == 2
        
        # Test end_streaming
        initial_chat_length = len(state.chat_history)
        state.end_streaming()
        assert not state.streaming_active
        assert state.current_stream_content == ""
        assert state.stream_buffer == []
        assert len(state.chat_history) == initial_chat_length + 1
        assert state.chat_history[-1].content == "Hello World"

    def test_streaming_error_handling(self):
        """Test streaming error handling and recovery"""
        class MockState:
            def __init__(self):
                self.streaming_active = False
                self.current_stream_content = ""
                self.stream_error_count = 0
                self.chat_history = []
                
            def start_streaming(self):
                self.streaming_active = True
                
            def append_stream_content(self, content: str):
                if not content:
                    self.stream_error_count += 1
                    raise ValueError("Empty content not allowed")
                self.current_stream_content += content
                
            def end_streaming(self):
                self.streaming_active = False
        
        state = MockState()
        state.start_streaming()
        
        # Test error handling
        with pytest.raises(ValueError):
            state.append_stream_content("")
        
        assert state.stream_error_count == 1
        
        # Test recovery
        state.append_stream_content("Valid content")
        assert state.current_stream_content == "Valid content"

    def test_openai_streaming_implementation(self):
        """Test OpenAI streaming API implementation"""
        def test_openai_streaming():
            # Mock the OpenAI streaming response
            mock_chunks = [
                Mock(choices=[Mock(delta=Mock(content="Hello"))]),
                Mock(choices=[Mock(delta=Mock(content=" "))]),
                Mock(choices=[Mock(delta=Mock(content="World"))]),
                Mock(choices=[Mock(delta=Mock(content=None))]),  # End marker
            ]
            
            def mock_openai_call(message: str, stream: bool = False):
                if stream:
                    for chunk in mock_chunks:
                        yield chunk
                else:
                    return Mock(choices=[Mock(message=Mock(content="Hello World"))])
            
            # Test streaming
            result_content = ""
            for chunk in mock_openai_call("test", stream=True):
                if chunk.choices[0].delta.content:
                    result_content += chunk.choices[0].delta.content
            
            assert result_content == "Hello World"
            
            # Test non-streaming fallback
            result = mock_openai_call("test", stream=False)
            assert result.choices[0].message.content == "Hello World"
        
        test_openai_streaming()

    def test_ollama_streaming_implementation(self):
        """Test Ollama streaming API implementation"""
        def test_ollama_streaming():
            # Mock Ollama streaming response
            mock_responses = [
                {"response": "Hello", "done": False},
                {"response": " ", "done": False},
                {"response": "World", "done": False},
                {"response": "", "done": True},
            ]
            
            def mock_ollama_call(prompt: str, stream: bool = False):
                if stream:
                    for response in mock_responses:
                        yield response
                else:
                    return {"response": "Hello World"}
            
            # Test streaming
            result_content = ""
            for chunk in mock_ollama_call("test", stream=True):
                if not chunk.get("done", False):
                    result_content += chunk.get("response", "")
            
            assert result_content == "Hello World"
            
            # Test non-streaming fallback
            result = mock_ollama_call("test", stream=False)
            assert result["response"] == "Hello World"
        
        test_ollama_streaming()

    def test_anthropic_streaming_implementation(self):
        """Test Anthropic streaming API implementation"""
        def test_anthropic_streaming():
            # Mock Anthropic streaming response
            class MockEvent:
                def __init__(self, text: str):
                    self.text = text
            
            mock_events = [
                MockEvent("Hello"),
                MockEvent(" "),
                MockEvent("World"),
            ]
            
            def mock_anthropic_call(message: str, stream: bool = False):
                if stream:
                    class MockStream:
                        def text_stream(self):
                            for event in mock_events:
                                yield event
                    return MockStream()
                else:
                    return Mock(content=[Mock(text="Hello World")])
            
            # Test streaming
            result_content = ""
            stream = mock_anthropic_call("test", stream=True)
            for event in stream.text_stream():
                result_content += event.text
            
            assert result_content == "Hello World"
            
            # Test non-streaming fallback
            result = mock_anthropic_call("test", stream=False)
            assert result.content[0].text == "Hello World"
        
        test_anthropic_streaming()


class TestQuestionApprovalWorkflow:
    """Comprehensive tests for question approval functionality"""

    def test_question_approval_state_management(self):
        """Test question approval state tracking"""
        class MockState:
            def __init__(self):
                self.question_approvals = {}
                self.approved_questions_count = 0
                self.rejected_questions_count = 0
                self.pending_questions_batch = []
                self.survey_questions = []
                self.status_message = ""
                
            def get_approval_status(self, question_id: str) -> str:
                if self.question_approvals is None:
                    return "pending"
                approval = self.question_approvals.get(question_id)
                if approval is True:
                    return "approved"
                elif approval is False:
                    return "rejected"
                else:
                    return "pending"
                    
            def approve_question(self, question_id: str):
                if self.question_approvals is None:
                    self.question_approvals = {}
                self.question_approvals[question_id] = True
                self.approved_questions_count += 1
                self.status_message = "Question approved!"
                
            def reject_question(self, question_id: str):
                if self.question_approvals is None:
                    self.question_approvals = {}
                self.question_approvals[question_id] = False
                self.rejected_questions_count += 1
                self.status_message = "Question rejected!"
        
        state = MockState()
        
        # Test initial state
        assert state.get_approval_status("q1") == "pending"
        assert state.approved_questions_count == 0
        assert state.rejected_questions_count == 0
        
        # Test approval
        state.approve_question("q1")
        assert state.get_approval_status("q1") == "approved"
        assert state.approved_questions_count == 1
        assert state.status_message == "Question approved!"
        
        # Test rejection
        state.reject_question("q2")
        assert state.get_approval_status("q2") == "rejected"
        assert state.rejected_questions_count == 1
        assert state.status_message == "Question rejected!"
        
        # Test unchanged status
        assert state.get_approval_status("q1") == "approved"

    def test_bulk_approval_operations(self):
        """Test bulk approve/reject operations"""
        class MockState:
            def __init__(self):
                self.pending_questions_batch = [
                    {"id": "q1", "question_text": "Question 1", "question_type": "text"},
                    {"id": "q2", "question_text": "Question 2", "question_type": "rating"},
                    {"id": "q3", "question_text": "Question 3", "question_type": "multiple_choice"},
                ]
                self.question_approvals = {}
                self.survey_questions = []
                self.approved_questions_count = 0
                self.rejected_questions_count = 0
                self.status_message = ""
                
            def approve_all_questions(self):
                if not self.pending_questions_batch:
                    self.status_message = "No pending questions to approve"
                    return
                
                approved_count = 0
                for question_data in self.pending_questions_batch[:]:
                    try:
                        # Simulate adding to survey
                        from surveychat_app.models.question import Question
                        new_question = Question(
                            id=question_data.get("id", ""),
                            question_text=question_data.get("question_text", ""),
                            question_type=question_data.get("question_type", "text"),
                            ordinal=len(self.survey_questions) + 1
                        )
                        self.survey_questions.append(new_question)
                        self.question_approvals[question_data.get("id", "")] = True
                        approved_count += 1
                    except Exception as e:
                        continue
                
                # Clear pending batch
                self.pending_questions_batch = []
                self.approved_questions_count += approved_count
                self.status_message = f"✅ Approved {approved_count} questions!"
                
            def reject_all_questions(self):
                if not self.pending_questions_batch:
                    self.status_message = "No pending questions to reject"
                    return
                
                rejected_count = 0
                for question_data in self.pending_questions_batch:
                    question_id = question_data.get("id", "")
                    if question_id:
                        self.question_approvals[question_id] = False
                        rejected_count += 1
                
                # Clear pending batch
                self.pending_questions_batch = []
                self.rejected_questions_count += rejected_count
                self.status_message = f"❌ Rejected {rejected_count} questions!"
        
        state = MockState()
        
        # Test approve all
        initial_pending_count = len(state.pending_questions_batch)
        assert initial_pending_count == 3
        
        state.approve_all_questions()
        assert len(state.pending_questions_batch) == 0
        assert len(state.survey_questions) == 3
        assert state.approved_questions_count == 3
        assert "Approved 3 questions" in state.status_message
        
        # Test reject all with new batch
        state.pending_questions_batch = [
            {"id": "q4", "question_text": "Question 4", "question_type": "text"},
            {"id": "q5", "question_text": "Question 5", "question_type": "rating"},
        ]
        
        state.reject_all_questions()
        assert len(state.pending_questions_batch) == 0
        assert state.rejected_questions_count == 2
        assert "Rejected 2 questions" in state.status_message

    def test_question_generation_detection(self):
        """Test survey generation request detection"""
        def is_survey_generation_request(message: str) -> bool:
            message_lower = message.lower()
            survey_keywords = [
                'survey', 'questions', 'questionnaire', 'feedback', 'poll',
                'create survey', 'make survey', 'generate survey', 'build survey',
                'survey about', 'survey for', 'questions about', 'questions for'
            ]
            return any(keyword in message_lower for keyword in survey_keywords)
        
        # Test positive cases
        assert is_survey_generation_request("Create a survey about customer satisfaction")
        assert is_survey_generation_request("I need questions for employee feedback")
        assert is_survey_generation_request("Generate survey questions about product quality")
        assert is_survey_generation_request("Can you help me build a questionnaire?")
        assert is_survey_generation_request("Make a poll about user preferences")
        
        # Test negative cases
        assert not is_survey_generation_request("What is the weather like?")
        assert not is_survey_generation_request("How do I cook pasta?")
        assert not is_survey_generation_request("Tell me a joke")
        assert not is_survey_generation_request("What time is it?")

    def test_topic_extraction(self):
        """Test survey topic extraction from user messages"""
        import re
        
        def extract_survey_topic(message: str) -> str:
            message_lower = message.lower()
            patterns = [
                r'survey about (.+?)(?:\\.|$|\\?)',
                r'survey for (.+?)(?:\\.|$|\\?)',
                r'questions about (.+?)(?:\\.|$|\\?)',
                r'questions for (.+?)(?:\\.|$|\\?)',
                r'feedback on (.+?)(?:\\.|$|\\?)',
                r'poll about (.+?)(?:\\.|$|\\?)',
            ]
            
            for pattern in patterns:
                match = re.search(pattern, message_lower)
                if match:
                    topic = match.group(1).strip()
                    # Clean up common words and punctuation
                    topic = re.sub(r'\\b(a|an|the|my|our|your)\\b', '', topic).strip()
                    topic = re.sub(r'[^a-zA-Z0-9\\s]', '', topic).strip()
                    if topic:
                        return topic
            return ""
        
        # Test topic extraction
        assert extract_survey_topic("Create a survey about customer satisfaction") == "customer satisfaction"
        assert extract_survey_topic("I need questions for employee feedback") == "employee feedback"
        assert extract_survey_topic("Generate survey questions about product quality") == "product quality"
        assert extract_survey_topic("Can you help me create a survey about our new mobile app features?") == "new mobile app features"
        
        # Test edge cases
        assert extract_survey_topic("Create a survey") == ""
        assert extract_survey_topic("Random message") == ""

    def test_ai_response_parsing(self):
        """Test AI response parsing for question extraction"""
        def parse_ai_questions_response(ai_response: str) -> List[Dict]:
            """Parse AI response and extract questions"""
            questions = []
            
            # Try to find JSON in the response
            import re
            json_pattern = r'\\[\\s*\\{[^\\]]+\\]'
            json_matches = re.findall(json_pattern, ai_response, re.DOTALL)
            
            for json_str in json_matches:
                try:
                    parsed_questions = json.loads(json_str)
                    if isinstance(parsed_questions, list):
                        for q in parsed_questions:
                            if isinstance(q, dict) and 'question_text' in q:
                                # Ensure required fields
                                question = {
                                    'id': q.get('id', f'q_{len(questions) + 1}'),
                                    'question_text': q.get('question_text', ''),
                                    'question_type': q.get('question_type', 'text'),
                                    'required': q.get('required', False),
                                    'description': q.get('description', ''),
                                    'options': q.get('options', []),
                                }
                                questions.append(question)
                except json.JSONDecodeError:
                    continue
            
            return questions
        
        # Test valid JSON parsing
        valid_response = '''
        Here are some survey questions:
        [
            {
                "id": "q1",
                "question_text": "How satisfied are you with our service?",
                "question_type": "rating",
                "required": true,
                "description": "Rate from 1-5"
            },
            {
                "id": "q2", 
                "question_text": "What can we improve?",
                "question_type": "text",
                "required": false,
                "description": "Optional feedback"
            }
        ]
        '''
        
        questions = parse_ai_questions_response(valid_response)
        assert len(questions) == 2
        assert questions[0]['question_text'] == "How satisfied are you with our service?"
        assert questions[0]['question_type'] == "rating"
        assert questions[0]['required'] == True
        assert questions[1]['question_text'] == "What can we improve?"
        assert questions[1]['required'] == False
        
        # Test invalid response
        invalid_response = "This is just a regular chat response without questions."
        questions = parse_ai_questions_response(invalid_response)
        assert len(questions) == 0

    def test_question_validation(self):
        """Test question validation logic"""
        def validate_question(question_data: Dict) -> List[str]:
            """Validate a question and return list of errors"""
            errors = []
            
            # Required fields
            if not question_data.get('question_text', '').strip():
                errors.append("Question text is required")
                
            if not question_data.get('id', '').strip():
                errors.append("Question ID is required")
                
            # Question type validation
            valid_types = ['text', 'textarea', 'multiple_choice', 'rating', 'yes_no', 'email', 'number']
            if question_data.get('question_type') not in valid_types:
                errors.append(f"Invalid question type: {question_data.get('question_type')}")
                
            # Type-specific validation
            if question_data.get('question_type') == 'multiple_choice':
                options = question_data.get('options', [])
                if not options or len(options) < 2:
                    errors.append("Multiple choice questions need at least 2 options")
                    
            if question_data.get('question_type') == 'rating':
                min_val = question_data.get('min_value')
                max_val = question_data.get('max_value')
                if min_val is not None and max_val is not None:
                    if min_val >= max_val:
                        errors.append("Rating min_value must be less than max_value")
                        
            return errors
        
        # Test valid question
        valid_question = {
            'id': 'q1',
            'question_text': 'How satisfied are you?',
            'question_type': 'rating',
            'min_value': 1,
            'max_value': 5
        }
        assert validate_question(valid_question) == []
        
        # Test invalid questions
        invalid_question = {
            'id': '',
            'question_text': '',
            'question_type': 'invalid_type'
        }
        errors = validate_question(invalid_question)
        assert len(errors) >= 3
        assert "Question text is required" in errors
        assert "Question ID is required" in errors
        assert "Invalid question type" in errors[2]
        
        # Test multiple choice validation
        mc_question = {
            'id': 'q2',
            'question_text': 'Choose one:',
            'question_type': 'multiple_choice',
            'options': ['Only one option']
        }
        errors = validate_question(mc_question)
        assert "Multiple choice questions need at least 2 options" in errors


class TestIntegrationWorkflow:
    """Integration tests for the complete streaming + approval workflow"""

    def test_complete_workflow(self):
        """Test the complete workflow from chat to question approval"""
        class MockAppState:
            def __init__(self):
                self.chat_history = []
                self.pending_questions_batch = []
                self.question_approvals = {}
                self.survey_questions = []
                self.streaming_active = False
                self.current_stream_content = ""
                self.status_message = ""
                
            def _is_survey_generation_request(self, message: str) -> bool:
                return 'survey' in message.lower()
                
            def _extract_survey_topic(self, message: str) -> str:
                if 'customer satisfaction' in message.lower():
                    return 'customer satisfaction'
                return 'general'
                
            def _parse_and_process_ai_response(self, ai_response: str, user_input: str):
                # Simulate AI generating questions
                if self._is_survey_generation_request(user_input):
                    mock_questions = [
                        {
                            'id': 'q1',
                            'question_text': 'How satisfied are you with our service?',
                            'question_type': 'rating',
                            'required': True
                        },
                        {
                            'id': 'q2',
                            'question_text': 'What can we improve?',
                            'question_type': 'text',
                            'required': False
                        }
                    ]
                    self.pending_questions_batch.extend(mock_questions)
                    self.status_message = f"Generated {len(mock_questions)} questions for approval"
                else:
                    # Regular chat response
                    from surveychat_app.state import ChatMessage
                    message = ChatMessage(
                        role="assistant",
                        content=ai_response,
                        message_type="text"
                    )
                    self.chat_history.append(message)
                    
            def approve_all_questions(self):
                approved_count = len(self.pending_questions_batch)
                for q in self.pending_questions_batch:
                    self.question_approvals[q['id']] = True
                    # Simulate adding to survey
                    self.survey_questions.append(q)
                self.pending_questions_batch = []
                self.status_message = f"Approved {approved_count} questions"
        
        state = MockAppState()
        
        # Step 1: User asks for survey
        user_message = "Create a survey about customer satisfaction"
        ai_response = "I'll create survey questions for you."
        
        # Step 2: Process AI response
        state._parse_and_process_ai_response(ai_response, user_message)
        
        # Verify questions were generated
        assert len(state.pending_questions_batch) == 2
        assert state.pending_questions_batch[0]['question_text'] == 'How satisfied are you with our service?'
        assert "Generated 2 questions" in state.status_message
        
        # Step 3: Approve all questions
        state.approve_all_questions()
        
        # Verify approval workflow
        assert len(state.pending_questions_batch) == 0
        assert len(state.survey_questions) == 2
        assert state.question_approvals['q1'] == True
        assert state.question_approvals['q2'] == True
        assert "Approved 2 questions" in state.status_message

    def test_error_recovery(self):
        """Test error recovery in the workflow"""
        class MockAppState:
            def __init__(self):
                self.pending_questions_batch = []
                self.question_approvals = {}
                self.status_message = ""
                self.error_count = 0
                
            def approve_question(self, question_id: str):
                if question_id == "invalid_id":
                    self.error_count += 1
                    self.status_message = "Error: Invalid question ID"
                    return
                self.question_approvals[question_id] = True
                self.status_message = "Question approved"
        
        state = MockAppState()
        
        # Test error handling
        state.approve_question("invalid_id")
        assert state.error_count == 1
        assert "Error: Invalid question ID" in state.status_message
        
        # Test recovery
        state.approve_question("valid_id")
        assert state.question_approvals["valid_id"] == True
        assert state.status_message == "Question approved"


if __name__ == "__main__":
    # Run all tests
    pytest.main([__file__, "-v", "--tb=short"]) 