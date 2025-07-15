"""WebSocket API for real-time chat and survey functionality."""

import asyncio
import json
import logging
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, List

import openai
import requests
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from sqlalchemy import desc

from Validata_app.core.config import settings
from Validata_app.db.session import get_db
from Validata_app.models.chat_message import ChatMessage
from Validata_app.models.chat_session import ChatSession
from Validata_app.models.survey import Survey, StatusEnum
from Validata_app.models.survey_question import SurveyQuestion, QuestionTypeEnum
from Validata_app.models.survey_response import SurveyResponse
from Validata_app.models.user import User
from Validata_app.api.dependencies import get_current_user_websocket
from Validata_app.services import survey_service

logger = logging.getLogger(__name__)

router = APIRouter()


# WebSocket connection manager
class ConnectionManager:
    """Manages WebSocket connections for real-time communication."""

    def __init__(self):
        self.active_connections: dict[str, WebSocket] = {}
        self.session_connections: dict[str, list[str]] = {}
        self.user_connections: dict[str, list[str]] = {}  # user_id -> connection_ids
        self.chat_sessions: dict[str, str] = {}  # connection_id -> chat_session_id

    async def connect(
        self, websocket: WebSocket, session_id: str, user_id: str | None = None
    ) -> str:
        """Connect a new WebSocket client."""
        await websocket.accept()
        connection_id = str(uuid.uuid4())
        self.active_connections[connection_id] = websocket

        if session_id not in self.session_connections:
            self.session_connections[session_id] = []
        self.session_connections[session_id].append(connection_id)

        if user_id:
            if user_id not in self.user_connections:
                self.user_connections[user_id] = []
            self.user_connections[user_id].append(connection_id)

        logger.info(
            f"WebSocket connected: {connection_id} for session: {session_id}, user: {user_id}"
        )
        return connection_id

    def disconnect(self, connection_id: str, session_id: str, user_id: str | None = None):
        """Disconnect a WebSocket client."""
        if connection_id in self.active_connections:
            del self.active_connections[connection_id]

        if connection_id in self.chat_sessions:
            del self.chat_sessions[connection_id]

        if session_id in self.session_connections:
            if connection_id in self.session_connections[session_id]:
                self.session_connections[session_id].remove(connection_id)
            if not self.session_connections[session_id]:
                del self.session_connections[session_id]

        if user_id and user_id in self.user_connections:
            if connection_id in self.user_connections[user_id]:
                self.user_connections[user_id].remove(connection_id)
            if not self.user_connections[user_id]:
                del self.user_connections[user_id]

        logger.info(f"WebSocket disconnected: {connection_id} from session: {session_id}")

    async def send_personal_message(self, message: dict[str, Any], connection_id: str):
        """Send a message to a specific WebSocket connection."""
        if connection_id in self.active_connections:
            try:
                await self.active_connections[connection_id].send_text(json.dumps(message))
            except Exception as e:
                logger.error(f"Error sending message to {connection_id}: {e}")
                self.disconnect(connection_id, "")

    async def broadcast_to_session(self, message: dict[str, Any], session_id: str):
        """Broadcast a message to all connections in a session."""
        if session_id in self.session_connections:
            for connection_id in self.session_connections[session_id]:
                await self.send_personal_message(message, connection_id)

    async def broadcast_to_user(self, message: dict[str, Any], user_id: str):
        """Broadcast a message to all connections for a specific user."""
        if user_id in self.user_connections:
            for connection_id in self.user_connections[user_id]:
                await self.send_personal_message(message, connection_id)

    def set_chat_session(self, connection_id: str, chat_session_id: str):
        """Set chat session for a connection."""
        self.chat_sessions[connection_id] = chat_session_id

    def get_chat_session(self, connection_id: str) -> str | None:
        """Get chat session for a connection."""
        return self.chat_sessions.get(connection_id)


# Global connection manager
manager = ConnectionManager()


# OpenAI client for mock connections
def get_openai_client() -> openai.OpenAI | None:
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
    data: dict[str, Any] | None = None


class ChatMessageRequest(BaseModel):
    """Chat message request model."""

    message: str
    session_id: str
    model: str | None = None


class ChatSessionCreateRequest(BaseModel):
    """Chat session creation request model."""

    survey_id: str | None = None
    title: str | None = None


class ChatHistoryRequest(BaseModel):
    """Chat history request model."""

    chat_session_id: str
    limit: int = 50
    offset: int = 0


class SurveyGenerationRequest(BaseModel):
    """Survey generation request model."""

    prompt: str
    session_id: str
    model: str | None = None


class SurveyCreateRequest(BaseModel):
    """Survey creation request model."""

    title: str
    description: str | None = None
    topic: str | None = None
    meta_prompt: str | None = None
    ai_provider: str | None = None
    model: str | None = None


class SurveyUpdateRequest(BaseModel):
    """Survey update request model."""

    title: str | None = None
    description: str | None = None
    topic: str | None = None
    status: str | None = None
    is_published: bool | None = None


class QuestionCreateRequest(BaseModel):
    """Question creation request model."""

    survey_id: str
    question_text: str
    question_type: str = "text"
    required: bool = False
    description: str | None = None
    options: list[str] | None = None
    ordinal: int | None = None


class SurveyResponseRequest(BaseModel):
    """Survey response request model."""

    survey_id: str
    responses: dict[str, Any]
    respondent_name: str | None = None
    respondent_email: str | None = None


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


async def generate_survey_questions(prompt: str, model: str | None = None) -> List[Dict[str, Any]]:
    """Generate survey questions using AI."""
    try:
        # Create a structured prompt for question generation
        structured_prompt = f"""
        Create a survey based on this prompt: {prompt}
        
        Return a JSON array of questions with the following structure:
        [
            {{
                "question_text": "Question text here",
                "question_type": "text|multiple_choice|rating|yes_no|email|number",
                "required": true/false,
                "description": "Optional description",
                "options": ["option1", "option2"] // for multiple_choice questions
            }}
        ]
        
        Generate 5-10 relevant questions. Make sure the JSON is valid.
        """

        full_response = ""
        async for chunk in stream_ai_response(structured_prompt, model):
            full_response += chunk

        # Try to parse the response as JSON
        try:
            # Clean up the response to extract JSON
            json_start = full_response.find("[")
            json_end = full_response.rfind("]") + 1
            if json_start != -1 and json_end != -1:
                json_str = full_response[json_start:json_end]
                questions = json.loads(json_str)
                return questions
            else:
                # Fallback: try to parse the entire response
                questions = json.loads(full_response)
                return questions
        except json.JSONDecodeError:
            logger.error(f"Failed to parse AI response as JSON: {full_response}")
            # Return a default question structure
            return [
                {
                    "question_text": f"Please provide feedback about {prompt}",
                    "question_type": "text",
                    "required": True,
                    "description": "Generated from AI response",
                    "options": [],
                }
            ]

    except Exception as e:
        logger.error(f"Error generating survey questions: {e}")
        return []


def create_or_get_chat_session(
    db: Session, user_id: str, survey_id: str | None = None
) -> ChatSession:
    """Create or get existing chat session for user."""
    try:
        # Look for existing session
        query = db.query(ChatSession).filter(ChatSession.user_id == uuid.UUID(user_id))
        if survey_id:
            query = query.filter(ChatSession.survey_id == uuid.UUID(survey_id))
        else:
            query = query.filter(ChatSession.survey_id == None)

        chat_session = query.first()

        if not chat_session:
            # Create new session
            chat_session = ChatSession(
                user_id=uuid.UUID(user_id),
                survey_id=uuid.UUID(survey_id) if survey_id else None,
            )
            db.add(chat_session)
            db.commit()
            db.refresh(chat_session)
            logger.info(f"Created new chat session: {chat_session.id}")
        else:
            logger.info(f"Using existing chat session: {chat_session.id}")

        return chat_session
    except Exception as e:
        logger.error(f"Error creating/getting chat session: {e}")
        db.rollback()
        raise


def save_chat_message(
    db: Session,
    chat_session_id: str,
    role: str,
    content: str,
    message_type: str = "text",
    question_data: dict | None = None,
) -> ChatMessage:
    """Save chat message to database."""
    try:
        # Simple token count estimation (rough approximation)
        token_count = len(content.split()) + len(content) // 4

        chat_message = ChatMessage(
            session_id=uuid.UUID(chat_session_id),
            role=role,
            content=content,
            message_type=message_type,
            question_data=question_data or {},
            token_count=token_count,
        )

        db.add(chat_message)
        db.commit()
        db.refresh(chat_message)

        logger.info(f"Saved chat message: {chat_message.id}")
        return chat_message
    except Exception as e:
        logger.error(f"Error saving chat message: {e}")
        db.rollback()
        raise


def get_chat_history(
    db: Session, chat_session_id: str, limit: int = 50, offset: int = 0
) -> List[ChatMessage]:
    """Get chat history for a session."""
    try:
        messages = (
            db.query(ChatMessage)
            .filter(ChatMessage.session_id == uuid.UUID(chat_session_id))
            .order_by(desc(ChatMessage.created_at))
            .offset(offset)
            .limit(limit)
            .all()
        )

        # Return in chronological order
        return list(reversed(messages))
    except Exception as e:
        logger.error(f"Error getting chat history: {e}")
        return []


@router.websocket("/ws/{session_id}")
async def websocket_endpoint(websocket: WebSocket, session_id: str):
    """WebSocket endpoint for real-time chat and survey functionality."""
    connection_id = None
    user_id = None
    try:
        # Try to get user from session (optional for anonymous access)
        try:
            user = await get_current_user_websocket(websocket)
            user_id = str(user.id) if user else None
        except Exception:
            user_id = None

        connection_id = await manager.connect(websocket, session_id, user_id)

        # Send connection confirmation
        await manager.send_personal_message(
            {
                "type": "connection_established",
                "session_id": session_id,
                "connection_id": connection_id,
                "user_id": user_id,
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
                    await handle_chat_message(message, connection_id, session_id, user_id)
                elif message.type == "chat_session_create":
                    await handle_chat_session_create(message, connection_id, session_id, user_id)
                elif message.type == "chat_history":
                    await handle_chat_history(message, connection_id, session_id, user_id)
                elif message.type == "survey_generation":
                    await handle_survey_generation(message, connection_id, session_id)
                elif message.type == "survey_create":
                    await handle_survey_create(message, connection_id, session_id, user_id)
                elif message.type == "survey_update":
                    await handle_survey_update(message, connection_id, session_id, user_id)
                elif message.type == "survey_delete":
                    await handle_survey_delete(message, connection_id, session_id, user_id)
                elif message.type == "survey_list":
                    await handle_survey_list(message, connection_id, session_id, user_id)
                elif message.type == "survey_get":
                    await handle_survey_get(message, connection_id, session_id, user_id)
                elif message.type == "question_create":
                    await handle_question_create(message, connection_id, session_id, user_id)
                elif message.type == "question_update":
                    await handle_question_update(message, connection_id, session_id, user_id)
                elif message.type == "question_delete":
                    await handle_question_delete(message, connection_id, session_id, user_id)
                elif message.type == "survey_response_submit":
                    await handle_survey_response_submit(message, connection_id, session_id)
                elif message.type == "survey_responses_get":
                    await handle_survey_responses_get(message, connection_id, session_id, user_id)
                elif message.type == "survey_analytics":
                    await handle_survey_analytics(message, connection_id, session_id, user_id)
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
            manager.disconnect(connection_id, session_id, user_id)


async def handle_chat_session_create(
    message: WebSocketMessage, connection_id: str, session_id: str, user_id: str | None
):
    """Handle chat session creation via WebSocket."""
    try:
        if not user_id:
            await manager.send_personal_message(
                {"type": "error", "session_id": session_id, "error": "Authentication required"},
                connection_id,
            )
            return

        chat_data = message.data or {}
        chat_request = ChatSessionCreateRequest(**chat_data)

        # Get database session
        db = next(get_db())
        try:
            # Create or get chat session
            chat_session = create_or_get_chat_session(
                db=db, user_id=user_id, survey_id=chat_request.survey_id
            )

            # Set chat session for this connection
            manager.set_chat_session(connection_id, str(chat_session.id))

            await manager.send_personal_message(
                {
                    "type": "chat_session_created",
                    "session_id": session_id,
                    "chat_session": {
                        "id": str(chat_session.id),
                        "user_id": str(chat_session.user_id),
                        "survey_id": (
                            str(chat_session.survey_id) if chat_session.survey_id else None
                        ),
                    },
                    "timestamp": asyncio.get_event_loop().time(),
                },
                connection_id,
            )

        finally:
            db.close()

    except Exception as e:
        logger.error(f"Error handling chat session creation: {e}")
        await manager.send_personal_message(
            {
                "type": "error",
                "session_id": session_id,
                "error": f"Chat session creation error: {str(e)}",
            },
            connection_id,
        )


async def handle_chat_history(
    message: WebSocketMessage, connection_id: str, session_id: str, user_id: str | None
):
    """Handle chat history retrieval via WebSocket."""
    try:
        if not user_id:
            await manager.send_personal_message(
                {"type": "error", "session_id": session_id, "error": "Authentication required"},
                connection_id,
            )
            return

        chat_data = message.data or {}
        chat_request = ChatHistoryRequest(**chat_data)

        # Get database session
        db = next(get_db())
        try:
            # Get chat history
            messages = get_chat_history(
                db=db,
                chat_session_id=chat_request.chat_session_id,
                limit=chat_request.limit,
                offset=chat_request.offset,
            )

            message_list = []
            for msg in messages:
                message_list.append(
                    {
                        "id": str(msg.id),
                        "role": msg.role,
                        "content": msg.content,
                        "message_type": msg.message_type,
                        "question_data": msg.question_data,
                        "token_count": msg.token_count,
                        "created_at": msg.created_at.isoformat() if msg.created_at else None,
                    }
                )

            await manager.send_personal_message(
                {
                    "type": "chat_history",
                    "session_id": session_id,
                    "messages": message_list,
                    "total_count": len(message_list),
                    "timestamp": asyncio.get_event_loop().time(),
                },
                connection_id,
            )

        finally:
            db.close()

    except Exception as e:
        logger.error(f"Error handling chat history: {e}")
        await manager.send_personal_message(
            {
                "type": "error",
                "session_id": session_id,
                "error": f"Chat history error: {str(e)}",
            },
            connection_id,
        )


async def handle_chat_message(
    message: WebSocketMessage, connection_id: str, session_id: str, user_id: str | None
):
    """Handle chat message via WebSocket with database persistence."""
    try:
        chat_data = message.data or {}
        user_message = chat_data.get("message", "")
        model = chat_data.get("model", settings.OPENAI_MODEL)
        chat_session_id = chat_data.get("chat_session_id")

        if not user_message:
            await manager.send_personal_message(
                {"type": "error", "session_id": session_id, "error": "Message is required"},
                connection_id,
            )
            return

        # Get database session
        db = next(get_db())
        try:
            # Create or get chat session if not provided
            if not chat_session_id:
                if not user_id:
                    await manager.send_personal_message(
                        {
                            "type": "error",
                            "session_id": session_id,
                            "error": "Authentication required for chat",
                        },
                        connection_id,
                    )
                    return

                chat_session = create_or_get_chat_session(db=db, user_id=user_id)
                chat_session_id = str(chat_session.id)
                manager.set_chat_session(connection_id, chat_session_id)

            # Save user message to database
            user_chat_message = save_chat_message(
                db=db,
                chat_session_id=chat_session_id,
                role="user",
                content=user_message,
                message_type="text",
            )

            # Send typing indicator
            await manager.send_personal_message(
                {
                    "type": "typing_start",
                    "session_id": session_id,
                    "chat_session_id": chat_session_id,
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
                        "chat_session_id": chat_session_id,
                        "token": chunk,
                        "timestamp": asyncio.get_event_loop().time(),
                    },
                    connection_id,
                )

            # Save AI response to database
            ai_chat_message = save_chat_message(
                db=db,
                chat_session_id=chat_session_id,
                role="assistant",
                content=full_response,
                message_type="text",
            )

            # Send completion message
            await manager.send_personal_message(
                {
                    "type": "chat_complete",
                    "session_id": session_id,
                    "chat_session_id": chat_session_id,
                    "response": full_response,
                    "message_id": str(ai_chat_message.id),
                    "timestamp": asyncio.get_event_loop().time(),
                },
                connection_id,
            )

            # Send typing end
            await manager.send_personal_message(
                {
                    "type": "typing_end",
                    "session_id": session_id,
                    "chat_session_id": chat_session_id,
                    "timestamp": asyncio.get_event_loop().time(),
                },
                connection_id,
            )

        finally:
            db.close()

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

        # Generate survey questions using AI
        questions = await generate_survey_questions(prompt, model)

        # Send questions as they're generated
        for i, question in enumerate(questions):
            await manager.send_personal_message(
                {
                    "type": "survey_question_generated",
                    "session_id": session_id,
                    "question": question,
                    "question_index": i,
                    "total_questions": len(questions),
                    "timestamp": asyncio.get_event_loop().time(),
                },
                connection_id,
            )

        # Send completion message
        await manager.send_personal_message(
            {
                "type": "survey_generation_complete",
                "session_id": session_id,
                "questions": questions,
                "total_questions": len(questions),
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


async def handle_survey_create(
    message: WebSocketMessage, connection_id: str, session_id: str, user_id: str | None
):
    """Handle survey creation via WebSocket."""
    try:
        if not user_id:
            await manager.send_personal_message(
                {"type": "error", "session_id": session_id, "error": "Authentication required"},
                connection_id,
            )
            return

        survey_data = message.data or {}
        survey_request = SurveyCreateRequest(**survey_data)

        # Get database session
        db = next(get_db())
        try:
            # Create survey using service
            survey_create_data = {
                "meta_prompt": survey_request.meta_prompt or survey_request.description,
                "ai_provider": survey_request.ai_provider,
                "model": survey_request.model,
            }

            # Get user
            user = db.query(User).filter(User.id == user_id).first()
            if not user:
                await manager.send_personal_message(
                    {"type": "error", "session_id": session_id, "error": "User not found"},
                    connection_id,
                )
                return

            survey = survey_service.create_survey_meta_prompt(
                db=db, meta_prompt_request=survey_request, user=user
            )

            await manager.send_personal_message(
                {
                    "type": "survey_created",
                    "session_id": session_id,
                    "survey": {
                        "id": str(survey.id),
                        "title": survey.title,
                        "description": survey.description,
                        "topic": survey.topic,
                        "status": survey.status,
                        "created_at": survey.created_at.isoformat(),
                    },
                    "timestamp": asyncio.get_event_loop().time(),
                },
                connection_id,
            )

        finally:
            db.close()

    except Exception as e:
        logger.error(f"Error handling survey creation: {e}")
        await manager.send_personal_message(
            {
                "type": "error",
                "session_id": session_id,
                "error": f"Survey creation error: {str(e)}",
            },
            connection_id,
        )


async def handle_survey_update(
    message: WebSocketMessage, connection_id: str, session_id: str, user_id: str | None
):
    """Handle survey update via WebSocket."""
    try:
        if not user_id:
            await manager.send_personal_message(
                {"type": "error", "session_id": session_id, "error": "Authentication required"},
                connection_id,
            )
            return

        survey_data = message.data or {}
        survey_id = survey_data.get("survey_id")
        update_data = survey_data.get("update_data", {})

        if not survey_id:
            await manager.send_personal_message(
                {"type": "error", "session_id": session_id, "error": "Survey ID is required"},
                connection_id,
            )
            return

        # Get database session
        db = next(get_db())
        try:
            # Get survey and verify ownership
            survey = survey_service.get_survey(
                db=db, survey_id=uuid.UUID(survey_id), user_id=uuid.UUID(user_id)
            )
            if not survey:
                await manager.send_personal_message(
                    {"type": "error", "session_id": session_id, "error": "Survey not found"},
                    connection_id,
                )
                return

            # Update survey
            from Validata_app.schemas.survey import SurveyUpdate

            survey_update = SurveyUpdate(**update_data)
            updated_survey = survey_service.update_survey(
                db=db, survey=survey, survey_update=survey_update
            )

            await manager.send_personal_message(
                {
                    "type": "survey_updated",
                    "session_id": session_id,
                    "survey": {
                        "id": str(updated_survey.id),
                        "title": updated_survey.title,
                        "description": updated_survey.description,
                        "topic": updated_survey.topic,
                        "status": updated_survey.status,
                        "updated_at": updated_survey.updated_at.isoformat(),
                    },
                    "timestamp": asyncio.get_event_loop().time(),
                },
                connection_id,
            )

        finally:
            db.close()

    except Exception as e:
        logger.error(f"Error handling survey update: {e}")
        await manager.send_personal_message(
            {
                "type": "error",
                "session_id": session_id,
                "error": f"Survey update error: {str(e)}",
            },
            connection_id,
        )


async def handle_survey_delete(
    message: WebSocketMessage, connection_id: str, session_id: str, user_id: str | None
):
    """Handle survey deletion via WebSocket."""
    try:
        if not user_id:
            await manager.send_personal_message(
                {"type": "error", "session_id": session_id, "error": "Authentication required"},
                connection_id,
            )
            return

        survey_data = message.data or {}
        survey_id = survey_data.get("survey_id")

        if not survey_id:
            await manager.send_personal_message(
                {"type": "error", "session_id": session_id, "error": "Survey ID is required"},
                connection_id,
            )
            return

        # Get database session
        db = next(get_db())
        try:
            # Get survey and verify ownership
            survey = survey_service.get_survey(
                db=db, survey_id=uuid.UUID(survey_id), user_id=uuid.UUID(user_id)
            )
            if not survey:
                await manager.send_personal_message(
                    {"type": "error", "session_id": session_id, "error": "Survey not found"},
                    connection_id,
                )
                return

            # Delete survey
            db.delete(survey)
            db.commit()

            await manager.send_personal_message(
                {
                    "type": "survey_deleted",
                    "session_id": session_id,
                    "survey_id": survey_id,
                    "timestamp": asyncio.get_event_loop().time(),
                },
                connection_id,
            )

        finally:
            db.close()

    except Exception as e:
        logger.error(f"Error handling survey deletion: {e}")
        await manager.send_personal_message(
            {
                "type": "error",
                "session_id": session_id,
                "error": f"Survey deletion error: {str(e)}",
            },
            connection_id,
        )


async def handle_survey_list(
    message: WebSocketMessage, connection_id: str, session_id: str, user_id: str | None
):
    """Handle survey list retrieval via WebSocket."""
    try:
        if not user_id:
            await manager.send_personal_message(
                {"type": "error", "session_id": session_id, "error": "Authentication required"},
                connection_id,
            )
            return

        # Get database session
        db = next(get_db())
        try:
            # Get surveys for user
            surveys = db.query(Survey).filter(Survey.user_id == uuid.UUID(user_id)).all()

            survey_list = []
            for survey in surveys:
                survey_list.append(
                    {
                        "id": str(survey.id),
                        "title": survey.title,
                        "description": survey.description,
                        "topic": survey.topic,
                        "status": survey.status,
                        "is_published": survey.is_published,
                        "created_at": survey.created_at.isoformat(),
                        "updated_at": survey.updated_at.isoformat(),
                    }
                )

            await manager.send_personal_message(
                {
                    "type": "survey_list",
                    "session_id": session_id,
                    "surveys": survey_list,
                    "total_count": len(survey_list),
                    "timestamp": asyncio.get_event_loop().time(),
                },
                connection_id,
            )

        finally:
            db.close()

    except Exception as e:
        logger.error(f"Error handling survey list: {e}")
        await manager.send_personal_message(
            {
                "type": "error",
                "session_id": session_id,
                "error": f"Survey list error: {str(e)}",
            },
            connection_id,
        )


async def handle_survey_get(
    message: WebSocketMessage, connection_id: str, session_id: str, user_id: str | None
):
    """Handle survey retrieval via WebSocket."""
    try:
        survey_data = message.data or {}
        survey_id = survey_data.get("survey_id")

        if not survey_id:
            await manager.send_personal_message(
                {"type": "error", "session_id": session_id, "error": "Survey ID is required"},
                connection_id,
            )
            return

        # Get database session
        db = next(get_db())
        try:
            # Get survey
            survey = db.query(Survey).filter(Survey.id == uuid.UUID(survey_id)).first()
            if not survey:
                await manager.send_personal_message(
                    {"type": "error", "session_id": session_id, "error": "Survey not found"},
                    connection_id,
                )
                return

            # Get questions for survey
            questions = (
                db.query(SurveyQuestion)
                .filter(SurveyQuestion.survey_id == uuid.UUID(survey_id))
                .all()
            )

            question_list = []
            for question in questions:
                question_list.append(
                    {
                        "id": str(question.id),
                        "question_text": question.question_text,
                        "question_type": question.question_type,
                        "required": question.required,
                        "description": question.description,
                        "options": question.options,
                        "ordinal": question.ordinal,
                    }
                )

            await manager.send_personal_message(
                {
                    "type": "survey_get",
                    "session_id": session_id,
                    "survey": {
                        "id": str(survey.id),
                        "title": survey.title,
                        "description": survey.description,
                        "topic": survey.topic,
                        "status": survey.status,
                        "is_published": survey.is_published,
                        "created_at": survey.created_at.isoformat(),
                        "updated_at": survey.updated_at.isoformat(),
                    },
                    "questions": question_list,
                    "timestamp": asyncio.get_event_loop().time(),
                },
                connection_id,
            )

        finally:
            db.close()

    except Exception as e:
        logger.error(f"Error handling survey get: {e}")
        await manager.send_personal_message(
            {
                "type": "error",
                "session_id": session_id,
                "error": f"Survey get error: {str(e)}",
            },
            connection_id,
        )


async def handle_question_create(
    message: WebSocketMessage, connection_id: str, session_id: str, user_id: str | None
):
    """Handle question creation via WebSocket."""
    try:
        if not user_id:
            await manager.send_personal_message(
                {"type": "error", "session_id": session_id, "error": "Authentication required"},
                connection_id,
            )
            return

        question_data = message.data or {}
        question_request = QuestionCreateRequest(**question_data)

        # Get database session
        db = next(get_db())
        try:
            # Verify survey ownership
            survey = survey_service.get_survey(
                db=db, survey_id=uuid.UUID(question_request.survey_id), user_id=uuid.UUID(user_id)
            )
            if not survey:
                await manager.send_personal_message(
                    {"type": "error", "session_id": session_id, "error": "Survey not found"},
                    connection_id,
                )
                return

            # Create question
            question = SurveyQuestion(
                survey_id=uuid.UUID(question_request.survey_id),
                question_text=question_request.question_text,
                question_type=QuestionTypeEnum(question_request.question_type),
                required=question_request.required,
                description=question_request.description,
                options=question_request.options or [],
                ordinal=question_request.ordinal or 1,
            )

            db.add(question)
            db.commit()
            db.refresh(question)

            await manager.send_personal_message(
                {
                    "type": "question_created",
                    "session_id": session_id,
                    "question": {
                        "id": str(question.id),
                        "question_text": question.question_text,
                        "question_type": question.question_type,
                        "required": question.required,
                        "description": question.description,
                        "options": question.options,
                        "ordinal": question.ordinal,
                    },
                    "timestamp": asyncio.get_event_loop().time(),
                },
                connection_id,
            )

        finally:
            db.close()

    except Exception as e:
        logger.error(f"Error handling question creation: {e}")
        await manager.send_personal_message(
            {
                "type": "error",
                "session_id": session_id,
                "error": f"Question creation error: {str(e)}",
            },
            connection_id,
        )


async def handle_question_update(
    message: WebSocketMessage, connection_id: str, session_id: str, user_id: str | None
):
    """Handle question update via WebSocket."""
    try:
        if not user_id:
            await manager.send_personal_message(
                {"type": "error", "session_id": session_id, "error": "Authentication required"},
                connection_id,
            )
            return

        question_data = message.data or {}
        question_id = question_data.get("question_id")
        update_data = question_data.get("update_data", {})

        if not question_id:
            await manager.send_personal_message(
                {"type": "error", "session_id": session_id, "error": "Question ID is required"},
                connection_id,
            )
            return

        # Get database session
        db = next(get_db())
        try:
            # Get question and verify survey ownership
            question = (
                db.query(SurveyQuestion).filter(SurveyQuestion.id == uuid.UUID(question_id)).first()
            )
            if not question:
                await manager.send_personal_message(
                    {"type": "error", "session_id": session_id, "error": "Question not found"},
                    connection_id,
                )
                return

            survey = survey_service.get_survey(
                db=db, survey_id=question.survey_id, user_id=uuid.UUID(user_id)
            )
            if not survey:
                await manager.send_personal_message(
                    {"type": "error", "session_id": session_id, "error": "Survey not found"},
                    connection_id,
                )
                return

            # Update question
            for field, value in update_data.items():
                if hasattr(question, field):
                    setattr(question, field, value)

            db.commit()
            db.refresh(question)

            await manager.send_personal_message(
                {
                    "type": "question_updated",
                    "session_id": session_id,
                    "question": {
                        "id": str(question.id),
                        "question_text": question.question_text,
                        "question_type": question.question_type,
                        "required": question.required,
                        "description": question.description,
                        "options": question.options,
                        "ordinal": question.ordinal,
                    },
                    "timestamp": asyncio.get_event_loop().time(),
                },
                connection_id,
            )

        finally:
            db.close()

    except Exception as e:
        logger.error(f"Error handling question update: {e}")
        await manager.send_personal_message(
            {
                "type": "error",
                "session_id": session_id,
                "error": f"Question update error: {str(e)}",
            },
            connection_id,
        )


async def handle_question_delete(
    message: WebSocketMessage, connection_id: str, session_id: str, user_id: str | None
):
    """Handle question deletion via WebSocket."""
    try:
        if not user_id:
            await manager.send_personal_message(
                {"type": "error", "session_id": session_id, "error": "Authentication required"},
                connection_id,
            )
            return

        question_data = message.data or {}
        question_id = question_data.get("question_id")

        if not question_id:
            await manager.send_personal_message(
                {"type": "error", "session_id": session_id, "error": "Question ID is required"},
                connection_id,
            )
            return

        # Get database session
        db = next(get_db())
        try:
            # Get question and verify survey ownership
            question = (
                db.query(SurveyQuestion).filter(SurveyQuestion.id == uuid.UUID(question_id)).first()
            )
            if not question:
                await manager.send_personal_message(
                    {"type": "error", "session_id": session_id, "error": "Question not found"},
                    connection_id,
                )
                return

            survey = survey_service.get_survey(
                db=db, survey_id=question.survey_id, user_id=uuid.UUID(user_id)
            )
            if not survey:
                await manager.send_personal_message(
                    {"type": "error", "session_id": session_id, "error": "Survey not found"},
                    connection_id,
                )
                return

            # Delete question
            db.delete(question)
            db.commit()

            await manager.send_personal_message(
                {
                    "type": "question_deleted",
                    "session_id": session_id,
                    "question_id": question_id,
                    "timestamp": asyncio.get_event_loop().time(),
                },
                connection_id,
            )

        finally:
            db.close()

    except Exception as e:
        logger.error(f"Error handling question deletion: {e}")
        await manager.send_personal_message(
            {
                "type": "error",
                "session_id": session_id,
                "error": f"Question deletion error: {str(e)}",
            },
            connection_id,
        )


async def handle_survey_response_submit(
    message: WebSocketMessage, connection_id: str, session_id: str
):
    """Handle survey response submission via WebSocket."""
    try:
        response_data = message.data or {}
        response_request = SurveyResponseRequest(**response_data)

        # Get database session
        db = next(get_db())
        try:
            # Verify survey exists and is published
            survey = (
                db.query(Survey).filter(Survey.id == uuid.UUID(response_request.survey_id)).first()
            )
            if not survey:
                await manager.send_personal_message(
                    {"type": "error", "session_id": session_id, "error": "Survey not found"},
                    connection_id,
                )
                return

            if not survey.is_published:
                await manager.send_personal_message(
                    {"type": "error", "session_id": session_id, "error": "Survey is not published"},
                    connection_id,
                )
                return

            # Create response
            response = SurveyResponse(
                survey_id=uuid.UUID(response_request.survey_id),
                responses=response_request.responses,
                respondent_name=response_request.respondent_name,
                respondent_email=response_request.respondent_email,
            )

            db.add(response)
            db.commit()
            db.refresh(response)

            await manager.send_personal_message(
                {
                    "type": "survey_response_submitted",
                    "session_id": session_id,
                    "response": {
                        "id": str(response.id),
                        "survey_id": str(response.survey_id),
                        "submitted_at": response.submitted_at.isoformat(),
                        "respondent_name": response.respondent_name,
                        "respondent_email": response.respondent_email,
                    },
                    "timestamp": asyncio.get_event_loop().time(),
                },
                connection_id,
            )

        finally:
            db.close()

    except Exception as e:
        logger.error(f"Error handling survey response submission: {e}")
        await manager.send_personal_message(
            {
                "type": "error",
                "session_id": session_id,
                "error": f"Survey response submission error: {str(e)}",
            },
            connection_id,
        )


async def handle_survey_responses_get(
    message: WebSocketMessage, connection_id: str, session_id: str, user_id: str | None
):
    """Handle survey responses retrieval via WebSocket."""
    try:
        if not user_id:
            await manager.send_personal_message(
                {"type": "error", "session_id": session_id, "error": "Authentication required"},
                connection_id,
            )
            return

        response_data = message.data or {}
        survey_id = response_data.get("survey_id")

        if not survey_id:
            await manager.send_personal_message(
                {"type": "error", "session_id": session_id, "error": "Survey ID is required"},
                connection_id,
            )
            return

        # Get database session
        db = next(get_db())
        try:
            # Verify survey ownership
            survey = survey_service.get_survey(
                db=db, survey_id=uuid.UUID(survey_id), user_id=uuid.UUID(user_id)
            )
            if not survey:
                await manager.send_personal_message(
                    {"type": "error", "session_id": session_id, "error": "Survey not found"},
                    connection_id,
                )
                return

            # Get responses
            responses = (
                db.query(SurveyResponse)
                .filter(SurveyResponse.survey_id == uuid.UUID(survey_id))
                .all()
            )

            response_list = []
            for response in responses:
                response_list.append(
                    {
                        "id": str(response.id),
                        "survey_id": str(response.survey_id),
                        "submitted_at": response.submitted_at.isoformat(),
                        "respondent_name": response.respondent_name,
                        "respondent_email": response.respondent_email,
                        "responses": response.responses,
                    }
                )

            await manager.send_personal_message(
                {
                    "type": "survey_responses_get",
                    "session_id": session_id,
                    "responses": response_list,
                    "total_count": len(response_list),
                    "timestamp": asyncio.get_event_loop().time(),
                },
                connection_id,
            )

        finally:
            db.close()

    except Exception as e:
        logger.error(f"Error handling survey responses get: {e}")
        await manager.send_personal_message(
            {
                "type": "error",
                "session_id": session_id,
                "error": f"Survey responses get error: {str(e)}",
            },
            connection_id,
        )


async def handle_survey_analytics(
    message: WebSocketMessage, connection_id: str, session_id: str, user_id: str | None
):
    """Handle survey analytics via WebSocket."""
    try:
        if not user_id:
            await manager.send_personal_message(
                {"type": "error", "session_id": session_id, "error": "Authentication required"},
                connection_id,
            )
            return

        analytics_data = message.data or {}
        survey_id = analytics_data.get("survey_id")

        if not survey_id:
            await manager.send_personal_message(
                {"type": "error", "session_id": session_id, "error": "Survey ID is required"},
                connection_id,
            )
            return

        # Get database session
        db = next(get_db())
        try:
            # Verify survey ownership
            survey = survey_service.get_survey(
                db=db, survey_id=uuid.UUID(survey_id), user_id=uuid.UUID(user_id)
            )
            if not survey:
                await manager.send_personal_message(
                    {"type": "error", "session_id": session_id, "error": "Survey not found"},
                    connection_id,
                )
                return

            # Get responses
            responses = (
                db.query(SurveyResponse)
                .filter(SurveyResponse.survey_id == uuid.UUID(survey_id))
                .all()
            )

            # Calculate basic analytics
            total_responses = len(responses)
            completion_rate = 100.0 if total_responses > 0 else 0.0

            # Calculate response trends (last 7 days)
            from datetime import timedelta

            week_ago = datetime.now(timezone.utc) - timedelta(days=7)
            recent_responses = [r for r in responses if r.submitted_at >= week_ago]
            recent_count = len(recent_responses)

            analytics = {
                "total_responses": total_responses,
                "completion_rate": completion_rate,
                "recent_responses": recent_count,
                "average_completion_time": 0,  # Would need to track start/end times
                "response_trend": "stable",  # Would need historical data
            }

            await manager.send_personal_message(
                {
                    "type": "survey_analytics",
                    "session_id": session_id,
                    "analytics": analytics,
                    "timestamp": asyncio.get_event_loop().time(),
                },
                connection_id,
            )

        finally:
            db.close()

    except Exception as e:
        logger.error(f"Error handling survey analytics: {e}")
        await manager.send_personal_message(
            {
                "type": "error",
                "session_id": session_id,
                "error": f"Survey analytics error: {str(e)}",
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
        "active_users": len(manager.user_connections),
        "websocket_enabled": settings.WEBSOCKET_ENABLED,
    }
