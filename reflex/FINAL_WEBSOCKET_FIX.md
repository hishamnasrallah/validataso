# Final WebSocket Connection Fix

## Problem
The frontend shows: "Cannot connect to server: timeout. Check if server is reachable at wss://localhost/_event"

The issue is that the browser is trying to connect to `wss://localhost/_event` instead of `wss://localhost:8000/_event`.

## Root Cause Analysis
1. **Reflex frontend determines WebSocket URL from browser's current URL**
2. **Current URL is https://localhost:8000 but WebSocket URL becomes wss://localhost/_event**  
3. **The port number (8000) is being stripped from the WebSocket URL**

## Complete Fix

### Step 1: Force Frontend URL in Environment
Update `docker-compose.yml` to explicitly set the frontend origin:

```yaml
reflex:
  environment:
    - REFLEX_FRONTEND_URL=https://localhost:8000
    - REFLEX_API_URL=https://localhost:8000
    - FRONTEND_URL=https://localhost:8000
    - BACKEND_URL=http://reflex:8000
```

### Step 2: Update rxconfig.py to Override WebSocket URL
```python
import reflex as rx
import os

# Force the frontend URL to include port 8000
frontend_url = "https://localhost:8000"
api_url = os.getenv("REFLEX_API_URL", frontend_url)

config = rx.Config(
    app_name="surveychat_app",
    api_url=frontend_url,  # Use frontend_url for consistency
    deploy_url=frontend_url,
    frontend_url=frontend_url,
    backend_port=8000,
    frontend_port=3000,
    backend_host="0.0.0.0",
    plugins=[rx.plugins.TailwindV3Plugin()],
    log_level="debug",
)
```

### Step 3: Update Caddy to Ensure Proper Headers
```caddyfile
localhost:8000 {
    tls internal
    
    # Add headers to ensure frontend knows the correct origin
    header {
        X-Forwarded-Host localhost:8000
        X-Forwarded-Proto https
        Access-Control-Allow-Origin https://localhost:8000
    }
    
    # WebSocket routes MUST come first
    handle /_event* {
        reverse_proxy reflex:8000 {
            header_up Host localhost:8000
            header_up X-Real-IP {remote}
            header_up X-Forwarded-For {remote}
            header_up X-Forwarded-Proto https
            header_up X-Forwarded-Host localhost:8000
        }
    }
    
    # API routes
    handle /api/* {
        reverse_proxy reflex:8000
    }
    
    # Frontend (catch-all)
    handle /* {
        reverse_proxy reflex:3000
    }
}
```

### Step 4: Complete Rebuild Process
```bash
# 1. Stop everything
docker-compose down -v

# 2. Remove Reflex build cache
rm -rf backend/2-reflex/.web

# 3. Rebuild and restart
docker-compose build --no-cache reflex
docker-compose up -d

# 4. Wait for services (important!)
sleep 60

# 5. Test
curl -k https://localhost:8000/
```

### Step 5: Browser Testing
1. **Use incognito/private browsing mode** (bypasses cache)
2. **Open https://localhost:8000**
3. **Accept the SSL certificate warning**
4. **Open DevTools → Network → Filter by "WS"**
5. **Look for WebSocket connection attempts**
6. **Should see: `wss://localhost:8000/_event/ws`**

## Alternative Solution: Direct Port Access
If the above still doesn't work, try accessing the frontend directly:

1. **Frontend only**: http://localhost:3000
2. **Check if buttons work when accessed directly**

## Debugging Commands
```bash
# Check if services are running
docker-compose ps

# Check Reflex logs
docker-compose logs --tail=50 reflex

# Check Caddy logs  
docker-compose logs --tail=20 caddy

# Test WebSocket endpoint
curl -k https://localhost:8000/_event/

# Check environment variables in container
docker exec surveychat-reflex-1 env | grep -E "FRONTEND|API|URL"
```

## Expected Results
After applying this fix:
- ✅ Frontend loads at https://localhost:8000
- ✅ WebSocket connects to wss://localhost:8000/_event/ws  
- ✅ Buttons work and trigger state changes
- ✅ No "Cannot connect to server" errors

## If This Still Doesn't Work
The issue might be in Reflex's frontend generation. In that case:
1. **Use the frontend directly**: http://localhost:3000
2. **Or check if there's a Reflex version issue**
3. **Or consider using a different port setup** 