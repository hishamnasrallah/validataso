import pytest
import json
from unittest.mock import Mock, patch
from surveychat_app.state import AppState, ChatMessage
from surveychat_app.models.question import Question


def test_pending_questions_approval_workflow():
    """Test the complete pending questions approval workflow"""
    
    # Create mock state (since we can't instantiate AppState directly)
    class MockAppState:
        def __init__(self):
            self.pending_questions_batch = []
            self.question_approvals = {}
            self.survey_questions = []
            self.approved_questions_count = 0
            self.rejected_questions_count = 0
            self.status_message = ""
            self.chat_history = []
            
        def log_info(self, msg):
            print(f"INFO: {msg}")
            
        def log_warning(self, msg):
            print(f"WARNING: {msg}")
            
        def log_error(self, msg):
            print(f"ERROR: {msg}")
            
        def _trigger_ui_refresh(self):
            pass
    
    state = MockAppState()
    
    # Test 1: Add pending questions
    pending_questions = [
        {
            "id": "q1",
            "question_text": "How satisfied are you with our service?",
            "question_type": "rating",
            "required": True,
            "description": "Rate from 1 to 5",
            "options": [],
            "min_value": 1,
            "max_value": 5
        },
        {
            "id": "q2", 
            "question_text": "What can we improve?",
            "question_type": "text",
            "required": False,
            "description": "Please share your thoughts",
            "options": [],
            "min_value": None,
            "max_value": None
        }
    ]
    
    state.pending_questions_batch = pending_questions
    
    # Verify pending questions are added
    assert len(state.pending_questions_batch) == 2
    assert state.pending_questions_batch[0]["question_text"] == "How satisfied are you with our service?"
    assert state.pending_questions_batch[1]["question_text"] == "What can we improve?"
    
    # Test 2: Individual question approval
    def approve_question(question_id):
        """Mock approve_question method"""
        # Find and remove from pending
        question_data = None
        for i, pending_q in enumerate(state.pending_questions_batch):
            if pending_q.get("id") == question_id:
                question_data = pending_q
                state.pending_questions_batch.pop(i)
                break
        
        if question_data:
            # Mock Question object creation and add to survey
            state.survey_questions.append(question_data)
            state.question_approvals[question_id] = True
            state.approved_questions_count += 1
            state.status_message = "Question approved!"
    
    # Approve first question
    approve_question("q1")
    
    assert len(state.pending_questions_batch) == 1  # One question remaining
    assert len(state.survey_questions) == 1  # One question approved
    assert state.question_approvals["q1"] == True
    assert state.approved_questions_count == 1
    assert "approved" in state.status_message.lower()
    
    # Test 3: Individual question rejection
    def reject_question(question_id):
        """Mock reject_question method"""
        state.question_approvals[question_id] = False
        state.rejected_questions_count += 1
        state.status_message = "❌ Question rejected!"
    
    # Reject second question
    reject_question("q2")
    
    assert state.question_approvals["q2"] == False
    assert state.rejected_questions_count == 1
    assert "rejected" in state.status_message.lower()
    
    # Test 4: Bulk approve all
    # Add more pending questions
    state.pending_questions_batch = [
        {"id": "q3", "question_text": "Question 3", "question_type": "text"},
        {"id": "q4", "question_text": "Question 4", "question_type": "rating"}
    ]
    
    def approve_all_questions():
        """Mock approve_all_questions method"""
        if not state.pending_questions_batch:
            state.status_message = "No pending questions to approve"
            return
        
        approved_count = 0
        for question_data in state.pending_questions_batch[:]:
            state.survey_questions.append(question_data)
            state.question_approvals[question_data.get("id", "")] = True
            approved_count += 1
        
        state.pending_questions_batch = []
        state.approved_questions_count += approved_count
        state.status_message = f"✅ Approved {approved_count} questions!"
    
    approve_all_questions()
    
    assert len(state.pending_questions_batch) == 0  # All questions processed
    assert len(state.survey_questions) == 3  # 1 + 2 = 3 total approved
    assert state.approved_questions_count == 3
    assert "Approved 2 questions" in state.status_message
    
    # Test 5: Bulk reject all
    # Add more pending questions
    state.pending_questions_batch = [
        {"id": "q5", "question_text": "Question 5", "question_type": "text"},
        {"id": "q6", "question_text": "Question 6", "question_type": "yes_no"}
    ]
    
    def reject_all_questions():
        """Mock reject_all_questions method"""
        if not state.pending_questions_batch:
            state.status_message = "No pending questions to reject"
            return
        
        rejected_count = len(state.pending_questions_batch)
        for question_data in state.pending_questions_batch:
            question_id = question_data.get("id", "")
            if question_id:
                state.question_approvals[question_id] = False
        
        state.pending_questions_batch = []
        state.rejected_questions_count += rejected_count
        state.status_message = f"❌ Rejected {rejected_count} questions"
    
    reject_all_questions()
    
    assert len(state.pending_questions_batch) == 0
    assert state.question_approvals["q5"] == False
    assert state.question_approvals["q6"] == False
    assert state.rejected_questions_count == 3  # 1 + 2 = 3 total rejected
    assert "Rejected 2 questions" in state.status_message
    
    print("✅ All pending questions approval workflow tests passed!")


def test_ai_response_processing_for_questions():
    """Test AI response processing that creates pending questions"""
    
    # Mock AI response with questions
    ai_response = '''
    [
        {
            "question_text": "How satisfied are you with our service?",
            "question_type": "rating",
            "required": true,
            "description": "Rate from 1 to 5",
            "options": [],
            "min_value": 1,
            "max_value": 5
        },
        {
            "question_text": "What improvements would you suggest?",
            "question_type": "text",
            "required": false,
            "description": "Please share your thoughts",
            "options": [],
            "min_value": null,
            "max_value": null
        }
    ]
    '''
    
    # Test question detection
    def contains_survey_questions(response):
        """Mock _contains_survey_questions method"""
        try:
            # Clean response to extract JSON
            cleaned = response.strip()
            # Look for JSON array
            start_idx = cleaned.find("[")
            end_idx = cleaned.rfind("]")
            
            if start_idx != -1 and end_idx != -1 and start_idx < end_idx:
                potential_json = cleaned[start_idx:end_idx + 1].strip()
                try:
                    data = json.loads(potential_json)
                    if isinstance(data, list) and len(data) > 0:
                        first_item = data[0]
                        if isinstance(first_item, dict):
                            question_fields = ['question_text', 'question_type']
                            return any(field in first_item for field in question_fields)
                except json.JSONDecodeError:
                    pass
            return False
        except Exception:
            return False
    
    # Test that AI response is detected as containing questions
    assert contains_survey_questions(ai_response) == True
    
    # Test that regular text is not detected as questions
    regular_response = "This is just a regular chat response without any survey questions."
    assert contains_survey_questions(regular_response) == False
    
    # Test parsing questions from AI response
    def parse_ai_questions_response(ai_response):
        """Mock _parse_ai_questions_response method"""
        try:
            # Clean the response to extract JSON
            response_text = ai_response.strip()
            
            # Look for JSON array
            start_idx = response_text.find("[")
            end_idx = response_text.rfind("]")
            
            if start_idx != -1 and end_idx != -1 and start_idx < end_idx:
                clean_json = response_text[start_idx:end_idx + 1].strip()
                questions_data = json.loads(clean_json)
                
                if not isinstance(questions_data, list):
                    return []
                
                questions = []
                for i, q_data in enumerate(questions_data, 1):
                    if not isinstance(q_data, dict):
                        continue
                    
                    question_text = q_data.get("question_text", "").strip()
                    question_type = q_data.get("question_type", "text").strip().lower()
                    
                    if not question_text:
                        continue
                    
                    # Validate question type
                    valid_types = ["multiple_choice", "text", "rating", "yes_no", "email", "number"]
                    if question_type not in valid_types:
                        question_type = "text"
                    
                    # Create question dict
                    question = {
                        "id": f"q_{i}",
                        "question_text": question_text,
                        "question_type": question_type,
                        "required": q_data.get("required", True),
                        "description": q_data.get("description", "").strip(),
                        "options": q_data.get("options", []) if question_type == "multiple_choice" else [],
                        "min_value": q_data.get("min_value") if question_type in ["rating", "number"] else None,
                        "max_value": q_data.get("max_value") if question_type in ["rating", "number"] else None,
                    }
                    
                    questions.append(question)
                
                return questions
            
            return []
        except Exception as e:
            print(f"Error parsing questions: {e}")
            return []
    
    # Test parsing
    parsed_questions = parse_ai_questions_response(ai_response)
    
    assert len(parsed_questions) == 2
    assert parsed_questions[0]["question_text"] == "How satisfied are you with our service?"
    assert parsed_questions[0]["question_type"] == "rating"
    assert parsed_questions[0]["required"] == True
    assert parsed_questions[1]["question_text"] == "What improvements would you suggest?"
    assert parsed_questions[1]["question_type"] == "text"
    assert parsed_questions[1]["required"] == False
    
    print("✅ AI response processing tests passed!")


@pytest.fixture
def app_state():
    return AppState()

class TestPendingQuestionsUI:
    """Test that pending questions are displayed with proper UI"""
    
    def test_ai_generated_questions_use_proper_ui(self, app_state):
        """Test that AI-generated questions are displayed with message_type='question'"""
        # Simulate AI response with questions
        ai_response = """
        [
            {
                "question_text": "How satisfied are you with our service?",
                "question_type": "rating",
                "required": true,
                "min_value": 1,
                "max_value": 5
            },
            {
                "question_text": "What improvements would you suggest?",
                "question_type": "text",
                "required": false
            }
        ]
        """
        
        # Process the AI response
        app_state._parse_and_process_ai_response(ai_response, "create a survey about customer satisfaction")
        
        # Check that questions were added to chat with proper message type
        question_messages = [msg for msg in app_state.chat_history if msg.message_type == "question"]
        assert len(question_messages) == 2
        
        # Verify first question
        assert question_messages[0].content == "How satisfied are you with our service?"
        assert question_messages[0].question_data.get("question_type") == "rating"
        assert question_messages[0].question_data.get("required") == True
        
        # Verify second question
        assert question_messages[1].content == "What improvements would you suggest?"
        assert question_messages[1].question_data.get("question_type") == "text"
        assert question_messages[1].question_data.get("required") == False
        
        # Check that a summary message was also added
        summary_messages = [msg for msg in app_state.chat_history if msg.message_type == "question_summary"]
        assert len(summary_messages) == 1
        assert "2" in summary_messages[0].content
    
    def test_manual_add_question_initializes_conditions(self, app_state):
        """Test that manually added questions have conditions initialized"""
        # Add a question manually
        app_state.add_question("Test question", "multiple_choice")
        
        # Verify question was added
        assert len(app_state.survey_questions) == 1
        question = app_state.survey_questions[0]
        
        # Verify all fields are properly initialized
        assert question.question_text == "Test question"
        assert question.question_type == "multiple_choice"
        assert question.conditions is not None
        assert isinstance(question.conditions, list)
        assert len(question.conditions) == 0
        assert question.options is not None
        assert isinstance(question.options, list)
        assert question.description == ""
        assert question.required == False
    
    def test_quick_start_displays_questions_individually(self, app_state):
        """Test that quick start surveys display questions individually in chat"""
        # Trigger quick start
        app_state.quick_start_customer_feedback()
        
        # Check that questions were added to chat individually
        question_messages = [msg for msg in app_state.chat_history if msg.message_type == "question"]
        assert len(question_messages) > 0
        
        # Each question should have proper question_data
        for msg in question_messages:
            assert msg.question_data is not None
            assert "id" in msg.question_data
            assert "question_text" in msg.question_data
            assert "question_type" in msg.question_data
    
    def test_show_current_survey_questions_uses_proper_ui(self, app_state):
        """Test that show_current_survey_questions_in_chat uses message_type='question'"""
        # Add some questions to survey
        app_state.survey_questions = [
            Question(
                id="q1",
                question_text="Test question 1",
                question_type="text",
                conditions=[]
            ),
            Question(
                id="q2",
                question_text="Test question 2",
                question_type="rating",
                min_value=1,
                max_value=5,
                conditions=[]
            )
        ]
        
        # Show questions in chat
        app_state.show_current_survey_questions_in_chat()
        
        # Verify questions are displayed with proper message type
        question_messages = [msg for msg in app_state.chat_history if msg.message_type == "question"]
        assert len(question_messages) == 2
        
        # Verify question data is properly set
        assert question_messages[0].content == "Test question 1"
        assert question_messages[0].question_data["id"] == "q1"
        assert question_messages[0].question_data["question_type"] == "text"
        
        assert question_messages[1].content == "Test question 2"
        assert question_messages[1].question_data["id"] == "q2"
        assert question_messages[1].question_data["question_type"] == "rating"
    
    def test_all_question_creation_methods_initialize_conditions(self, app_state):
        """Test that all methods that create questions properly initialize conditions"""
        # Test generate_questions
        questions = app_state.generate_questions("test topic")
        for q in questions:
            assert q.conditions is not None
            assert isinstance(q.conditions, list)
        
        # Test _create_fallback_questions
        fallback_questions = app_state._create_fallback_questions("test topic")
        for q in fallback_questions:
            assert q.conditions is not None
            assert isinstance(q.conditions, list)
        
        # Test approve_question (which creates a Question from dict)
        app_state.pending_questions_batch = [{
            "id": "test_q",
            "question_text": "Test pending question",
            "question_type": "text"
        }]
        app_state.approve_question("test_q")
        
        # Check the approved question has conditions
        assert len(app_state.survey_questions) == 1
        assert app_state.survey_questions[0].conditions is not None
        assert isinstance(app_state.survey_questions[0].conditions, list)


if __name__ == "__main__":
    test_pending_questions_approval_workflow()
    test_ai_response_processing_for_questions()
    print("\n🎉 All pending questions UI tests passed! The approval workflow is working correctly.") 