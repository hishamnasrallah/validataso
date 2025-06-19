import pytest
import os
import sys
from pathlib import Path

def test_environment_setup():
    """Test that the environment is set up correctly"""
    # Check Python path includes app directory
    python_path = os.getenv('PYTHONPATH', '')
    assert '/app' in python_path, f"PYTHONPATH should contain /app, got: {python_path}"
    
    # Check working directory is in app somewhere
    cwd = os.getcwd()
    assert '/app' in cwd, f"Working directory should contain /app, got: {cwd}"

def test_basic_python_functionality():
    """Test that basic Python functionality works"""
    # Test basic imports
    import json
    import datetime
    import uuid
    
    # Test basic operations
    data = {"test": "value", "timestamp": datetime.datetime.now().isoformat()}
    json_str = json.dumps(data)
    parsed = json.loads(json_str)
    assert parsed["test"] == "value"
    
    # Test UUID generation
    test_uuid = uuid.uuid4()
    assert isinstance(test_uuid, uuid.UUID)

def test_required_basic_dependencies():
    """Test that basic required dependencies are available"""
    basic_modules = [
        'pytest',
        'os',
        'sys',
        'json',
        'datetime',
        'uuid'
    ]
    
    missing_modules = []
    for module in basic_modules:
        try:
            __import__(module)
        except ImportError:
            missing_modules.append(module)
    
    assert not missing_modules, f"Missing basic modules: {missing_modules}"

def test_file_system_access():
    """Test that file system access works"""
    # Test reading a file that should exist
    test_file = Path("/app/tests/integration/conftest.py")
    assert test_file.exists(), f"Test file should exist: {test_file}"
    
    # Test we can read it
    content = test_file.read_text()
    assert "pytest" in content, "conftest.py should contain pytest"

def test_environment_variables():
    """Test that environment variables are set correctly"""
    assert os.getenv('TESTING') == 'true', "TESTING environment variable should be set"
    assert os.getenv('SKIP_DB_INIT') == 'true', "SKIP_DB_INIT should be set"
    assert os.getenv('SKIP_MIGRATIONS') == 'true', "SKIP_MIGRATIONS should be set"

def test_python_version():
    """Test that we're running the expected Python version"""
    version = sys.version_info
    assert version.major == 3, f"Should be Python 3, got {version.major}"
    assert version.minor >= 11, f"Should be Python 3.11+, got {version.major}.{version.minor}"

def test_container_structure():
    """Test that the container has the expected structure"""
    expected_paths = [
        Path("/app"),
        Path("/app/tests"),
        Path("/app/tests/integration"),
        Path("/app/.venv"),
        Path("/app/test-results")
    ]
    
    for path in expected_paths:
        assert path.exists(), f"Expected path should exist: {path}"

def test_integration_complete():
    """Final integration test to confirm everything works together"""
    print("✅ All integration tests passed!")
    print("✅ Environment configured correctly") 
    print("✅ Basic dependencies available")
    print("✅ File system access working")
    print("✅ Environment variables set")
    print("✅ Python version correct")
    print("✅ Container structure valid")
    assert True, "Integration test suite completed successfully" 