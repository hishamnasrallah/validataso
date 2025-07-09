#!/bin/bash
set -e

echo "🧪 Validata Test Suite Runner"
echo "=============================="

# Parse command line arguments
TEST_TYPE=${1:-unit}
TEST_PATH=${2:-}
ADDITIONAL_ARGS=${@:3}

# Determine the path to test
if [ -z "$TEST_PATH" ]; then
    # Default test paths for each test type
    case $TEST_TYPE in
        "unit"|"u") TEST_PATH="tests/unit/" ;;
        "reflex"|"r") TEST_PATH="tests/unit/reflex/" ;;
        "integration"|"i") TEST_PATH="tests/integration/" ;;
        "property"|"p") TEST_PATH="tests/property/" ;;
        "e2e"|"e") TEST_PATH="tests/e2e/" ;;
        "all"|"a") TEST_PATH="tests/" ;;
        *) TEST_PATH="tests/" ;;
    esac
fi

case $TEST_TYPE in
    "unit"|"u")
        echo "🏃‍♂️ Running Unit Tests (fast, no browsers)"
        echo "Excludes: Playwright, E2E, OAuth tests"
        python -m pytest -vv --tb=short --maxfail=3 -m "not playwright and not e2e and not oauth" $TEST_PATH $ADDITIONAL_ARGS
        ;;
    "reflex"|"r")
        echo "🔄 Running Reflex-specific Unit Tests"
        echo "Testing only Reflex components"
        python -m pytest -vv --tb=short --maxfail=3 -m "not playwright and not e2e and not oauth" $TEST_PATH $ADDITIONAL_ARGS
        ;;
    "integration"|"i")
        echo "🔗 Running Integration Tests (includes database)"
        echo "Excludes: Playwright, E2E tests"
        python -m pytest -vv --tb=short --maxfail=3 -m "not playwright and not e2e" $TEST_PATH $ADDITIONAL_ARGS
        ;;
    "property"|"p")
        echo "🔬 Running Property-based Tests"
        echo "Testing with generated test cases"
        python -m pytest -vv --tb=short --maxfail=3 $TEST_PATH $ADDITIONAL_ARGS
        ;;
    "oauth"|"o")
        echo "🔐 Running OAuth Tests (may open browsers)"
        echo "Warning: These tests may open browser windows"
        python -m pytest -vv --tb=short --maxfail=3 -m "oauth" $TEST_PATH $ADDITIONAL_ARGS
        ;;
    "e2e"|"e")
        echo "🎭 Running E2E/Playwright Tests (in containers)"
        echo "This will run tests in isolated Docker containers"
        ./scripts/run-e2e-tests.sh
        ;;
    "all"|"a")
        echo "🌟 Running All Tests (unit + integration + property)"
        echo "Note: E2E tests run separately with './scripts/run-tests.sh e2e'"
        python -m pytest -vv --tb=short --maxfail=5 -m "not playwright and not e2e" $TEST_PATH $ADDITIONAL_ARGS
        ;;
    "help"|"h"|"-h"|"--help")
        echo ""
        echo "Usage: $0 [TEST_TYPE] [TEST_PATH] [ADDITIONAL_ARGS]"
        echo ""
        echo "TEST_TYPE options:"
        echo "  unit, u       - Unit tests only (fast, no browsers)"
        echo "  reflex, r     - Reflex-specific unit tests"
        echo "  integration, i - Integration tests (includes database)"
        echo "  property, p   - Property-based tests"
        echo "  oauth, o      - OAuth tests only (may open browsers)"
        echo "  e2e, e        - E2E/Playwright tests (in containers)"
        echo "  all, a        - All tests except E2E"
        echo "  help, h       - Show this help message"
        echo ""
        echo "TEST_PATH:       Optional path to specific test file or directory"
        echo "ADDITIONAL_ARGS: Optional additional arguments to pass to pytest"
        echo ""
        echo "Examples:"
        echo "  $0 unit                    # All unit tests"
        echo "  $0 unit tests/unit/test_specific.py    # Specific test file"
        echo "  $0 reflex                  # Only Reflex component tests"
        echo "  $0 integration             # All integration tests"
        echo "  $0 property                # All property-based tests"
        echo "  $0 e2e                     # Full browser tests in containers"
        echo "  $0 all                     # Everything except E2E"
        echo "  $0 unit tests/unit/test_specific.py -v # With additional args"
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