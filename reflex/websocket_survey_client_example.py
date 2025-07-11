#!/usr/bin/env python3
"""Comprehensive WebSocket client example for survey functionality."""

import asyncio
import json
import logging
import uuid
from typing import Dict, List, Any

import websockets

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ValidataSurveyWebSocketClient:
    """Comprehensive WebSocket client for Validata survey functionality."""

    def __init__(self, base_url: str = "ws://localhost:8000", session_id: str | None = None):
        self.base_url = base_url
        self.session_id = session_id or str(uuid.uuid4())
        self.websocket = None
        self.connected = False
        self.message_handlers = {}

    async def connect(self, token: str | None = None) -> bool:
        """Connect to the WebSocket server."""
        try:
            # Build connection URL
            url = f"{self.base_url}/ws/{self.session_id}"
            if token:
                url += f"?token={token}"

            logger.info(f"Connecting to {url}")
            self.websocket = await websockets.connect(url)
            self.connected = True
            logger.info("Connected successfully")
            return True

        except Exception as e:
            logger.error(f"Connection failed: {e}")
            return False

    async def disconnect(self):
        """Disconnect from the WebSocket server."""
        if self.websocket:
            await self.websocket.close()
            self.connected = False
            logger.info("Disconnected")

    async def send_message(self, message_type: str, data: Dict[str, Any] | None = None):
        """Send a message to the WebSocket server."""
        if not self.connected:
            logger.error("Not connected")
            return

        message = {"type": message_type, "session_id": self.session_id, "data": data or {}}

        try:
            await self.websocket.send(json.dumps(message))
            logger.info(f"Sent message: {message_type}")
        except Exception as e:
            logger.error(f"Failed to send message: {e}")

    async def receive_messages(self, timeout: int = 30):
        """Receive and handle messages from the WebSocket server."""
        if not self.websocket:
            logger.error("Not connected")
            return

        try:
            async with asyncio.timeout(timeout):
                while True:
                    message = await self.websocket.recv()
                    data = json.loads(message)
                    await self.handle_message(data)

        except asyncio.TimeoutError:
            logger.info("Timeout reached")
        except Exception as e:
            logger.error(f"Error receiving messages: {e}")

    async def handle_message(self, data: Dict[str, Any]):
        """Handle incoming WebSocket messages."""
        message_type = data.get("type")
        logger.info(f"Received: {message_type}")

        # Handle different message types
        if message_type == "connection_established":
            logger.info("Connection established successfully")
            logger.info(f"Connection ID: {data.get('connection_id')}")
            logger.info(f"User ID: {data.get('user_id')}")

        elif message_type == "chat_token":
            print(data.get("token", ""), end="", flush=True)

        elif message_type == "chat_complete":
            print(f"\n[Chat Complete] Response: {data.get('response', '')[:100]}...")

        elif message_type == "survey_generation_start":
            print(f"\n[Survey Generation Started]")

        elif message_type == "survey_question_generated":
            question = data.get("question", {})
            index = data.get("question_index", 0)
            total = data.get("total_questions", 0)
            print(f"\n[Question {index + 1}/{total}] {question.get('question_text', '')}")

        elif message_type == "survey_generation_complete":
            questions = data.get("questions", [])
            total = data.get("total_questions", 0)
            print(f"\n[Survey Generation Complete] Generated {total} questions")
            for i, q in enumerate(questions):
                print(f"  {i + 1}. {q.get('question_text', '')} ({q.get('question_type', '')})")

        elif message_type == "survey_created":
            survey = data.get("survey", {})
            print(f"\n[Survey Created] ID: {survey.get('id')}")
            print(f"  Title: {survey.get('title')}")
            print(f"  Status: {survey.get('status')}")

        elif message_type == "survey_updated":
            survey = data.get("survey", {})
            print(f"\n[Survey Updated] ID: {survey.get('id')}")
            print(f"  Title: {survey.get('title')}")
            print(f"  Status: {survey.get('status')}")

        elif message_type == "survey_deleted":
            survey_id = data.get("survey_id")
            print(f"\n[Survey Deleted] ID: {survey_id}")

        elif message_type == "survey_list":
            surveys = data.get("surveys", [])
            total = data.get("total_count", 0)
            print(f"\n[Survey List] Found {total} surveys:")
            for survey in surveys:
                print(
                    f"  - {survey.get('title')} (ID: {survey.get('id')}) - {survey.get('status')}"
                )

        elif message_type == "survey_get":
            survey = data.get("survey", {})
            questions = data.get("questions", [])
            print(f"\n[Survey Details] {survey.get('title')}")
            print(f"  Description: {survey.get('description')}")
            print(f"  Status: {survey.get('status')}")
            print(f"  Questions: {len(questions)}")
            for i, q in enumerate(questions):
                print(f"    {i + 1}. {q.get('question_text')} ({q.get('question_type')})")

        elif message_type == "question_created":
            question = data.get("question", {})
            print(f"\n[Question Created] {question.get('question_text')}")

        elif message_type == "question_updated":
            question = data.get("question", {})
            print(f"\n[Question Updated] {question.get('question_text')}")

        elif message_type == "question_deleted":
            question_id = data.get("question_id")
            print(f"\n[Question Deleted] ID: {question_id}")

        elif message_type == "survey_response_submitted":
            response = data.get("response", {})
            print(f"\n[Response Submitted] ID: {response.get('id')}")
            print(f"  Respondent: {response.get('respondent_name')}")

        elif message_type == "survey_responses_get":
            responses = data.get("responses", [])
            total = data.get("total_count", 0)
            print(f"\n[Survey Responses] Found {total} responses:")
            for response in responses:
                print(f"  - {response.get('respondent_name')} ({response.get('submitted_at')})")

        elif message_type == "survey_analytics":
            analytics = data.get("analytics", {})
            print(f"\n[Survey Analytics]")
            print(f"  Total Responses: {analytics.get('total_responses')}")
            print(f"  Completion Rate: {analytics.get('completion_rate')}%")
            print(f"  Recent Responses: {analytics.get('recent_responses')}")

        elif message_type == "typing_start":
            print("[AI is typing...]", end="", flush=True)

        elif message_type == "typing_end":
            print("\n[AI finished typing]")

        elif message_type == "pong":
            print(f"[Pong] Timestamp: {data.get('timestamp')}")

        elif message_type == "error":
            error = data.get("error", "Unknown error")
            logger.error(f"Error: {error}")

        else:
            logger.info(f"Unknown message type: {message_type}")

    # Survey Management Methods
    async def create_survey(
        self, title: str, description: str, topic: str, meta_prompt: str | None = None
    ):
        """Create a new survey."""
        data = {
            "title": title,
            "description": description,
            "topic": topic,
            "meta_prompt": meta_prompt,
            "ai_provider": "ollama",
            "model": "deepseek-r1:latest",
        }
        await self.send_message("survey_create", data)

    async def update_survey(self, survey_id: str, **updates):
        """Update an existing survey."""
        data = {"survey_id": survey_id, "update_data": updates}
        await self.send_message("survey_update", data)

    async def delete_survey(self, survey_id: str):
        """Delete a survey."""
        data = {"survey_id": survey_id}
        await self.send_message("survey_delete", data)

    async def list_surveys(self):
        """List all surveys for the current user."""
        await self.send_message("survey_list")

    async def get_survey(self, survey_id: str):
        """Get a specific survey with its questions."""
        data = {"survey_id": survey_id}
        await self.send_message("survey_get", data)

    # Question Management Methods
    async def create_question(
        self,
        survey_id: str,
        question_text: str,
        question_type: str = "text",
        required: bool = False,
        description: str | None = None,
        options: List[str] | None = None,
        ordinal: int | None = None,
    ):
        """Create a new question for a survey."""
        data = {
            "survey_id": survey_id,
            "question_text": question_text,
            "question_type": question_type,
            "required": required,
            "description": description,
            "options": options or [],
            "ordinal": ordinal,
        }
        await self.send_message("question_create", data)

    async def update_question(self, question_id: str, **updates):
        """Update an existing question."""
        data = {"question_id": question_id, "update_data": updates}
        await self.send_message("question_update", data)

    async def delete_question(self, question_id: str):
        """Delete a question."""
        data = {"question_id": question_id}
        await self.send_message("question_delete", data)

    # Response Management Methods
    async def submit_response(
        self,
        survey_id: str,
        responses: Dict[str, Any],
        respondent_name: str | None = None,
        respondent_email: str | None = None,
    ):
        """Submit a response to a survey."""
        data = {
            "survey_id": survey_id,
            "responses": responses,
            "respondent_name": respondent_name,
            "respondent_email": respondent_email,
        }
        await self.send_message("survey_response_submit", data)

    async def get_responses(self, survey_id: str):
        """Get all responses for a survey."""
        data = {"survey_id": survey_id}
        await self.send_message("survey_responses_get", data)

    # Analytics Methods
    async def get_analytics(self, survey_id: str):
        """Get analytics for a survey."""
        data = {"survey_id": survey_id}
        await self.send_message("survey_analytics", data)

    # Chat and Generation Methods
    async def send_chat_message(self, message: str, model: str | None = None):
        """Send a chat message."""
        data = {"message": message, "model": model}
        await self.send_message("chat_message", data)

    async def generate_survey(self, prompt: str, model: str | None = None):
        """Generate a survey using AI."""
        data = {"prompt": prompt, "model": model}
        await self.send_message("survey_generation", data)

    async def ping(self):
        """Send a ping message."""
        await self.send_message("ping")


async def demo_survey_workflow():
    """Demonstrate the complete survey workflow."""
    client = ValidataSurveyWebSocketClient()

    try:
        # Connect to WebSocket
        if await client.connect():
            print("=== Validata Survey WebSocket Demo ===\n")

            # 1. Generate a survey using AI
            print("1. Generating survey using AI...")
            await client.generate_survey("Create a customer satisfaction survey for a coffee shop")
            await asyncio.sleep(5)  # Wait for generation to complete

            # 2. Create a survey
            print("\n2. Creating a new survey...")
            await client.create_survey(
                title="Coffee Shop Customer Feedback",
                description="Gather feedback from coffee shop customers",
                topic="Customer Satisfaction",
                meta_prompt="Create a comprehensive customer feedback survey",
            )
            await asyncio.sleep(2)

            # 3. List surveys
            print("\n3. Listing surveys...")
            await client.list_surveys()
            await asyncio.sleep(2)

            # 4. Get survey details (assuming we have a survey ID)
            print("\n4. Getting survey details...")
            # Note: In a real scenario, you'd get the survey ID from the create response
            # await client.get_survey("survey-id-here")
            await asyncio.sleep(1)

            # 5. Create questions manually
            print("\n5. Creating questions manually...")
            # Note: In a real scenario, you'd get the survey ID from the create response
            # await client.create_question(
            #     survey_id="survey-id-here",
            #     question_text="How satisfied are you with our coffee?",
            #     question_type="rating",
            #     required=True
            # )
            await asyncio.sleep(1)

            # 6. Submit a response
            print("\n6. Submitting a survey response...")
            # Note: In a real scenario, you'd get the survey ID from the create response
            # await client.submit_response(
            #     survey_id="survey-id-here",
            #     responses={"question1": "Very satisfied", "question2": "Great service!"},
            #     respondent_name="John Doe",
            #     respondent_email="john@example.com"
            # )
            await asyncio.sleep(1)

            # 7. Get responses
            print("\n7. Getting survey responses...")
            # await client.get_responses("survey-id-here")
            await asyncio.sleep(1)

            # 8. Get analytics
            print("\n8. Getting survey analytics...")
            # await client.get_analytics("survey-id-here")
            await asyncio.sleep(1)

            # 9. Chat with AI
            print("\n9. Chatting with AI...")
            await client.send_chat_message(
                "Can you help me create a survey about employee satisfaction?"
            )
            await asyncio.sleep(3)

            # 10. Ping to test connection
            print("\n10. Testing connection...")
            await client.ping()
            await asyncio.sleep(1)

            print("\n=== Demo completed successfully! ===")

    except Exception as e:
        logger.error(f"Demo failed: {e}")
    finally:
        await client.disconnect()


async def demo_chat_only():
    """Demonstrate chat functionality only."""
    client = ValidataSurveyWebSocketClient()

    try:
        if await client.connect():
            print("=== Chat Demo ===\n")

            # Send a chat message
            await client.send_chat_message(
                "Hello! Can you help me create a customer feedback survey?"
            )

            # Receive responses
            await client.receive_messages(timeout=30)

    finally:
        await client.disconnect()


async def demo_survey_generation():
    """Demonstrate survey generation only."""
    client = ValidataSurveyWebSocketClient()

    try:
        if await client.connect():
            print("=== Survey Generation Demo ===\n")

            # Generate a survey
            await client.generate_survey(
                "Create a comprehensive employee satisfaction survey with questions about work environment, management, and career growth"
            )

            # Receive responses
            await client.receive_messages(timeout=60)

    finally:
        await client.disconnect()


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        demo_type = sys.argv[1].lower()
        if demo_type == "chat":
            asyncio.run(demo_chat_only())
        elif demo_type == "generate":
            asyncio.run(demo_survey_generation())
        elif demo_type == "full":
            asyncio.run(demo_survey_workflow())
        else:
            print("Usage: python websocket_survey_client_example.py [chat|generate|full]")
            print("  chat     - Chat with AI only")
            print("  generate - Survey generation only")
            print("  full     - Complete survey workflow (default)")
    else:
        # Run the full demo by default
        asyncio.run(demo_survey_workflow())
