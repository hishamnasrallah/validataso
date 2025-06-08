# Frontend-Backend Communication Fixes

## Issues Identified
1. Reflex container ports were not exposed to Docker network
2. API URLs were incorrectly configured for internal vs external communication
3. Caddyfile needed better WebSocket and CORS handling
4. SSL verification issues with internal API calls

## Changes Made

### 1. Docker Compose Updates (`docker-compose.yml`)
```yaml
reflex:
  ports:
    - "3000:3000"  # Expose frontend port
    - "8001:8000"  # Expose backend port on different host port
  environment:
    - API_URL=http://reflex:8000/api/v1  # Internal backend-to-backend
    - REFLEX_API_URL=https://localhost:8000  # External frontend-to-backend
    - FRONTEND_PORT=3000
```

### 2. Caddyfile Improvements
- Added proper request buffering
- Enhanced WebSocket handling with proper headers
- Improved CORS configuration
- Added Content-Security-Policy for WebSocket support
- Better routing with `handle` directives

### 3. Reflex Configuration (`rxconfig.py`)
```python
api_url = os.getenv("REFLEX_API_URL", "https://localhost:8000")
backend_port = int(os.getenv("API_PORT", "8000"))
frontend_port = int(os.getenv("FRONTEND_PORT", "3000"))
backend_host="0.0.0.0"
```

### 4. Backend API Calls (`state.py`)
- Removed `verify=False` from requests
- Using HTTP for internal backend-to-backend communication
- API_URL now defaults to `http://localhost:8000/api/v1`

## Architecture Overview
```
Browser → https://localhost:8000 (Caddy) → 
  ├── /api/* → reflex:8000 (Backend)
  ├── /_event/* → reflex:3000 (WebSocket)
  └── /* → reflex:3000 (Frontend)
```

## Testing
Run the diagnostic script to verify setup:
```bash
cd backend/2-reflex
python test_frontend_backend_comm.py
```

Run integration tests:
```bash
pytest test_frontend_backend_integration.py -vv
```

## Troubleshooting
1. If API calls fail, check container logs: `docker-compose logs reflex`
2. Verify services are running: `docker-compose ps`
3. Test endpoints directly: `curl -k https://localhost:8000/api/health/live`
4. Check WebSocket connections in browser DevTools Network tab 