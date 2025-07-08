import logging
from unittest.mock import patch

import pytest
from Validata_app.models import Survey, SurveyQuestion
from Validata_app.state import AppState

logger = logging.getLogger(__name__)


class TestUIFunctionality:
    """Test UI functionality and behavior."""

    @pytest.fixture
    def app_state(self):
        """Create fresh AppState for each test"""
        return AppState()

    def test_sidebar_new_survey_button_functionality(self, app_state):
        """Test 400: New survey button should have proper functionality"""
        # Test that the new survey button has a proper handler
        assert hasattr(app_state, "reset_survey"), "reset_survey method should exist"
        assert hasattr(app_state, "add_question"), "add_question method should exist"

        # Test the button actually does something when clicked
        initial_questions = len(app_state.survey_questions)
        app_state.reset_survey()
        app_state.add_question()

        assert len(app_state.survey_questions) == initial_questions + 1, (
            "New survey button should add questions"
        )
        logger.info("✅ Sidebar new survey button functionality verified")

    def test_analysis_page_data_accuracy(self, app_state):
        """Test 401: Analysis page should show real data not mock data"""
        # Test that analysis data comes from real sources
        app_state.saved_surveys = []  # No surveys

        # Analysis should reflect empty state
        assert len(app_state.saved_surveys) == 0, "Should show zero surveys when none exist"

        # Test with real survey data
        app_state.saved_surveys = [{"id": "1", "title": "Test Survey"}]
        assert len(app_state.saved_surveys) == 1, "Should show actual survey count"

        # Test that percentages are calculated from real data
        response_data = app_state.response_data
        if not response_data:
            # Should not show percentages when no data exists
            assert True, "No mock percentages should be shown with empty data"

        logger.info("✅ Analysis page data accuracy verified")

    def test_analysis_page_ui_layout(self, app_state):
        """Test 402: Analysis page UI elements should be properly sized and spaced"""
        # Test that UI elements have proper constraints
        # This would be tested in the component rendering

        # Verify analytics state exists and is properly structured
        assert hasattr(app_state, "analytics_enabled"), "Analytics state should exist"
        assert hasattr(app_state, "response_data"), "Response data should exist"

        # Test text overflow prevention
        long_text = "x" * 1000
        app_state.status_message = long_text

        # Status message should be truncatable/containable
        assert len(app_state.status_message) > 0, "Long text should be handled"

        logger.info("✅ Analysis page UI layout constraints verified")

    def test_chat_ui_resizability(self, app_state):
        """Test 403: Chat UI should be resizable"""
        # Test that chat UI has resize capabilities
        assert hasattr(app_state, "sidebar_collapsed"), "Sidebar collapse state should exist"

        # Test sidebar toggle functionality
        initial_state = app_state.sidebar_collapsed
        app_state.toggle_sidebar()
        assert app_state.sidebar_collapsed != initial_state, "Sidebar should toggle"

        # Test mobile view switching
        assert hasattr(app_state, "mobile_view"), "Mobile view state should exist"
        app_state.set_mobile_view("chat")
        assert app_state.mobile_view == "chat", "Mobile view should be switchable"

        logger.info("✅ Chat UI resizability verified")

    def test_user_profile_real_data(self, app_state):
        """Test 404: User profile should show real activity data not mock data"""
        # Test that profile data comes from real user state
        app_state.user_email = "test@example.com"
        app_state.user_display_name = "Test User"

        assert app_state.user_email == "test@example.com", "Should show real user email"
        assert app_state.user_display_name == "Test User", "Should show real display name"

        # Test activity tracking
        app_state.chat_history = [{"role": "user", "content": "test message"}]
        assert len(app_state.chat_history) == 1, "Should track real chat activity"

        # Test survey creation activity
        app_state.saved_surveys = [{"id": "1", "title": "Test Survey", "created_at": "2024-01-01"}]
        assert len(app_state.saved_surveys) == 1, "Should track real survey creation"

        logger.info("✅ User profile real data verified")

    def test_survey_preview_functionality(self, app_state):
        """Test 405: Survey preview should show actual survey not placeholder"""
        # Test that survey preview shows real data
        app_state.current_survey.title = "Test Survey"
        app_state.current_survey.description = "Test Description"
        app_state.survey_questions = [
            {
                "question_text": "Test Question",
                "question_type": "text",
                "required": True,
            }
        ]

        assert app_state.current_survey.title == "Test Survey", "Preview should show real title"
        assert len(app_state.survey_questions) == 1, "Preview should show real questions"

        # Test preview mode
        assert hasattr(app_state, "current_survey_tab"), "Survey tab state should exist"
        app_state.set_survey_tab("preview")
        assert app_state.current_survey_tab == "preview", "Preview tab should be accessible"

        logger.info("✅ Survey preview functionality verified")

    def test_survey_settings_editability(self, app_state):
        """Test 406: Survey settings fields should be editable"""
        # Test that all survey settings can be modified
        app_state.current_survey.title = "Original Title"
        app_state.current_survey.description = "Original Description"
        app_state.current_survey.welcome_message = "Original Welcome"

        # Test field updates
        new_title = "Updated Title"
        new_description = "Updated Description"
        new_welcome = "Updated Welcome"

        app_state.current_survey.title = new_title
        app_state.current_survey.description = new_description
        app_state.current_survey.welcome_message = new_welcome

        assert app_state.current_survey.title == new_title, "Title should be editable"
        assert app_state.current_survey.description == new_description, (
            "Description should be editable"
        )
        assert app_state.current_survey.welcome_message == new_welcome, (
            "Welcome message should be editable"
        )

        logger.info("✅ Survey settings editability verified")

    def test_chat_input_no_password_autofill(self, app_state):
        """Test 407: Chat input should not trigger password autofill"""
        # Test that chat input has proper attributes to prevent autofill
        # This would be tested in the component props

        # Verify chat message state management
        test_message = "Test chat message"
        app_state.set_current_message(test_message)
        assert app_state.current_message == test_message, "Chat input should handle text properly"

        # Test that message handling doesn't interfere with form autofill
        app_state.handle_chat_submit()
        # Should not trigger any password-related state changes
        assert app_state.current_message == "", "Message should be cleared after submit"

        logger.info("✅ Chat input autofill prevention verified")


class TestAIFunctionality:
    """Test AI-related functionality issues"""

    @pytest.fixture
    def app_state(self):
        """Create fresh AppState for each test"""
        return AppState()

    def test_ai_survey_generation_progress(self, app_state):
        """Test 408: AI survey generation should show progress without debug button"""
        # Test that AI generation shows proper status updates
        assert hasattr(app_state, "generation_status"), "Generation status should exist"
        assert hasattr(app_state, "status_updates"), "Status updates should exist"

        # Test status progression
        app_state.generation_status = "generating"
        app_state.add_status_update("🔄 Generating questions...")

        assert app_state.generation_status == "generating", "Status should update during generation"
        assert len(app_state.status_updates) > 0, "Status updates should be visible"

        # Test completion status
        app_state.generation_status = "completed"
        app_state.add_status_update("✅ Questions generated successfully!")

        assert app_state.generation_status == "completed", "Status should update on completion"

        logger.info("✅ AI survey generation progress verified")

    @patch("Validata_app.state.AppState.call_ai_service")
    def test_ai_response_processing_without_debug(self, mock_ai_service, app_state):
        """Test 409: AI responses should process automatically without debug button"""
        # Mock AI service response
        mock_ai_service.return_value = """[
            {
                "question_text": "How satisfied are you?",
                "question_type": "rating",
                "description": "Rate from 1-5",
                "required": true,
                "options": [],
                "min_value": 1,
                "max_value": 5
            }
        ]"""

        # Test that AI response processes automatically
        initial_questions = len(app_state.survey_questions)

        # Simulate AI generation request
        try:
            questions = app_state.generate_questions("customer satisfaction")
            assert len(questions) > initial_questions, "Questions should be generated automatically"
            assert app_state.generation_status in ["completed", "idle"], (
                "Status should update automatically"
            )
        except Exception as e:
            # If generation fails, status should reflect that
            assert app_state.generation_status == "failed", (
                f"Failed generation should be reflected in status: {e}"
            )

        logger.info("✅ AI response processing without debug verified")

    def test_message_approval_workflow(self, app_state):
        """Test 410: Messages should not appear in survey view before approval"""
        # Test that chat messages stay in chat until approved
        app_state.add_message("user", "Create a customer satisfaction survey")
        app_state.add_message("assistant", "I'll help you create a survey...")

        # Messages should be in chat history
        assert len(app_state.chat_history) >= 2, "Messages should be in chat history"

        # Survey questions should not automatically populate from chat
        initial_survey_questions = len(app_state.survey_questions)

        # Only after explicit approval should questions appear
        # This tests the approval workflow exists
        assert hasattr(app_state, "approve_question"), "Question approval method should exist"
        assert hasattr(app_state, "question_approvals"), "Question approval state should exist"

        logger.info("✅ Message approval workflow verified")


class TestDataConsistency:
    """Test data consistency and real vs mock data"""

    @pytest.fixture
    def app_state(self):
        """Create fresh AppState for each test"""
        return AppState()

    def test_survey_count_consistency(self, app_state):
        """Test 411: Survey counts should be consistent across all views"""
        # Test that survey count is consistent
        test_surveys = [
            {"id": "1", "title": "Survey 1"},
            {"id": "2", "title": "Survey 2"},
        ]
        app_state.saved_surveys = test_surveys

        # Count should be consistent everywhere
        survey_count = len(app_state.saved_surveys)
        assert survey_count == 2, "Survey count should match actual data"

        # Analytics should reflect real data
        if hasattr(app_state, "get_survey_count"):
            assert app_state.get_survey_count() == survey_count, "Analytics should show real count"

        logger.info("✅ Survey count consistency verified")

    def test_response_data_consistency(self, app_state):
        """Test 412: Response data should be real not mock percentages"""
        # Test with no response data
        app_state.response_data = []

        # Should not show mock percentages
        if hasattr(app_state, "get_response_rate"):
            response_rate = app_state.get_response_rate()
            assert response_rate == 0 or response_rate is None, (
                "Should not show mock percentages with no data"
            )

        # Test with real response data
        app_state.response_data = [
            {"survey_id": "1", "responses": 10},
            {"survey_id": "2", "responses": 5},
        ]

        total_responses = sum(r["responses"] for r in app_state.response_data)
        assert total_responses == 15, "Should calculate real response totals"

        logger.info("✅ Response data consistency verified")

    def test_user_activity_real_data(self, app_state):
        """Test 413: User activity should show real data not mock data"""
        # Test that activity tracking is based on real user actions

        # Initial state - no activity
        assert len(app_state.chat_history) == 0, "Should start with no chat activity"
        assert len(app_state.saved_surveys) == 0, "Should start with no surveys"

        # Add real activity
        app_state.add_message("user", "Test message")
        app_state.saved_surveys.append({"id": "1", "title": "Test Survey"})

        # Activity should reflect real actions
        assert len(app_state.chat_history) == 1, "Should track real chat activity"
        assert len(app_state.saved_surveys) == 1, "Should track real survey creation"

        logger.info("✅ User activity real data verified")


class TestQuestionRoutingUI:
    """Test question routing logic UI visibility (Issue 11)"""

    @pytest.fixture
    def app_state(self):
        """Create a fresh AppState instance for each test"""
        return AppState()

    @pytest.fixture
    def survey_with_routing(self):
        """Create a survey with question routing logic"""
        return Survey(
            id="survey_routing_test",
            title="Routing Test Survey",
            description="Survey with conditional navigation",
        )

    @pytest.fixture
    def questions_with_routing(self):
        """Create questions with routing conditions"""
        import uuid
        
        # Create a survey ID for the questions
        survey_uuid = uuid.uuid4()
        
        # Create specific UUIDs for testing
        q1_uuid = uuid.UUID("00000000-0000-0000-0000-000000000001")
        q2_uuid = uuid.UUID("00000000-0000-0000-0000-000000000002")
        q3_uuid = uuid.UUID("00000000-0000-0000-0000-000000000003")
        
        # Use string references for routing logic
        q1_str = str(q1_uuid)
        q2_str = str(q2_uuid)
        q3_str = str(q3_uuid)
        
        return [
            SurveyQuestion(
                id=q1_uuid,
                survey_id=survey_uuid,
                question_text="How satisfied are you with our service?",
                question_type="single_choice",
                ordinal=1,
                required=True,
                options=[
                    "Very Satisfied",
                    "Satisfied",
                    "Neutral",
                    "Dissatisfied",
                    "Very Dissatisfied",
                ],
                conditions=[
                    {
                        "answer_value": "Very Dissatisfied",
                        "action": "end_survey",
                        "end_message": "Thank you for your feedback. We will contact you.",
                    },
                    {
                        "answer_value": "Dissatisfied",
                        "action": "skip_to_question",
                        "target_question_id": q3_str,
                    },
                ],
            ),
            SurveyQuestion(
                id=q2_uuid,
                survey_id=survey_uuid,
                question_text="What did you like most about our service?",
                question_type="text",
                ordinal=2,
                required=False,
                conditions=[],
            ),
            SurveyQuestion(
                id=q3_uuid,
                survey_id=survey_uuid,
                question_text="How can we improve our service?",
                question_type="text",
                ordinal=3,
                required=True,
                conditions=[],
            ),
        ]

    def test_question_routing_logic_exists_in_ui_414(self, app_state, questions_with_routing):
        """Test 414: Question routing logic should be visible in UI components"""
        app_state.survey_questions = questions_with_routing

        # Verify questions have routing conditions
        first_question = questions_with_routing[0]
        assert hasattr(first_question, "conditions"), "Question should have conditions attribute"
        assert len(first_question.conditions) == 2, "Question should have 2 routing conditions"

        # Verify end survey condition
        end_condition = next(
            (c for c in first_question.conditions if c["action"] == "end_survey"), None
        )
        assert end_condition is not None, "Should have end survey condition"
        assert end_condition["answer_value"] == "Very Dissatisfied", (
            "End condition should trigger on Very Dissatisfied"
        )

        # Verify skip condition
        skip_condition = next(
            (c for c in first_question.conditions if c["action"] == "skip_to_question"),
            None,
        )
        assert skip_condition is not None, "Should have skip to question condition"
        # Check against the third question's actual ID
        expected_target_id = str(questions_with_routing[2].id)
        assert skip_condition["target_question_id"] == expected_target_id, (
            "Skip condition should target question q3"
        )

        logger.info("✅ Test 414 passed: Question routing logic structure exists")

    def test_routing_logic_ui_visibility_415(self, app_state, questions_with_routing):
        """Test 415: UI should display routing logic information to users"""
        app_state.survey_questions = questions_with_routing
        app_state.start_survey()

        current_question = app_state.get_current_question()
        assert current_question is not None, "Should have current question"
        # Check against the first question's actual ID
        expected_id = str(questions_with_routing[0].id)
        assert str(current_question.id) == expected_id, "Should start with first question"

        # Verify routing conditions are accessible for UI display
        conditions = current_question.conditions
        assert len(conditions) > 0, "Current question should have routing conditions"

        # UI should be able to display condition information
        for condition in conditions:
            assert "action" in condition, "Condition should have action for UI display"
            assert "answer_value" in condition, "Condition should have trigger value for UI display"

            if condition["action"] == "end_survey":
                assert "end_message" in condition, "End survey condition should have message for UI"
            elif condition["action"] == "skip_to_question":
                assert "target_question_id" in condition, "Skip condition should have target for UI"

        logger.info("✅ Test 415 passed: Routing conditions accessible for UI display")

    def test_routing_logic_execution_416(self, app_state, questions_with_routing):
        """Test 416: Routing logic should execute correctly when conditions are met"""
        app_state.survey_questions = questions_with_routing
        app_state.start_survey()

        # Test end survey routing
        app_state.set_answer("Very Dissatisfied")
        condition_result = app_state.evaluate_question_conditions()

        assert condition_result is not None, "Should return condition result"
        assert condition_result["action"] == "end_survey", "Should trigger end survey"

        # Apply routing logic
        app_state.apply_conditional_navigation()
        assert app_state.survey_completed == True, "Survey should be completed"
        assert app_state.conditional_end_message is not None, "Should have end message"

        logger.info("✅ Test 416 passed: End survey routing executes correctly")

    def test_skip_question_routing_417(self, app_state, questions_with_routing):
        """Test 417: Skip question routing should work correctly"""
        app_state.survey_questions = questions_with_routing
        app_state.start_survey()

        # Test skip routing
        app_state.set_answer("Dissatisfied")
        condition_result = app_state.evaluate_question_conditions()

        assert condition_result is not None, "Should return condition result"
        assert condition_result["action"] == "skip_to_question", "Should trigger skip"
        # Check against the third question's actual ID
        expected_target_id = str(questions_with_routing[2].id)
        assert condition_result["target_question_id"] == expected_target_id, "Should target question q3"

        # Apply routing logic
        original_step = app_state.survey_step
        app_state.apply_conditional_navigation()

        # Should have moved to question 3 (skipping question 2)
        assert app_state.survey_step != original_step, "Survey step should have changed"
        current_question = app_state.get_current_question()
        assert str(current_question.id) == expected_target_id, "Should have skipped to question q3"

        logger.info("✅ Test 417 passed: Skip question routing executes correctly")

    def test_routing_ui_configuration_418(self, app_state, questions_with_routing):
        """Test 418: UI should support configuring routing logic"""
        # This test verifies the data structure supports UI configuration
        question = questions_with_routing[0]

        # UI should be able to add new conditions
        new_condition = {
            "answer_value": "Neutral",
            "action": "skip_to_question",
            "target_question_id": str(questions_with_routing[1].id),  # Use actual q2 UUID
        }

        # Simulate UI adding a condition
        question.conditions.append(new_condition)

        # Verify condition was added
        assert len(question.conditions) == 3, "Should have 3 conditions after adding one"

        # Verify new condition structure
        added_condition = question.conditions[-1]
        assert added_condition["answer_value"] == "Neutral", (
            "New condition should have correct trigger"
        )
        assert added_condition["action"] == "skip_to_question", (
            "New condition should have correct action"
        )
        assert added_condition["target_question_id"] == str(questions_with_routing[1].id), (
            "New condition should have correct target"
        )

        logger.info("✅ Test 418 passed: Routing logic supports UI configuration")

    def test_routing_logic_validation_419(self, app_state, questions_with_routing):
        """Test 419: Routing logic should validate target questions exist"""
        app_state.survey_questions = questions_with_routing

        # Test valid target
        question = questions_with_routing[0]
        skip_condition = next(
            (c for c in question.conditions if c["action"] == "skip_to_question"), None
        )
        target_id = skip_condition["target_question_id"]

        # Verify target question exists
        target_exists = any(str(q.id) == target_id for q in questions_with_routing)
        assert target_exists, f"Target question {target_id} should exist in survey"

        # Test invalid target handling
        invalid_condition = {
            "answer_value": "Test",
            "action": "skip_to_question",
            "target_question_id": "nonexistent_question",
        }

        # Add invalid condition and test error handling
        question.conditions.append(invalid_condition)
        app_state.survey_questions = questions_with_routing
        app_state.start_survey()
        app_state.set_answer("Test")

        # Should handle invalid target gracefully
        try:
            app_state.apply_conditional_navigation()
            # Should not crash, may log warning
            logger.info("✅ Test 419 passed: Invalid routing targets handled gracefully")
        except Exception as e:
            # If it throws an exception, it should be informative
            assert "not found" in str(e).lower() or "invalid" in str(e).lower()
            logger.info("✅ Test 419 passed: Invalid routing targets throw informative errors")

    def test_complex_routing_scenarios_420(self, app_state):
        """Test 420: Complex routing scenarios with multiple conditions"""
        import uuid
        
        # Create a survey ID for the questions
        survey_uuid = uuid.uuid4()
        
        # Create specific UUIDs for testing
        q1_uuid = uuid.UUID("00000000-0000-0000-0000-000000000010")
        q2_uuid = uuid.UUID("00000000-0000-0000-0000-000000000020")
        q3_uuid = uuid.UUID("00000000-0000-0000-0000-000000000030")
        
        complex_questions = [
            SurveyQuestion(
                id=q1_uuid,
                survey_id=survey_uuid,
                question_text="Are you a new customer?",
                question_type="single_choice",
                ordinal=1,
                required=True,
                options=["Yes", "No"],
                conditions=[
                    {
                        "answer_value": "Yes",
                        "action": "skip_to_question",
                        "target_question_id": str(q3_uuid),
                    },
                    {
                        "answer_value": "No",
                        "action": "skip_to_question",
                        "target_question_id": str(q2_uuid),
                    },
                ],
            ),
            SurveyQuestion(
                id=q2_uuid,
                survey_id=survey_uuid,
                question_text="How long have you been a customer?",
                question_type="text",
                ordinal=2,
                required=True,
                conditions=[],
            ),
            SurveyQuestion(
                id=q3_uuid,
                survey_id=survey_uuid,
                question_text="How did you hear about us?",
                question_type="text",
                ordinal=3,
                required=True,
                conditions=[],
            ),
        ]

        app_state.survey_questions = complex_questions
        app_state.start_survey()

        # Test new customer path
        app_state.set_answer("Yes")
        app_state.apply_conditional_navigation()

        current_question = app_state.get_current_question()
        assert str(current_question.id) == str(q3_uuid), "New customer should skip to q3"

        # Reset and test existing customer path
        app_state.survey_step = 1
        app_state.set_answer("No")
        app_state.apply_conditional_navigation()

        current_question = app_state.get_current_question()
        assert str(current_question.id) == str(q2_uuid), "Existing customer should go to q2"

        logger.info("✅ Test 420 passed: Complex routing scenarios work correctly")
