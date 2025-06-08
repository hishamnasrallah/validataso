#!/usr/bin/env python3
"""
Comprehensive Integration Test Suite for Survey & Chat Platform
Tests all major functionality and generates a detailed report.
"""

import requests
import json
import sys
from datetime import datetime
from typing import Dict, Any, List

BASE_URL = "https://localhost:8000"
TEST_USER_EMAIL = "integration_test@example.com"
TEST_USER_PASSWORD = "testpassword123"


class TestResult:
    def __init__(
        self, name: str, passed: bool, details: str = "", response_time: float = 0.0
    ):
        self.name = name
        self.passed = passed
        self.details = details
        self.response_time = response_time


class IntegrationTester:
    def __init__(self):
        self.results: List[TestResult] = []
        self.access_token = None
        self.user_id = None
        self.survey_id = None

    def log_result(
        self, name: str, passed: bool, details: str = "", response_time: float = 0.0
    ):
        result = TestResult(name, passed, details, response_time)
        self.results.append(result)
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status} {name} ({response_time:.3f}s)")
        if details and not passed:
            print(f"    Details: {details}")

    def test_health_endpoints(self):
        """Test health and readiness endpoints"""
        try:
            start_time = datetime.now()
            response = requests.get(f"{BASE_URL}/health/live", verify=False)
            response_time = (datetime.now() - start_time).total_seconds()

            if response.status_code == 200 and response.json().get("status") == "alive":
                self.log_result(
                    "Health Check - Live", True, response_time=response_time
                )
            else:
                self.log_result(
                    "Health Check - Live",
                    False,
                    f"Status: {response.status_code}",
                    response_time,
                )
        except Exception as e:
            self.log_result("Health Check - Live", False, str(e))

        try:
            start_time = datetime.now()
            response = requests.get(f"{BASE_URL}/health/ready", verify=False)
            response_time = (datetime.now() - start_time).total_seconds()

            if response.status_code == 200 and response.json().get("status") == "ready":
                self.log_result(
                    "Health Check - Ready", True, response_time=response_time
                )
            else:
                self.log_result(
                    "Health Check - Ready",
                    False,
                    f"Status: {response.status_code}",
                    response_time,
                )
        except Exception as e:
            self.log_result("Health Check - Ready", False, str(e))

    def test_user_registration(self):
        """Test user registration"""
        try:
            start_time = datetime.now()
            response = requests.post(
                f"{BASE_URL}/api/v1/auth/users/",
                json={"email": TEST_USER_EMAIL, "password": TEST_USER_PASSWORD},
                verify=False
            )
            response_time = (datetime.now() - start_time).total_seconds()

            if response.status_code in [200, 201]:
                user_data = response.json()
                self.user_id = user_data.get("id")
                self.log_result(
                    "User Registration", True, f"User ID: {self.user_id}", response_time
                )
            else:
                self.log_result(
                    "User Registration",
                    False,
                    f"Status: {response.status_code}, Response: {response.text}",
                    response_time,
                )
        except Exception as e:
            self.log_result("User Registration", False, str(e))

    def test_user_login(self):
        """Test user login and token generation"""
        try:
            start_time = datetime.now()
            response = requests.post(
                f"{BASE_URL}/api/v1/auth/token",
                data={"username": TEST_USER_EMAIL, "password": TEST_USER_PASSWORD},
                headers={"Content-Type": "application/x-www-form-urlencoded"},
                verify=False
            )
            response_time = (datetime.now() - start_time).total_seconds()

            if response.status_code == 200:
                token_data = response.json()
                self.access_token = token_data.get("access_token")
                self.log_result(
                    "User Login", True, "Token generated successfully", response_time
                )
            else:
                self.log_result(
                    "User Login",
                    False,
                    f"Status: {response.status_code}, Response: {response.text}",
                    response_time,
                )
        except Exception as e:
            self.log_result("User Login", False, str(e))

    def test_survey_creation(self):
        """Test survey creation"""
        if not self.access_token:
            self.log_result("Survey Creation", False, "No access token available")
            return

        try:
            start_time = datetime.now()
            response = requests.post(
                f"{BASE_URL}/api/v1/surveys/meta-prompt",
                json={
                    "meta_prompt": "Create a comprehensive customer satisfaction survey"
                },
                headers={"Authorization": f"Bearer {self.access_token}"},
                verify=False
            )
            response_time = (datetime.now() - start_time).total_seconds()

            if response.status_code == 201:
                survey_data = response.json()
                self.survey_id = survey_data.get("id")
                self.log_result(
                    "Survey Creation",
                    True,
                    f"Survey ID: {self.survey_id}",
                    response_time,
                )
            else:
                self.log_result(
                    "Survey Creation",
                    False,
                    f"Status: {response.status_code}, Response: {response.text}",
                    response_time,
                )
        except Exception as e:
            self.log_result("Survey Creation", False, str(e))

    def test_survey_retrieval(self):
        """Test survey retrieval"""
        if not self.access_token or not self.survey_id:
            self.log_result(
                "Survey Retrieval", False, "No access token or survey ID available"
            )
            return

        try:
            start_time = datetime.now()
            response = requests.get(
                f"{BASE_URL}/api/v1/surveys/{self.survey_id}",
                headers={"Authorization": f"Bearer {self.access_token}"},
                verify=False
            )
            response_time = (datetime.now() - start_time).total_seconds()

            if response.status_code == 200:
                survey_data = response.json()
                self.log_result(
                    "Survey Retrieval",
                    True,
                    f"Status: {survey_data.get('status')}",
                    response_time,
                )
            else:
                self.log_result(
                    "Survey Retrieval",
                    False,
                    f"Status: {response.status_code}, Response: {response.text}",
                    response_time,
                )
        except Exception as e:
            self.log_result("Survey Retrieval", False, str(e))

    def test_add_questions(self):
        """Test adding questions to survey"""
        if not self.access_token or not self.survey_id:
            self.log_result(
                "Add Questions", False, "No access token or survey ID available"
            )
            return

        questions = [
            {
                "ordinal": 1,
                "question_text": "How satisfied are you with our service?",
                "question_type": "multiple_choice",
            },
            {
                "ordinal": 2,
                "question_text": "What can we improve?",
                "question_type": "text",
            },
            {
                "ordinal": 3,
                "question_text": "Would you recommend us?",
                "question_type": "yes_no",
            },
        ]

        try:
            start_time = datetime.now()
            response = requests.post(
                f"{BASE_URL}/api/v1/surveys/{self.survey_id}/questions",
                json=questions,
                headers={"Authorization": f"Bearer {self.access_token}"},
                verify=False
            )
            response_time = (datetime.now() - start_time).total_seconds()

            if response.status_code == 200:
                survey_data = response.json()
                question_count = len(survey_data.get("questions", []))
                self.log_result(
                    "Add Questions",
                    True,
                    f"Added {question_count} questions",
                    response_time,
                )
            else:
                self.log_result(
                    "Add Questions",
                    False,
                    f"Status: {response.status_code}, Response: {response.text}",
                    response_time,
                )
        except Exception as e:
            self.log_result("Add Questions", False, str(e))

    def test_chat_endpoint(self):
        """Test chat completions endpoint"""
        try:
            start_time = datetime.now()
            response = requests.post(
                f"{BASE_URL}/api/v1/chat/completions",
                json={
                    "session_id": "test-session-123",
                    "message": "Hello, how are you?",
                },
                verify=False
            )
            response_time = (datetime.now() - start_time).total_seconds()

            # We expect this to fail since Ollama is not configured
            if response.status_code == 503:
                error_detail = response.json().get("detail", "")
                if "Chat service is not available" in error_detail:
                    self.log_result(
                        "Chat Endpoint Error Handling",
                        True,
                        "Correctly returns 503 when service unavailable",
                        response_time,
                    )
                else:
                    self.log_result(
                        "Chat Endpoint Error Handling",
                        False,
                        f"Unexpected error: {error_detail}",
                        response_time,
                    )
            else:
                self.log_result(
                    "Chat Endpoint Error Handling",
                    False,
                    f"Status: {response.status_code}, Response: {response.text}",
                    response_time,
                )
        except Exception as e:
            self.log_result("Chat Endpoint Error Handling", False, str(e))

    def test_authentication_security(self):
        """Test authentication security"""
        try:
            start_time = datetime.now()
            response = requests.get(
                f"{BASE_URL}/api/v1/surveys/{self.survey_id if self.survey_id else 'test'}",
                verify=False
            )
            response_time = (datetime.now() - start_time).total_seconds()

            if response.status_code == 401:
                self.log_result(
                    "Authentication Security",
                    True,
                    "Correctly blocks unauthenticated requests",
                    response_time,
                )
            else:
                self.log_result(
                    "Authentication Security",
                    False,
                    f"Status: {response.status_code}, Should be 401",
                    response_time,
                )
        except Exception as e:
            self.log_result("Authentication Security", False, str(e))

    def test_admin_security(self):
        """Test admin endpoint security"""
        if not self.access_token:
            self.log_result("Admin Security", False, "No access token available")
            return

        try:
            start_time = datetime.now()
            response = requests.get(
                f"{BASE_URL}/api/v1/admin/users/",
                headers={"Authorization": f"Bearer {self.access_token}"},
                verify=False
            )
            response_time = (datetime.now() - start_time).total_seconds()

            if response.status_code == 403:
                self.log_result(
                    "Admin Security",
                    True,
                    "Correctly blocks non-admin users",
                    response_time,
                )
            else:
                self.log_result(
                    "Admin Security",
                    False,
                    f"Status: {response.status_code}, Should be 403",
                    response_time,
                )
        except Exception as e:
            self.log_result("Admin Security", False, str(e))

    def run_all_tests(self):
        """Run all integration tests"""
        print("🚀 Starting Integration Tests for Survey & Chat Platform")
        print("=" * 60)

        self.test_health_endpoints()
        self.test_user_registration()
        self.test_user_login()
        self.test_survey_creation()
        self.test_survey_retrieval()
        self.test_add_questions()
        self.test_chat_endpoint()
        self.test_authentication_security()
        self.test_admin_security()

    def generate_report(self):
        """Generate test report"""
        passed_tests = [r for r in self.results if r.passed]
        failed_tests = [r for r in self.results if not r.passed]
        total_tests = len(self.results)
        pass_rate = (len(passed_tests) / total_tests * 100) if total_tests > 0 else 0

        print("\n" + "=" * 60)
        print("📊 INTEGRATION TEST REPORT")
        print("=" * 60)
        print(f"Total Tests: {total_tests}")
        print(f"Passed: {len(passed_tests)} ✅")
        print(f"Failed: {len(failed_tests)} ❌")
        print(f"Pass Rate: {pass_rate:.1f}%")

        if failed_tests:
            print("\n❌ FAILED TESTS:")
            for test in failed_tests:
                print(f"  - {test.name}: {test.details}")

        avg_response_time = (
            sum(r.response_time for r in self.results) / len(self.results)
            if self.results
            else 0
        )
        print(f"\n⏱️  Average Response Time: {avg_response_time:.3f}s")

        print("\n🎯 SUMMARY:")
        if pass_rate >= 90:
            print("🟢 EXCELLENT: All critical functionality is working!")
        elif pass_rate >= 75:
            print("🟡 GOOD: Most functionality is working, minor issues detected.")
        else:
            print("🔴 NEEDS ATTENTION: Multiple issues detected, review required.")


if __name__ == "__main__":
    tester = IntegrationTester()
    tester.run_all_tests()
    tester.generate_report()
