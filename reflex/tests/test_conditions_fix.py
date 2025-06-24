import pytest
from surveychat_app.models.question import Question
from surveychat_app.state import AppState

@pytest.fixture
def app_state():
    return AppState()

class TestConditionsFix:
    """Test that conditions field is always properly initialized"""
    
    def test_question_model_default_conditions(self):
        """Test Question model has empty list for conditions by default"""
        q = Question()
        assert q.conditions is not None
        assert isinstance(q.conditions, list)
        assert len(q.conditions) == 0
    
    def test_add_question_has_conditions(self, app_state):
        """Test adding question initializes conditions"""
        app_state.add_question("Test question", "text")
        
        assert len(app_state.survey_questions) == 1
        question = app_state.survey_questions[0]
        assert question.conditions is not None
        assert isinstance(question.conditions, list)
        assert len(question.conditions) == 0
    
    def test_generate_questions_have_conditions(self, app_state):
        """Test generated questions have conditions initialized"""
        questions = app_state.generate_questions("Customer Feedback")
        
        assert len(questions) > 0
        for question in questions:
            assert question.conditions is not None
            assert isinstance(question.conditions, list)
            assert len(question.conditions) == 0
    
    def test_fallback_questions_have_conditions(self, app_state):
        """Test fallback questions have conditions initialized"""
        questions = app_state._create_fallback_questions("Test Topic")
        
        assert len(questions) == 3
        for question in questions:
            assert question.conditions is not None
            assert isinstance(question.conditions, list)
            assert len(question.conditions) == 0
    
    def test_approve_question_preserves_conditions(self, app_state):
        """Test approving question preserves conditions field"""
        # Add pending question
        app_state.pending_questions_batch = [{
            "id": "test_q1",
            "question_text": "Test question",
            "question_type": "text",
            "required": True
        }]
        
        # Approve it
        app_state.approve_question("test_q1")
        
        # Check the approved question
        assert len(app_state.survey_questions) == 1
        question = app_state.survey_questions[0]
        assert question.conditions is not None
        assert isinstance(question.conditions, list)
        assert len(question.conditions) == 0
    
    def test_add_routing_condition_works(self, app_state):
        """Test adding routing condition to question"""
        # Add a question
        app_state.add_question("Test question", "yes_no")
        
        # Add routing condition
        app_state.add_routing_condition(0)
        
        # Check condition was added
        question = app_state.survey_questions[0]
        assert question.conditions is not None
        assert isinstance(question.conditions, list)
        assert len(question.conditions) == 1
        assert question.conditions[0]["action"] == "skip_to_question"
    
    def test_question_serialization_includes_conditions(self):
        """Test that Question serialization includes conditions"""
        q = Question(
            id="test",
            question_text="Test",
            question_type="text",
            ordinal=1
        )
        
        # Simulate serialization (what would happen when sending to frontend)
        data = {
            "id": q.id,
            "question_text": q.question_text,
            "question_type": q.question_type,
            "ordinal": q.ordinal,
            "conditions": q.conditions,
            "required": q.required,
            "description": q.description,
            "options": q.options,
            "min_value": q.min_value,
            "max_value": q.max_value
        }
        
        assert "conditions" in data
        assert data["conditions"] is not None
        assert isinstance(data["conditions"], list)
        assert len(data["conditions"]) == 0

if __name__ == "__main__":
    pytest.main([__file__, "-v"]) 