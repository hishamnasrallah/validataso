#!/usr/bin/env python3
"""
Authentication Test Runner

This script runs comprehensive authentication tests including:
- Unit tests for authentication state and logic
- Integration tests with real API calls
- Performance and security tests
- Database interaction tests

Usage:
    python run_auth_tests.py [options]

Options:
    --unit-only         Run only unit tests
    --integration-only  Run only integration tests
    --with-db          Run tests that require database
    --performance      Run performance tests
    --security         Run security tests
    --verbose          Verbose output
    --coverage         Run with coverage reporting
"""

import os
import sys
import subprocess
import argparse
import logging
from pathlib import Path

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Add the reflex directory to the path
REFLEX_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(REFLEX_DIR))

def run_command(cmd, description, capture_output=True):
    """Run a command and handle output"""
    logger.info(f"Running: {description}")
    logger.debug(f"Command: {' '.join(cmd)}")
    
    try:
        if capture_output:
            result = subprocess.run(cmd, capture_output=True, text=True, cwd=REFLEX_DIR)
            if result.returncode == 0:
                logger.info(f"✅ {description} - PASSED")
                if result.stdout.strip():
                    logger.debug(f"Output: {result.stdout}")
            else:
                logger.error(f"❌ {description} - FAILED")
                if result.stderr.strip():
                    logger.error(f"Error: {result.stderr}")
                if result.stdout.strip():
                    logger.error(f"Output: {result.stdout}")
            return result.returncode == 0
        else:
            # Stream output in real time
            process = subprocess.Popen(cmd, cwd=REFLEX_DIR)
            process.wait()
            return process.returncode == 0
    except Exception as e:
        logger.error(f"❌ Failed to run {description}: {str(e)}")
        return False

def check_dependencies():
    """Check if required dependencies are available"""
    logger.info("🔍 Checking dependencies...")
    
    dependencies = [
        ("python", "Python interpreter"),
        ("pytest", "Pytest testing framework"),
    ]
    
    missing = []
    for cmd, desc in dependencies:
        try:
            result = subprocess.run([cmd, "--version"], capture_output=True, text=True)
            if result.returncode == 0:
                logger.debug(f"✅ {desc}: {result.stdout.strip()}")
            else:
                missing.append(desc)
        except FileNotFoundError:
            missing.append(desc)
    
    if missing:
        logger.error(f"❌ Missing dependencies: {', '.join(missing)}")
        return False
    
    logger.info("✅ All dependencies available")
    return True

def run_unit_tests(verbose=False, coverage=False):
    """Run unit tests for authentication"""
    logger.info("🧪 Running authentication unit tests...")
    
    cmd = ["python", "-m", "pytest", "tests/test_authentication_comprehensive.py"]
    
    if verbose:
        cmd.append("-v")
    else:
        cmd.append("-q")
    
    cmd.extend(["--tb=short", "--maxfail=5"])
    
    if coverage:
        cmd.extend(["--cov=surveychat_app.state", "--cov=surveychat_app.api.endpoints.auth"])
    
    return run_command(cmd, "Unit Tests", capture_output=not verbose)

def run_integration_tests(verbose=False, with_db=False):
    """Run integration tests for authentication"""
    logger.info("🧪 Running authentication integration tests...")
    
    cmd = ["python", "-m", "pytest", "tests/test_authentication_integration.py"]
    
    if verbose:
        cmd.append("-v")
    else:
        cmd.append("-q")
    
    cmd.extend(["--tb=short", "--maxfail=3"])
    
    # Set environment variables for integration tests
    env = os.environ.copy()
    if with_db:
        env["TEST_WITH_DB"] = "true"
    else:
        env["TEST_WITH_DB"] = "false"
    
    return run_command(cmd, "Integration Tests", capture_output=not verbose)

def run_existing_tests(verbose=False):
    """Run existing authentication tests"""
    logger.info("🧪 Running existing authentication tests...")
    
    existing_test_files = [
        "test_auth_reflex.py",
        "test_google_oauth.py", 
        "test_comprehensive_reflex.py",
    ]
    
    success = True
    for test_file in existing_test_files:
        test_path = f"tests/{test_file}" if os.path.exists(f"tests/{test_file}") else test_file
        if os.path.exists(test_path):
            cmd = ["python", "-m", "pytest", test_path]
            if verbose:
                cmd.append("-v")
            cmd.extend(["--tb=short", "--maxfail=3"])
            
            if not run_command(cmd, f"Existing Tests ({test_file})", capture_output=not verbose):
                success = False
        else:
            logger.warning(f"⚠️ Test file not found: {test_file}")
    
    return success

def run_performance_tests(verbose=False):
    """Run performance tests"""
    logger.info("🧪 Running authentication performance tests...")
    
    cmd = [
        "python", "-m", "pytest", 
        "tests/test_authentication_integration.py::TestAuthenticationPerformance",
        "-v" if verbose else "-q",
        "--tb=short"
    ]
    
    return run_command(cmd, "Performance Tests", capture_output=not verbose)

def run_security_tests(verbose=False):
    """Run security tests"""
    logger.info("🧪 Running authentication security tests...")
    
    cmd = [
        "python", "-m", "pytest",
        "tests/test_authentication_integration.py::TestAuthenticationSecurity",
        "-v" if verbose else "-q", 
        "--tb=short"
    ]
    
    return run_command(cmd, "Security Tests", capture_output=not verbose)

def run_linting():
    """Run code linting on authentication modules"""
    logger.info("🔍 Running linting checks...")
    
    files_to_lint = [
        "surveychat_app/state.py",
        "surveychat_app/api/endpoints/auth.py",
        "surveychat_app/core/security.py",
        "surveychat_app/services/user_service.py",
    ]
    
    success = True
    for file_path in files_to_lint:
        if os.path.exists(file_path):
            # Run flake8 if available
            try:
                cmd = ["python", "-m", "flake8", file_path, "--max-line-length=100"]
                if not run_command(cmd, f"Linting {file_path}"):
                    success = False
            except:
                logger.debug(f"Flake8 not available for {file_path}")
        else:
            logger.warning(f"⚠️ File not found for linting: {file_path}")
    
    return success

def generate_test_report():
    """Generate a comprehensive test report"""
    logger.info("📊 Generating test report...")
    
    cmd = [
        "python", "-m", "pytest",
        "tests/test_authentication_comprehensive.py",
        "tests/test_authentication_integration.py",
        "--html=auth_test_report.html",
        "--self-contained-html",
        "-v"
    ]
    
    return run_command(cmd, "Test Report Generation")

def main():
    """Main test runner function"""
    parser = argparse.ArgumentParser(description="Authentication Test Runner")
    parser.add_argument("--unit-only", action="store_true", help="Run only unit tests")
    parser.add_argument("--integration-only", action="store_true", help="Run only integration tests")
    parser.add_argument("--existing-only", action="store_true", help="Run only existing tests")
    parser.add_argument("--with-db", action="store_true", help="Run tests that require database")
    parser.add_argument("--performance", action="store_true", help="Run performance tests")
    parser.add_argument("--security", action="store_true", help="Run security tests")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    parser.add_argument("--coverage", action="store_true", help="Run with coverage reporting")
    parser.add_argument("--lint", action="store_true", help="Run linting checks")
    parser.add_argument("--report", action="store_true", help="Generate HTML test report")
    parser.add_argument("--all", action="store_true", help="Run all tests")
    
    args = parser.parse_args()
    
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    logger.info("🚀 Starting Authentication Test Suite")
    logger.info("=" * 50)
    
    # Check dependencies first
    if not check_dependencies():
        logger.error("❌ Dependency check failed. Exiting.")
        sys.exit(1)
    
    success = True
    
    # Run tests based on arguments
    if args.all or (not args.unit_only and not args.integration_only and not args.existing_only and not args.performance and not args.security):
        # Run all tests by default
        success &= run_unit_tests(args.verbose, args.coverage)
        success &= run_integration_tests(args.verbose, args.with_db)
        success &= run_existing_tests(args.verbose)
        if args.performance:
            success &= run_performance_tests(args.verbose)
        if args.security:
            success &= run_security_tests(args.verbose)
    else:
        # Run specific test categories
        if args.unit_only:
            success &= run_unit_tests(args.verbose, args.coverage)
        if args.integration_only:
            success &= run_integration_tests(args.verbose, args.with_db)
        if args.existing_only:
            success &= run_existing_tests(args.verbose)
        if args.performance:
            success &= run_performance_tests(args.verbose)
        if args.security:
            success &= run_security_tests(args.verbose)
    
    # Optional additional checks
    if args.lint:
        success &= run_linting()
    
    if args.report:
        generate_test_report()
    
    # Summary
    logger.info("=" * 50)
    if success:
        logger.info("🎉 All authentication tests completed successfully!")
        sys.exit(0)
    else:
        logger.error("❌ Some authentication tests failed. Check the output above.")
        sys.exit(1)

if __name__ == "__main__":
    main() 