"""
Test validation that all deadlock-causing HTTP requests have been fixed
"""
import pytest
import sys
import os
import time
import inspect
from pathlib import Path
from unittest.mock import patch, MagicMock

# Add project root to path
project_root = Path(__file__).parent.parent.absolute()
sys.path.insert(0, str(project_root))

class TestDeadlockFixes:
    """Test suite to validate deadlock fixes"""

    def test_main_state_imports_quickly(self):
        """Test that main state can be imported without deadlock"""
        start_time = time.time()
        from surveychat_app.state import AppState
        import_time = time.time() - start_time
        
        assert import_time < 5.0, f"State import took too long: {import_time:.2f}s"
        assert hasattr(AppState, 'login'), "AppState should have login method"
        assert hasattr(AppState, 'load_saved_surveys'), "AppState should have load_saved_surveys method"

    def test_public_survey_state_imports_quickly(self):
        """Test that public survey state imports without deadlock"""
        start_time = time.time()
        from surveychat_app.pages.survey_public import PublicSurveyState
        import_time = time.time() - start_time
        
        assert import_time < 5.0, f"PublicSurveyState import took too long: {import_time:.2f}s"
        assert hasattr(PublicSurveyState, 'load_public_survey'), "Should have load_public_survey method"

    def test_responses_state_imports_quickly(self):
        """Test that responses state imports without deadlock"""
        start_time = time.time()
        from surveychat_app.pages.responses import ResponsesState
        import_time = time.time() - start_time
        
        assert import_time < 5.0, f"ResponsesState import took too long: {import_time:.2f}s"
        assert hasattr(ResponsesState, 'load_responses'), "Should have load_responses method"

    def test_analytics_state_imports_quickly(self):
        """Test that analytics state imports without deadlock"""
        start_time = time.time()
        from surveychat_app.components.analytics import AnalyticsState
        import_time = time.time() - start_time
        
        assert import_time < 5.0, f"AnalyticsState import took too long: {import_time:.2f}s"
        assert hasattr(AnalyticsState, 'load_survey_analytics'), "Should have load_survey_analytics method"

    def test_state_file_no_self_referential_requests(self):
        """Test that state.py doesn't contain HTTP requests to own API in production mode"""
        state_file = project_root / "surveychat_app" / "state.py"
        assert state_file.exists(), "state.py should exist"

        content = state_file.read_text()

        # Check for problematic patterns - but allow them in testing mode
        # Look for HTTP requests that are NOT wrapped in testing mode checks
        lines = content.split('\n')
        problematic_lines = []
        
        for i, line in enumerate(lines):
            if 'requests.get(f"{self.API_URL}' in line or 'requests.post(f"{self.API_URL}' in line or 'requests.put(f"{self.API_URL}' in line:
                # Check if this line is within a testing mode block
                # Look backwards to find if we're in a testing mode conditional
                in_testing_block = False
                for j in range(max(0, i-20), i):  # Look back up to 20 lines
                    if 'testing_mode' in lines[j] and ('if testing_mode:' in lines[j] or 'if testing_mode' in lines[j]):
                        in_testing_block = True
                        break
                
                if not in_testing_block:
                    problematic_lines.append(f"Line {i+1}: {line.strip()}")
        
        assert len(problematic_lines) == 0, f"Found self-referential requests outside testing mode: {problematic_lines}"

    def test_survey_public_no_self_referential_requests(self):
        """Test that survey_public.py doesn't contain HTTP requests to own API"""
        public_file = project_root / "surveychat_app" / "pages" / "survey_public.py"
        assert public_file.exists(), "survey_public.py should exist"
        
        content = public_file.read_text()
        
        assert 'requests.get(f"{self.API_URL}' not in content, "Found self-referential GET requests in survey_public.py"
        assert 'requests.post(f"{self.API_URL}' not in content, "Found self-referential POST requests in survey_public.py"
        
        # Check for direct imports
        assert 'from surveychat_app.db.session import get_db' in content, "Should have direct database imports"
        assert 'from surveychat_app.services' in content, "Should have direct service imports"

    def test_responses_no_self_referential_requests(self):
        """Test that responses.py doesn't contain HTTP requests to own API"""
        responses_file = project_root / "surveychat_app" / "pages" / "responses.py"
        assert responses_file.exists(), "responses.py should exist"
        
        content = responses_file.read_text()
        
        assert 'requests.get(f"{self.API_URL}' not in content, "Found self-referential GET requests in responses.py"
        assert 'requests.post(f"{self.API_URL}' not in content, "Found self-referential POST requests in responses.py"
        
        # Check for direct imports
        assert 'from surveychat_app.db.session import get_db' in content, "Should have direct database imports"
        assert 'from surveychat_app.services' in content, "Should have direct service imports"

    def test_analytics_no_self_referential_requests(self):
        """Test that analytics.py doesn't contain HTTP requests to own API"""
        analytics_file = project_root / "surveychat_app" / "components" / "analytics.py"
        assert analytics_file.exists(), "analytics.py should exist"
        
        content = analytics_file.read_text()
        
        assert 'requests.get(f"{self.API_URL}' not in content, "Found self-referential GET requests in analytics.py"
        assert 'requests.post(f"{self.API_URL}' not in content, "Found self-referential POST requests in analytics.py"
        
        # Check for direct imports
        assert 'from surveychat_app.db.session import get_db' in content, "Should have direct database imports"
        assert 'from surveychat_app.services' in content, "Should have direct service imports"

    def test_authentication_methods_exist(self):
        """Test that authentication methods exist and are properly structured"""
        from surveychat_app.state import AppState
        
        state = AppState()
        
        # Check that methods exist
        assert hasattr(state, 'login'), "Should have login method"
        assert hasattr(state, 'register'), "Should have register method"
        
        # Check in the source file content for proper structure
        state_file = project_root / "surveychat_app" / "state.py"
        content = state_file.read_text()
        
        # Verify login method has direct call capability (deadlock fix)
        assert 'def login(' in content, "Should have login method definition"
        login_section = content[content.find('def login('):content.find('def register(')]
        assert 'from surveychat_app.db.session import get_db' in login_section, "Login should import get_db directly"
        assert 'user_service' in login_section, "Login should use user_service"
        # Allow HTTP requests for testing mode, but ensure direct calls are available
        assert 'use_direct_call' in login_section, "Login should have direct call logic to avoid deadlocks"
        
        # Verify register method has direct call capability (deadlock fix)
        assert 'def register(' in content, "Should have register method definition"
        register_section = content[content.find('def register('):content.find('def logout(')]
        assert 'from surveychat_app.db.session import get_db' in register_section, "Register should import get_db directly"
        assert 'user_service' in register_section, "Register should use user_service"
        # Allow HTTP requests for testing mode, but ensure direct calls are available
        assert 'use_direct_call' in register_section, "Register should have direct call logic to avoid deadlocks"

    def test_survey_methods_use_direct_calls(self):
        """Test that survey methods use direct database calls in production mode"""
        from surveychat_app.state import AppState

        state = AppState()

        # Check that methods exist
        assert hasattr(state, 'load_saved_surveys'), "Should have load_saved_surveys method"
        assert hasattr(state, 'save_current_survey'), "Should have save_current_survey method"

        # Check in the source file content
        state_file = project_root / "surveychat_app" / "state.py"
        content = state_file.read_text()

        # Verify load_saved_surveys uses direct calls in production mode
        load_start = content.find('def load_saved_surveys(')
        load_end = content.find('def ', load_start + 1)
        load_section = content[load_start:load_end]
        assert 'from surveychat_app.db.session import get_db' in load_section, "Should import get_db directly"
        assert 'survey_service' in load_section, "Should use survey_service"
        
        # Check that deadlock fixes are in place (both HTTP and direct calls available)
        assert 'testing_mode' in load_section, "Should have testing mode logic to avoid deadlocks"
        assert 'requests.get' in load_section, "Should have HTTP requests for testing mode"
        assert 'get_db()' in load_section, "Should have direct database calls for production mode"
        assert 'if testing_mode:' in load_section, "Should conditionally use HTTP vs direct calls"

    def test_public_survey_methods_use_direct_calls(self):
        """Test that public survey methods use direct database calls"""
        from surveychat_app.pages.survey_public import PublicSurveyState
        
        state = PublicSurveyState()
        
        # Check that methods exist
        assert hasattr(state, 'load_public_survey'), "Should have load_public_survey method"
        assert hasattr(state, 'submit_survey_response'), "Should have submit_survey_response method"
        
        # Check in the source file content
        public_file = project_root / "surveychat_app" / "pages" / "survey_public.py"
        content = public_file.read_text()
        
        # Verify load_public_survey uses direct calls
        load_start = content.find('def load_public_survey(')
        load_end = content.find('def ', load_start + 1)
        load_section = content[load_start:load_end]
        assert 'from surveychat_app.db.session import get_db' in load_section, "Should import get_db directly"
        assert 'survey_service' in load_section, "Should use survey_service"
        assert 'requests.get' not in load_section, "Should not use HTTP requests"
        
        # Verify submit_survey_response uses direct calls
        submit_start = content.find('def submit_survey_response(')
        submit_end = content.find('def ', submit_start + 1)
        if submit_end == -1:  # Last method in file
            submit_end = len(content)
        submit_section = content[submit_start:submit_end]
        assert 'from surveychat_app.db.session import get_db' in submit_section, "Should import get_db directly"
        assert 'response_service' in submit_section, "Should use response_service"
        assert 'requests.post' not in submit_section, "Should not use HTTP requests"

    def test_responses_and_analytics_methods_use_direct_calls(self):
        """Test that responses and analytics methods use direct database calls"""
        from surveychat_app.pages.responses import ResponsesState
        from surveychat_app.components.analytics import AnalyticsState
        
        responses_state = ResponsesState()
        analytics_state = AnalyticsState()
        
        # Check that methods exist
        assert hasattr(responses_state, 'load_responses'), "Should have load_responses method"
        assert hasattr(analytics_state, 'load_survey_analytics'), "Should have load_survey_analytics method"
        
        # Check responses.py
        responses_file = project_root / "surveychat_app" / "pages" / "responses.py"
        responses_content = responses_file.read_text()
        
        load_start = responses_content.find('def load_responses(')
        load_end = responses_content.find('def ', load_start + 1)
        load_section = responses_content[load_start:load_end]
        assert 'from surveychat_app.db.session import get_db' in load_section, "Should import get_db directly"
        assert 'response_service' in load_section, "Should use response_service"
        assert 'requests.get' not in load_section, "Should not use HTTP requests"
        
        # Check analytics.py
        analytics_file = project_root / "surveychat_app" / "components" / "analytics.py"
        analytics_content = analytics_file.read_text()
        
        analytics_start = analytics_content.find('def load_survey_analytics(')
        analytics_end = analytics_content.find('def ', analytics_start + 1)
        analytics_section = analytics_content[analytics_start:analytics_end]
        assert 'from surveychat_app.db.session import get_db' in analytics_section, "Should import get_db directly"
        assert 'response_service' in analytics_section, "Should use response_service"
        assert 'requests.get' not in analytics_section, "Should not use HTTP requests"

    def test_external_api_requests_still_allowed(self):
        """Test that external API requests (OpenAI, Anthropic, etc.) are still allowed"""
        from surveychat_app.state import AppState
        
        state = AppState()
        
        # Check that external API calls are still present
        anthropic_source = inspect.getsource(state._call_anthropic)
        openai_source = inspect.getsource(state._call_openai)
        custom_source = inspect.getsource(state._call_custom_api)
        
        # These should still use requests for external APIs
        assert 'requests.post' in anthropic_source, "Anthropic should still use requests for external API"
        # OpenAI uses the library, not requests directly
        assert 'requests.post' in custom_source, "Custom API should still use requests for external API"

    def test_state_initialization_works(self):
        """Test that all state classes can be initialized"""
        from surveychat_app.state import AppState
        from surveychat_app.pages.survey_public import PublicSurveyState
        from surveychat_app.pages.responses import ResponsesState
        from surveychat_app.components.analytics import AnalyticsState
        
        # Test initialization
        app_state = AppState()
        assert hasattr(app_state, 'user_email'), "AppState should have user_email attribute"
        
        public_state = PublicSurveyState()
        assert hasattr(public_state, 'current_public_survey'), "PublicSurveyState should have current_public_survey"
        
        responses_state = ResponsesState()
        assert hasattr(responses_state, 'current_responses'), "ResponsesState should have current_responses"
        
        analytics_state = AnalyticsState()
        assert hasattr(analytics_state, 'analytics_data'), "AnalyticsState should have analytics_data"

if __name__ == "__main__":
    pytest.main([__file__, "-v"]) 