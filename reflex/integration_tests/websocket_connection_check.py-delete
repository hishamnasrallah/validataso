#!/usr/bin/env python3
import asyncio
import websockets
import ssl
import json
import logging
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

async def test_websocket_connection():
    urls = [
        "wss://localhost:8000/_event/ws",
        "ws://localhost:8001/_event/ws",
        "ws://localhost:8000/_event/ws"
    ]
    
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    for url in urls:
        logger.info(f"\nTesting WebSocket connection to: {url}")
        try:
            if url.startswith("wss://"):
                async with websockets.connect(url, ssl=ssl_context) as websocket:
                    logger.info(f"✓ Connected to {url}")
                    test_message = json.dumps({"type": "ping"})
                    await websocket.send(test_message)
                    logger.info(f"  Sent: {test_message}")
                    try:
                        response = await asyncio.wait_for(websocket.recv(), timeout=5.0)
                        logger.info(f"  Received: {response}")
                    except asyncio.TimeoutError:
                        logger.warning("  No response received (timeout)")
                    await websocket.close()
            else:
                async with websockets.connect(url) as websocket:
                    logger.info(f"✓ Connected to {url}")
                    test_message = json.dumps({"type": "ping"})
                    await websocket.send(test_message)
                    logger.info(f"  Sent: {test_message}")
                    try:
                        response = await asyncio.wait_for(websocket.recv(), timeout=5.0)
                        logger.info(f"  Received: {response}")
                    except asyncio.TimeoutError:
                        logger.warning("  No response received (timeout)")
                    await websocket.close()
        except websockets.exceptions.WebSocketException as e:
            logger.error(f"✗ WebSocket error for {url}: {type(e).__name__}: {e}")
        except Exception as e:
            logger.error(f"✗ Connection failed for {url}: {type(e).__name__}: {e}")
    
    logger.info("\n" + "=" * 60)
    logger.info("WebSocket Connection Test Complete")
    logger.info("=" * 60)
    logger.info("\nIf WebSocket connections are failing:")
    logger.info("1. Check if services are running: docker-compose ps")
    logger.info("2. Check Reflex logs: docker-compose logs reflex")
    logger.info("3. Check Caddy logs: docker-compose logs caddy")
    logger.info("4. Verify the _event endpoint is properly configured in Reflex")

if __name__ == "__main__":
    asyncio.run(test_websocket_connection()) 