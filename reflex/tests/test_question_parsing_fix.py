import pytest
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from surveychat_app.state import AppState, Question, ChatMessage

class TestQuestionParsingFix:
    """Test suite for enhanced question parsing and thinking tag support"""
    
    def test_extract_thinking_tags_basic(self):
        """Test basic thinking tag extraction"""
        app_state = AppState()
        
        response = "<think>This is my thinking process</think>This is the regular response"
        thinking, clean = app_state._extract_thinking_tags(response)
        
        assert thinking == "This is my thinking process"
        assert clean == "This is the regular response"
    
    def test_extract_thinking_tags_multiple(self):
        """Test multiple thinking tag extraction"""
        app_state = AppState()
        
        response = """<think>First thought</think>
        Some text here
        <think>Second thought</think>
        Final response"""
        
        thinking, clean = app_state._extract_thinking_tags(response)
        
        assert "First thought" in thinking
        assert "Second thought" in thinking
        assert "Some text here" in clean
        assert "Final response" in clean
    
    def test_extract_thinking_tags_none(self):
        """Test response with no thinking tags"""
        app_state = AppState()
        
        response = "Just a regular response with no thinking"
        thinking, clean = app_state._extract_thinking_tags(response)
        
        assert thinking == ""
        assert clean == "Just a regular response with no thinking"
    
    def test_extract_questions_from_json(self):
        """Test question extraction from JSON response"""
        app_state = AppState()
        
        response = '''Here are some survey questions:
        [
            {"question_text": "How satisfied are you?", "question_type": "rating", "min_value": 1, "max_value": 5},
            {"question_text": "What is your name?", "question_type": "text", "required": true}
        ]
        Hope these help!'''
        
        questions = app_state._extract_questions_from_response(response)
        
        assert len(questions) == 2
        assert questions[0].question_text == "How satisfied are you?"
        assert questions[0].question_type == "rating"
        assert questions[1].question_text == "What is your name?"
        assert questions[1].question_type == "text"
    
    def test_extract_numbered_questions(self):
        """Test extraction of numbered questions from text"""
        app_state = AppState()
        
        response = """Here are the questions:
        
        1. How old are you?
        2. What is your favorite color?
        3. Do you like pizza?
        
        That's all!"""
        
        questions = app_state._extract_numbered_questions(response)
        
        assert len(questions) == 3
        assert questions[0].question_text == "How old are you?"
        assert questions[1].question_text == "What is your favorite color?"
        assert questions[2].question_text == "Do you like pizza?"
    
    def test_thinking_section_toggle(self):
        """Test thinking section expansion toggling"""
        app_state = AppState()
        
        thinking_id = "test_thinking_123"
        
        # Initially should be collapsed
        assert app_state.thinking_sections_expanded.get(thinking_id, False) == False
        
        # Toggle to expand
        app_state.toggle_thinking_expanded(thinking_id)
        assert app_state.thinking_sections_expanded[thinking_id] == True
        
        # Toggle to collapse
        app_state.toggle_thinking_expanded(thinking_id)
        assert app_state.thinking_sections_expanded[thinking_id] == False
    
    def test_add_questions_to_chat_individual_messages(self):
        """Test that questions are added as individual chat messages"""
        app_state = AppState()
        
        questions = [
            Question(id="q1", question_text="Question 1", question_type="text"),
            Question(id="q2", question_text="Question 2", question_type="rating", min_value=1, max_value=5),
        ]
        
        initial_count = len(app_state.chat_history)
        app_state.add_questions_to_chat(questions)
        
        # Should add: 1 intro + 2 questions + 1 summary = 4 messages
        assert len(app_state.chat_history) == initial_count + 4
        
        # Check that question messages have correct type
        question_messages = [msg for msg in app_state.chat_history if msg.message_type == "question"]
        assert len(question_messages) == 2
        
        # Check that summary message exists
        summary_messages = [msg for msg in app_state.chat_history if msg.message_type == "question_summary"]
        assert len(summary_messages) == 1
    
    def test_question_approval_workflow(self):
        """Test question approval and rejection workflow"""
        app_state = AppState()
        
        # Add a question
        app_state.survey_questions = [
            Question(id="q1", question_text="Test question", question_type="text")
        ]
        
        # Test approval
        app_state.approve_question("q1")
        assert app_state.get_approval_status("q1") == True
        
        # Test rejection  
        app_state.reject_question("q1")
        assert app_state.get_approval_status("q1") == False
        
        # Test bulk approval
        app_state.survey_questions.append(Question(id="q2", question_text="Question 2"))
        app_state.approve_all_questions()
        assert app_state.get_approval_status("q1") == True
        assert app_state.get_approval_status("q2") == True
    
    def test_parse_and_process_ai_response_with_thinking_and_questions(self):
        """Test the complete AI response parsing pipeline"""
        app_state = AppState()
        
        ai_response = """<think>I need to create survey questions about customer satisfaction. Let me think about what would be most useful.</think>
        
        Here are some customer satisfaction questions:
        
        1. How would you rate your overall experience?
        2. What did you like most about our service?
        3. Would you recommend us to others?
        
        These should give good insights!"""
        
        user_input = "Create a customer satisfaction survey"
        
        # Process the response
        app_state._parse_and_process_ai_response(ai_response, user_input)
        
        # Check that thinking message was added
        thinking_messages = [msg for msg in app_state.chat_history if msg.message_type == "thinking"]
        assert len(thinking_messages) == 1
        assert "customer satisfaction" in thinking_messages[0].content
        
        # Check that questions were extracted and added
        question_messages = [msg for msg in app_state.chat_history if msg.message_type == "question"]
        assert len(question_messages) == 3
        
        # Check that survey was set up
        assert app_state.current_survey.topic == "customer satisfaction"
        assert len(app_state.survey_questions) == 3

if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short", "--maxfail=1"]) 