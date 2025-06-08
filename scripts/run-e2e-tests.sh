#!/bin/bash

set -e

echo "🧪 Running SurveyChat E2E Tests"
echo "================================"

# Check if environment is specified
ENV=${1:-dev}

if [ "$ENV" = "prod" ]; then
    echo "🏭 Running tests against production environment..."
    docker compose -f docker-compose.prod.yml --env-file .env.prod --profile testing run --rm e2e-tests
elif [ "$ENV" = "dev" ]; then
    echo "🛠️ Running tests against development environment..."
    docker compose --profile testing run --rm e2e-tests
else
    echo "❌ Invalid environment. Use 'dev' or 'prod'"
    echo "Usage: $0 [dev|prod]"
    exit 1
fi

echo ""
echo "✅ E2E tests completed!"
echo "📸 Screenshots saved to ./test-results/" 