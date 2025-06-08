# Quick Fix for WebSocket Connection Issue

## Problem
Frontend shows: "Cannot connect to server: websocket error. Check if server is reachable at wss://localhost/_event"
The URL is missing port 8000.

## Immediate Solutions

### Option 1: Access via Port 3000 Directly (Temporary Workaround)
Instead of https://localhost:8000, try accessing:
- http://localhost:3000

This bypasses Caddy and connects directly to the Reflex frontend.

### Option 2: Fix the Configuration and Rebuild

1. **Stop all services**
   ```bash
   docker-compose down
   ```

2. **Add explicit frontend URL configuration**
   Edit `backend/2-reflex/rxconfig.py` and add:
   ```python
   frontend_url="https://localhost:8000",
   ```

3. **Clear Reflex cache and rebuild**
   ```bash
   cd backend/2-reflex
   rm -rf .web
   cd ../..
   docker-compose build --no-cache reflex
   docker-compose up -d
   ```

4. **Wait for services to start** (60-90 seconds)

5. **Clear browser cache completely**
   - Open Chrome DevTools (F12)
   - Go to Application tab
   - Click "Clear Storage" → "Clear site data"
   - OR use Incognito/Private mode

6. **Access the application**
   - https://localhost:8000

### Option 3: Check WebSocket in Browser Console
1. Open https://localhost:8000
2. Open DevTools (F12) → Console
3. Type: `window.location.origin`
4. If it shows `https://localhost:8000`, the WebSocket should connect to `wss://localhost:8000/_event`

### Why This Happens
Reflex generates the WebSocket URL based on the current page's origin. If the configuration isn't properly set during build time, it defaults to just the hostname without the port.

### Verification
After applying the fix, in browser DevTools Network tab:
- Filter by "WS" 
- You should see connection attempts to `wss://localhost:8000/_event/ws`
- Status should be 101 (WebSocket Protocol Handshake) 