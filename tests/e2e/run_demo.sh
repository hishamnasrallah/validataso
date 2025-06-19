#!/bin/bash

# Demo script for running Playwright tests in headful mode
# This script showcases the AI Survey Creation features for Milestone 1

set -e

echo "🎭 SurveyChat AI Demo - Milestone 1"
echo "===================================="
echo "This demo will showcase:"
echo "1. User registration and login"
echo "2. AI-powered survey generation from prompts"
echo "3. Real-time WebSocket streaming"
echo "4. Question refresh functionality"
echo "5. Error handling and recovery"
echo ""

# Check if running in Docker or local
if [ -f /.dockerenv ]; then
    echo "🐳 Running in Docker container"
    BASE_CMD="pytest"
else
    echo "💻 Running locally"
    BASE_CMD="docker compose run --rm e2e-tests pytest"
fi

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Function to run a specific test with description
run_demo() {
    local test_name=$1
    local description=$2
    
    echo -e "\n${BLUE}▶ Demo: ${description}${NC}"
    echo "Press Enter to start..."
    read
    
    $BASE_CMD tests/e2e/test_ai_survey_creation.py::$test_name \
        --headed \
        --slowmo=1000 \
        --browser=chromium \
        --video=on \
        --screenshot=on \
        -v
    
    echo -e "${GREEN}✓ Demo completed${NC}"
}

# Function to run all demos
run_all_demos() {
    echo -e "\n${YELLOW}Running all AI Survey Creation demos...${NC}\n"
    
    $BASE_CMD tests/e2e/test_ai_survey_creation.py \
        --headed \
        --slowmo=800 \
        --browser=chromium \
        --video=on \
        --screenshot=on \
        --tracing=on \
        -v
}

# Menu for demo selection
echo -e "\n${BLUE}Select demo to run:${NC}"
echo "1) Complete AI Survey Creation Flow"
echo "2) WebSocket Token Streaming"
echo "3) JSON Schema Validation"
echo "4) Error Injection & Recovery"
echo "5) Survey Preview & Editing"
echo "6) API Endpoint Testing"
echo "7) Performance Metrics"
echo "8) Mobile Responsive View"
echo "9) Run All Demos"
echo "0) Exit"

read -p "Enter your choice (0-9): " choice

case $choice in
    1)
        run_demo "test_ai_survey_creation_complete_flow" \
            "Complete AI Survey Creation Flow - User signup, login, and AI survey generation"
        ;;
    2)
        run_demo "test_websocket_streaming_tokens" \
            "WebSocket Token Streaming - Real-time AI response streaming"
        ;;
    3)
        run_demo "test_json_schema_validation" \
            "JSON Schema Validation - Verify survey data structure"
        ;;
    4)
        run_demo "test_deterministic_error_injection" \
            "Error Injection & Recovery - Test error handling"
        ;;
    5)
        run_demo "test_survey_preview_and_editing" \
            "Survey Preview & Editing - Inline editing capabilities"
        ;;
    6)
        run_demo "test_api_endpoint_direct_access" \
            "API Endpoint Testing - Direct API access"
        ;;
    7)
        run_demo "test_performance_metrics" \
            "Performance Metrics - Loading time analysis"
        ;;
    8)
        run_demo "test_mobile_responsive_survey_creation" \
            "Mobile Responsive View - Mobile UI testing"
        ;;
    9)
        run_all_demos
        ;;
    0)
        echo "Exiting..."
        exit 0
        ;;
    *)
        echo -e "${RED}Invalid choice. Please try again.${NC}"
        exit 1
        ;;
esac

# After demo completion
echo -e "\n${GREEN}Demo completed!${NC}"
echo -e "Screenshots saved to: ${BLUE}tests/e2e/screenshots/${NC}"
echo -e "Videos saved to: ${BLUE}tests/e2e/test-results/${NC}"

# Generate summary report
if [ -f /.dockerenv ]; then
    echo -e "\n${YELLOW}Generating demo summary...${NC}"
    python -c "
import json
import os
from datetime import datetime

summary = {
    'demo_run': datetime.now().isoformat(),
    'tests_executed': '$choice',
    'status': 'completed',
    'artifacts': {
        'screenshots': os.listdir('/app/screenshots') if os.path.exists('/app/screenshots') else [],
        'videos': [f for f in os.listdir('/app/test-results') if f.endswith('.webm')] if os.path.exists('/app/test-results') else []
    }
}

with open('/app/test-results/demo-summary.json', 'w') as f:
    json.dump(summary, f, indent=2)

print(f'📄 Summary saved to: test-results/demo-summary.json')
"
fi 