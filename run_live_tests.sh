#!/bin/bash

echo "🎭 Setting up Live Headful E2E Tests"
echo "=" * 50

# Check if playwright is installed
if ! python -c "import playwright" 2>/dev/null; then
    echo "📦 Installing Playwright..."
    pip install playwright
    echo "🔧 Installing browser binaries..."
    playwright install chromium
else
    echo "✅ Playwright already installed"
fi

# Make sure the test script is executable
chmod +x test_live_headful.py

echo ""
echo "🚀 Ready to run tests!"
echo ""
echo "Available commands:"
echo "  python test_live_headful.py                    # Run all tests"
echo "  python test_live_headful.py --slow             # Run tests slowly for better visibility"
echo "  python test_live_headful.py --debug            # Run with debug logging"
echo "  python test_live_headful.py --test=chat        # Run only chat tests"
echo "  python test_live_headful.py --test=auth        # Run only auth tests"
echo "  python test_live_headful.py --test=survey      # Run only survey tests"
echo ""
echo "⚠️  Make sure your app is running on https://localhost:8000 before running tests!"
echo ""

# Ask if user wants to run tests now
read -p "Do you want to run the tests now? (y/N): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "🎬 Starting tests..."
    python test_live_headful.py --slow --debug
fi 