"""Unit tests for WebSocket functionality."""

import asyncio
import json
import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from fastapi import WebSocketDisconnect

from Validata_app.api.websocket import (
    ConnectionManager,
    WebSocketMessage,
    get_openai_client,
    stream_ai_response,
)


class TestConnectionManager:
    """Test the WebSocket connection manager."""

    def test_connection_manager_init(self):
        """Test connection manager initialization."""
        manager = ConnectionManager()
        assert manager.active_connections == {}
        assert manager.session_connections == {}

    @pytest.mark.asyncio
    async def test_connect_and_disconnect(self):
        """Test connecting and disconnecting a WebSocket."""
        manager = ConnectionManager()
        websocket = AsyncMock()
        session_id = "test-session"

        # Test connection
        connection_id = await manager.connect(websocket, session_id)
        assert connection_id in manager.active_connections
        assert manager.active_connections[connection_id] == websocket
        assert session_id in manager.session_connections
        assert connection_id in manager.session_connections[session_id]

        # Test disconnect
        manager.disconnect(connection_id, session_id)
        assert connection_id not in manager.active_connections
        assert session_id not in manager.session_connections

    @pytest.mark.asyncio
    async def test_send_personal_message(self):
        """Test sending a personal message."""
        manager = ConnectionManager()
        websocket = AsyncMock()
        session_id = "test-session"
        connection_id = await manager.connect(websocket, session_id)

        message = {"type": "test", "data": "test"}
        await manager.send_personal_message(message, connection_id)

        websocket.send_text.assert_called_once_with(json.dumps(message))

    @pytest.mark.asyncio
    async def test_broadcast_to_session(self):
        """Test broadcasting to a session."""
        manager = ConnectionManager()
        websocket1 = AsyncMock()
        websocket2 = AsyncMock()
        session_id = "test-session"

        connection_id1 = await manager.connect(websocket1, session_id)
        connection_id2 = await manager.connect(websocket2, session_id)

        message = {"type": "broadcast", "data": "test"}
        await manager.broadcast_to_session(message, session_id)

        websocket1.send_text.assert_called_once_with(json.dumps(message))
        websocket2.send_text.assert_called_once_with(json.dumps(message))


class TestWebSocketMessage:
    """Test WebSocket message models."""

    def test_websocket_message_creation(self):
        """Test creating a WebSocket message."""
        message = WebSocketMessage(
            type="chat_message", session_id="test-session", data={"message": "Hello"}
        )
        assert message.type == "chat_message"
        assert message.session_id == "test-session"
        assert message.data == {"message": "Hello"}


class TestOpenAIClient:
    """Test OpenAI client functionality."""

    @patch("Validata_app.api.websocket.openai.OpenAI")
    def test_get_openai_client_success(self, mock_openai):
        """Test successful OpenAI client creation."""
        mock_client = MagicMock()
        mock_openai.return_value = mock_client

        client = get_openai_client()
        assert client == mock_client
        mock_openai.assert_called_once()

    @patch("Validata_app.api.websocket.openai.OpenAI")
    def test_get_openai_client_failure(self, mock_openai):
        """Test OpenAI client creation failure."""
        mock_openai.side_effect = Exception("Connection failed")

        client = get_openai_client()
        assert client is None


class TestStreamAIResponse:
    """Test AI response streaming."""

    @pytest.mark.asyncio
    async def test_stream_ai_response_openai_success(self):
        """Test successful OpenAI streaming."""
        mock_chunk = MagicMock()
        mock_chunk.choices = [MagicMock()]
        mock_chunk.choices[0].delta.content = "Hello"

        mock_stream = [mock_chunk]

        with patch("Validata_app.api.websocket.get_openai_client") as mock_get_client:
            mock_client = MagicMock()
            mock_client.chat.completions.create.return_value = mock_stream
            mock_get_client.return_value = mock_client

            chunks = []
            async for chunk in stream_ai_response("Test message"):
                chunks.append(chunk)

            assert chunks == ["Hello"]

    @pytest.mark.asyncio
    async def test_stream_ai_response_ollama_fallback(self):
        """Test Ollama fallback when OpenAI fails."""
        with patch("Validata_app.api.websocket.get_openai_client") as mock_get_client:
            mock_get_client.return_value = None

            with patch("Validata_app.api.websocket.requests.post") as mock_post:
                mock_response = MagicMock()
                mock_response.raise_for_status.return_value = None
                mock_response.iter_lines.return_value = [
                    b'{"response": "Hello", "done": false}',
                    b'{"response": " World", "done": true}',
                ]
                mock_post.return_value.__enter__.return_value = mock_response

                chunks = []
                async for chunk in stream_ai_response("Test message"):
                    chunks.append(chunk)

                assert chunks == ["Hello", " World"]

    @pytest.mark.asyncio
    async def test_stream_ai_response_error(self):
        """Test error handling in streaming."""
        with patch("Validata_app.api.websocket.get_openai_client") as mock_get_client:
            mock_get_client.return_value = None

            with patch("Validata_app.api.websocket.requests.post") as mock_post:
                mock_post.side_effect = Exception("Connection failed")

                chunks = []
                async for chunk in stream_ai_response("Test message"):
                    chunks.append(chunk)

                assert chunks == ["Error: AI service is not available"]
