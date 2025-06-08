# Integration Tests

This directory contains integration tests that require external services and are not suitable for regular unit testing.

## Frontend-Backend Integration Test

The `test_frontend_backend_integration.py` file contains tests that:

- Start Docker services (requires Docker to be running)
- Test real HTTP endpoints and proxies
- Verify authentication flows
- Check CORS configuration
- Validate WebSocket connections

## When to Run Integration Tests

**NOT for regular development:**
- These tests take minutes to run
- They require Docker to be running
- They can hang if services don't start properly
- They are environment-dependent

**When to run:**
- Before major releases
- When testing deployment configurations
- When validating Docker setup
- As part of CI/CD pipeline (separate stage)

## Running Integration Tests

```bash
# Make sure Docker is running first
docker-compose up -d

# Run the integration tests
cd integration_tests
pytest test_frontend_backend_integration.py -v

# Clean up
docker-compose down -v
```

## Main Unit Tests

For regular development, run the main unit tests instead:
```bash
cd ..
pytest tests/ -v
``` 