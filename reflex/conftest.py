import os
import pytest

# Use an in-memory SQLite database for tests to avoid external dependencies
os.environ["DATABASE_URL"] = "sqlite:///:memory:"
import os

@pytest.fixture(scope="function", autouse=True)
def setup_test_environment(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite:///:memory:")
    monkeypatch.setenv("TESTING", "true")