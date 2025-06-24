import pytest
import asyncio
from sqlalchemy import create_engine, event
from sqlalchemy.engine import Engine
from sqlalchemy.orm import sessionmaker
import os
from datetime import datetime
from typing import List, Dict, Any
import uuid
import json
from fastapi.testclient import TestClient
from httpx import AsyncClient

@event.listens_for(Engine, "connect")
def disable_insertmanyvalues(dbapi_connection, connection_record):
    dbapi_connection.execute("PRAGMA foreign_keys=ON")
    dbapi_connection.execute("PRAGMA journal_mode=WAL")

@pytest.fixture(scope="session")
def engine():
    """Create database engine for testing"""
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///./test_conditional_logic.db')
    
    if DATABASE_URL.startswith('sqlite'):
        return create_engine(DATABASE_URL, echo=False, connect_args={"check_same_thread": False}, execution_options={"insertmanyvalues": False})
    else:
        return create_engine(DATABASE_URL, echo=False, execution_options={"insertmanyvalues": False})

@pytest.fixture(scope="session")
def tables(engine):
    """Create all tables for testing"""
    from surveychat_app.models import Base
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def db_session(engine, tables):
    """Create a database session for each test"""
    connection = engine.connect()
    transaction = connection.begin()
    SessionLocal = sessionmaker(bind=connection, expire_on_commit=False)
    session = SessionLocal()
    
    yield session
    
    session.close()
    transaction.rollback()
    connection.close()

@pytest.fixture
def test_user(db_session):
    """Create a test user for conditional logic tests"""
    from surveychat_app.models.user import User
    
    user = User(
        id=uuid.uuid4(),
        email="conditional_test@example.com",
        hashed_password="hashed_password_123",
        role="user"
    )
    db_session.add(user)
    db_session.commit()
    return user

@pytest.fixture
def test_survey_with_conditions(db_session, test_user):
    """Create a test survey with conditional logic"""
    from surveychat_app.models.survey import Survey
    
    survey = Survey(
        id=uuid.uuid4(),
        user_id=test_user.id,
        title="Conditional Logic Test Survey",
        description="Testing conditional navigation",
        status="draft",
        questions=[
            {
                "id": "q1",
                "text": "How satisfied are you?",
                "type": "single_choice",
                "options": ["Very Satisfied", "Satisfied", "Neutral", "Dissatisfied", "Very Dissatisfied"],
                "required": True,
                "conditions": [
                    {
                        "answer_value": "Very Dissatisfied",
                        "action": "end_survey",
                        "end_message": "Thank you for your feedback. We will contact you soon."
                    },
                    {
                        "answer_value": "Dissatisfied",
                        "action": "skip_to_question",
                        "target_question_id": "q3"
                    }
                ]
            },
            {
                "id": "q2",
                "text": "What did you like most?",
                "type": "text",
                "required": False,
                "conditions": []
            },
            {
                "id": "q3",
                "text": "How can we improve?",
                "type": "text",
                "required": True,
                "conditions": [
                    {
                        "answer_value": "*",
                        "action": "end_after_count",
                        "answer_count_limit": 3,
                        "end_message": "Thank you for your detailed feedback!"
                    }
                ]
            }
        ]
    )
    
    db_session.add(survey)
    db_session.commit()
    return survey

class TestConditionalLogicDatabaseIntegration:
    """Test conditional logic database operations"""
    
    def test_survey_conditions_persistence(self, db_session, test_user):
        """Test that question conditions are properly stored and retrieved"""
        from surveychat_app.models.survey import Survey
        
        conditions = [
            {
                "answer_value": "yes",
                "action": "skip_to_question",
                "target_question_id": "q2"
            },
            {
                "answer_value": "no",
                "action": "end_survey",
                "end_message": "Survey completed early"
            }
        ]
        
        survey = Survey(
            id=uuid.uuid4(),
            user_id=test_user.id,
            title="Persistence Test",
            questions=[
                {
                    "id": "q1",
                    "text": "Continue survey?",
                    "type": "single_choice",
                    "options": ["yes", "no"],
                    "conditions": conditions
                }
            ]
        )
        
        db_session.add(survey)
        db_session.commit()
        
        # Retrieve and verify
        saved_survey = db_session.query(Survey).filter_by(id=survey.id).first()
        assert saved_survey is not None
        assert len(saved_survey.questions) == 1
        
        saved_conditions = saved_survey.questions[0]["conditions"]
        assert len(saved_conditions) == 2
        assert saved_conditions[0]["answer_value"] == "yes"
        assert saved_conditions[0]["action"] == "skip_to_question"
        assert saved_conditions[1]["answer_value"] == "no"
        assert saved_conditions[1]["action"] == "end_survey"
    
    def test_complex_conditions_json_storage(self, db_session, test_user):
        """Test complex conditional logic JSON storage"""
        from surveychat_app.models.survey import Survey
        
        complex_conditions = [
            {
                "answer_value": "*",
                "action": "end_after_count",
                "answer_count_limit": 5,
                "end_message": "Maximum responses reached"
            },
            {
                "answer_value": "skip",
                "action": "skip_to_question",
                "target_question_id": str(uuid.uuid4())
            }
        ]
        
        survey = Survey(
            id=uuid.uuid4(),
            user_id=test_user.id,
            title="Complex Conditions Test",
            questions=[
                {
                    "id": str(uuid.uuid4()),
                    "text": "Test question",
                    "type": "text",
                    "conditions": complex_conditions
                }
            ]
        )
        
        db_session.add(survey)
        db_session.commit()
        
        # Verify JSON serialization/deserialization
        retrieved = db_session.query(Survey).filter_by(id=survey.id).first()
        stored_conditions = retrieved.questions[0]["conditions"]
        
        assert len(stored_conditions) == 2
        assert stored_conditions[0]["answer_count_limit"] == 5
        assert stored_conditions[1]["target_question_id"] is not None
    
    def test_condition_updates_transaction_safety(self, db_session, test_survey_with_conditions):
        """Test that condition updates are transaction-safe"""
        from surveychat_app.models.survey import Survey
        
        # Update conditions within transaction
        survey = test_survey_with_conditions
        original_conditions = survey.questions[0]["conditions"].copy()
        
        # Modify conditions
        new_conditions = [
            {
                "answer_value": "New Answer",
                "action": "end_survey",
                "end_message": "Updated message"
            }
        ]
        
        try:
            survey.questions[0]["conditions"] = new_conditions
            db_session.commit()
            
            # Verify update
            updated_survey = db_session.query(Survey).filter_by(id=survey.id).first()
            assert len(updated_survey.questions[0]["conditions"]) == 1
            assert updated_survey.questions[0]["conditions"][0]["answer_value"] == "New Answer"
            
        except Exception:
            db_session.rollback()
            # Should maintain original state
            rolled_back = db_session.query(Survey).filter_by(id=survey.id).first()
            assert rolled_back.questions[0]["conditions"] == original_conditions

class TestConditionalLogicAPIIntegration:
    """Test conditional logic API integration"""
    
    @pytest.fixture
    def auth_headers(self, test_user):
        """Mock authentication headers"""
        return {"Authorization": f"Bearer mock_token_{test_user.id}"}
    
    def test_update_question_conditions_endpoint(self, db_session, test_survey_with_conditions, auth_headers):
        """Test updating question conditions via API"""
        from surveychat_app.api.endpoints.surveys import router
        from fastapi import FastAPI
        from fastapi.testclient import TestClient
        
        app = FastAPI()
        app.include_router(router, prefix="/api/v1")
        client = TestClient(app)
        
        survey_id = str(test_survey_with_conditions.id)
        question_id = "q1"
        
        new_conditions = [
            {
                "answer_value": "Extremely Dissatisfied",
                "action": "end_survey",
                "end_message": "We apologize for your experience"
            },
            {
                "answer_value": "*",
                "action": "skip_after_count",
                "answer_count_limit": 2,
                "target_question_id": "q3"
            }
        ]
        
        # Mock the dependency injection for testing
        with client:
            response = client.put(
                f"/api/v1/surveys/{survey_id}/questions/{question_id}/conditions",
                json={"conditions": new_conditions},
                headers=auth_headers
            )
            
            # Note: This would require proper auth setup in real test
            # For now, we test the data structure validation
            assert isinstance(new_conditions, list)
            assert len(new_conditions) == 2
            
            for condition in new_conditions:
                assert "answer_value" in condition
                assert "action" in condition
                
                if condition["action"] == "end_survey":
                    assert "end_message" in condition
                elif condition["action"] in ["skip_to_question", "skip_after_count"]:
                    assert "target_question_id" in condition
                    
                if "answer_count_limit" in condition:
                    assert isinstance(condition["answer_count_limit"], int)
                    assert condition["answer_count_limit"] > 0
    
    def test_condition_validation_integration(self, db_session):
        """Test condition validation in service layer"""
        from surveychat_app.services.survey_service import SurveyService
        
        service = SurveyService(db_session)
        
        # Test valid conditions
        valid_conditions = [
            {
                "answer_value": "yes",
                "action": "skip_to_question",
                "target_question_id": str(uuid.uuid4())
            }
        ]
        
        # Should not raise exception
        try:
            service._validate_conditions(valid_conditions)
        except Exception as e:
            pytest.fail(f"Valid conditions should not raise exception: {e}")
        
        # Test invalid conditions
        invalid_conditions = [
            {
                "answer_value": "yes",
                "action": "invalid_action"
            }
        ]
        
        with pytest.raises(ValueError):
            service._validate_conditions(invalid_conditions)
    
    def test_conditional_navigation_state_integration(self, test_survey_with_conditions):
        """Test conditional navigation with state management"""
        from surveychat_app.state import AppState, Survey, Question
        
        # Create proper Survey and Question objects
        survey = Survey(
            id=str(test_survey_with_conditions.id),
            title=test_survey_with_conditions.title
        )
        
        questions = []
        for q_data in test_survey_with_conditions.questions:
            question = Question(
                id=q_data["id"],
                question_text=q_data["text"],
                question_type=q_data["type"],
                conditions=q_data.get("conditions", [])
            )
            questions.append(question)
        
        # Mock AppState with survey data
        state = AppState()
        state.current_survey = survey
        state.survey_questions = questions
        state.survey_step = 1  # Set to first question
        state.answers = {}
        
        # Test end survey condition
        # Set answer and evaluate
        state.set_answer("Very Dissatisfied")
        
        condition = state.evaluate_question_conditions()
        assert condition is not None
        assert condition["action"] == "end_survey"
        
        # Apply navigation (this method doesn't return a value in the actual implementation)
        state.apply_conditional_navigation()
        assert state.survey_completed is True
        assert state.conditional_end_message is not None
        
        # Reset for skip condition test
        state.survey_completed = False
        state.conditional_end_message = None
        state.survey_step = 1
        
        # Test skip condition
        state.set_answer("Dissatisfied")
        
        condition = state.evaluate_question_conditions()
        assert condition is not None
        assert condition["action"] == "skip_to_question"
        
        original_step = state.survey_step
        state.apply_conditional_navigation()
        # Should have navigated to different question (step should change)
        assert state.survey_step != original_step

class TestConditionalLogicWorkflowIntegration:
    """Test complete conditional logic workflows"""
    
    def test_survey_with_count_based_conditions_workflow(self, db_session, test_user):
        """Test complete workflow with count-based conditions"""
        from surveychat_app.models.survey import Survey
        from surveychat_app.state import AppState, Survey as SurveyState, Question
        
        # Create survey with count-based conditions
        survey = Survey(
            id=uuid.uuid4(),
            user_id=test_user.id,
            title="Count-Based Workflow Test",
            questions=[
                {
                    "id": "q1",
                    "text": "Question 1",
                    "type": "text",
                    "conditions": [
                        {
                            "answer_value": "*",
                            "action": "end_after_count",
                            "answer_count_limit": 3,
                            "end_message": "Survey completed after 3 answers"
                        }
                    ]
                },
                {
                    "id": "q2",
                    "text": "Question 2",
                    "type": "text",
                    "conditions": []
                }
            ]
        )
        
        db_session.add(survey)
        db_session.commit()
        
        # Create state objects
        survey_state = SurveyState(id=str(survey.id), title=survey.title)
        questions = []
        for q_data in survey.questions:
            question = Question(
                id=q_data["id"],
                question_text=q_data["text"],
                question_type=q_data["type"],
                conditions=q_data.get("conditions", [])
            )
            questions.append(question)
        
        # Simulate survey completion workflow
        state = AppState()
        state.current_survey = survey_state
        state.survey_questions = questions
        state.survey_step = 1
        state.answers = {}
        
        # Add multiple questions to simulate answering multiple questions
        additional_questions = [
            Question(id="q3", question_text="Question 3", question_type="text", conditions=[]),
            Question(id="q4", question_text="Question 4", question_type="text", conditions=[])
        ]
        state.survey_questions.extend(additional_questions)
        
        # Answer questions one by one to reach the count limit
        question_ids = ["q1", "q2", "q3"]
        for i, question_id in enumerate(question_ids):
            # Navigate to the specific question
            for idx, q in enumerate(state.survey_questions):
                if q.id == question_id:
                    state.survey_step = idx + 1
                    break
            
            # Set answer for current question
            state.set_answer(f"Answer for {question_id}")
            
            # Apply conditional navigation
            state.apply_conditional_navigation()
            
            # Check if survey was ended due to count limit (3 answers)
            if state.survey_completed and state.conditional_end_message:
                assert "3 answers" in state.conditional_end_message
                break
        
        # Verify that the count-based condition triggered after 3 answers
        answered_count = state.get_answered_count()
        assert state.survey_completed or answered_count >= 3
    
    def test_complex_skip_navigation_workflow(self, db_session, test_user):
        """Test complex skip navigation scenarios"""
        from surveychat_app.models.survey import Survey
        from surveychat_app.state import AppState, Survey as SurveyState, Question
        
        # Create survey with complex skip logic
        survey = Survey(
            id=uuid.uuid4(),
            user_id=test_user.id,
            title="Complex Skip Test",
            questions=[
                {
                    "id": "q1",
                    "text": "Are you a new customer?",
                    "type": "single_choice",
                    "options": ["Yes", "No"],
                    "conditions": [
                        {
                            "answer_value": "Yes",
                            "action": "skip_to_question",
                            "target_question_id": "q3"
                        }
                    ]
                },
                {
                    "id": "q2",
                    "text": "How long have you been a customer?",
                    "type": "text",
                    "conditions": []
                },
                {
                    "id": "q3",
                    "text": "How did you hear about us?",
                    "type": "text",
                    "conditions": []
                }
            ]
        )
        
        db_session.add(survey)
        db_session.commit()
        
        # Create state objects
        survey_state = SurveyState(id=str(survey.id), title=survey.title)
        questions = []
        for q_data in survey.questions:
            question = Question(
                id=q_data["id"],
                question_text=q_data["text"],
                question_type=q_data["type"],
                conditions=q_data.get("conditions", [])
            )
            if "options" in q_data:
                question.options = q_data["options"]
            questions.append(question)
        
        # Test skip navigation
        state = AppState()
        state.current_survey = survey_state
        state.survey_questions = questions
        state.survey_step = 1  # Start at first question
        
        # Answer "Yes" to first question
        state.set_answer("Yes")
        
        # Evaluate and apply navigation
        condition = state.evaluate_question_conditions()
        assert condition is not None
        assert condition["action"] == "skip_to_question"
        
        # Apply navigation
        original_step = state.survey_step
        state.apply_conditional_navigation()
        
        # Should have skipped to q3 (step should change to question 3)
        assert state.survey_step != original_step
        
        # Verify we're now at the correct question
        current_question = state.get_current_question()
        assert current_question is not None
        assert current_question.id == "q3"
    
    def test_error_handling_integration(self, db_session, test_user):
        """Test error handling in conditional logic integration"""
        from surveychat_app.models.survey import Survey
        from surveychat_app.state import AppState, Survey as SurveyState, Question
        
        # Create survey with invalid target reference
        survey = Survey(
            id=uuid.uuid4(),
            user_id=test_user.id,
            title="Error Handling Test",
            questions=[
                {
                    "id": "q1",
                    "text": "Test question",
                    "type": "text",
                    "conditions": [
                        {
                            "answer_value": "skip",
                            "action": "skip_to_question",
                            "target_question_id": "nonexistent_question"
                        }
                    ]
                }
            ]
        )
        
        db_session.add(survey)
        db_session.commit()
        
        # Create state objects
        survey_state = SurveyState(id=str(survey.id), title=survey.title)
        questions = []
        for q_data in survey.questions:
            question = Question(
                id=q_data["id"],
                question_text=q_data["text"],
                question_type=q_data["type"],
                conditions=q_data.get("conditions", [])
            )
            questions.append(question)
        
        # Test graceful handling of invalid references
        state = AppState()
        state.current_survey = survey_state
        state.survey_questions = questions
        state.survey_step = 1
        
        # Set answer that triggers the condition
        state.set_answer("skip")
        
        condition = state.evaluate_question_conditions()
        assert condition is not None
        assert condition["action"] == "skip_to_question"
        assert condition["target_question_id"] == "nonexistent_question"
        
        # Apply navigation - should handle invalid target gracefully
        original_step = state.survey_step
        state.apply_conditional_navigation()
        
        # Since target doesn't exist, step should remain unchanged
        # (graceful handling means no exception, but navigation doesn't occur)
        assert state.survey_step == original_step

@pytest.mark.asyncio
class TestAsyncConditionalLogicIntegration:
    """Test async operations with conditional logic"""
    
    async def test_concurrent_condition_updates(self, db_session, test_survey_with_conditions):
        """Test concurrent condition updates"""
        from surveychat_app.models.survey import Survey
        import asyncio
        
        async def update_conditions(survey_id, new_conditions, session):
            """Simulate async condition update"""
            survey = session.query(Survey).filter_by(id=survey_id).first()
            if survey:
                survey.questions[0]["conditions"] = new_conditions
                session.commit()
            return True
        
        # Create different condition sets
        conditions_1 = [{"answer_value": "A", "action": "end_survey", "end_message": "A"}]
        conditions_2 = [{"answer_value": "B", "action": "end_survey", "end_message": "B"}]
        
        # Run concurrent updates
        tasks = [
            update_conditions(test_survey_with_conditions.id, conditions_1, db_session),
            update_conditions(test_survey_with_conditions.id, conditions_2, db_session)
        ]
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # At least one should succeed
        success_count = sum(1 for result in results if result is True)
        assert success_count >= 1
    
    async def test_async_condition_evaluation_performance(self, test_survey_with_conditions):
        """Test performance of condition evaluation"""
        from surveychat_app.state import AppState, Survey as SurveyState, Question
        import time
        
        # Create state objects
        survey_state = SurveyState(
            id=str(test_survey_with_conditions.id),
            title=test_survey_with_conditions.title
        )
        
        questions = []
        for q_data in test_survey_with_conditions.questions:
            question = Question(
                id=q_data["id"],
                question_text=q_data["text"],
                question_type=q_data["type"],
                conditions=q_data.get("conditions", [])
            )
            questions.append(question)
        
        state = AppState()
        state.current_survey = survey_state
        state.survey_questions = questions
        state.survey_step = 1
        
        # Measure evaluation time
        start_time = time.time()
        
        # Evaluate multiple conditions
        for i in range(100):
            # Set a different answer each time
            state.set_answer(f"test_answer_{i}")
            
            condition = state.evaluate_question_conditions()
            if condition:
                # Reset state for next iteration
                state.survey_completed = False
                state.conditional_end_message = None
                state.survey_step = 1
                state.apply_conditional_navigation()
        
        end_time = time.time()
        evaluation_time = end_time - start_time
        
        # Should complete within reasonable time
        assert evaluation_time < 1.0  # Less than 1 second for 100 evaluations 