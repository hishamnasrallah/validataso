#!/bin/bash

set -e

echo "🎭 Starting Playwright/E2E Test Suite"
echo "======================================"

# Function to cleanup on exit
cleanup() {
    echo "🧹 Cleaning up containers..."
    docker-compose -f docker-compose.e2e.yml down -v
}
trap cleanup EXIT

# Build and start services
echo "🏗️ Building test environment..."
docker-compose -f docker-compose.e2e.yml build

echo "🚀 Starting application under test..."
docker-compose -f docker-compose.e2e.yml up -d app-under-test postgres

# Wait for application to be ready
echo "⏳ Waiting for application to be ready..."
timeout=60
while ! curl -s http://localhost:8000/health >/dev/null 2>&1; do
    timeout=$((timeout - 1))
    if [ $timeout -eq 0 ]; then
        echo "❌ Application failed to start in time"
        docker-compose -f docker-compose.e2e.yml logs app-under-test
        exit 1
    fi
    sleep 1
done

echo "✅ Application is ready!"

# Run the tests
echo "🧪 Running Playwright/E2E tests..."
if docker-compose -f docker-compose.e2e.yml run --rm e2e-tests; then
    echo "✅ All E2E tests passed!"
    exit_code=0
else
    echo "❌ Some E2E tests failed!"
    exit_code=1
fi

# Show logs if tests failed
if [ $exit_code -ne 0 ]; then
    echo "📋 Application logs:"
    docker-compose -f docker-compose.e2e.yml logs app-under-test
fi

exit $exit_code 