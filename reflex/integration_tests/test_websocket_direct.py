#!/usr/bin/env python3
import asyncio
import websockets
import ssl

async def test_ws():
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    try:
        async with websockets.connect('wss://localhost:8000/_event/ws', ssl=ssl_context, timeout=5) as websocket:
            print('✓ WebSocket connection successful')
            return True
    except Exception as e:
        print(f'✗ WebSocket connection failed: {e}')
        return False

if __name__ == "__main__":
    result = asyncio.run(test_ws())
    print(f'WebSocket test result: {result}') 