"""WebSocket API for real-time chat and survey functionality."""

import asyncio
import json
import logging
import uuid
from typing import Any, Dict, List, Optional

import openai
import requests
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, HTTPException
from pydantic import BaseModel

from Validata_app.core.config import settings
from Validata_app.models.chat_message import ChatMessage
from Validata_app.models.chat_session import ChatSession

logger = logging.getLogger(__name__)

router = APIRouter()


# WebSocket connection manager
class ConnectionManager:
    """Manages WebSocket connections for real-time communication."""

    def __init__(self):
        self.active_connections: Dict[str, WebSocket] = {}
        self.session_connections: Dict[str, List[str]] = {}

    async def connect(self, websocket: WebSocket, session_id: str) -> str:
        """Connect a new WebSocket client."""
        await websocket.accept()
        connection_id = str(uuid.uuid4())
        self.active_connections[connection_id] = websocket

        if session_id not in self.session_connections:
            self.session_connections[session_id] = []
        self.session_connections[session_id].append(connection_id)

        logger.info(f"WebSocket connected: {connection_id} for session: {session_id}")
        return connection_id

    def disconnect(self, connection_id: str, session_id: str):
        """Disconnect a WebSocket client."""
        if connection_id in self.active_connections:
            del self.active_connections[connection_id]

        if session_id in self.session_connections:
            if connection_id in self.session_connections[session_id]:
                self.session_connections[session_id].remove(connection_id)
            if not self.session_connections[session_id]:
                del self.session_connections[session_id]

        logger.info(f"WebSocket disconnected: {connection_id} from session: {session_id}")

    async def send_personal_message(self, message: Dict[str, Any], connection_id: str):
        """Send a message to a specific WebSocket connection."""
        if connection_id in self.active_connections:
            try:
                await self.active_connections[connection_id].send_text(json.dumps(message))
            except Exception as e:
                logger.error(f"Error sending message to {connection_id}: {e}")
                self.disconnect(connection_id, "")

    async def broadcast_to_session(self, message: Dict[str, Any], session_id: str):
        """Broadcast a message to all connections in a session."""
        if session_id in self.session_connections:
            for connection_id in self.session_connections[session_id]:
                await self.send_personal_message(message, connection_id)


# Global connection manager
manager = ConnectionManager()


# OpenAI client for mock connections
def get_openai_client() -> Optional[openai.OpenAI]:
    """Get OpenAI client with mock configuration."""
    try:
        return openai.OpenAI(
            api_key=settings.OPENAI_API_KEY,
            base_url=settings.OPENAI_BASE_URL,
        )
    except Exception as e:
        logger.error(f"Failed to create OpenAI client: {e}")
        return None


class WebSocketMessage(BaseModel):
    """Base WebSocket message model."""

    type: str
    session_id: str
    data: Optional[Dict[str, Any]] = None


class ChatMessageRequest(BaseModel):
    """Chat message request model."""

    message: str
    session_id: str
    model: Optional[str] = None


class SurveyGenerationRequest(BaseModel):
    """Survey generation request model."""

    prompt: str
    session_id: str
    model: Optional[str] = None


async def stream_ai_response(message: str, model: str | None = None):
    """Stream AI response using OpenAI client or Ollama fallback."""
    if model is None:
        model = settings.OPENAI_MODEL

    client = get_openai_client()
    if client is not None:
        try:
            # Use OpenAI client for streaming
            stream = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": message}],
                stream=True,
            )

            for chunk in stream:
                if chunk.choices and chunk.choices[0].delta.content:
                    content = chunk.choices[0].delta.content
                    yield content
            return
        except Exception as e:
            logger.warning(f"OpenAI streaming failed: {e}, falling back to Ollama")

    # Fallback to Ollama streaming
    try:
        ollama_url = settings.OLLAMA_BASE_URL.replace("/v1", "")
        url = f"{ollama_url}/api/generate"
        payload = {
            "model": model,
            "prompt": message,
            "stream": True,
            "options": {"temperature": 0.7, "top_p": 0.9, "num_predict": 1024},
        }

        with requests.post(url, json=payload, timeout=300, stream=True) as response:
            response.raise_for_status()
            for line in response.iter_lines():
                if not line:
                    continue
                try:
                    chunk = json.loads(line.decode("utf-8"))
                except json.JSONDecodeError:
                    continue
                if "response" in chunk:
                    content = chunk["response"]
                    yield content
                if chunk.get("done", False):
                    break
    except Exception as e:
        logger.error(f"Ollama streaming failed: {e}")
        yield "Error: AI service is not available"


@router.websocket("/ws/{session_id}")
async def websocket_endpoint(websocket: WebSocket, session_id: str):
    """WebSocket endpoint for real-time chat and survey functionality."""
    connection_id = None
    try:
        connection_id = await manager.connect(websocket, session_id)

        # Send connection confirmation
        await manager.send_personal_message(
            {
                "type": "connection_established",
                "session_id": session_id,
                "connection_id": connection_id,
                "timestamp": asyncio.get_event_loop().time(),
            },
            connection_id,
        )

        # Handle incoming messages
        while True:
            try:
                data = await websocket.receive_text()
                message_data = json.loads(data)
                message = WebSocketMessage(**message_data)

                logger.info(f"Received WebSocket message: {message.type} for session {session_id}")

                if message.type == "chat_message":
                    await handle_chat_message(message, connection_id, session_id)
                elif message.type == "survey_generation":
                    await handle_survey_generation(message, connection_id, session_id)
                elif message.type == "ping":
                    await manager.send_personal_message(
                        {
                            "type": "pong",
                            "session_id": session_id,
                            "timestamp": asyncio.get_event_loop().time(),
                        },
                        connection_id,
                    )
                else:
                    await manager.send_personal_message(
                        {
                            "type": "error",
                            "session_id": session_id,
                            "error": f"Unknown message type: {message.type}",
                        },
                        connection_id,
                    )

            except json.JSONDecodeError:
                await manager.send_personal_message(
                    {"type": "error", "session_id": session_id, "error": "Invalid JSON format"},
                    connection_id,
                )
            except Exception as e:
                logger.error(f"Error processing WebSocket message: {e}")
                await manager.send_personal_message(
                    {
                        "type": "error",
                        "session_id": session_id,
                        "error": f"Internal server error: {str(e)}",
                    },
                    connection_id,
                )

    except WebSocketDisconnect:
        logger.info(f"WebSocket disconnected: {connection_id}")
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
    finally:
        if connection_id:
            manager.disconnect(connection_id, session_id)


async def handle_chat_message(message: WebSocketMessage, connection_id: str, session_id: str):
    """Handle chat message via WebSocket."""
    try:
        chat_data = message.data or {}
        user_message = chat_data.get("message", "")
        model = chat_data.get("model", settings.OPENAI_MODEL)

        if not user_message:
            await manager.send_personal_message(
                {"type": "error", "session_id": session_id, "error": "Message is required"},
                connection_id,
            )
            return

        # Send typing indicator
        await manager.send_personal_message(
            {
                "type": "typing_start",
                "session_id": session_id,
                "timestamp": asyncio.get_event_loop().time(),
            },
            connection_id,
        )

        # Stream AI response
        full_response = ""
        async for chunk in stream_ai_response(user_message, model):
            full_response += chunk
            await manager.send_personal_message(
                {
                    "type": "chat_token",
                    "session_id": session_id,
                    "token": chunk,
                    "timestamp": asyncio.get_event_loop().time(),
                },
                connection_id,
            )

        # Send completion message
        await manager.send_personal_message(
            {
                "type": "chat_complete",
                "session_id": session_id,
                "response": full_response,
                "timestamp": asyncio.get_event_loop().time(),
            },
            connection_id,
        )

        # Send typing end
        await manager.send_personal_message(
            {
                "type": "typing_end",
                "session_id": session_id,
                "timestamp": asyncio.get_event_loop().time(),
            },
            connection_id,
        )

    except Exception as e:
        logger.error(f"Error handling chat message: {e}")
        await manager.send_personal_message(
            {"type": "error", "session_id": session_id, "error": f"Chat error: {str(e)}"},
            connection_id,
        )


async def handle_survey_generation(message: WebSocketMessage, connection_id: str, session_id: str):
    """Handle survey generation via WebSocket."""
    try:
        survey_data = message.data or {}
        prompt = survey_data.get("prompt", "")
        model = survey_data.get("model", settings.OPENAI_MODEL)

        if not prompt:
            await manager.send_personal_message(
                {"type": "error", "session_id": session_id, "error": "Survey prompt is required"},
                connection_id,
            )
            return

        # Send generation start
        await manager.send_personal_message(
            {
                "type": "survey_generation_start",
                "session_id": session_id,
                "timestamp": asyncio.get_event_loop().time(),
            },
            connection_id,
        )

        # Generate survey using AI
        survey_prompt = f"Create a survey based on this prompt: {prompt}. Return a JSON object with sections and questions."

        full_response = ""
        async for chunk in stream_ai_response(survey_prompt, model):
            full_response += chunk
            await manager.send_personal_message(
                {
                    "type": "survey_token",
                    "session_id": session_id,
                    "token": chunk,
                    "timestamp": asyncio.get_event_loop().time(),
                },
                connection_id,
            )

        # Try to parse the response as JSON
        try:
            survey_json = json.loads(full_response)
            await manager.send_personal_message(
                {
                    "type": "survey_complete",
                    "session_id": session_id,
                    "survey": survey_json,
                    "timestamp": asyncio.get_event_loop().time(),
                },
                connection_id,
            )
        except json.JSONDecodeError:
            # If not valid JSON, send as text
            await manager.send_personal_message(
                {
                    "type": "survey_complete",
                    "session_id": session_id,
                    "survey_text": full_response,
                    "timestamp": asyncio.get_event_loop().time(),
                },
                connection_id,
            )

    except Exception as e:
        logger.error(f"Error handling survey generation: {e}")
        await manager.send_personal_message(
            {
                "type": "error",
                "session_id": session_id,
                "error": f"Survey generation error: {str(e)}",
            },
            connection_id,
        )


@router.get("/ws/health")
async def websocket_health():
    """Health check for WebSocket service."""
    return {
        "status": "healthy",
        "active_connections": len(manager.active_connections),
        "active_sessions": len(manager.session_connections),
        "websocket_enabled": settings.WEBSOCKET_ENABLED,
    }
