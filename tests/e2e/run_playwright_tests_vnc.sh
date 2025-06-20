#!/bin/bash

# Script to run Playwright tests with VNC support for viewing browser
set -e

echo "🖥️  Starting Playwright tests with VNC support..."
echo ""
echo "📺 To view the browser during tests:"
echo "   1. Open your web browser to: http://localhost:6080/vnc.html"
echo "   2. Click 'Connect' (no password needed for web interface)"
echo "   OR"
echo "   Use VNC client: vnc://localhost:5900 (password: password)"
echo ""
echo "⏳ Starting services..."

# Make sure API is running
if ! docker ps | grep -q "api.*Up"; then
    echo "❌ API container is not running. Please run: docker-compose up -d api"
    exit 1
fi

# Build the VNC container if needed
echo "🔨 Building VNC test container..."
docker-compose -f docker-compose.vnc.yml build e2e-tests-vnc

# Run the VNC container
echo "🚀 Starting VNC container..."
docker-compose -f docker-compose.vnc.yml run --rm \
    --service-ports \
    e2e-tests-vnc \
    pytest tests/e2e/test_simple_playwright.py -v -s --tb=short --headed

echo "✅ Tests completed!" 