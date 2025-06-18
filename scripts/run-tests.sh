#!/bin/bash
set -e

echo "🧪 SurveyChat Test Suite Runner"
echo "=============================="

# Parse command line arguments
TEST_TYPE=${1:-unit}

case $TEST_TYPE in
    "unit"|"u")
        echo "🏃‍♂️ Running Unit Tests (fast, no browsers)"
        echo "Excludes: Playwright, E2E, OAuth tests"
        pytest -vv --tb=short --maxfail=3 -m "not playwright and not e2e and not oauth"
        ;;
    "integration"|"i")
        echo "🔗 Running Integration Tests (includes database)"
        echo "Excludes: Playwright, E2E tests"
        pytest -vv --tb=short --maxfail=3 -m "not playwright and not e2e"
        ;;
    "oauth"|"o")
        echo "🔐 Running OAuth Tests (may open browsers)"
        echo "Warning: These tests may open browser windows"
        pytest -vv --tb=short --maxfail=3 -m "oauth"
        ;;
    "e2e"|"e")
        echo "🎭 Running E2E/Playwright Tests (in containers)"
        echo "This will run tests in isolated Docker containers"
        ./scripts/run-e2e-tests.sh
        ;;
    "all"|"a")
        echo "🌟 Running All Tests (unit + integration + oauth)"
        echo "Note: E2E tests run separately with './scripts/run-tests.sh e2e'"
        pytest -vv --tb=short --maxfail=5 -m "not playwright and not e2e"
        ;;
    "help"|"h"|"-h"|"--help")
        echo ""
        echo "Usage: $0 [TEST_TYPE]"
        echo ""
        echo "TEST_TYPE options:"
        echo "  unit, u       - Unit tests only (fast, no browsers)"
        echo "  integration, i - Unit + Integration tests (no browsers)"
        echo "  oauth, o      - OAuth tests only (may open browsers)"
        echo "  e2e, e        - E2E/Playwright tests (in containers)"
        echo "  all, a        - All tests except E2E"
        echo "  help, h       - Show this help message"
        echo ""
        echo "Examples:"
        echo "  $0 unit       # Fast unit tests for development"
        echo "  $0 integration # All tests except E2E and OAuth"
        echo "  $0 e2e        # Full browser tests in containers"
        echo "  $0 all        # Everything except E2E"
        echo ""
        exit 0
        ;;
    *)
        echo "❌ Unknown test type: $TEST_TYPE"
        echo "Run '$0 help' for usage information"
        exit 1
        ;;
esac

echo ""
echo "✅ Test run completed!" 