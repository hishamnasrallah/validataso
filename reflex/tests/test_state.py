import pytest
from unittest.mock import patch, MagicMock
from surveychat_app.state import AppState, Survey, Question
import uuid

class TestAppStateBasics:
    """Test basic AppState functionality"""
    
    def test_state_initialization(self, app_state):
        """Test that AppState initializes with correct defaults"""
        assert app_state.current_survey.id == ""
        assert app_state.current_survey.title == ""
        assert app_state.current_survey_id == ""
        assert app_state.current_survey_public_url == ""
        assert app_state.survey_topic == ""
        assert app_state.survey_questions == []
        assert app_state.saved_surveys == []
        assert app_state.current_view_mode == "builder"
        assert app_state.mobile_view == "builder"  # Actual default is "builder"
    
    def test_set_view_mode(self, app_state):
        """Test setting view mode"""
        app_state.set_view_mode("responses")
        assert app_state.current_view_mode == "responses"
        
        app_state.set_view_mode("builder")
        assert app_state.current_view_mode == "builder"
    
    def test_set_mobile_view(self, app_state):
        """Test setting mobile view"""
        app_state.set_mobile_view(True)
        assert app_state.mobile_view == True
        
        app_state.set_mobile_view(False)
        assert app_state.mobile_view == False

class TestSurveyManagement:
    """Test survey management functionality"""
    
    def test_reset_survey(self, app_state):
        """Test resetting survey state"""
        # First add some data
        app_state.add_question("Test question", "text")
        app_state.current_survey.title = "Test Survey"
        
        app_state.reset_survey()
        
        assert app_state.current_survey.id == ""
        assert app_state.current_survey.title == ""
        assert app_state.current_survey.description == ""
        assert app_state.current_survey.is_published == False
        assert app_state.survey_questions == []
    
    def test_select_survey_by_title(self, app_state):
        """Test selecting a survey by title"""
        # Add some surveys to the saved_surveys list
        survey1 = Survey(id="1", title="Survey One", description="First survey")
        survey2 = Survey(id="2", title="Survey Two", description="Second survey")
        app_state.saved_surveys = [survey1, survey2]
        
        app_state.select_survey_by_title("Survey Two")
        
        assert app_state.current_survey.id == "2"
        assert app_state.current_survey.title == "Survey Two"
        assert app_state.current_survey_id == "2"
    
    def test_select_nonexistent_survey(self, app_state):
        """Test selecting a survey that doesn't exist"""
        survey1 = Survey(id="1", title="Survey One")
        app_state.saved_surveys = [survey1]
        
        # This should not crash and should not change current survey
        original_id = app_state.current_survey_id
        app_state.select_survey_by_title("Nonexistent Survey")
        assert app_state.current_survey_id == original_id
    
    @patch('requests.post')
    def test_save_current_survey_success(self, mock_post, app_state):
        """Test saving current survey successfully"""
        # Mock successful API response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_post.return_value = mock_response
        
        # Set up current survey
        app_state.current_survey = Survey(
            id="test-survey",
            title="Test Survey",
            description="A test survey"
        )
        app_state.survey_questions = [
            Question(
                id="q1",
                question_text="Test question?",
                question_type="text",
                ordinal=1,
                required=True
            )
        ]
        
        result = app_state.save_current_survey()
        
        assert result == True
        mock_post.assert_called_once()
        
        # Verify the API call
        call_args = mock_post.call_args
        assert call_args[1]['json']['title'] == "Test Survey"
        assert call_args[1]['json']['description'] == "A test survey"
        assert len(call_args[1]['json']['questions']) == 1
    
    @patch('requests.post')
    def test_save_current_survey_failure(self, mock_post, app_state):
        """Test saving current survey with API failure"""
        # Mock failed API response
        mock_response = MagicMock()
        mock_response.status_code = 500
        mock_post.return_value = mock_response
        
        app_state.current_survey = Survey(title="Test Survey")
        
        result = app_state.save_current_survey()
        
        assert result == False
    
    @patch('requests.post')
    def test_publish_survey(self, mock_post, app_state):
        """Test publishing a survey"""
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_post.return_value = mock_response
        
        app_state.current_survey = Survey(
            id="test-survey",
            title="Test Survey",
            is_published=False
        )
        
        result = app_state.publish_survey()
        
        assert result == True
        assert app_state.current_survey.is_published == True
        assert app_state.current_survey_public_url == "/survey/test-survey"
    
    @patch('requests.post')
    def test_unpublish_survey(self, mock_post, app_state):
        """Test unpublishing a survey"""
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_post.return_value = mock_response
        
        app_state.current_survey = Survey(
            id="test-survey",
            title="Test Survey",
            is_published=True
        )
        app_state.current_survey_public_url = "/survey/test-survey"
        
        result = app_state.unpublish_survey()
        
        assert result == True
        assert app_state.current_survey.is_published == False
        assert app_state.current_survey_public_url == ""

class TestQuestionManagement:
    """Test question management functionality"""
    
    def test_add_question(self, app_state):
        """Test adding a new question"""
        app_state.add_question()
        
        assert len(app_state.survey_questions) == 1
        question = app_state.survey_questions[0]
        assert question.id != ""  # Should have a UUID
        assert question.question_text == "New question..."  # Actual default
        assert question.question_type == "multiple_choice"  # Actual default
        assert question.ordinal == 1
        assert question.required == True  # Actual default is True
    
    def test_add_multiple_questions(self, app_state):
        """Test adding multiple questions"""
        app_state.add_question()
        app_state.add_question()
        app_state.add_question()
        
        assert len(app_state.survey_questions) == 3
        
        # Check ordinals are correct
        for i, question in enumerate(app_state.survey_questions):
            assert question.ordinal == i + 1
    
    def test_delete_question(self, app_state):
        """Test deleting a question"""
        # Add some questions first
        app_state.add_question()
        app_state.add_question()
        app_state.add_question()
        
        assert len(app_state.survey_questions) == 3
        
        # Delete the middle question (index 1)
        app_state.delete_question(1)
        
        assert len(app_state.survey_questions) == 2
    
    def test_delete_nonexistent_question(self, app_state):
        """Test deleting a question that doesn't exist"""
        app_state.add_question()
        original_count = len(app_state.survey_questions)
        
        # Try to delete a non-existent question (index out of bounds)
        app_state.delete_question(999)
        
        # Should not change the number of questions
        assert len(app_state.survey_questions) == original_count
    
    def test_update_question_text(self, app_state):
        """Test updating a question's text"""
        app_state.add_question()
        original_id = app_state.survey_questions[0].id
        
        # Update the question text
        app_state.update_question_text(0, "Updated question text")
        
        updated_question = app_state.survey_questions[0]
        assert updated_question.id == original_id
        assert updated_question.question_text == "Updated question text"
    
    def test_update_question_type(self, app_state):
        """Test updating question type"""
        app_state.add_question()
        
        app_state.update_question_type(0, "text")
        
        assert app_state.survey_questions[0].question_type == "text"
    
    def test_add_question_option(self, app_state):
        """Test adding question options"""
        app_state.add_question()
        
        # Add some options
        app_state.add_question_option(0, "Option 1")
        app_state.add_question_option(0, "Option 2")
        app_state.add_question_option(0, "Option 3")
        
        assert len(app_state.survey_questions[0].options) == 3
        assert "Option 1" in app_state.survey_questions[0].options

class TestSurveyOperations:
    """Test survey CRUD operations"""
    
    def test_edit_survey(self, app_state):
        """Test editing an existing survey"""
        # Add a survey to saved_surveys
        survey = Survey(
            id="edit-test",
            title="Survey to Edit",
            description="Original description"
        )
        app_state.saved_surveys = [survey]
        
        app_state.edit_survey("edit-test")
        
        assert app_state.current_survey_id == "edit-test"
        assert app_state.current_survey.title == "Survey to Edit"
        assert app_state.current_view_mode == "builder"
    
    def test_duplicate_survey(self, app_state):
        """Test duplicating an existing survey"""
        # Add a survey to saved_surveys
        original_survey = Survey(
            id="original-survey",
            title="Original Survey",
            description="Original description",
            is_published=True
        )
        app_state.saved_surveys = [original_survey]
        
        app_state.duplicate_survey("original-survey")
        
        # Should add a new survey to saved_surveys
        assert len(app_state.saved_surveys) == 2
        
        # Find the duplicated survey
        duplicated_survey = None
        for survey in app_state.saved_surveys:
            if survey.id != "original-survey":
                duplicated_survey = survey
                break
        
        assert duplicated_survey is not None
        assert duplicated_survey.title == "Original Survey (Copy)"
        assert duplicated_survey.description == "Original description"
        assert duplicated_survey.is_published == False  # Copies are drafts
    
    def test_delete_survey(self, app_state):
        """Test deleting a survey"""
        # Add surveys to saved_surveys
        survey1 = Survey(id="1", title="Survey 1")
        survey2 = Survey(id="2", title="Survey 2")
        app_state.saved_surveys = [survey1, survey2]
        app_state.current_survey_id = "1"
        
        app_state.delete_survey("1")
        
        # Should be removed from saved_surveys
        assert len(app_state.saved_surveys) == 1
        assert app_state.saved_surveys[0].id == "2"
        
        # Should reset current survey if it was the one being edited
        # Note: current_survey_id is not reset by reset_survey(), only current_survey
        assert app_state.current_survey.id == ""  # Survey object is reset
        assert app_state.current_survey.title == ""

class TestUtilityFunctions:
    """Test utility functions"""
    
    def test_copy_to_clipboard(self, app_state):
        """Test clipboard functionality"""
        result = app_state.copy_to_clipboard("test text")
        # This is a mock function, should always return True
        assert result == True
    
    @patch('requests.get')
    def test_load_saved_surveys_success(self, mock_get, app_state):
        """Test loading surveys from API successfully"""
        # Mock successful API response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = [
            {
                "id": "1",
                "title": "Survey 1",
                "description": "Description 1",
                "welcome_title": "Welcome 1",
                "welcome_message": "Welcome message 1",
                "thank_you_message": "Thank you 1",
                "topic": "topic1",
                "is_published": True,
                "created_at": "2024-01-01T00:00:00"
            },
            {
                "id": "2",
                "title": "Survey 2",
                "description": "Description 2",
                "welcome_title": "Welcome 2",
                "welcome_message": "Welcome message 2",
                "thank_you_message": "Thank you 2",
                "topic": "topic2",
                "is_published": False,
                "created_at": "2024-01-02T00:00:00"
            }
        ]
        mock_get.return_value = mock_response
        
        app_state.load_saved_surveys()
        
        assert len(app_state.saved_surveys) == 2
        assert app_state.saved_surveys[0].title == "Survey 1"
        assert app_state.saved_surveys[1].title == "Survey 2"
        assert app_state.saved_surveys[0].is_published == True
        assert app_state.saved_surveys[1].is_published == False
    
    @patch('requests.get')
    def test_load_saved_surveys_failure(self, mock_get, app_state):
        """Test loading surveys from API with failure"""
        # Mock failed API response
        mock_response = MagicMock()
        mock_response.status_code = 500
        mock_get.return_value = mock_response
        
        original_surveys = app_state.saved_surveys.copy()
        app_state.load_saved_surveys()
        
        # Should not change saved_surveys on failure
        assert app_state.saved_surveys == original_surveys

class TestEdgeCases:
    """Test edge cases and error conditions"""
    
    def test_update_nonexistent_question(self, app_state):
        """Test updating a question that doesn't exist"""
        app_state.add_question()
        original_question = app_state.survey_questions[0].question_text
        
        # Try to update non-existent question (index out of bounds)
        app_state.update_question_text(999, "New text")
        
        # Original question should be unchanged
        assert app_state.survey_questions[0].question_text == original_question
    
    def test_save_survey_without_title(self, app_state):
        """Test saving a survey without a title"""
        app_state.current_survey = Survey(id="", title="", description="No title")
        
        with patch('requests.post') as mock_post:
            mock_response = MagicMock()
            mock_response.status_code = 200
            mock_post.return_value = mock_response
            
            app_state.save_current_survey()
            
            # Should assign a default title
            call_args = mock_post.call_args
            assert "Survey" in call_args[1]['json']['title']
    
    def test_survey_operations_with_empty_state(self, app_state):
        """Test survey operations when state is empty"""
        # These should not crash
        app_state.edit_survey("nonexistent-id")
        app_state.duplicate_survey("nonexistent-id")
        app_state.delete_survey("nonexistent-id")
        
        # State should remain in valid condition
        assert isinstance(app_state.saved_surveys, list)
        assert isinstance(app_state.survey_questions, list) 