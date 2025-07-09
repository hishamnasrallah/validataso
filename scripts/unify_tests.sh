#!/usr/bin/env bash
set -e

echo "🔄 Unifying test directory structure"
echo "==================================="

# Root directory
ROOT_DIR=$(pwd)
REFLEX_TESTS_DIR="${ROOT_DIR}/reflex/tests"
MAIN_TESTS_DIR="${ROOT_DIR}/tests"

# Ensure the target directories exist
mkdir -p "${MAIN_TESTS_DIR}/unit/reflex"
mkdir -p "${MAIN_TESTS_DIR}/unit/conftest_backup"

# Check if the reflex/tests directory exists
if [ ! -d "${REFLEX_TESTS_DIR}" ]; then
    echo "❌ Error: ${REFLEX_TESTS_DIR} does not exist"
    exit 1
fi

# First, backup any conflicting files
echo "📦 Backing up any potential conflicts..."
if [ -f "${MAIN_TESTS_DIR}/unit/conftest.py" ] && [ -f "${REFLEX_TESTS_DIR}/unit/conftest.py" ]; then
    cp "${MAIN_TESTS_DIR}/unit/conftest.py" "${MAIN_TESTS_DIR}/unit/conftest_backup/conftest.py.bak"
    echo "  ✅ Backed up main conftest.py"
fi

# Move tests from reflex/tests/unit to tests/unit/reflex
echo "🚚 Moving unit tests from reflex/tests to tests/unit/reflex..."
for TEST_FILE in "${REFLEX_TESTS_DIR}/unit/"*.py; do
    if [ -f "$TEST_FILE" ]; then
        FILENAME=$(basename "$TEST_FILE")
        
        # Check if a file with the same name already exists in the target directory
        if [ -f "${MAIN_TESTS_DIR}/unit/${FILENAME}" ]; then
            # Rename to avoid conflicts
            cp "$TEST_FILE" "${MAIN_TESTS_DIR}/unit/reflex/${FILENAME}"
            echo "  ✅ Copied $FILENAME to tests/unit/reflex/ (to avoid conflicts)"
        else
            # No conflict, move directly
            cp "$TEST_FILE" "${MAIN_TESTS_DIR}/unit/${FILENAME}"
            echo "  ✅ Copied $FILENAME to tests/unit/"
        fi
    fi
done

# Create a unified pytest.ini
echo "📝 Creating unified pytest.ini..."
cat > "${ROOT_DIR}/pytest.ini" << EOF
[tool:pytest]
pythonpath = 
    .
    reflex
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
asyncio_mode = auto
asyncio_default_fixture_loop_scope = function
addopts = 
    -v 
    --tb=short 
    --strict-markers
    --maxfail=50
env =
    TESTING = true
markers =
    e2e: marks tests as end-to-end (deselected by default)
    playwright: marks tests as playwright UI tests (deselected by default)
    unit: marks tests as unit tests
    integration: marks tests as integration tests
    oauth: marks tests as OAuth authentication tests
    slow: marks tests as slow running
    database: Tests that require database
    mock: Tests that use mocking
    asyncio: Async tests
    api: API tests
    state: State management tests
filterwarnings =
    ignore::UserWarning
    ignore::DeprecationWarning
    ignore::PendingDeprecationWarning
log_cli = true
log_cli_level = INFO
log_cli_format = %(asctime)s [%(levelname)8s] %(name)s: %(message)s
log_cli_date_format = %Y-%m-%d %H:%M:%S
EOF
echo "  ✅ Created unified pytest.ini"

# Create a symlink in the reflex directory to point to the main test directory
echo "🔗 Creating symlink from reflex/tests to main tests directory..."
rm -rf "${REFLEX_TESTS_DIR}"
ln -s "${MAIN_TESTS_DIR}" "${REFLEX_TESTS_DIR}"
echo "  ✅ Created symlink"

# Update the Makefile to use the unified test structure
echo "🔧 Updating Makefile test commands..."
sed -i 's|@python -m pytest reflex/ -v|@python -m pytest tests/ -v|g' "${ROOT_DIR}/Makefile"
sed -i 's|@python -m pytest reflex/ tests/unit/|@python -m pytest tests/|g' "${ROOT_DIR}/Makefile"
echo "  ✅ Updated Makefile"

echo ""
echo "✅ Unification complete! The test structure is now organized as follows:"
echo "  - All tests are in the /tests directory"
echo "  - There's a symlink from reflex/tests to /tests"
echo "  - A unified pytest.ini with merged configurations"
echo ""
echo "To run tests, use the Makefile commands:"
echo "  make test-unit        - Run unit tests"
echo "  make test-integration - Run integration tests"
echo "  make test-e2e         - Run e2e tests"
echo "  make test-all         - Run all tests"
echo ""
echo "For running individual tests, use:"
echo "  python -m pytest tests/unit/test_file.py -v"
echo ""