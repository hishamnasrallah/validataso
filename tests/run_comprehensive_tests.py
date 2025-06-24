#!/usr/bin/env python3
"""
Comprehensive Test Runner for UI and API Functionality Issues

This script runs all tests covering the 10 identified issues:
1. New survey sidebar button not working
2. Analysis page showing mock data instead of real data  
3. Analysis page UI elements incorrectly spaced
4. Chat UI element cannot be resized
5. User profile showing mock data instead of real data
6. Survey preview showing "coming soon" instead of real preview
7. Cannot edit fields in Survey Settings
8. Chat message box triggers password autofill
9. AI survey generation hangs until debug button pressed
10. Messages appear in center survey view before approval

Test Coverage:
- Unit tests (400-series): Direct functionality testing
- Property tests (500-series): Edge cases and invariants  
- API tests (600-series): Backend functionality
- Property API tests (700-series): API edge cases and invariants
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
    """Run comprehensive tests for UI and API functionality issues"""
    
    def __init__(self):
        self.test_suites = {
            "ui_functionality": {
                "file": "tests/unit/test_ui_functionality.py",
                "description": "UI Functionality Tests (400-series)",
                "issues_covered": [
                    "400: New survey button functionality",
                    "401: Analysis page data accuracy", 
                    "402: Analysis page UI layout",
                    "403: Chat UI resizability",
                    "404: User profile real data",
                    "405: Survey preview functionality",
                    "406: Survey settings editability",
                    "407: Chat input autofill prevention"
                ]
            },
            "ai_functionality": {
                "file": "tests/unit/test_ui_functionality.py::TestAIFunctionality",
                "description": "AI Functionality Tests (408-410)",
                "issues_covered": [
                    "408: AI survey generation progress",
                    "409: AI response processing without debug",
                    "410: Message approval workflow"
                ]
            },
            "data_consistency": {
                "file": "tests/unit/test_ui_functionality.py::TestDataConsistency",
                "description": "Data Consistency Tests (411-413)",
                "issues_covered": [
                    "411: Survey count consistency",
                    "412: Response data consistency", 
                    "413: User activity real data"
                ]
            },
            "ui_properties": {
                "file": "tests/property/test_ui_properties.py",
                "description": "UI Property Tests (500-series)",
                "issues_covered": [
                    "500: Survey count consistency property",
                    "501: Text field overflow property",
                    "502: Response data calculation property",
                    "503: UI state consistency property",
                    "504: Chat message handling property"
                ]
            },
            "ai_properties": {
                "file": "tests/property/test_ui_properties.py::TestAIProperties",
                "description": "AI Property Tests (505-507)",
                "issues_covered": [
                    "505: AI topic handling property",
                    "506: Question approval workflow property",
                    "507: AI response parsing property"
                ]
            },
            "data_integrity": {
                "file": "tests/property/test_ui_properties.py::TestDataIntegrity",
                "description": "Data Integrity Property Tests (508-510)",
                "issues_covered": [
                    "508: Analytics data integrity property",
                    "509: User profile data consistency property",
                    "510: Survey question integrity property"
                ]
            },
            "api_functionality": {
                "file": "tests/unit/test_api_functionality.py",
                "description": "API Functionality Tests (600-series)",
                "issues_covered": [
                    "600: Survey CRUD operations",
                    "601: Survey settings persistence",
                    "602: Question management API",
                    "603: Response data API",
                    "604: Analytics calculation API"
                ]
            },
            "ai_integration": {
                "file": "tests/unit/test_api_functionality.py::TestAIIntegration", 
                "description": "AI Integration Tests (605-607)",
                "issues_covered": [
                    "605: AI survey generation API",
                    "606: AI response processing workflow",
                    "607: Question approval API"
                ]
            },
            "user_interface": {
                "file": "tests/unit/test_api_functionality.py::TestUserInterface",
                "description": "User Interface Tests (608-611)",
                "issues_covered": [
                    "608: Chat input configuration",
                    "609: UI layout constraints",
                    "610: Sidebar functionality",
                    "611: Survey preview functionality"
                ]
            },
            "api_data_consistency": {
                "file": "tests/unit/test_api_functionality.py::TestDataConsistency",
                "description": "API Data Consistency Tests (612-614)",
                "issues_covered": [
                    "612: Cross-page data consistency",
                    "613: Real vs mock data separation",
                    "614: User activity tracking"
                ]
            },
            "api_properties": {
                "file": "tests/property/test_api_properties.py",
                "description": "API Property Tests (700-series)",
                "issues_covered": [
                    "700: Survey title description property",
                    "701: Survey questions property",
                    "702: Response data handling property",
                    "703: Analytics calculations property",
                    "704: AI response parsing property"
                ]
            },
            "state_management": {
                "file": "tests/property/test_api_properties.py::TestStateManagementProperties",
                "description": "State Management Property Tests (705-708)",
                "issues_covered": [
                    "705: Message handling property",
                    "706: Status updates property",
                    "707: Generation status property",
                    "708: UI toggle states property"
                ]
            },
            "edge_cases": {
                "file": "tests/property/test_api_properties.py::TestEdgeCases",
                "description": "Edge Cases Property Tests (709-713)",
                "issues_covered": [
                    "709: Empty string handling property",
                    "710: Unicode handling property",
                    "711: Empty lists property",
                    "712: Mixed data types property",
                    "713: Numeric edge cases property"
                ]
            },
            "concurrency": {
                "file": "tests/property/test_api_properties.py::TestConcurrencyProperties",
                "description": "Concurrency Property Tests (714-715)",
                "issues_covered": [
                    "714: Concurrent message addition property",
                    "715: Concurrent survey operations property"
                ]
            },
            "question_routing_ui": {
                "file": "tests/unit/test_ui_functionality.py::TestQuestionRoutingUI",
                "description": "Question Routing UI Tests (414-420)",
                "issues_covered": [
                    "414: Question routing logic exists in UI components",
                    "415: UI displays routing logic information to users",
                    "416: Routing logic executes correctly when conditions met",
                    "417: Skip question routing works correctly",
                    "418: UI supports configuring routing logic",
                    "419: Routing logic validates target questions exist",
                    "420: Complex routing scenarios with multiple conditions"
                ]
            },
            "question_routing_api": {
                "file": "tests/unit/test_api_functionality.py::TestQuestionRoutingAPI",
                "description": "Question Routing API Tests (615-621)",
                "issues_covered": [
                    "615: API supports routing conditions data structure",
                    "616: API supports CRUD operations on routing conditions",
                    "617: API validates routing logic configuration",
                    "618: API executes routing logic correctly",
                    "619: API tracks routing analytics",
                    "620: API supports export/import of routing logic",
                    "621: API handles routing logic efficiently"
                ]
            },
            "question_routing_ui_properties": {
                "file": "tests/property/test_ui_properties.py::TestQuestionRoutingUIProperties",
                "description": "Question Routing UI Property Tests (511-515)",
                "issues_covered": [
                    "511: Routing conditions handle various answer option formats",
                    "512: Routing targets validate against available questions",
                    "513: Routing conditions maintain structural integrity",
                    "514: Routing handles various answer formats and matching",
                    "515: Routing handles nested/chained conditional logic"
                ]
            },
            "question_routing_api_properties": {
                "file": "tests/property/test_api_properties.py::TestQuestionRoutingAPIProperties",
                "description": "Question Routing API Property Tests (716-720)",
                "issues_covered": [
                    "716: API maintains routing data integrity across operations",
                    "717: API properly serializes/deserializes routing conditions",
                    "718: API handles large numbers of routing conditions efficiently",
                    "719: API resolves routing targets correctly",
                    "720: API handles all routing action types correctly"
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
        logger.info(f"File: {suite_config['file']}")
        logger.info(f"Issues covered:")
        for issue in suite_config['issues_covered']:
            logger.info(f"  - {issue}")
        logger.info(f"{'='*60}")
        
        start_time = time.time()
        
        # Build pytest command
        # Adjust path to be relative to project root
        test_file = f"../{suite_config['file']}"
        cmd = [
            sys.executable, "-m", "pytest",
            test_file,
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
            logger.info(f"  File: {suite_config['file']}")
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