#!/bin/bash
set -e

echo "=== Running Unit Tests ==="
echo "Current directory: $(pwd)"
echo "Python path: $PYTHONPATH"
echo "Checking directories:"
ls -la reflex/ | head -5
ls -la tests/unit/
echo "Collecting tests first:"
cd /app
python -m pytest reflex/ tests/unit/ --collect-only | tail -5
echo "Now running tests:"
python -m pytest reflex/ tests/unit/ -v --tb=short --maxfail=50 -m 'not (e2e or playwright)' --junit-xml=/app/test-results/unit-results.xml --cov=/app/reflex --cov-report=xml:/app/test-results/unit-coverage.xml
echo "=== Unit Tests Completed Successfully ===" 