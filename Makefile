# Validata Testing Pipeline Makefile

.PHONY: help test-all test-unit test-property test-integration test-e2e test-report test-clean clean-pycache clean test-comprehensive test-comprehensive-ui test-comprehensive-api test-comprehensive-properties test-list-suites

# Default target
help:
	@echo "Validata Testing Pipeline"
	@echo "=========================="
	@echo ""
	@echo "Available commands:"
	@echo "  make help             - Print this screen"
	@echo "  make test-all         - Run complete containerized test pipeline"
	@echo "  make test-unit        - Run unit tests in Docker container"
	@echo "  make test-unit-local  - Run unit tests locally from current directory (excludes integration tests)"
	@echo "  make test-unit-xml    - Run unit tests locally with XML reports (test-results/)"
	@echo "  make test-unit-all    - Run all tests locally including integration tests (requires API running)"
	@echo "  make test-property    - Run property-based tests locally"
	@echo "  make test-integration - Run integration tests locally"
	@echo "  make test-e2e         - Run e2e tests locally"
	@echo "  make test-report      - View test report (after test-all)"
	@echo "  make test-clean       - Clean test artifacts and containers"
	@echo "  make clean-pycache    - Clean Python cache files (__pycache__, .pyc, .pyo)"
	@echo "  make clean            - Quick cleanup (alias for clean-pycache)"
	@echo ""
	@echo "Playwright commands:"
	@echo "  make test-playwright        - Run Playwright tests (headless)"
	@echo "  make test-playwright-headed - Run Playwright tests (visible browser)"
	@echo "  make test-playwright-vnc    - Run tests with VNC viewer (http://localhost:6080/vnc.html)"
	@echo "  make test-playwright-demo   - Interactive demo menu"
	@echo "  make test-ai-survey        - Run AI survey creation tests"
	@echo "  make test-ai-survey-demo   - Run AI survey demo (slow motion)"
	@echo ""
	@echo "Docker commands:"
	@echo "  make docker-build     - Build all containers (fresh build)"
	@echo "  make docker-build-dev - Build all containers for development"
	@echo "  make docker-up        - Start all services in PRODUCTION mode"
	@echo "  make up               - Start services in DEVELOPMENT mode (faster)"
	@echo "  make docker-down      - Stop all services and remove volumes"
	@echo "  make docker-restart   - Restart all services"
	@echo "  make docker-logs      - Show logs (follow mode)"
	@echo "  make docker-ps        - Show container status"
	@echo "  make docker-prune     - Clean up unused Docker resources"
	@echo "  make docker-prune-all - DANGER: Remove ALL Docker data"
	@echo ""
	@echo "Development shortcuts:"
	@echo "  make dev              - Start development environment (fast)"
	@echo "  make dev-clean        - Clean development environment"
	@echo "  make fresh-start      - Complete rebuild and restart"
	@echo "  make status           - Check service health"
	@echo ""

test-all: test-unit test-property test-integration test-e2e

# Docker-based testing
test-unit:
	@echo "🧪 Running unit tests in Docker container..."
	@-docker-compose --profile test run --rm --build unit-tests

test-unit-local:
	@echo "🧪 Running unit tests in current directory (reflex)..."
	@python -m pytest reflex/ -v --tb=short --maxfail=1 -m 'not (e2e or playwright or integration)' --ignore=test_live_headful.py --ignore=test_live_playwright.py --ignore=test_websocket_final.py || echo "Unit tests completed with issues"

test-unit-xml:
	@echo "🧪 Running unit tests with XML reports..."
	@mkdir -p test-results
	@python -m pytest reflex/ tests/unit/ -v --tb=short --maxfail=50 -m 'not (e2e or playwright)' --junit-xml=test-results/unit-results.xml --cov=reflex/Validata_app --cov-report=xml:test-results/unit-coverage.xml || echo "Unit tests completed with issues"

test-unit-all:
	@echo "🧪 Running all tests including integration tests..."
	@python -m pytest reflex/ -v --tb=short --maxfail=1 -m 'not (e2e or playwright)' --ignore=test_live_headful.py --ignore=test_live_playwright.py --ignore=test_websocket_final.py || echo "Unit tests completed with issues"

test-property:
	@-docker-compose --profile test run --rm --build property-tests

test-integration:
	@-docker-compose --profile test run --rm --build -e TESTING=true integration-tests

test-e2e:
	@-docker-compose --profile test run --rm --build e2e-tests

# Playwright specific targets
test-playwright:
	@echo "🎭 Running Playwright tests (headless mode)..."
	@./tests/e2e/run_playwright_tests.sh

test-playwright-headed:
	@echo "👀 Running Playwright tests (headed mode)..."
	@./tests/e2e/run_playwright_tests.sh --headed

test-playwright-vnc:
	@echo "🖥️  Running Playwright tests with VNC viewer..."
	@chmod +x tests/e2e/run_playwright_tests_vnc.sh
	@./tests/e2e/run_playwright_tests_vnc.sh

test-playwright-demo:
	@echo "🎬 Running Playwright demo..."
	@./tests/e2e/run_demo.sh

test-ai-survey:
	@echo "🤖 Running AI Survey Creation tests..."
	@./tests/e2e/run_playwright_tests.sh --ai-survey

test-ai-survey-demo:
	@echo "🎪 Running AI Survey Creation demo (headed)..."
	@./tests/e2e/run_playwright_tests.sh --ai-survey --demo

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
	@echo "🔨 Building all containers..."
	docker-compose -f docker-compose.yml build --no-cache

docker-build-dev:
	@echo "🔨 Building all containers for development..."
	docker-compose -f docker-compose.dev.yml build --no-cache

docker-up:
	@echo "🚀 Starting all services in PRODUCTION mode..."
	@echo "⚠️  This will do a production build (slow). Use 'make up' for development."
	docker-compose up -d
	@echo "✅ Services started. Check status with 'docker-compose ps'"

up:
	@echo "🚀 Starting all services in DEVELOPMENT mode (faster)..."
	docker-compose -f docker-compose.dev.yml up -d
	@echo "✅ Development services started. Check status with 'docker-compose -f docker-compose.dev.yml ps'"

docker-down:
	@echo "🛑 Stopping all services..."
	docker-compose down -v --remove-orphans
	docker-compose -f docker-compose.dev.yml down -v --remove-orphans 2>/dev/null || true
	@echo "✅ All services stopped and volumes removed"

docker-restart: docker-down docker-up
	@echo "♻️  Services restarted"

docker-logs:
	@echo "📋 Showing logs (Ctrl+C to exit)..."
	docker-compose logs -f

docker-ps:
	@echo "📊 Current container status:"
	@docker-compose ps

docker-prune:
	@echo "🧹 Pruning Docker system..."
	@echo "This will remove:"
	@echo "  - All stopped containers"
	@echo "  - All networks not used by containers"
	@echo "  - All dangling images"
	@echo "  - All build cache"
	@read -p "Continue? [y/N] " -n 1 -r; \
	echo ""; \
	if [[ $$REPLY =~ ^[Yy]$$ ]]; then \
		docker system prune -af --volumes; \
		echo "✅ Docker system pruned"; \
	else \
		echo "❌ Prune cancelled"; \
	fi

docker-prune-all: docker-down
	@echo "⚠️  AGGRESSIVE PRUNE - This will remove EVERYTHING!"
	@echo "This includes:"
	@echo "  - All containers (running or stopped)"
	@echo "  - All images (including tagged ones)"
	@echo "  - All volumes"
	@echo "  - All networks"
	@echo "  - All build cache"
	@read -p "Are you SURE? [y/N] " -n 1 -r; \
	echo ""; \
	if [[ $$REPLY =~ ^[Yy]$$ ]]; then \
		docker stop $$(docker ps -aq) 2>/dev/null || true; \
		docker rm $$(docker ps -aq) 2>/dev/null || true; \
		docker rmi $$(docker images -aq) 2>/dev/null || true; \
		docker volume rm $$(docker volume ls -q) 2>/dev/null || true; \
		docker network rm $$(docker network ls -q) 2>/dev/null || true; \
		docker system prune -af --volumes; \
		echo "✅ Complete Docker cleanup done"; \
	else \
		echo "❌ Aggressive prune cancelled"; \
	fi

# Clean up
test-clean:
	@echo "Cleaning test artifacts..."
	docker-compose --profile clean up test-cleanup --abort-on-container-exit
	docker-compose --profile clean down -v --remove-orphans
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -name "*.pyc" -delete 2>/dev/null || true
	find . -name "*.pyo" -delete 2>/dev/null || true
	rm -rf .pytest_cache/
	rm -rf .coverage
	rm -rf htmlcov/

# Clean Python cache files specifically
clean-pycache:
	@echo "🧹 Cleaning Python cache files..."
	@echo "Removing __pycache__ directories..."
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	@echo "Removing .pyc files..."
	find . -name "*.pyc" -delete 2>/dev/null || true
	@echo "Removing .pyo files..."
	find . -name "*.pyo" -delete 2>/dev/null || true
	@echo "Removing .pytest_cache..."
	rm -rf .pytest_cache/ 2>/dev/null || true
	@echo "✅ Python cache files cleaned"

# Development shortcuts
dev: up
	@echo "🚀 Development environment ready!"
	@echo "API: http://localhost:8000"
	@echo "Frontend: http://localhost:3000"
	@echo "Database: localhost:5432"
	@echo ""
	@echo "Run 'make docker-logs' to see logs"

dev-clean: docker-down docker-prune
	@echo "🧹 Development environment cleaned"

# Quick cache cleanup
clean: clean-pycache
	@echo "🧹 Quick cleanup completed"

fresh-start: docker-prune-all docker-build docker-up
	@echo "🎉 Fresh development environment started!"

# Quick status check
status: docker-ps
	@echo ""
	@echo "🔍 Checking service health..."
	@docker-compose exec -T api curl -sf http://localhost:8000/health/live > /dev/null 2>&1 && echo "✅ API is healthy" || echo "❌ API is not responding"
	@docker-compose exec -T db pg_isready -U postgres > /dev/null 2>&1 && echo "✅ Database is ready" || echo "❌ Database is not ready"

# CI/CD integration
ci-test:
	@echo "Running tests for CI/CD..."
	docker-compose -f docker-compose.test.yml up --build --abort-on-container-exit --exit-code-from test-reporter
	@exit_code=$$?; \
	docker-compose -f docker-compose.test.yml down -v; \
	exit $$exit_code 

# Comprehensive functionality tests
test-comprehensive:
	@echo "🧪 Running comprehensive UI and API functionality tests..."
	cd reflex && python ../tests/unit/run_comprehensive_tests.py

test-comprehensive-ui:
	@echo "🖥️  Running UI functionality tests..."
	cd reflex && python ../tests/unit/run_comprehensive_tests.py --suites ui_functionality ai_functionality data_consistency

test-comprehensive-api:
	@echo "🔌 Running API functionality tests..."
	cd reflex && python ../tests/unit/run_comprehensive_tests.py --suites api_functionality ai_integration user_interface api_data_consistency

test-comprehensive-properties:
	@echo "🔬 Running property-based tests..."
	cd reflex && python ../tests/unit/run_comprehensive_tests.py --suites ui_properties ai_properties data_integrity api_properties state_management edge_cases concurrency

test-list-suites:
	@echo "📋 Listing all available test suites..."
	cd reflex && python ../tests/unit/run_comprehensive_tests.py --list-suites

# Unified test structure command
unify-tests:
	@echo "🔄 Unifying test directory structure..."
	@./scripts/unify_tests.sh
