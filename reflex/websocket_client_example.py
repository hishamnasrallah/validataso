#!/usr/bin/env python3
"""Simple WebSocket client example for testing the Validata API."""

import asyncio
import json
import logging
import websockets
from typing import Dict, Any

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ValidataWebSocketClient:
    """Simple WebSocket client for testing Validata API."""

    def __init__(self, base_url: str = "ws://localhost:8000"):
        self.base_url = base_url
        self.websocket = None
        self.session_id = "test-session-123"

    async def connect(self):
        """Connect to the WebSocket endpoint."""
        url = f"{self.base_url}/ws/{self.session_id}"
        logger.info(f"Connecting to {url}")

        try:
            self.websocket = await websockets.connect(url)
            logger.info("Connected successfully")
            return True
        except Exception as e:
            logger.error(f"Failed to connect: {e}")
            return False

    async def disconnect(self):
        """Disconnect from the WebSocket."""
        if self.websocket:
            await self.websocket.close()
            logger.info("Disconnected")

    async def send_message(self, message_type: str, data: Dict[str, Any] | None = None):
        """Send a message to the WebSocket."""
        if not self.websocket:
            logger.error("Not connected")
            return

        message = {"type": message_type, "session_id": self.session_id, "data": data or {}}

        await self.websocket.send(json.dumps(message))
        logger.info(f"Sent message: {message_type}")

    async def receive_messages(self, timeout: int = 30):
        """Receive messages from the WebSocket."""
        if not self.websocket:
            logger.error("Not connected")
            return

        try:
            async with asyncio.timeout(timeout):
                while True:
                    message = await self.websocket.recv()
                    data = json.loads(message)
                    logger.info(f"Received: {data['type']}")

                    if data["type"] == "connection_established":
                        logger.info("Connection established successfully")
                    elif data["type"] == "chat_token":
                        print(data.get("token", ""), end="", flush=True)
                    elif data["type"] == "chat_complete":
                        print(f"\n[Complete] Response: {data.get('response', '')[:100]}...")
                    elif data["type"] == "survey_token":
                        print(data.get("token", ""), end="", flush=True)
                    elif data["type"] == "survey_complete":
                        print(f"\n[Survey Complete]")
                        if "survey" in data:
                            logger.info(f"Survey: {json.dumps(data['survey'], indent=2)}")
                        else:
                            logger.info(f"Survey text: {data.get('survey_text', '')[:200]}...")
                    elif data["type"] == "error":
                        logger.error(f"Error: {data.get('error', 'Unknown error')}")
                    elif data["type"] == "typing_start":
                        print("[AI is typing...]", end="", flush=True)
                    elif data["type"] == "typing_end":
                        print("\n[AI finished typing]")

        except asyncio.TimeoutError:
            logger.info("Timeout reached")
        except Exception as e:
            logger.error(f"Error receiving messages: {e}")


async def test_chat_functionality():
    """Test chat functionality via WebSocket."""
    client = ValidataWebSocketClient()

    try:
        if await client.connect():
            # Send a chat message
            await client.send_message(
                "chat_message",
                {
                    "message": "Hello! Can you help me create a customer satisfaction survey?",
                    "model": "deepseek-r1:latest",
                },
            )

            # Receive responses
            await client.receive_messages(timeout=60)

    finally:
        await client.disconnect()


async def test_survey_generation():
    """Test survey generation via WebSocket."""
    client = ValidataWebSocketClient()

    try:
        if await client.connect():
            # Send a survey generation request
            await client.send_message(
                "survey_generation",
                {
                    "prompt": "Create a customer satisfaction survey for a coffee shop",
                    "model": "deepseek-r1:latest",
                },
            )

            # Receive responses
            await client.receive_messages(timeout=60)

    finally:
        await client.disconnect()


async def test_ping_pong():
    """Test ping/pong functionality."""
    client = ValidataWebSocketClient()

    try:
        if await client.connect():
            # Send ping
            await client.send_message("ping")

            # Receive pong
            await client.receive_messages(timeout=10)

    finally:
        await client.disconnect()


async def main():
    """Main function to run tests."""
    logger.info("Starting WebSocket client tests...")

    # Test ping/pong
    logger.info("\n=== Testing Ping/Pong ===")
    await test_ping_pong()

    # Test chat functionality
    logger.info("\n=== Testing Chat Functionality ===")
    await test_chat_functionality()

    # Test survey generation
    logger.info("\n=== Testing Survey Generation ===")
    await test_survey_generation()

    logger.info("\nAll tests completed!")


if __name__ == "__main__":
    asyncio.run(main())
