# E2E Tests for SurveyChat

This directory contains end-to-end tests for the SurveyChat application using Playwright and pytest.

## Overview

The E2E tests run in containerized environment and can test both development and production deployments of SurveyChat.

## Test Files

- `test_simple.py` - Basic connectivity and response analysis tests (synchronous)
- `test_e2e.py` - Full browser-based tests using Playwright (async)
- `requirements.txt` - Python dependencies for the test environment
- `Dockerfile` - Container configuration for running tests
- `pytest.ini` - Test configuration

## Running Tests

### Quick Start

```bash
# Run tests against production environment
./scripts/run-e2e-tests.sh prod

# Run tests against development environment  
./scripts/run-e2e-tests.sh dev
```

### Manual Commands

```bash
# Production environment
docker compose -f docker-compose.prod.yml --env-file .env.prod --profile testing run --rm e2e-tests

# Development environment
docker compose --profile testing run --rm e2e-tests

# Run specific test file
docker compose --profile testing run --rm e2e-tests python -m pytest test_simple.py -v -s

# Run with full Playwright tests (if working)
docker compose --profile testing run --rm e2e-tests python -m pytest test_e2e.py -v -s
```

## Test Results

- Screenshots are saved to `./test-results/` directory
- Test output shows connectivity status, response analysis, and any errors
- Failed tests will include detailed error messages and screenshots

## What Tests Check

### Basic Connectivity (`test_simple.py`)
- ✅ Main page loads (status 200)
- ✅ Streamlit application detected
- ✅ Health endpoints responding
- ✅ Content analysis (HTML, CSS, JS presence)
- ✅ Error detection in responses

### Browser Tests (`test_e2e.py`) 
- 🔧 Page loading with Playwright
- 🔧 Streamlit element detection
- 🔧 Authentication form interaction
- 🔧 Network request monitoring
- 🔧 JavaScript console error detection
- 🔧 Screenshot capture

## Configuration

The tests are configured to work with:
- HTTPS self-signed certificates (for localhost testing)
- Docker internal networking (`host.docker.internal:8000`)
- Streamlit health endpoints
- CORS and allowed origins settings

## Troubleshooting

### Common Issues

1. **Connection refused**: Ensure the application is running
2. **SSL certificate errors**: Tests ignore SSL verification for local testing
3. **Async test failures**: Use `test_simple.py` for reliable synchronous testing
4. **Allowed origins errors**: Check Streamlit configuration in `web-ui/.streamlit/config.toml`

### Debug Commands

```bash
# Check application logs
docker compose logs web-ui --tail 50

# Check if containers are healthy
docker compose ps

# Test direct connectivity
curl -k https://localhost:8000
```

## CI/CD Integration

These tests can be integrated into CI/CD pipelines:

```yaml
# Example GitHub Actions step
- name: Run E2E Tests
  run: |
    docker compose up -d
    sleep 30  # Wait for services to start
    ./scripts/run-e2e-tests.sh prod
``` 