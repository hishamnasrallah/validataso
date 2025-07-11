"""Unit tests for WebSocket survey functionality."""

import asyncio
import json
import uuid
from datetime import datetime, timezone
from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from fastapi.testclient import TestClient

from Validata_app.api.websocket import (
    ConnectionManager,
    WebSocketMessage,
    SurveyCreateRequest,
    SurveyUpdateRequest,
    QuestionCreateRequest,
    SurveyResponseRequest,
    generate_survey_questions,
    handle_survey_create,
    handle_survey_update,
    handle_survey_delete,
    handle_survey_list,
    handle_survey_get,
    handle_question_create,
    handle_question_update,
    handle_question_delete,
    handle_survey_response_submit,
    handle_survey_responses_get,
    handle_survey_analytics,
)
from Validata_app.models.survey import Survey, StatusEnum
from Validata_app.models.survey_question import SurveyQuestion, QuestionTypeEnum
from Validata_app.models.survey_response import SurveyResponse
from Validata_app.models.user import User


class TestConnectionManager:
    """Test the WebSocket connection manager."""

    def setup_method(self):
        """Set up test fixtures."""
        self.manager = ConnectionManager()
        self.mock_websocket = AsyncMock()
        self.session_id = "test-session-123"
        self.user_id = "test-user-456"

    @pytest.mark.asyncio
    async def test_connect(self):
        """Test WebSocket connection."""
        connection_id = await self.manager.connect(
            self.mock_websocket, self.session_id, self.user_id
        )

        assert connection_id in self.manager.active_connections
        assert self.manager.active_connections[connection_id] == self.mock_websocket
        assert connection_id in self.manager.session_connections[self.session_id]
        assert connection_id in self.manager.user_connections[self.user_id]
        assert self.mock_websocket.accept.called

    @pytest.mark.asyncio
    async def test_connect_anonymous(self):
        """Test WebSocket connection without user ID."""
        connection_id = await self.manager.connect(self.mock_websocket, self.session_id)

        assert connection_id in self.manager.active_connections
        assert connection_id in self.manager.session_connections[self.session_id]
        assert self.user_id not in self.manager.user_connections

    def test_disconnect(self):
        """Test WebSocket disconnection."""
        # First connect
        asyncio.run(self.manager.connect(self.mock_websocket, self.session_id, self.user_id))
        connection_id = list(self.manager.active_connections.keys())[0]

        # Then disconnect
        self.manager.disconnect(connection_id, self.session_id, self.user_id)

        assert connection_id not in self.manager.active_connections
        assert self.session_id not in self.manager.session_connections
        assert self.user_id not in self.manager.user_connections

    @pytest.mark.asyncio
    async def test_send_personal_message(self):
        """Test sending personal message."""
        connection_id = await self.manager.connect(self.mock_websocket, self.session_id)
        message = {"type": "test", "data": "test"}

        await self.manager.send_personal_message(message, connection_id)

        self.mock_websocket.send_text.assert_called_once_with(json.dumps(message))

    @pytest.mark.asyncio
    async def test_broadcast_to_session(self):
        """Test broadcasting to session."""
        # Connect multiple clients to same session
        ws1 = AsyncMock()
        ws2 = AsyncMock()
        connection_id1 = await self.manager.connect(ws1, self.session_id)
        connection_id2 = await self.manager.connect(ws2, self.session_id)

        message = {"type": "broadcast", "data": "test"}
        await self.manager.broadcast_to_session(message, self.session_id)

        ws1.send_text.assert_called_once_with(json.dumps(message))
        ws2.send_text.assert_called_once_with(json.dumps(message))

    @pytest.mark.asyncio
    async def test_broadcast_to_user(self):
        """Test broadcasting to user."""
        # Connect multiple clients for same user
        ws1 = AsyncMock()
        ws2 = AsyncMock()
        connection_id1 = await self.manager.connect(ws1, "session1", self.user_id)
        connection_id2 = await self.manager.connect(ws2, "session2", self.user_id)

        message = {"type": "user_broadcast", "data": "test"}
        await self.manager.broadcast_to_user(message, self.user_id)

        ws1.send_text.assert_called_once_with(json.dumps(message))
        ws2.send_text.assert_called_once_with(json.dumps(message))


class TestSurveyGeneration:
    """Test survey question generation."""

    @pytest.mark.asyncio
    async def test_generate_survey_questions_success(self):
        """Test successful survey question generation."""
        mock_response = """[
            {
                "question_text": "How satisfied are you with our service?",
                "question_type": "rating",
                "required": true,
                "description": "Rate your satisfaction level",
                "options": []
            },
            {
                "question_text": "What improvements would you suggest?",
                "question_type": "text",
                "required": false,
                "description": "Please provide detailed feedback",
                "options": []
            }
        ]"""

        with patch("Validata_app.api.websocket.stream_ai_response") as mock_stream:
            mock_stream.return_value.__aiter__.return_value = [mock_response]

            questions = await generate_survey_questions("Customer satisfaction survey")

            assert len(questions) == 2
            assert questions[0]["question_text"] == "How satisfied are you with our service?"
            assert questions[0]["question_type"] == "rating"
            assert questions[1]["question_text"] == "What improvements would you suggest?"
            assert questions[1]["question_type"] == "text"

    @pytest.mark.asyncio
    async def test_generate_survey_questions_json_error(self):
        """Test survey question generation with JSON parsing error."""
        mock_response = "Invalid JSON response"

        with patch("Validata_app.api.websocket.stream_ai_response") as mock_stream:
            mock_stream.return_value.__aiter__.return_value = [mock_response]

            questions = await generate_survey_questions("Customer satisfaction survey")

            assert len(questions) == 1
            assert "Please provide feedback about" in questions[0]["question_text"]
            assert questions[0]["question_type"] == "text"


class TestSurveyHandlers:
    """Test survey-related WebSocket handlers."""

    def setup_method(self):
        """Set up test fixtures."""
        self.manager = ConnectionManager()
        self.connection_id = "test-connection-123"
        self.session_id = "test-session-456"
        self.user_id = "test-user-789"

        # Mock database session
        self.mock_db = MagicMock()

        # Mock user
        self.mock_user = User(
            id=uuid.UUID(self.user_id),
            email="test@example.com",
            hashed_password="hashed_password",
            role="user",
        )

        # Mock survey
        self.mock_survey = Survey(
            id=uuid.uuid4(),
            user_id=uuid.UUID(self.user_id),
            title="Test Survey",
            description="Test Description",
            topic="Test Topic",
            status=StatusEnum.draft,
            created_at=datetime.now(timezone.utc),
            updated_at=datetime.now(timezone.utc),
        )

    @pytest.mark.asyncio
    async def test_handle_survey_create_success(self):
        """Test successful survey creation."""
        survey_data = {
            "title": "New Survey",
            "description": "Survey description",
            "topic": "Customer Feedback",
            "meta_prompt": "Create a customer feedback survey",
            "ai_provider": "ollama",
            "model": "deepseek-r1:latest",
        }

        message = WebSocketMessage(
            type="survey_create", session_id=self.session_id, data=survey_data
        )

        with (
            patch("Validata_app.api.websocket.get_db") as mock_get_db,
            patch("Validata_app.services.survey_service.create_survey_meta_prompt") as mock_create,
        ):

            mock_get_db.return_value.__next__.return_value = self.mock_db
            self.mock_db.query.return_value.filter.return_value.first.return_value = self.mock_user
            mock_create.return_value = self.mock_survey

            await handle_survey_create(message, self.connection_id, self.session_id, self.user_id)

            # Verify the service was called
            mock_create.assert_called_once()

    @pytest.mark.asyncio
    async def test_handle_survey_create_no_auth(self):
        """Test survey creation without authentication."""
        message = WebSocketMessage(
            type="survey_create", session_id=self.session_id, data={"title": "Test"}
        )

        with patch.object(self.manager, "send_personal_message") as mock_send:
            await handle_survey_create(message, self.connection_id, self.session_id, None)

            mock_send.assert_called_once()
            call_args = mock_send.call_args[0]
            assert call_args[1]["type"] == "error"
            assert "Authentication required" in call_args[1]["error"]

    @pytest.mark.asyncio
    async def test_handle_survey_list_success(self):
        """Test successful survey list retrieval."""
        message = WebSocketMessage(type="survey_list", session_id=self.session_id, data={})

        with patch("Validata_app.api.websocket.get_db") as mock_get_db:
            mock_get_db.return_value.__next__.return_value = self.mock_db
            self.mock_db.query.return_value.filter.return_value.all.return_value = [
                self.mock_survey
            ]

            with patch.object(self.manager, "send_personal_message") as mock_send:
                await handle_survey_list(message, self.connection_id, self.session_id, self.user_id)

                mock_send.assert_called_once()
                call_args = mock_send.call_args[0]
                assert call_args[1]["type"] == "survey_list"
                assert len(call_args[1]["surveys"]) == 1
                assert call_args[1]["surveys"][0]["title"] == "Test Survey"

    @pytest.mark.asyncio
    async def test_handle_survey_get_success(self):
        """Test successful survey retrieval."""
        survey_id = str(self.mock_survey.id)
        message = WebSocketMessage(
            type="survey_get", session_id=self.session_id, data={"survey_id": survey_id}
        )

        # Mock question
        mock_question = SurveyQuestion(
            id=uuid.uuid4(),
            survey_id=self.mock_survey.id,
            question_text="Test Question",
            question_type=QuestionTypeEnum.text,
            required=True,
            ordinal=1,
        )

        with patch("Validata_app.api.websocket.get_db") as mock_get_db:
            mock_get_db.return_value.__next__.return_value = self.mock_db
            self.mock_db.query.return_value.filter.return_value.first.side_effect = [
                self.mock_survey,
                mock_question,
            ]
            self.mock_db.query.return_value.filter.return_value.all.return_value = [mock_question]

            with patch.object(self.manager, "send_personal_message") as mock_send:
                await handle_survey_get(message, self.connection_id, self.session_id, self.user_id)

                mock_send.assert_called_once()
                call_args = mock_send.call_args[0]
                assert call_args[1]["type"] == "survey_get"
                assert call_args[1]["survey"]["id"] == survey_id
                assert len(call_args[1]["questions"]) == 1
                assert call_args[1]["questions"][0]["question_text"] == "Test Question"


class TestQuestionHandlers:
    """Test question-related WebSocket handlers."""

    def setup_method(self):
        """Set up test fixtures."""
        self.manager = ConnectionManager()
        self.connection_id = "test-connection-123"
        self.session_id = "test-session-456"
        self.user_id = "test-user-789"
        self.survey_id = str(uuid.uuid4())
        self.question_id = str(uuid.uuid4())

        # Mock database session
        self.mock_db = MagicMock()

        # Mock survey
        self.mock_survey = Survey(
            id=uuid.UUID(self.survey_id),
            user_id=uuid.UUID(self.user_id),
            title="Test Survey",
            status=StatusEnum.draft,
        )

        # Mock question
        self.mock_question = SurveyQuestion(
            id=uuid.UUID(self.question_id),
            survey_id=uuid.UUID(self.survey_id),
            question_text="Test Question",
            question_type=QuestionTypeEnum.text,
            required=True,
            ordinal=1,
        )

    @pytest.mark.asyncio
    async def test_handle_question_create_success(self):
        """Test successful question creation."""
        question_data = {
            "survey_id": self.survey_id,
            "question_text": "New Question",
            "question_type": "text",
            "required": True,
            "description": "Question description",
            "options": [],
            "ordinal": 1,
        }

        message = WebSocketMessage(
            type="question_create", session_id=self.session_id, data=question_data
        )

        with (
            patch("Validata_app.api.websocket.get_db") as mock_get_db,
            patch("Validata_app.services.survey_service.get_survey") as mock_get_survey,
        ):

            mock_get_db.return_value.__next__.return_value = self.mock_db
            mock_get_survey.return_value = self.mock_survey
            self.mock_db.add.return_value = None
            self.mock_db.commit.return_value = None
            self.mock_db.refresh.return_value = None

            with patch.object(self.manager, "send_personal_message") as mock_send:
                await handle_question_create(
                    message, self.connection_id, self.session_id, self.user_id
                )

                mock_send.assert_called_once()
                call_args = mock_send.call_args[0]
                assert call_args[1]["type"] == "question_created"
                assert call_args[1]["question"]["question_text"] == "New Question"

    @pytest.mark.asyncio
    async def test_handle_question_update_success(self):
        """Test successful question update."""
        update_data = {
            "question_id": self.question_id,
            "update_data": {"question_text": "Updated Question", "required": False},
        }

        message = WebSocketMessage(
            type="question_update", session_id=self.session_id, data=update_data
        )

        with (
            patch("Validata_app.api.websocket.get_db") as mock_get_db,
            patch("Validata_app.services.survey_service.get_survey") as mock_get_survey,
        ):

            mock_get_db.return_value.__next__.return_value = self.mock_db
            self.mock_db.query.return_value.filter.return_value.first.return_value = (
                self.mock_question
            )
            mock_get_survey.return_value = self.mock_survey
            self.mock_db.commit.return_value = None
            self.mock_db.refresh.return_value = None

            with patch.object(self.manager, "send_personal_message") as mock_send:
                await handle_question_update(
                    message, self.connection_id, self.session_id, self.user_id
                )

                mock_send.assert_called_once()
                call_args = mock_send.call_args[0]
                assert call_args[1]["type"] == "question_updated"
                assert call_args[1]["question"]["question_text"] == "Updated Question"


class TestResponseHandlers:
    """Test response-related WebSocket handlers."""

    def setup_method(self):
        """Set up test fixtures."""
        self.manager = ConnectionManager()
        self.connection_id = "test-connection-123"
        self.session_id = "test-session-456"
        self.user_id = "test-user-789"
        self.survey_id = str(uuid.uuid4())

        # Mock database session
        self.mock_db = MagicMock()

        # Mock survey
        self.mock_survey = Survey(
            id=uuid.UUID(self.survey_id),
            user_id=uuid.UUID(self.user_id),
            title="Test Survey",
            status=StatusEnum.active,
            is_published=True,
        )

        # Mock response
        self.mock_response = SurveyResponse(
            id=uuid.uuid4(),
            survey_id=uuid.UUID(self.survey_id),
            responses={"question1": "answer1"},
            respondent_name="Test User",
            respondent_email="test@example.com",
            submitted_at=datetime.now(timezone.utc),
        )

    @pytest.mark.asyncio
    async def test_handle_survey_response_submit_success(self):
        """Test successful survey response submission."""
        response_data = {
            "survey_id": self.survey_id,
            "responses": {"question1": "answer1"},
            "respondent_name": "Test User",
            "respondent_email": "test@example.com",
        }

        message = WebSocketMessage(
            type="survey_response_submit", session_id=self.session_id, data=response_data
        )

        with patch("Validata_app.api.websocket.get_db") as mock_get_db:
            mock_get_db.return_value.__next__.return_value = self.mock_db
            self.mock_db.query.return_value.filter.return_value.first.return_value = (
                self.mock_survey
            )
            self.mock_db.add.return_value = None
            self.mock_db.commit.return_value = None
            self.mock_db.refresh.return_value = None

            with patch.object(self.manager, "send_personal_message") as mock_send:
                await handle_survey_response_submit(message, self.connection_id, self.session_id)

                mock_send.assert_called_once()
                call_args = mock_send.call_args[0]
                assert call_args[1]["type"] == "survey_response_submitted"

    @pytest.mark.asyncio
    async def test_handle_survey_responses_get_success(self):
        """Test successful survey responses retrieval."""
        message = WebSocketMessage(
            type="survey_responses_get",
            session_id=self.session_id,
            data={"survey_id": self.survey_id},
        )

        with (
            patch("Validata_app.api.websocket.get_db") as mock_get_db,
            patch("Validata_app.services.survey_service.get_survey") as mock_get_survey,
        ):

            mock_get_db.return_value.__next__.return_value = self.mock_db
            mock_get_survey.return_value = self.mock_survey
            self.mock_db.query.return_value.filter.return_value.all.return_value = [
                self.mock_response
            ]

            with patch.object(self.manager, "send_personal_message") as mock_send:
                await handle_survey_responses_get(
                    message, self.connection_id, self.session_id, self.user_id
                )

                mock_send.assert_called_once()
                call_args = mock_send.call_args[0]
                assert call_args[1]["type"] == "survey_responses_get"
                assert len(call_args[1]["responses"]) == 1
                assert call_args[1]["total_count"] == 1

    @pytest.mark.asyncio
    async def test_handle_survey_analytics_success(self):
        """Test successful survey analytics retrieval."""
        message = WebSocketMessage(
            type="survey_analytics", session_id=self.session_id, data={"survey_id": self.survey_id}
        )

        with (
            patch("Validata_app.api.websocket.get_db") as mock_get_db,
            patch("Validata_app.services.survey_service.get_survey") as mock_get_survey,
        ):

            mock_get_db.return_value.__next__.return_value = self.mock_db
            mock_get_survey.return_value = self.mock_survey
            self.mock_db.query.return_value.filter.return_value.all.return_value = [
                self.mock_response
            ]

            with patch.object(self.manager, "send_personal_message") as mock_send:
                await handle_survey_analytics(
                    message, self.connection_id, self.session_id, self.user_id
                )

                mock_send.assert_called_once()
                call_args = mock_send.call_args[0]
                assert call_args[1]["type"] == "survey_analytics"
                assert call_args[1]["analytics"]["total_responses"] == 1
                assert call_args[1]["analytics"]["completion_rate"] == 100.0


class TestWebSocketMessageModels:
    """Test WebSocket message models."""

    def test_websocket_message_creation(self):
        """Test WebSocket message model creation."""
        data = {"key": "value"}
        message = WebSocketMessage(type="test_message", session_id="test-session", data=data)

        assert message.type == "test_message"
        assert message.session_id == "test-session"
        assert message.data == data

    def test_survey_create_request_creation(self):
        """Test survey create request model creation."""
        request = SurveyCreateRequest(
            title="Test Survey",
            description="Test Description",
            topic="Test Topic",
            meta_prompt="Create a test survey",
            ai_provider="ollama",
            model="deepseek-r1:latest",
        )

        assert request.title == "Test Survey"
        assert request.description == "Test Description"
        assert request.topic == "Test Topic"
        assert request.meta_prompt == "Create a test survey"
        assert request.ai_provider == "ollama"
        assert request.model == "deepseek-r1:latest"

    def test_question_create_request_creation(self):
        """Test question create request model creation."""
        request = QuestionCreateRequest(
            survey_id="test-survey-id",
            question_text="Test Question",
            question_type="text",
            required=True,
            description="Question description",
            options=["option1", "option2"],
            ordinal=1,
        )

        assert request.survey_id == "test-survey-id"
        assert request.question_text == "Test Question"
        assert request.question_type == "text"
        assert request.required is True
        assert request.description == "Question description"
        assert request.options == ["option1", "option2"]
        assert request.ordinal == 1

    def test_survey_response_request_creation(self):
        """Test survey response request model creation."""
        responses = {"question1": "answer1", "question2": "answer2"}
        request = SurveyResponseRequest(
            survey_id="test-survey-id",
            responses=responses,
            respondent_name="Test User",
            respondent_email="test@example.com",
        )

        assert request.survey_id == "test-survey-id"
        assert request.responses == responses
        assert request.respondent_name == "Test User"
        assert request.respondent_email == "test@example.com"
