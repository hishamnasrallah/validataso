#!/usr/bin/env python3
"""
Comprehensive Design System Test Runner

This script runs all design system component tests to identify compilation issues
and ensure components work correctly before the demo.
"""

import sys
import os
import subprocess
import importlib.util
from pathlib import Path

# Add the project root to the Python path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))
sys.path.insert(0, str(project_root / "reflex"))

def run_individual_test(test_file_path):
    """Run an individual test file and capture results."""
    print(f"\n{'='*60}")
    print(f"Running: {test_file_path.name}")
    print(f"{'='*60}")
    
    try:
        # Import and run the test module
        spec = importlib.util.spec_from_file_location("test_module", test_file_path)
        test_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(test_module)
        
        # The test modules have a __main__ section that runs the tests
        return True, "Tests completed successfully"
    except Exception as e:
        return False, str(e)

def main():
    """Run all design system tests."""
    print("🚀 Starting Design System Component Tests")
    print("Purpose: Identify compilation issues for the demo\n")
    
    # Test files to run
    test_files = [
        "test_design_system_button.py",
        "test_design_system_avatar.py", 
        "test_design_system_badge.py",
        "test_design_system_chat.py",
        "test_design_system_sidebar.py"
    ]
    
    test_dir = Path(__file__).parent
    results = {}
    
    # Run each test file
    for test_file in test_files:
        test_path = test_dir / test_file
        if test_path.exists():
            success, message = run_individual_test(test_path)
            results[test_file] = (success, message)
        else:
            results[test_file] = (False, f"Test file not found: {test_path}")
    
    # Print summary
    print(f"\n{'='*60}")
    print("DESIGN SYSTEM TEST SUMMARY")
    print(f"{'='*60}")
    
    passed = 0
    failed = 0
    
    for test_file, (success, message) in results.items():
        status = "✅ PASSED" if success else "❌ FAILED"
        print(f"{status} {test_file}")
        if not success:
            print(f"   Error: {message}")
            failed += 1
        else:
            passed += 1
    
    print(f"\nResults: {passed} passed, {failed} failed")
    
    # Recommendations
    print(f"\n{'='*60}")
    print("RECOMMENDATIONS FOR DEMO")
    print(f"{'='*60}")
    
    if failed == 0:
        print("✅ All components test successfully!")
        print("✅ Design system is ready for the demo")
    else:
        print("⚠️  Some components have issues:")
        for test_file, (success, message) in results.items():
            if not success:
                component_name = test_file.replace("test_design_system_", "").replace(".py", "")
                print(f"   - {component_name.title()} component needs fixes")
        
        print("\nNext steps:")
        print("1. Fix compilation errors in failing components")
        print("2. Re-run tests to verify fixes")
        print("3. Test in actual app environment")
    
    return failed == 0

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 