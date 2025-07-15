#!/bin/bash

# Script to run Playwright tests in different modes
# Default: headless for CI/CD
# Optional: headful for demos and debugging

set -e

# Default values
HEADLESS=true
SLOWMO=0
VIDEO="off"
SCREENSHOT="only-on-failure"
BROWSER="chromium"
TESTS_PATH="tests/e2e/"
SPECIFIC_TEST=""

# Parse command line arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --headed|--headful)
            HEADLESS=false
            SLOWMO=500
            VIDEO="on"
            SCREENSHOT="on"
            shift
            ;;
        --demo)
            HEADLESS=false
            SLOWMO=1000
            VIDEO="on"
            SCREENSHOT="on"
            shift
            ;;
        --browser)
            BROWSER="$2"
            shift 2
            ;;
        --test)
            SPECIFIC_TEST="$2"
            shift 2
            ;;
        --ai-survey)
            TESTS_PATH="tests/e2e/test_ai_survey_creation.py"
            shift
            ;;
        --help)
            echo "Usage: $0 [options]"
            echo "Options:"
            echo "  --headed, --headful  Run tests in headed mode (visible browser)"
            echo "  --demo              Run in demo mode (headed with slow motion)"
            echo "  --browser BROWSER   Browser to use (chromium, firefox, webkit)"
            echo "  --test TEST_NAME    Run specific test"
            echo "  --ai-survey         Run only AI survey creation tests"
            echo "  --help              Show this help message"
            exit 0
            ;;
        *)
            echo "Unknown option: $1"
            exit 1
            ;;
    esac
done

# Determine if running in Docker
if [ -f /.dockerenv ]; then
    echo "🐳 Running in Docker container"
    BASE_CMD="pytest"
else
    echo "💻 Running locally via Docker Compose"
    BASE_CMD="docker compose run --rm e2e-tests pytest"
fi

# Build pytest command with environment variables for browser configuration
ENV_VARS=""

# Set headed/headless mode
if [ "$HEADLESS" = false ]; then
    ENV_VARS="HEADED=true PWDEBUG=0"
    echo "👀 Running in headed mode (visible browser)"
else
    echo "🤖 Running in headless mode (CI/CD)"
fi

# Set browser
ENV_VARS="$ENV_VARS BROWSER=$BROWSER"

# Build pytest command
PYTEST_ARGS=(
    "$TESTS_PATH"
    "-v"
    "--tb=short"
    "-m" "playwright"
)

# Add specific test if provided
if [ -n "$SPECIFIC_TEST" ]; then
    PYTEST_ARGS+=("-k" "$SPECIFIC_TEST")
fi

# Run tests
echo "🎭 Starting Playwright tests..."
if [ -n "$ENV_VARS" ]; then
    if [ -f /.dockerenv ]; then
        # Inside container
        echo "Command: $ENV_VARS $BASE_CMD ${PYTEST_ARGS[@]}"
        eval "$ENV_VARS $BASE_CMD ${PYTEST_ARGS[@]}"
    else
        # Using docker compose
        echo "Command: docker compose run --rm -e $ENV_VARS e2e-tests pytest ${PYTEST_ARGS[@]}"
        docker compose run --rm -e HEADED=$HEADLESS -e BROWSER=$BROWSER e2e-tests pytest "${PYTEST_ARGS[@]}"
    fi
else
    echo "Command: $BASE_CMD ${PYTEST_ARGS[@]}"
    $BASE_CMD "${PYTEST_ARGS[@]}"
fi

# Check exit code
if [ $? -eq 0 ]; then
    echo "✅ All tests passed!"
else
    echo "❌ Some tests failed!"
    exit 1
fi 