# 🎭 Playwright Tests for SurveyChat AI

## Overview

This directory contains comprehensive Playwright tests for the SurveyChat AI platform, with a focus on **Milestone 1: AI Question Creation** features. The tests are designed to run headless by default for CI/CD but can be run in headed mode for demonstrations and debugging.

## Test Structure

### Core Test Files

1. **`test_ai_survey_creation.py`** - Milestone 1 specific tests
   - Complete user flow (signup → login → survey creation)
   - AI-powered survey generation from prompts
   - WebSocket streaming validation
   - JSON schema conformance
   - Error injection and recovery
   - Performance metrics

2. **`test_ui_playwright.py`** - General UI tests
   - Homepage functionality
   - Authentication flows
   - Survey management
   - Analytics dashboard
   - Responsive design
   - Accessibility features

### Test Categories

#### 🤖 AI Survey Creation Tests
- `test_ai_survey_creation_complete_flow` - End-to-end survey creation
- `test_websocket_streaming_tokens` - Real-time AI response streaming
- `test_json_schema_validation` - Survey data structure validation
- `test_deterministic_error_injection` - Error handling scenarios
- `test_survey_preview_and_editing` - Inline editing capabilities
- `test_api_endpoint_direct_access` - Direct API testing
- `test_performance_metrics` - Loading time analysis
- `test_mobile_responsive_survey_creation` - Mobile UI testing

## Running Tests

### Quick Start

```bash
# Run all Playwright tests (headless)
make test-playwright

# Run tests with visible browser
make test-playwright-headed

# Run interactive demo
make test-playwright-demo

# Run only AI survey tests
make test-ai-survey

# Run AI survey demo with slow motion
make test-ai-survey-demo
```

### Advanced Usage

```bash
# Run specific test
./tests/e2e/run_playwright_tests.sh --test test_websocket_streaming_tokens

# Use different browser
./tests/e2e/run_playwright_tests.sh --browser firefox

# Run with custom options
docker compose run --rm e2e-tests pytest \
  tests/e2e/test_ai_survey_creation.py \
  --headed \
  --slowmo=2000 \
  --video=on \
  --tracing=on
```

## Demo Script

The `run_demo.sh` script provides an interactive menu for demonstrating specific features:

```bash
./tests/e2e/run_demo.sh
```

### Demo Options
1. **Complete AI Survey Creation Flow** - Full user journey
2. **WebSocket Token Streaming** - Real-time AI streaming
3. **JSON Schema Validation** - Data structure verification
4. **Error Injection & Recovery** - Error handling demo
5. **Survey Preview & Editing** - Inline editing features
6. **API Endpoint Testing** - Direct API access
7. **Performance Metrics** - Speed analysis
8. **Mobile Responsive View** - Mobile UI
9. **Run All Demos** - Complete showcase

## Test Configuration

### Environment Variables
- `BASE_URL` - Target application URL (default: `https://localhost:8000`)
- `PLAYWRIGHT_BROWSERS_PATH` - Browser installation path
- `TESTING` - Enable test mode

### Playwright Options
- `--headed` - Show browser window
- `--slowmo=<ms>` - Slow down actions by milliseconds
- `--video=on` - Record video
- `--screenshot=on` - Take screenshots
- `--tracing=on` - Enable trace recording
- `--browser=<name>` - Browser choice (chromium, firefox, webkit)

## CI/CD Integration

Tests run automatically in headless mode on:
- Pull requests
- Merges to main branch
- Nightly builds

### GitHub Actions Example
```yaml
- name: Run Playwright tests
  run: make test-playwright
  
- name: Upload test artifacts
  if: failure()
  uses: actions/upload-artifact@v3
  with:
    name: playwright-artifacts
    path: |
      tests/e2e/screenshots/
      tests/e2e/test-results/
```

## Debugging Failed Tests

1. **Check screenshots**: `tests/e2e/screenshots/`
2. **View videos**: `tests/e2e/test-results/*.webm`
3. **Analyze traces**: `npx playwright show-trace trace.zip`
4. **Run specific test in headed mode**:
   ```bash
   ./tests/e2e/run_playwright_tests.sh --headed --test <test_name>
   ```

## Writing New Tests

### Test Template
```python
@pytest.mark.playwright
@pytest.mark.asyncio
async def test_new_feature(page: Page):
    """Test description"""
    # Navigate
    await page.goto(f"{BASE_URL}/feature")
    
    # Interact
    await page.fill("input[name='field']", "value")
    await page.click("button[type='submit']")
    
    # Assert
    await expect(page.locator(".result")).to_be_visible()
    await expect(page).to_have_url(f"{BASE_URL}/success")
```

### Best Practices
1. Use semantic selectors (text, role, label)
2. Add explicit waits for dynamic content
3. Test both happy and error paths
4. Include mobile viewport tests
5. Verify accessibility attributes
6. Measure performance metrics

## Troubleshooting

### Common Issues

1. **Browser not installed**
   ```bash
   playwright install chromium
   ```

2. **Connection refused**
   - Ensure API container is running: `docker compose up api`
   - Check health: `docker compose ps`

3. **Timeout errors**
   - Increase timeout in test: `timeout=60000`
   - Check network connectivity
   - Verify API responses

4. **Flaky tests**
   - Add explicit waits: `await page.wait_for_load_state("networkidle")`
   - Use more specific selectors
   - Check for race conditions

## Performance Benchmarks

Expected performance metrics:
- Page load: < 3 seconds
- AI survey generation: < 15 seconds
- WebSocket connection: < 1 second
- DOM updates: < 100ms

## Future Enhancements

- [ ] Visual regression testing
- [ ] Cross-browser test matrix
- [ ] Accessibility audit integration
- [ ] Performance budget enforcement
- [ ] Test data factories
- [ ] Parallel test execution
- [ ] Cloud browser testing

## Resources

- [Playwright Documentation](https://playwright.dev/)
- [Pytest-Playwright](https://github.com/microsoft/playwright-pytest)
- [Writing Better Selectors](https://playwright.dev/docs/selectors)
- [Debugging Tests](https://playwright.dev/docs/debug) 