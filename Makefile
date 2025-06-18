# Surveychat Testing Pipeline Makefile

.PHONY: help test-all test-unit test-property test-integration test-e2e test-report test-clean

# Default target
help:
	@echo "Surveychat Testing Pipeline"
	@echo "=========================="
	@echo ""
	@echo "Available commands:"
	@echo "  make help             - Print this screen"
	@echo "  make test-all         - Run complete containerized test pipeline"
	@echo "  make test-unit        - Run unit tests locally (includes reflex tests)"
	@echo "  make test-property    - Run property-based tests locally"
	@echo "  make test-integration - Run integration tests locally"
	@echo "  make test-e2e         - Run e2e tests locally"
	@echo "  make test-report      - View test report (after test-all)"
	@echo "  make test-clean       - Clean test artifacts and containers"
	@echo ""
	@echo "Docker commands:"
	@echo "  make docker-build     - Build all test containers"
	@echo "  make docker-down      - Stop and remove test containers"
	@echo ""

test-all: test-unit test-property test-integration test-e2e

# Local testing
test-unit:
	@-docker-compose -f docker-compose.test.yml run --rm unit-tests

test-property:
	@-docker-compose -f docker-compose.test.yml run --rm property-tests

test-integration:
	@-docker-compose -f docker-compose.test.yml up -d db-test app-under-test
	@-docker-compose -f docker-compose.test.yml run --rm integration-tests

test-e2e:
	@-docker-compose -f docker-compose.test.yml run --rm e2e-tests

# Containerized testing
test-container:
#	@echo "Starting comprehensive test pipeline..."
#	@echo "This will run: Unit → Property → Integration → E2E tests"
#	@echo ""
#	@echo "=== Step 1: Running Unit Tests ==="
#	docker-compose -f docker-compose.test.yml run --rm unit-tests
#	@echo ""
#	@echo "=== Step 2: Running Property Tests ==="
#	docker-compose -f docker-compose.test.yml run --rm property-tests
#	@echo ""
#	@echo "=== Step 3: Starting Application and Database ==="
	docker-compose -f docker-compose.test.yml up -d db-test app-under-test
#	@echo "Waiting for application to be ready..."
#	@sleep 10
#	@echo ""
#	@echo "=== Step 4: Running Integration Tests ==="
#	docker-compose -f docker-compose.test.yml run --rm integration-tests
#	@echo ""
#	@echo "=== Step 5: Running E2E Tests ==="
#	docker-compose -f docker-compose.test.yml run --rm e2e-tests
#	@echo ""
	@echo "=== Step 6: Generating Test Report ==="
	docker-compose -f docker-compose.test.yml run --rm test-reporter
	@echo ""
	@echo "=== Cleaning up ==="
	docker-compose -f docker-compose.test.yml down
	@echo ""
	@echo "Test pipeline completed successfully! Check test-report/ for detailed results."

# Quick test commands for specific test types in containers
test-e2e-docker:
	docker-compose -f docker-compose.test.yml up --build db-test app-under-test e2e-tests --abort-on-container-exit

# View test report
test-report:
	@if [ -f "test-report/index.html" ]; then \
		echo "Opening test report..."; \
		open test-report/index.html || xdg-open test-report/index.html || echo "Please open test-report/index.html in your browser"; \
	else \
		echo "No test report found. Run 'make test-all' first."; \
	fi

# Docker management
docker-build:
	docker-compose -f docker-compose.test.yml build

docker-down:
	docker-compose -f docker-compose.test.yml down -v

# Clean up
test-clean:
	@echo "Cleaning test artifacts..."
	docker-compose -f docker-compose.test.yml up test-cleanup --abort-on-container-exit
	docker-compose -f docker-compose.test.yml down -v --remove-orphans
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	rm -rf .pytest_cache/
	rm -rf .coverage
	rm -rf htmlcov/

# Development helpers
dev-setup:
	@echo "Setting up development environment..."
	pip install -r requirements.txt
	pip install -r tests/unit/requirements.txt
	pip install -r tests/property/requirements.txt
	pip install -r tests/integration/requirements.txt
	pip install -r tests/e2e/requirements.txt

# CI/CD integration
ci-test:
	@echo "Running tests for CI/CD..."
	docker-compose -f docker-compose.test.yml up --build --abort-on-container-exit --exit-code-from test-reporter
	@exit_code=$$?; \
	docker-compose -f docker-compose.test.yml down -v; \
	exit $$exit_code 
