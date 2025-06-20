# Surveychat Testing Pipeline Makefile

.PHONY: help test-all test-unit test-property test-integration test-e2e test-report test-clean


PROJECT_NAME := $(shell basename "$(PWD)")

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
	@-docker-compose --profile test run --rm unit-tests

test-property:
	@-docker-compose --profile test run --rm property-tests

test-integration:
	@-docker-compose --profile test run --rm integration-tests

test-e2e:
	@-docker-compose --profile test run --rm e2e-tests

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
	docker compose build -v --no-cache

docker-up:
	docker compose up -d --no-cache

docker-down:
	docker compose down

docker-clean:
	@-docker-compose down
	@-docker image rm validata/api:latest
	docker volume rm ${PROJECT_NAME}_pgdata
	

# Clean up
test-clean:
	@echo "Cleaning test artifacts..."
	docker-compose --profile clean up test-cleanup --abort-on-container-exit
	docker-compose --profile clean down -v --remove-orphans
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	rm -rf .pytest_cache/
	rm -rf .coverage
	rm -rf htmlcov/

# CI/CD integration
ci-test:
	@echo "Running tests for CI/CD..."
	docker-compose -f docker-compose.test.yml up --build --abort-on-container-exit --exit-code-from test-reporter
	@exit_code=$$?; \
	docker-compose -f docker-compose.test.yml down -v; \
	exit $$exit_code 
