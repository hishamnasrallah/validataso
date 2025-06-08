# WebSocket Connection Troubleshooting Guide

## Issue
Frontend shows error: "Cannot connect to server: websocket error. Check if server is reachable at wss://localhost/_event"

## Root Cause
The WebSocket URL is missing the port number (8000). It should be `wss://localhost:8000/_event`.

## Fixes Applied

### 1. Updated `rxconfig.py`
```python
# Added explicit WebSocket URL configuration
ws_url = api_url.replace("https://", "wss://").replace("http://", "ws://")
config = rx.Config(
    ...
    websocket_url=ws_url,
    ...
)
```

### 2. Fixed Caddyfile WebSocket Routing
Changed WebSocket routing from `reflex:3000` to `reflex:8000` because the `_event` endpoint is handled by the backend, not the frontend.

### 3. Added Environment Variable
Added `WEBSOCKET_URL=wss://localhost:8000` to docker-compose.yml

## Testing Steps

1. **Restart services**:
   ```bash
   docker-compose down
   docker-compose up -d
   ```

2. **Wait for services to be ready** (30-60 seconds)

3. **Run diagnostic tests**:
   ```bash
   cd backend/2-reflex
   python test_websocket_connection.py
   python test_frontend_backend_comm.py
   ```

4. **Check service logs**:
   ```bash
   # Check Reflex logs for WebSocket errors
   docker-compose logs -f reflex | grep -i websocket
   
   # Check Caddy logs for proxy errors
   docker-compose logs -f caddy | grep -i "event\|websocket"
   ```

5. **Verify in browser**:
   - Open https://localhost:8000
   - Open browser DevTools (F12)
   - Go to Network tab
   - Filter by "WS" (WebSocket)
   - Look for `_event` connection attempts
   - Should see: `wss://localhost:8000/_event/ws` (Status: 101)

## Common Issues & Solutions

### Issue 1: Still connecting to wrong URL
**Solution**: Clear browser cache and hard refresh (Ctrl+Shift+R)

### Issue 2: SSL/TLS errors
**Solution**: Accept the self-signed certificate by visiting https://localhost:8000 first

### Issue 3: Connection refused
**Solution**: Ensure Reflex backend is running on port 8000:
```bash
docker-compose ps
# Should show reflex container with ports 3000:3000 and 8001:8000
```

### Issue 4: CORS or security policy errors
**Solution**: Check browser console for CSP violations. The Caddyfile includes WebSocket support in CSP.

## Architecture Diagram
```
Browser WebSocket Client
    ↓
wss://localhost:8000/_event/ws
    ↓
Caddy Proxy (port 8000)
    ↓
Reflex Backend (port 8000)
    ↓
WebSocket Handler
```

## Verification Commands

```bash
# Test WebSocket endpoint directly
curl -i -N -H "Connection: Upgrade" -H "Upgrade: websocket" \
     -H "Sec-WebSocket-Version: 13" -H "Sec-WebSocket-Key: x3JJHMbDL1EzLkh9GBhXDw==" \
     https://localhost:8000/_event/ws -k

# Check if Reflex is listening on the WebSocket endpoint
docker exec reflex netstat -tlnp | grep 8000
```

## If All Else Fails

1. Check Reflex version compatibility:
   ```bash
   docker exec reflex pip show reflex
   ```

2. Rebuild the Reflex container:
   ```bash
   docker-compose build --no-cache reflex
   docker-compose up -d
   ```

3. Enable debug logging in Reflex:
   - Already set to "debug" in rxconfig.py
   - Check logs: `docker-compose logs reflex` 