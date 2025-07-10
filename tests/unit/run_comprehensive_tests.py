#!/usr/bin/env python3
"""
Comprehensive Test Runner for Refactored Unit Test Suite

This script runs all tests organized by the new numbered file structure:
001-050: Core Infrastructure Tests
051-100: Authentication Tests  
101-150: State Management Tests
151-200: Chat and Streaming Tests
201-250: AI and Question Generation Tests
251-300: Survey and Navigation Tests
301-350: UI and Component Tests
351-400: Design System Tests
401-450: Reflex and Compilation Tests
451-500: UI State and Background Tests
501-550: Utility and Fix Tests

Test Coverage:
- Unit tests (001-550): Direct functionality testing
- Property tests: Edge cases and invariants  
- API tests: Backend functionality
- Integration tests: Cross-component functionality
"""

import subprocess
import sys
import logging
import argparse
from pathlib import Path
import time
from typing import List, Dict, Any

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('comprehensive_test_results.log')
    ]
)
logger = logging.getLogger(__name__)

class ComprehensiveTestRunner:
    """Run comprehensive tests for the refactored unit test suite"""
    
    def __init__(self):
        self.test_suites = {
            "core_infrastructure": {
                "pattern": "test_00[1-8]_*.py",
                "description": "Core Infrastructure Tests (001-008)",
                "issues_covered": [
                    "001: Admin service functionality",
                    "002: API functionality", 
                    "003: Main API endpoints",
                    "004: Main simple operations",
                    "005: Response service",
                    "006: Survey service",
                    "007: User service",
                    "008: Survey models"
                ]
            },
            "authentication": {
                "pattern": "test_05[1-7]_*.py",
                "description": "Authentication Tests (051-057)",
                "issues_covered": [
                    "051: Authentication comprehensive",
                    "052: Authentication integration", 
                    "053: Authentication flows comprehensive",
                    "054: Authentication design system",
                    "055: Auth reflex",
                    "056: Auth deadlock fix",
                    "057: Google OAuth"
                ]
            },
            "state_management": {
                "pattern": "test_10[1-3]_*.py",
                "description": "State Management Tests (101-103)",
                "issues_covered": [
                    "101: App state comprehensive",
                    "102: App state simple",
                    "103: App design system integration"
                ]
            },
            "chat_streaming": {
                "pattern": "test_15[1-8]_*.py",
                "description": "Chat and Streaming Tests (151-158)",
                "issues_covered": [
                    "151: Chat functionality",
                    "152: Chat streaming fixes",
                    "153: Chat UI sync fixes",
                    "154: Chat input component",
                    "155: Streaming chat",
                    "156: Streaming comprehensive",
                    "157: Streaming integration",
                    "158: Streaming and approval comprehensive"
                ]
            },
            "ai_question_generation": {
                "pattern": "test_20[1-8]_*.py",
                "description": "AI and Question Generation Tests (201-208)",
                "issues_covered": [
                    "201: Advanced AI generation",
                    "202: AI providers",
                    "203: AI question generation",
                    "204: Question generation state simple",
                    "205: Question parsing fix",
                    "206: Question UI display",
                    "207: Question conditional logic",
                    "208: Pending questions UI"
                ]
            },
            "survey_navigation": {
                "pattern": "test_25[1-5]_*.py",
                "description": "Survey and Navigation Tests (251-255)",
                "issues_covered": [
                    "251: Survey navigation enhanced",
                    "252: Survey workflow debug",
                    "253: Model integration",
                    "254: Validation app review",
                    "255: Real app integration"
                ]
            },
            "ui_components": {
                "pattern": "test_30[1-5]_*.py",
                "description": "UI and Component Tests (301-305)",
                "issues_covered": [
                    "301: UI integration",
                    "302: Sidebar component",
                    "303: Sidebar dynamic content",
                    "304: Instant send",
                    "305: Instant send simple"
                ]
            },
            "design_system": {
                "pattern": "test_35[1-9]_*.py",
                "description": "Design System Tests (351-359)",
                "issues_covered": [
                    "351: Design system integration",
                    "352: Design system integration comprehensive",
                    "353: Design system imports",
                    "354: Design system SCSS",
                    "355: Design system sidebar",
                    "356: Design system avatar",
                    "357: Design system badge",
                    "358: Design system button",
                    "359: Design system chat"
                ]
            },
            "icons_storybook": {
                "pattern": "test_36[0-1]_*.py",
                "description": "Icons and Storybook Tests (360-361)",
                "issues_covered": [
                    "360: Icon integration",
                    "361: Storybook component integration"
                ]
            },
            "reflex_compilation": {
                "pattern": "test_40[1-5]_*.py",
                "description": "Reflex and Compilation Tests (401-405)",
                "issues_covered": [
                    "401: Reflex compilation",
                    "402: Comprehensive reflex",
                    "403: Comprehensive reflex part2",
                    "404: Comprehensive reflex part3",
                    "405: Missing methods"
                ]
            },
            "ui_state_background": {
                "pattern": "test_45[1-7]_*.py",
                "description": "UI State and Background Tests (451-457)",
                "issues_covered": [
                    "451: UI chat presence",
                    "452: UI background sync",
                    "453: UI background sync comprehensive",
                    "454: UI functionality",
                    "455: UI refresh fix verification",
                    "456: UI state refresh fixes",
                    "457: UI state sync"
                ]
            },
            "utility_fixes": {
                "pattern": "test_50[1-3]_*.py",
                "description": "Utility and Fix Tests (501-503)",
                "issues_covered": [
                    "501: Conditions fix",
                    "502: Deadlock fixes validation",
                    "503: Demo readiness"
                ]
            }
        }
        
        self.results = {}
        self.failed_tests = []
        self.passed_tests = []
    
    def run_test_suite(self, suite_name: str, suite_config: Dict[str, Any]) -> Dict[str, Any]:
        """Run a specific test suite"""
        logger.info(f"\n{'='*60}")
        logger.info(f"Running {suite_config['description']}")
        logger.info(f"File pattern: {suite_config['pattern']}")
        logger.info(f"Issues covered:")
        for issue in suite_config['issues_covered']:
            logger.info(f"  - {issue}")
        logger.info(f"{'='*60}")
        
        start_time = time.time()
        
        # Build pytest command
        # Adjust path to be relative to project root
        test_dir = Path("tests/unit")
        test_files = list(test_dir.glob(suite_config['pattern']))
        
        if not test_files:
            logger.warning(f"No test files found matching pattern: {suite_config['pattern']}")
            return {
                "suite_name": suite_name,
                "description": suite_config['description'],
                "issues_covered": suite_config['issues_covered'],
                "duration": 0,
                "return_code": -3,
                "stdout": "",
                "stderr": f"No test files found matching pattern: {suite_config['pattern']}",
                "passed": False
            }

        test_file_paths = [str(f) for f in test_files]
        cmd = [
            sys.executable, "-m", "pytest",
            *test_file_paths,
            "-v",
            "--tb=short",
            "--maxfail=1",
            "-W", "ignore::DeprecationWarning",
            "--hypothesis-show-statistics"
        ]
        
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=300  # 5 minute timeout per suite
            )
            
            duration = time.time() - start_time
            
            suite_result = {
                "suite_name": suite_name,
                "description": suite_config['description'],
                "issues_covered": suite_config['issues_covered'],
                "duration": duration,
                "return_code": result.returncode,
                "stdout": result.stdout,
                "stderr": result.stderr,
                "passed": result.returncode == 0
            }
            
            if result.returncode == 0:
                logger.info(f"✅ {suite_config['description']} - PASSED ({duration:.2f}s)")
                self.passed_tests.append(suite_name)
            else:
                logger.error(f"❌ {suite_config['description']} - FAILED ({duration:.2f}s)")
                logger.error(f"STDOUT:\n{result.stdout}")
                logger.error(f"STDERR:\n{result.stderr}")
                self.failed_tests.append(suite_name)
            
            return suite_result
            
        except subprocess.TimeoutExpired:
            logger.error(f"⏰ {suite_config['description']} - TIMEOUT")
            return {
                "suite_name": suite_name,
                "description": suite_config['description'],
                "issues_covered": suite_config['issues_covered'],
                "duration": 300,
                "return_code": -1,
                "stdout": "",
                "stderr": "Test timed out after 5 minutes",
                "passed": False
            }
        
        except Exception as e:
            logger.error(f"💥 {suite_config['description']} - ERROR: {e}")
            return {
                "suite_name": suite_name,
                "description": suite_config['description'],
                "issues_covered": suite_config['issues_covered'],
                "duration": 0,
                "return_code": -2,
                "stdout": "",
                "stderr": str(e),
                "passed": False
            }
    
    def run_all_tests(self, suites_to_run: List[str] = None) -> Dict[str, Any]:
        """Run all test suites or specified suites"""
        if suites_to_run is None:
            suites_to_run = list(self.test_suites.keys())
        
        logger.info(f"🚀 Starting comprehensive test run for {len(suites_to_run)} test suites")
        logger.info(f"Suites to run: {', '.join(suites_to_run)}")
        
        start_time = time.time()
        
        for suite_name in suites_to_run:
            if suite_name not in self.test_suites:
                logger.warning(f"⚠️  Unknown test suite: {suite_name}")
                continue
                
            suite_config = self.test_suites[suite_name]
            result = self.run_test_suite(suite_name, suite_config)
            self.results[suite_name] = result
        
        total_duration = time.time() - start_time
        
        # Generate summary
        self.generate_summary(total_duration)
        
        return self.results
    
    def generate_summary(self, total_duration: float):
        """Generate comprehensive test summary"""
        total_suites = len(self.results)
        passed_suites = len(self.passed_tests)
        failed_suites = len(self.failed_tests)
        
        logger.info(f"\n{'='*80}")
        logger.info(f"COMPREHENSIVE TEST SUMMARY")
        logger.info(f"{'='*80}")
        logger.info(f"Total Duration: {total_duration:.2f} seconds")
        logger.info(f"Total Suites: {total_suites}")
        logger.info(f"Passed Suites: {passed_suites}")
        logger.info(f"Failed Suites: {failed_suites}")
        logger.info(f"Success Rate: {(passed_suites/total_suites*100):.1f}%" if total_suites > 0 else "N/A")
        
        if self.passed_tests:
            logger.info(f"\n✅ PASSED SUITES ({len(self.passed_tests)}):")
            for suite in self.passed_tests:
                description = self.test_suites[suite]['description']
                duration = self.results[suite]['duration']
                logger.info(f"  - {suite}: {description} ({duration:.2f}s)")
        
        if self.failed_tests:
            logger.info(f"\n❌ FAILED SUITES ({len(self.failed_tests)}):")
            for suite in self.failed_tests:
                description = self.test_suites[suite]['description']
                duration = self.results[suite]['duration']
                logger.info(f"  - {suite}: {description} ({duration:.2f}s)")
        
        # Issue coverage summary
        logger.info(f"\n📊 ISSUE COVERAGE SUMMARY:")
        all_issues = []
        for suite_name, result in self.results.items():
            if result['passed']:
                all_issues.extend(result['issues_covered'])
        
        covered_issues = list(set(all_issues))
        covered_issues.sort()
        
        logger.info(f"Total Issues Covered: {len(covered_issues)}")
        for issue in covered_issues:
            logger.info(f"  ✅ {issue}")
        
        # Failed issue coverage
        failed_issues = []
        for suite_name, result in self.results.items():
            if not result['passed']:
                failed_issues.extend(result['issues_covered'])
        
        if failed_issues:
            failed_issues = list(set(failed_issues))
            failed_issues.sort()
            logger.info(f"\n❌ ISSUES WITH FAILED TESTS ({len(failed_issues)}):")
            for issue in failed_issues:
                logger.info(f"  ❌ {issue}")
        
        logger.info(f"\n{'='*80}")

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description="Run comprehensive UI and API functionality tests")
    parser.add_argument(
        "--suites",
        nargs="*",
        help="Specific test suites to run (default: all)",
        choices=list(ComprehensiveTestRunner().test_suites.keys())
    )
    parser.add_argument(
        "--list-suites",
        action="store_true",
        help="List all available test suites"
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose logging"
    )
    
    args = parser.parse_args()
    
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    runner = ComprehensiveTestRunner()
    
    if args.list_suites:
        logger.info("Available test suites:")
        for suite_name, suite_config in runner.test_suites.items():
            logger.info(f"\n{suite_name}:")
            logger.info(f"  Description: {suite_config['description']}")
            logger.info(f"  File pattern: {suite_config['pattern']}")
            logger.info(f"  Issues covered:")
            for issue in suite_config['issues_covered']:
                logger.info(f"    - {issue}")
        return
    
    # Run tests
    results = runner.run_all_tests(args.suites)
    
    # Exit with appropriate code
    if all(result['passed'] for result in results.values()):
        logger.info("🎉 All tests passed!")
        sys.exit(0)
    else:
        logger.error("💥 Some tests failed!")
        sys.exit(1)

if __name__ == "__main__":
    main() 