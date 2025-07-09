# Validata Testing Infrastructure

This directory contains a comprehensive containerized testing pipeline for the Validata application.

> **Note on Test Organization**: There were previously two separate test directories in the project:
> 1. `/projects/validata-so/validata-app/reflex/tests/` - Contained unit tests specific to the Reflex component
> 2. `/projects/validata-so/validata-app/tests/` - Main test directory
>
> We have unified these test trees with the `scripts/unify_tests.sh` script, which moves all tests from 
> `reflex/tests` into this main test directory and creates a symlink for backward compatibility.

## Overview

The testing infrastructure is designed to provide complete isolation between different test types and ensure consistent, reproducible test results across different environments.

### Test Directory Structure

```
tests/
├── unit/             # Unit tests for all components
│   ├── reflex/       # Tests specific to the Reflex component
│   └── ...           # Other unit tests
├── integration/      # Integration tests
├── property/         # Property-based tests
└── e2e/              # End-to-end tests
```

### Test Types

1. **Unit Tests** (`tests/unit/`)
   - Fast, isolated tests for individual components
   - No external dependencies (database, network)
   - Focus on business logic and data validation
   - Coverage reporting included

2. **Property-Based Tests** (`tests/property/`)
   - Uses Hypothesis to generate test cases
   - Tests invariants and properties that should always hold
   - Finds edge cases automatically
   - Stateful testing for complex workflows

3. **Integration Tests** (`tests/integration/`)
   - Tests database interactions and transactions
   - Verifies ORM mappings and relationships
   - Tests complex queries and performance
   - Uses real PostgreSQL database

4. **End-to-End Tests** (`tests/e2e/`)
   - API endpoint testing
   - UI testing with Playwright
   - Full user journey testing
   - Tests against running application

## Quick Start

### Run All Tests
```bash
make test-all
```

This will:
1. Start PostgreSQL test database
2. Run unit tests
3. Run property-based tests
4. Start the application
5. Run integration tests
6. Run e2e tests (API + UI)
7. Generate comprehensive test report

### Run Specific Test Types

```bash
# Local execution (requires dependencies)
make test-unit
make test-property

# Containerized execution (recommended)
make test-unit-docker
make test-property-docker
make test-integration-docker
make test-e2e-docker
```

### View Test Report
```bash
make test-report
```

Opens the HTML test report in your browser with:
- Test results summary
- Coverage metrics
- Failed test details
- Visual charts

## Architecture

```
┌─────────────────┐     ┌──────────────────┐     ┌───────────────────┐
│   Unit Tests    │────▶│ Property Tests   │────▶│ Integration Tests │
│  (Isolated)     │     │ (Hypothesis)     │     │   (Database)      │
└─────────────────┘     └──────────────────┘     └───────────────────┘
                                                            │
                                                            ▼
┌─────────────────┐     ┌──────────────────┐     ┌───────────────────┐
│ Test Reporter   │◀────│   E2E Tests      │◀────│  App Under Test   │
│ (Aggregation)   │     │ (API + UI)       │     │   (Full Stack)    │
└─────────────────┘     └──────────────────┘     └───────────────────┘
```

### Container Dependencies

- Tests run sequentially with proper dependencies
- Each test type must pass before the next starts
- Application container waits for database health
- E2E tests wait for application readiness
- Reporter runs after all tests complete

## Test Organization

### Unit Tests
```
tests/unit/
├── test_survey_models.py      # Model validation and business logic
├── test_user_auth.py          # Authentication logic
├── test_analytics.py          # Analytics calculations
└── test_utils.py              # Utility functions
```

### Property Tests
```
tests/property/
├── test_survey_properties.py  # Survey invariants
├── test_response_properties.py # Response validation
└── test_state_machines.py     # Stateful testing
```

### Integration Tests
```
tests/integration/
├── test_database_integration.py # Database operations
├── test_api_integration.py      # API with database
└── test_transactions.py         # Transaction handling
```

### E2E Tests
```
tests/e2e/
├── test_api_e2e.py            # API endpoint tests
├── test_survey_management.py   # Survey CRUD operations
├── test_ui_playwright.py       # UI automation tests
└── test_user_journeys.py       # Complete workflows
```

## Configuration

### Environment Variables

Test containers use these environment variables:

- `POSTGRES_HOST`: Database host (default: postgres-test)
- `POSTGRES_USER`: Database user (default: postgres)
- `POSTGRES_PASSWORD`: Database password (default: postgres)
- `POSTGRES_DB`: Database name (default: Validata_test)
- `TESTING`: Set to "true" to enable test mode
- `BASE_URL`: API base URL for e2e tests

### Test Markers

Pytest markers for test organization:

- `@pytest.mark.unit`: Unit tests
- `@pytest.mark.integration`: Integration tests
- `@pytest.mark.e2e`: End-to-end tests
- `@pytest.mark.playwright`: UI tests
- `@pytest.mark.slow`: Slow-running tests
- `@pytest.mark.hypothesis`: Property-based tests

## CI/CD Integration

### GitHub Actions
```yaml
- name: Run Tests
  run: make ci-test
```

### GitLab CI
```yaml
test:
  script:
    - make ci-test
  artifacts:
    paths:
      - test-report/
    reports:
      junit:
        - tests/*/test-results/*-results.xml
```

## Debugging

### View Container Logs
```bash
docker-compose -f docker-compose.test.yml logs [service-name]
```

### Run Tests Interactively
```bash
docker-compose -f docker-compose.test.yml run --rm unit-tests bash
```

### Common Issues

1. **Port conflicts**: Change exposed ports in docker-compose.test.yml
2. **Memory issues**: Increase Docker memory allocation
3. **Slow tests**: Use `--maxfail=1` to stop on first failure
4. **Database errors**: Check postgres-test container health

## Best Practices

1. **Test Isolation**: Each test should be independent
2. **Use Fixtures**: Share common test data via fixtures
3. **Mock External Services**: Don't call real APIs in tests
4. **Test Data**: Use factories for consistent test data
5. **Assertions**: Be specific about what you're testing
6. **Performance**: Keep unit tests under 100ms each

## Adding New Tests

1. Choose appropriate test type (unit/property/integration/e2e)
2. Create test file following naming convention `test_*.py`
3. Use appropriate fixtures and markers
4. Run locally first: `pytest tests/[type]/test_new_feature.py`
5. Ensure tests pass in container: `make test-all`
6. Check coverage report for untested code

## Maintenance

### Update Dependencies
```bash
# Update test dependencies
pip-compile tests/unit/requirements.in
pip-compile tests/property/requirements.in
# etc...
```

### Clean Test Artifacts
```bash
make clean-test
```

### Rebuild Containers
```bash
make docker-build
```

## Metrics and Goals

- **Unit Test Coverage**: Target > 80%
- **Property Test Examples**: Minimum 50 per test
- **Integration Test Speed**: < 30 seconds total
- **E2E Test Reliability**: > 95% pass rate
- **Total Pipeline Time**: < 5 minutes

## Contributing

When adding new features:
1. Write unit tests first (TDD)
2. Add property tests for complex logic
3. Include integration tests for database changes
4. Add e2e tests for user-facing features
5. Ensure all tests pass before submitting PR 