"""Unit tests for WebSocket chat functionality."""

import json
import uuid
from unittest.mock import AsyncMock, MagicMock, patch
import pytest
from fastapi.testclient import TestClient

from Validata_app.api.websocket import (
    ConnectionManager,
    create_or_get_chat_session,
    save_chat_message,
    get_chat_history,
    handle_chat_message,
    handle_chat_session_create,
    handle_chat_history,
    WebSocketMessage,
    ChatSessionCreateRequest,
    ChatHistoryRequest,
)
from Validata_app.models.chat_message import ChatMessage
from Validata_app.models.chat_session import ChatSession


class TestConnectionManager:
    """Test the WebSocket connection manager."""

    def test_connection_manager_init(self):
        """Test connection manager initialization."""
        manager = ConnectionManager()
        assert manager.active_connections == {}
        assert manager.session_connections == {}
        assert manager.user_connections == {}
        assert manager.chat_sessions == {}

    @pytest.mark.asyncio
    async def test_connect(self):
        """Test WebSocket connection."""
        manager = ConnectionManager()
        websocket = AsyncMock()

        connection_id = await manager.connect(websocket, "session1", "user1")

        assert connection_id in manager.active_connections
        assert connection_id in manager.session_connections["session1"]
        assert connection_id in manager.user_connections["user1"]
        websocket.accept.assert_called_once()

    def test_disconnect(self):
        """Test WebSocket disconnection."""
        manager = ConnectionManager()
        manager.active_connections["conn1"] = AsyncMock()
        manager.session_connections["session1"] = ["conn1"]
        manager.user_connections["user1"] = ["conn1"]
        manager.chat_sessions["conn1"] = "chat1"

        manager.disconnect("conn1", "session1", "user1")

        assert "conn1" not in manager.active_connections
        # The session should be removed when no connections remain
        assert "session1" not in manager.session_connections
        assert "conn1" not in manager.user_connections["user1"]
        assert "conn1" not in manager.chat_sessions

    def test_set_get_chat_session(self):
        """Test chat session management."""
        manager = ConnectionManager()

        manager.set_chat_session("conn1", "chat1")
        assert manager.get_chat_session("conn1") == "chat1"
        assert manager.get_chat_session("nonexistent") is None


class TestChatSessionFunctions:
    """Test chat session database functions."""

    def test_create_or_get_chat_session_new(self):
        """Test creating a new chat session."""
        db = MagicMock()
        # Set up the mock chain properly - first() returns None for new session
        mock_query = MagicMock()
        mock_filter1 = MagicMock()
        mock_filter2 = MagicMock()
        mock_filter2.first.return_value = None  # No existing session found

        mock_filter1.filter.return_value = mock_filter2
        mock_query.filter.return_value = mock_filter1
        db.query.return_value = mock_query

        # Use valid UUIDs
        user_id = str(uuid.uuid4())
        survey_id = str(uuid.uuid4())

        session = create_or_get_chat_session(db, user_id, survey_id)

        assert session is not None
        db.add.assert_called_once()
        db.commit.assert_called_once()
        db.refresh.assert_called_once()

    def test_create_or_get_chat_session_existing(self):
        """Test getting an existing chat session."""
        db = MagicMock()
        existing_session = MagicMock()

        # Set up the mock chain properly - first() returns existing session
        mock_query = MagicMock()
        mock_filter1 = MagicMock()
        mock_filter2 = MagicMock()
        mock_filter2.first.return_value = existing_session  # Existing session found

        mock_filter1.filter.return_value = mock_filter2
        mock_query.filter.return_value = mock_filter1
        db.query.return_value = mock_query

        # Use valid UUIDs
        user_id = str(uuid.uuid4())
        survey_id = str(uuid.uuid4())

        session = create_or_get_chat_session(db, user_id, survey_id)

        assert session == existing_session
        db.add.assert_not_called()

    def test_save_chat_message(self):
        """Test saving a chat message."""
        db = MagicMock()

        # Use valid UUID
        chat_session_id = str(uuid.uuid4())

        message = save_chat_message(
            db=db,
            chat_session_id=chat_session_id,
            role="user",
            content="Hello",
            message_type="text",
        )

        assert message is not None
        db.add.assert_called_once()
        db.commit.assert_called_once()
        db.refresh.assert_called_once()

    def test_get_chat_history(self):
        """Test getting chat history."""
        db = MagicMock()
        mock_messages = [MagicMock(), MagicMock()]
        db.query.return_value.filter.return_value.order_by.return_value.offset.return_value.limit.return_value.all.return_value = (
            mock_messages
        )

        # Use valid UUID
        chat_session_id = str(uuid.uuid4())

        messages = get_chat_history(db, chat_session_id, limit=10, offset=0)

        assert len(messages) == 2
        db.query.assert_called_once()


class TestChatMessageHandlers:
    """Test chat message handlers."""

    @pytest.mark.asyncio
    async def test_handle_chat_session_create_success(self):
        """Test successful chat session creation."""
        message = WebSocketMessage(
            type="chat_session_create", session_id="session1", data={"survey_id": "survey1"}
        )
        connection_id = "conn1"
        session_id = "session1"
        user_id = "user1"

        with (
            patch("Validata_app.api.websocket.get_db") as mock_get_db,
            patch("Validata_app.api.websocket.create_or_get_chat_session") as mock_create_session,
            patch("Validata_app.api.websocket.manager") as mock_manager,
        ):

            mock_db = MagicMock()
            mock_get_db.return_value = iter([mock_db])
            mock_session = MagicMock()
            mock_session.id = "chat1"
            mock_session.user_id = "user1"
            mock_session.survey_id = "survey1"
            mock_create_session.return_value = mock_session
            mock_manager.send_personal_message = AsyncMock()

            await handle_chat_session_create(message, connection_id, session_id, user_id)

            # Check that the function was called with keyword arguments
            mock_create_session.assert_called_once()
            call_args = mock_create_session.call_args
            assert call_args[1]["user_id"] == "user1"
            assert call_args[1]["survey_id"] == "survey1"
            mock_manager.set_chat_session.assert_called_once_with(connection_id, "chat1")

    @pytest.mark.asyncio
    async def test_handle_chat_session_create_no_auth(self):
        """Test chat session creation without authentication."""
        message = WebSocketMessage(type="chat_session_create", session_id="session1", data={})
        connection_id = "conn1"
        session_id = "session1"
        user_id = None

        with patch("Validata_app.api.websocket.manager") as mock_manager:
            mock_manager.send_personal_message = AsyncMock()
            await handle_chat_session_create(message, connection_id, session_id, user_id)

            mock_manager.send_personal_message.assert_called_once()
            call_args = mock_manager.send_personal_message.call_args[0]
            assert call_args[1] == connection_id
            assert call_args[0]["type"] == "error"

    @pytest.mark.asyncio
    async def test_handle_chat_history_success(self):
        """Test successful chat history retrieval."""
        message = WebSocketMessage(
            type="chat_history",
            session_id="session1",
            data={"chat_session_id": "chat1", "limit": 10, "offset": 0},
        )
        connection_id = "conn1"
        session_id = "session1"
        user_id = "user1"

        with (
            patch("Validata_app.api.websocket.get_db") as mock_get_db,
            patch("Validata_app.api.websocket.get_chat_history") as mock_get_history,
            patch("Validata_app.api.websocket.manager") as mock_manager,
        ):

            mock_db = MagicMock()
            mock_get_db.return_value = iter([mock_db])
            mock_messages = [
                MagicMock(
                    id="msg1",
                    role="user",
                    content="Hello",
                    message_type="text",
                    question_data={},
                    token_count=5,
                    created_at=None,
                )
            ]
            mock_get_history.return_value = mock_messages
            mock_manager.send_personal_message = AsyncMock()

            await handle_chat_history(message, connection_id, session_id, user_id)

            # Check that the function was called with keyword arguments
            mock_get_history.assert_called_once()
            call_args = mock_get_history.call_args
            assert call_args[1]["chat_session_id"] == "chat1"
            assert call_args[1]["limit"] == 10
            assert call_args[1]["offset"] == 0
            mock_manager.send_personal_message.assert_called_once()
            call_args = mock_manager.send_personal_message.call_args[0]
            assert call_args[1] == connection_id
            assert call_args[0]["type"] == "chat_history"
            assert len(call_args[0]["messages"]) == 1

    @pytest.mark.asyncio
    async def test_handle_chat_message_success(self):
        """Test successful chat message handling."""
        message = WebSocketMessage(
            type="chat_message",
            session_id="session1",
            data={"message": "Hello", "model": "gpt-3.5-turbo"},
        )
        connection_id = "conn1"
        session_id = "session1"
        user_id = "user1"

        with (
            patch("Validata_app.api.websocket.get_db") as mock_get_db,
            patch("Validata_app.api.websocket.create_or_get_chat_session") as mock_create_session,
            patch("Validata_app.api.websocket.save_chat_message") as mock_save_message,
            patch("Validata_app.api.websocket.stream_ai_response") as mock_stream,
            patch("Validata_app.api.websocket.manager") as mock_manager,
        ):

            mock_db = MagicMock()
            mock_get_db.return_value = iter([mock_db])
            mock_session = MagicMock()
            mock_session.id = "chat1"
            mock_create_session.return_value = mock_session
            mock_user_message = MagicMock()
            mock_ai_message = MagicMock()
            mock_save_message.side_effect = [mock_user_message, mock_ai_message]

            # Create async iterator for streaming
            async def async_stream():
                yield "Hello"
                yield " there"

            mock_stream.return_value = async_stream()

            mock_manager.send_personal_message = AsyncMock()

            await handle_chat_message(message, connection_id, session_id, user_id)

            # Verify chat session creation
            mock_create_session.assert_called_once()
            call_args = mock_create_session.call_args
            assert call_args[1]["user_id"] == "user1"
            mock_manager.set_chat_session.assert_called_once_with(connection_id, "chat1")

            # Verify message saving
            assert mock_save_message.call_count == 2  # User message and AI response

            # Verify streaming
            mock_stream.assert_called_once_with("Hello", "gpt-3.5-turbo")

    @pytest.mark.asyncio
    async def test_handle_chat_message_no_auth(self):
        """Test chat message handling without authentication."""
        message = WebSocketMessage(
            type="chat_message", session_id="session1", data={"message": "Hello"}
        )
        connection_id = "conn1"
        session_id = "session1"
        user_id = None

        with patch("Validata_app.api.websocket.manager") as mock_manager:
            mock_manager.send_personal_message = AsyncMock()
            await handle_chat_message(message, connection_id, session_id, user_id)

            mock_manager.send_personal_message.assert_called_once()
            call_args = mock_manager.send_personal_message.call_args[0]
            assert call_args[1] == connection_id
            assert call_args[0]["type"] == "error"
            assert "Authentication required" in call_args[0]["error"]


class TestWebSocketMessageModels:
    """Test WebSocket message models."""

    def test_websocket_message_creation(self):
        """Test WebSocket message model creation."""
        message = WebSocketMessage(
            type="chat_message", session_id="session1", data={"message": "Hello"}
        )

        assert message.type == "chat_message"
        assert message.session_id == "session1"
        assert message.data["message"] == "Hello"

    def test_chat_session_create_request(self):
        """Test chat session create request model."""
        request = ChatSessionCreateRequest(survey_id="survey1", title="Test Chat")

        assert request.survey_id == "survey1"
        assert request.title == "Test Chat"

    def test_chat_history_request(self):
        """Test chat history request model."""
        request = ChatHistoryRequest(chat_session_id="chat1", limit=20, offset=10)

        assert request.chat_session_id == "chat1"
        assert request.limit == 20
        assert request.offset == 10


if __name__ == "__main__":
    pytest.main([__file__])
