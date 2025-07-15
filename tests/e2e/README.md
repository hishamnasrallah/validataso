# 🎭 E2E/Playwright Testing Suite

This directory contains end-to-end tests using Playwright that run **completely separately** from unit tests to prevent browser windows from opening during regular development testing.

## 🏗️ Architecture

### Test Separation
- **Unit Tests**: Fast, isolated tests in the main `tests/` directory
- **E2E Tests**: Browser-based tests in `tests/e2e/` (this directory)
- **Integration Tests**: Database/API tests that don't require browsers

### Isolation Benefits
- ✅ Unit tests run fast without browser overhead
- ✅ No browser windows opening during development
- ✅ E2E tests run in dedicated containers with proper browser setup
- ✅ Separate configurations prevent interference
- ✅ Can run E2E tests in CI/CD pipelines safely

## 🚀 Running Tests

### Quick Commands

```bash
# Run ONLY unit/integration tests (fast, no browsers)
pytest -vv

# Run ONLY E2E/Playwright tests (slow, uses browsers in container)
./scripts/run-e2e-tests.sh

# Run specific E2E test markers
cd tests/e2e && pytest -m "playwright"
cd tests/e2e && pytest -m "e2e"
```

### Local Development

```bash
# For regular development - unit tests only
pytest -vv --tb=short --maxfail=1

# For E2E testing - containerized
docker-compose -f docker-compose.e2e.yml up --build

# Manual E2E testing (if you have browsers installed)
cd tests/e2e
pytest -vv --headed  # Shows browser windows
```

### Container-based E2E Testing

```bash
# Full E2E test suite in containers
./scripts/run-e2e-tests.sh

# Build and run E2E tests manually
docker-compose -f docker-compose.e2e.yml build
docker-compose -f docker-compose.e2e.yml up
```

## 📁 File Structure

```
tests/e2e/
├── README.md              # This file
├── pytest.ini            # E2E-specific pytest config
├── conftest.py           # E2E test fixtures
├── requirements.txt      # E2E dependencies
├── Dockerfile           # Container for E2E tests
├── test_playwright.py   # Sync Playwright tests
├── test_e2e.py         # Async Playwright tests
├── test_ui.py          # UI interaction tests
└── screenshots/        # Test screenshots
```

## 🏷️ Test Markers

All E2E tests use pytest markers for organization:

- `@pytest.mark.playwright` - Tests using Playwright browser automation
- `@pytest.mark.e2e` - End-to-end integration tests
- `@pytest.mark.ui` - User interface tests
- `@pytest.mark.api` - API endpoint tests
- `@pytest.mark.oauth` - Tests involving OAuth flows (may open browsers)

## 🔧 Configuration

### E2E pytest.ini
- Isolated from main pytest configuration
- Includes browser-specific settings
- Captures screenshots and videos on failure
- Proper async handling

### Docker Configuration
- Uses official Playwright Docker image
- Pre-installed browsers (Chromium, Firefox, WebKit)
- Isolated network for testing
- Volume mounts for test files and screenshots

## 🚫 What NOT to Do

❌ **Don't run E2E tests with regular pytest commands**
```bash
# This will open browsers and slow down development
pytest tests/  # Includes E2E tests - BAD
```

✅ **Do run them separately**
```bash
# Unit tests only - GOOD
pytest -vv -m "not playwright and not e2e"

# E2E tests in containers - GOOD
./scripts/run-e2e-tests.sh
```

## 🐛 Debugging E2E Tests

### Screenshots
- Automatic screenshots on test failure
- Saved to `tests/e2e/screenshots/`
- Viewable in container volumes

### Browser Debugging
```bash
# Run with visible browser (local only)
cd tests/e2e
pytest --headed --slowmo=1000 test_playwright.py::test_specific_test

# Debug in container with VNC
docker-compose -f docker-compose.e2e.yml up --build
# Connect to VNC on localhost:5900
```

### Logs
```bash
# View application logs during E2E tests
docker-compose -f docker-compose.e2e.yml logs app-under-test

# View test output
docker-compose -f docker-compose.e2e.yml logs e2e-tests
```

## 🔄 CI/CD Integration

```yaml
# Example GitHub Actions workflow
- name: Run Unit Tests
  run: pytest -vv -m "not playwright and not e2e"
  
- name: Run E2E Tests
  run: ./scripts/run-e2e-tests.sh
```

## 📦 Dependencies

E2E tests have their own `requirements.txt` with:
- `playwright` - Browser automation
- `pytest-playwright` - Pytest integration
- `pytest-asyncio` - Async test support
- Application-specific dependencies

## 🎯 Best Practices

1. **Keep E2E tests focused** - Test critical user journeys only
2. **Use proper waits** - `wait_for_selector()` instead of `sleep()`
3. **Take screenshots** - For debugging failed tests
4. **Test in containers** - Consistent environment across machines
5. **Mark tests properly** - Use `@pytest.mark.playwright` and `@pytest.mark.e2e`
6. **Separate from unit tests** - Never mix browser tests with unit tests 