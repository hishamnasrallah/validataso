import pytest
import os
import sys
from pathlib import Path

# Add the app to Python path
app_path = Path(__file__).parent.parent.parent / "reflex"
if str(app_path) not in sys.path:
    sys.path.insert(0, str(app_path))

@pytest.fixture(scope="session")
def app_config():
    """Basic app configuration for integration tests"""
    return {
        "testing": True,
        "skip_db_init": True,
        "skip_migrations": True
    }

@pytest.fixture
def test_environment():
    """Set up test environment variables"""
    os.environ["TESTING"] = "true"
    os.environ["SKIP_DB_INIT"] = "true"
    os.environ["SKIP_MIGRATIONS"] = "true"
    return os.environ 