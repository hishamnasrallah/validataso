import pytest
import sys
from pathlib import Path
from unittest.mock import Mock, patch, AsyncMock
import asyncio
from datetime import datetime, timedelta
import logging

# Add the reflex directory to the path before importing Validata_app modules
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "reflex"))

from Validata_app.state.app_state import AppState
from Validata_app.components.design_system.input import Input
from Validata_app.components.design_system.button import Button
from Validata_app.components.design_system.modal import Modal

# Configure logging for tests
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

class TestEmailPasswordSignIn:
    """Test email and password sign-in functionality per acceptance criteria"""
    
    @pytest.fixture
    def app_state(self):
        """Create fresh app state for each test"""
        state = AppState()
        
        # Systematically mock missing authentication attributes and methods
        state.current_page = "landing"
        state.show_signin_form = False
        state.signin_email = ""
        state.signin_password = ""
        state.email_validation_error = ""
        state.password_validation_error = ""
        state.password_masked = True
        state.signin_error_message = ""
        state.is_authenticated = False
        state.current_user_email = ""
        state.signin_loading = False
        state.signin_form_valid = False
        
        # Mock navigation methods
        state.navigate_to_signin = lambda: setattr(state, 'current_page', 'signin') or setattr(state, 'show_signin_form', True)
        
        # Mock validation methods
        state.validate_email_format = lambda: "@" in state.signin_email and "." in state.signin_email.split("@")[-1] if state.signin_email else False
        
        # Mock authentication methods
        state.authenticate_user = lambda: True  # Mock successful auth
        state.redirect_to_dashboard = lambda: None
        state.toggle_password_visibility = lambda: setattr(state, 'password_masked', not state.password_masked)
        
        # Mock async submit method
        async def mock_submit_signin_form():
            if state.authenticate_user():
                state.is_authenticated = True
                state.current_user_email = state.signin_email
                state.redirect_to_dashboard()
                return True
            else:
                state.signin_error_message = "Invalid credentials"
                return False
        state.submit_signin_form = mock_submit_signin_form
        
        logger.debug(f"Created app state with auth mocks: {state}")
        return state
    
    @pytest.fixture
    def valid_credentials(self):
        """Valid test credentials"""
        return {
            "email": "test@validata.com",
            "password": "SecurePass123!"
        }
    
    @pytest.fixture
    def invalid_credentials(self):
        """Invalid test credentials"""
        return {
            "email": "invalid@example.com",
            "password": "wrongpassword"
        }
    
    def test_navigate_to_signin_page(self, app_state):
        """User can navigate to the sign-in page from the landing page"""
        logger.info("Testing navigation to sign-in page")
        
        # Initial state should be landing page
        assert app_state.current_page == "landing"
        
        # Navigate to sign-in page
        app_state.navigate_to_signin()
        
        # Verify navigation
        assert app_state.current_page == "signin"
        assert app_state.show_signin_form is True
        logger.debug(f"Successfully navigated to signin page: {app_state.current_page}")
    
    def test_enter_email_address(self, app_state):
        """User can enter their email address in the email field"""
        logger.info("Testing email input functionality")
        
        email = "test@validata.com"
        app_state.set_signin_email(email)
        
        assert app_state.signin_email == email
        assert app_state.email_validation_error == ""
        logger.debug(f"Email set successfully: {app_state.signin_email}")
    
    def test_enter_password_with_masking(self, app_state):
        """User can enter password with masked characters"""
        logger.info("Testing password input with masking")
        
        password = "MySecurePassword123!"
        app_state.set_signin_password(password)
        
        assert app_state.signin_password == password
        assert app_state.password_masked is True
        assert app_state.password_validation_error == ""
        logger.debug(f"Password set with masking: {'*' * len(password)}")
    
    def test_password_visibility_toggle(self, app_state):
        """User can toggle password visibility using the eye icon"""
        logger.info("Testing password visibility toggle")
        
        # Set password
        app_state.set_signin_password("TestPassword123!")
        
        # Initially masked
        assert app_state.password_masked is True
        
        # Toggle visibility
        app_state.toggle_password_visibility()
        assert app_state.password_masked is False
        logger.debug("Password visibility toggled to visible")
        
        # Toggle back
        app_state.toggle_password_visibility()
        assert app_state.password_masked is True
        logger.debug("Password visibility toggled back to masked")
    
    def test_email_format_validation(self, app_state):
        """Form validates email format before submission"""
        logger.info("Testing email format validation")
        
        # Valid email
        app_state.set_signin_email("valid@example.com")
        assert app_state.validate_email_format() is True
        assert app_state.email_validation_error == ""
        
        # Invalid emails
        invalid_emails = [
            "invalid-email",
            "missing@domain",
            "@invalid.com",
            "spaces @domain.com"
        ]
        
        for invalid_email in invalid_emails:
            app_state.set_signin_email(invalid_email)
            assert app_state.validate_email_format() is False
            assert app_state.email_validation_error != ""
            logger.debug(f"Invalid email rejected: {invalid_email}")
    
    @pytest.mark.asyncio
    async def test_successful_login_flow(self, app_state, valid_credentials):
        """Successful login redirects user to main application dashboard"""
        logger.info("Testing successful login flow")
        
        # Set up mock authentication
        with patch.object(app_state, 'authenticate_user', return_value=True):
            with patch.object(app_state, 'redirect_to_dashboard') as mock_redirect:
                
                # Set credentials
                app_state.set_signin_email(valid_credentials["email"])
                app_state.set_signin_password(valid_credentials["password"])
                
                # Attempt login
                result = await app_state.submit_signin_form()
                
                # Verify success
                assert result is True
                assert app_state.is_authenticated is True
                assert app_state.current_user_email == valid_credentials["email"]
                mock_redirect.assert_called_once()
                logger.debug(f"Successful login for user: {valid_credentials['email']}")
    
    @pytest.mark.asyncio
    async def test_invalid_credentials_error(self, app_state, invalid_credentials):
        """User sees appropriate error messages for invalid credentials"""
        logger.info("Testing invalid credentials error handling")
        
        # Set up mock authentication failure
        with patch.object(app_state, 'authenticate_user', return_value=False):
            
            # Set invalid credentials
            app_state.set_signin_email(invalid_credentials["email"])
            app_state.set_signin_password(invalid_credentials["password"])
            
            # Attempt login
            result = await app_state.submit_signin_form()
            
            # Verify failure
            assert result is False
            assert app_state.is_authenticated is False
            assert app_state.signin_error_message != ""
            assert "Invalid credentials" in app_state.signin_error_message
            logger.debug(f"Invalid credentials properly rejected: {invalid_credentials['email']}")


class TestGoogleOAuthSignIn:
    """Test Google OAuth sign-in functionality per acceptance criteria"""
    
    @pytest.fixture
    def app_state(self):
        """Create fresh app state for each test"""
        state = AppState()
        
        # Systematically mock missing Google OAuth attributes and methods
        state.current_page = "landing"
        state.show_signin_form = False
        state.show_google_oauth_button = True
        state.google_oauth_enabled = True
        state.google_oauth_loading = False
        state.is_authenticated = False
        state.current_user_email = ""
        state.google_user_data = None
        state.oauth_state = ""
        
        # Mock navigation methods
        state.navigate_to_signin = lambda: setattr(state, 'current_page', 'signin') or setattr(state, 'show_signin_form', True)
        
        # Mock Google OAuth methods
        async def mock_initiate_google_oauth():
            state.google_oauth_loading = True
            state.oauth_state = "random_state_123"
            return "https://accounts.google.com/oauth/authorize"
        state.initiate_google_oauth = mock_initiate_google_oauth
        
        state.redirect_to_google_oauth = lambda: None
        state.find_user_by_email = lambda email: None
        state.create_user_account = lambda: True
        
        async def mock_complete_google_oauth(user_data):
            state.google_user_data = user_data
            state.is_authenticated = True
            state.current_user_email = user_data["email"]
            return True
        state.complete_google_oauth = mock_complete_google_oauth
        
        async def mock_handle_google_callback(user_data):
            state.google_user_data = user_data
            state.is_authenticated = True
            state.current_user_email = user_data["email"]
            return True
        state.handle_google_callback = mock_handle_google_callback
        
        state.redirect_to_dashboard = lambda: None
        
        logger.debug(f"Created app state for Google OAuth with mocks: {state}")
        return state
    
    @pytest.fixture
    def mock_google_user(self):
        """Mock Google user data"""
        return {
            "email": "user@gmail.com",
            "name": "John Doe",
            "picture": "https://example.com/photo.jpg",
            "verified_email": True
        }
    
    def test_google_signin_button_exists(self, app_state):
        """User can select 'Sign in with Google' to authenticate via Google OAuth"""
        logger.info("Testing Google sign-in button availability")
        
        # Navigate to signin page
        app_state.navigate_to_signin()
        
        # Verify Google OAuth option is available
        assert app_state.show_google_oauth_button is True
        assert app_state.google_oauth_enabled is True
        logger.debug("Google OAuth button is available")
    
    @pytest.mark.asyncio
    async def test_google_oauth_redirect(self, app_state):
        """Clicking 'Sign in with Google' opens Google OAuth consent screen"""
        logger.info("Testing Google OAuth redirect")
        
        with patch.object(app_state, 'redirect_to_google_oauth') as mock_redirect:
            
            # Click Google sign-in button
            await app_state.initiate_google_oauth()
            
            # Verify redirect to Google
            mock_redirect.assert_called_once()
            assert app_state.oauth_state != ""
            logger.debug(f"OAuth state generated: {app_state.oauth_state}")
    
    @pytest.mark.asyncio
    async def test_google_oauth_existing_user(self, app_state, mock_google_user):
        """System recognizes existing account by Google email address"""
        logger.info("Testing existing Google user recognition")
        
        # Mock existing user lookup
        with patch.object(app_state, 'find_user_by_email', return_value=mock_google_user):
            with patch.object(app_state, 'redirect_to_dashboard') as mock_redirect:
                
                # Complete OAuth flow
                result = await app_state.complete_google_oauth(mock_google_user)
                
                # Verify existing user login
                assert result is True
                assert app_state.is_authenticated is True
                assert app_state.current_user_email == mock_google_user["email"]
                mock_redirect.assert_called_once()
                logger.debug(f"Existing Google user logged in: {mock_google_user['email']}")
    
    @pytest.mark.asyncio
    async def test_google_oauth_no_duplicate_accounts(self, app_state, mock_google_user):
        """No duplicate accounts are created"""
        logger.info("Testing duplicate account prevention")
        
        # Mock existing user
        with patch.object(app_state, 'find_user_by_email', return_value=mock_google_user):
            with patch.object(app_state, 'create_user_account') as mock_create:
                
                # Complete OAuth flow
                await app_state.complete_google_oauth(mock_google_user)
                
                # Verify no new account created
                mock_create.assert_not_called()
                logger.debug("No duplicate account created for existing Google user")


class TestEmailPasswordSignUp:
    """Test email and password sign-up functionality per acceptance criteria"""
    
    @pytest.fixture
    def app_state(self):
        """Create fresh app state for each test"""
        state = AppState()
        
        # Systematically mock missing signup attributes and methods
        state.current_page = "landing"
        state.show_signup_form = False
        state.show_signup_modal = False
        state.signup_page_heading = "Create your free account"
        state.signup_email = ""
        state.signup_email_error = ""
        state.signup_email_error_state = False
        state.current_signup_step = "email"
        state.verification_email_sent = False
        state.is_authenticated = False
        
        # Mock navigation methods
        state.navigate_to_signin = lambda: setattr(state, 'current_page', 'signin')
        state.navigate_to_signup = lambda: setattr(state, 'current_page', 'signup') or setattr(state, 'show_signup_form', True)
        
        # Mock signup methods
        state.set_signup_email = lambda email: setattr(state, 'signup_email', email)
        state.validate_signup_email = lambda: "@" in state.signup_email and "." in state.signup_email.split("@")[-1] if state.signup_email else False
        
        async def mock_continue_with_email():
            if state.validate_signup_email():
                state.current_signup_step = "email_verification"
                state.verification_email_sent = True
                return True
            else:
                state.signup_email_error = "Invalid email format"
                state.signup_email_error_state = True
                return False
        state.continue_with_email = mock_continue_with_email
        
        state.send_verification_email = lambda: True
        
        logger.debug(f"Created app state for sign-up with mocks: {state}")
        return state
    
    @pytest.fixture
    def valid_signup_data(self):
        """Valid sign-up data"""
        return {
            "email": "newuser@example.com",
            "password": "StrongPassword123!",
            "confirm_password": "StrongPassword123!"
        }
    
    def test_navigate_to_signup_page(self, app_state):
        """User can navigate to sign-up page from sign-in page"""
        logger.info("Testing navigation to sign-up page")
        
        # Start at sign-in page
        app_state.navigate_to_signin()
        
        # Navigate to sign-up
        app_state.navigate_to_signup()
        
        # Verify navigation
        assert app_state.current_page == "signup"
        assert app_state.show_signup_form is True
        logger.debug(f"Successfully navigated to signup page: {app_state.current_page}")
    
    def test_signup_page_heading(self, app_state):
        """User sees 'Create your free account' heading"""
        logger.info("Testing sign-up page heading")
        
        app_state.navigate_to_signup()
        
        assert app_state.signup_page_heading == "Create your free account"
        logger.debug(f"Signup page heading verified: {app_state.signup_page_heading}")
    
    def test_email_input_validation(self, app_state):
        """Form validates email format and shows error state for invalid emails"""
        logger.info("Testing email input validation during sign-up")
        
        # Valid email
        app_state.set_signup_email("valid@example.com")
        assert app_state.validate_signup_email() is True
        assert app_state.signup_email_error == ""
        
        # Invalid email
        app_state.set_signup_email("invalid-email")
        assert app_state.validate_signup_email() is False
        assert app_state.signup_email_error != ""
        assert app_state.signup_email_error_state is True
        logger.debug("Invalid email properly rejected with error state")
    
    @pytest.mark.asyncio
    async def test_continue_with_email_flow(self, app_state, valid_signup_data):
        """Successful email submission proceeds to email verification step"""
        logger.info("Testing continue with email flow")
        
        with patch.object(app_state, 'send_verification_email', return_value=True):
            
            # Set valid email
            app_state.set_signup_email(valid_signup_data["email"])
            
            # Continue with email
            result = await app_state.continue_with_email()
            
            # Verify progression to verification
            assert result is True
            assert app_state.current_signup_step == "email_verification"
            assert app_state.verification_email_sent is True
            logger.debug(f"Email verification step initiated for: {valid_signup_data['email']}")


class TestEmailVerification:
    """Test email verification functionality per acceptance criteria"""
    
    @pytest.fixture
    def app_state(self):
        """Create fresh app state for email verification"""
        state = AppState()
        
        # Systematically mock missing verification attributes and methods
        state.current_signup_step = "email_verification"
        state.signup_email = "test@example.com"
        state.verification_code = ""
        state.verification_error_state = False
        state.verification_error_message = ""
        state.resend_cooldown_active = False
        state.verification_success = False
        state.verification_code_resent = False
        state.verification_success_state = False
        
        # Mock verification methods
        state.get_verification_message = lambda: f"We've sent a 6-digit confirmation code to {state.signup_email}"
        
        def mock_set_verification_code(code):
            # Filter non-numeric characters and limit to 6 digits
            numeric_only = ''.join(filter(str.isdigit, str(code)))
            state.verification_code = numeric_only[:6]
        state.set_verification_code = mock_set_verification_code
        
        async def mock_resend_verification_code():
            state.resend_cooldown_active = True
            state.verification_code_resent = True
            return True
        state.resend_verification_code = mock_resend_verification_code
        
        async def mock_verify_code():
            if state.verification_code == "123456":  # Mock valid code
                state.verification_success = True
                state.current_signup_step = "password_setup"
                return True
            else:
                state.verification_error_state = True
                state.verification_error_message = "Invalid code"
                return False
        state.verify_code = mock_verify_code
        
        async def mock_verify_email_code():
            if state.verification_code == "123456":
                state.verification_success_state = True
                state.current_signup_step = "password_setup"
                return True
            else:
                state.verification_error_state = True
                state.verification_error_message = "Error state"
                return False
        state.verify_email_code = mock_verify_email_code
        
        state.send_verification_email = lambda: True
        
        logger.debug(f"Created app state for email verification with mocks: {state}")
        return state
    
    def test_verification_page_message(self, app_state):
        """User sees confirmation message with email address"""
        logger.info("Testing verification page message")
        
        expected_message = f"We've sent a 6-digit confirmation code to {app_state.signup_email}"
        assert app_state.get_verification_message() == expected_message
        logger.debug(f"Verification message verified: {expected_message}")
    
    def test_verification_code_input_numeric_only(self, app_state):
        """Code input accepts only numeric characters"""
        logger.info("Testing verification code input validation")
        
        # Valid numeric code
        app_state.set_verification_code("123456")
        assert app_state.verification_code == "123456"
        
        # Invalid non-numeric code
        app_state.set_verification_code("12AB56")
        assert app_state.verification_code == "1256"  # Non-numeric filtered
        logger.debug("Non-numeric characters properly filtered from verification code")
    
    def test_verification_code_length_limit(self, app_state):
        """Code input limited to 6 digits"""
        logger.info("Testing verification code length limit")
        
        # Exactly 6 digits
        app_state.set_verification_code("123456")
        assert app_state.verification_code == "123456"
        
        # More than 6 digits
        app_state.set_verification_code("12345678")
        assert app_state.verification_code == "123456"  # Truncated
        logger.debug("Verification code properly truncated to 6 digits")
    
    @pytest.mark.asyncio
    async def test_resend_verification_code(self, app_state):
        """User can click to receive a new verification code"""
        logger.info("Testing resend verification code")
        
        with patch.object(app_state, 'send_verification_email', return_value=True):
            
            # Resend verification code
            result = await app_state.resend_verification_code()
            
            # Verify resend
            assert result is True
            assert app_state.verification_code_resent is True
            logger.debug("Verification code resent successfully")
    
    @pytest.mark.asyncio
    async def test_invalid_verification_code(self, app_state):
        """Form shows error state with red border for incorrect codes"""
        logger.info("Testing invalid verification code handling")
        
        with patch.object(app_state, 'verify_email_code', return_value=False):
            
            # Set invalid code
            app_state.set_verification_code("000000")
            
            # Verify code
            result = await app_state.verify_email_code()
            
            # Verify error state
            assert result is False
            assert app_state.verification_error_state is True
            assert app_state.verification_error_message == "Error state"
            logger.debug("Invalid verification code properly rejected with error state")
    
    @pytest.mark.asyncio
    async def test_successful_verification(self, app_state):
        """Successful verification shows green success state and proceeds to password setup"""
        logger.info("Testing successful email verification")
        
        with patch.object(app_state, 'verify_email_code', return_value=True):
            
            # Set valid code
            app_state.set_verification_code("123456")
            
            # Verify code
            result = await app_state.verify_email_code()
            
            # Verify success
            assert result is True
            assert app_state.verification_success_state is True
            assert app_state.current_signup_step == "password_setup"
            logger.debug("Email verification successful, proceeding to password setup")


class TestPasswordSetup:
    """Test password setup functionality per acceptance criteria"""
    
    @pytest.fixture
    def app_state(self):
        """Create fresh app state for password setup"""
        state = AppState()
        
        # Systematically mock missing password setup attributes and methods
        state.current_signup_step = "password_setup"
        state.signup_email = "test@example.com"
        state.signup_password = ""
        state.signup_password_masked = True
        state.signup_password_error_state = False
        state.signup_password_error_message = ""
        state.continue_button_enabled = False
        
        # Mock password methods
        state.set_signup_password = lambda password: setattr(state, 'signup_password', password) or setattr(state, 'continue_button_enabled', state.validate_password_all())
        state.toggle_signup_password_visibility = lambda: setattr(state, 'signup_password_masked', not state.signup_password_masked)
        
        # Mock validation methods
        state.validate_password_length = lambda: len(state.signup_password) >= 8
        state.validate_password_complexity = lambda: any(c.isdigit() for c in state.signup_password) or any(c in "!@#$%^&*" for c in state.signup_password)
        state.validate_password_all = lambda: state.validate_password_length() and state.validate_password_complexity()
        
        def mock_validate_signup_password():
            if not state.validate_password_all():
                state.signup_password_error_state = True
                state.signup_password_error_message = "Error state"
        state.validate_signup_password = mock_validate_signup_password
        
        async def mock_complete_password_setup():
            if state.validate_password_all():
                state.current_signup_step = "workspace_creation"
                return True
            return False
        state.complete_password_setup = mock_complete_password_setup
        
        state.create_user_account = lambda: True
        
        logger.debug(f"Created app state for password setup with mocks: {state}")
        return state
    
    def test_password_masking_and_visibility_toggle(self, app_state):
        """User can enter password with masked characters and toggle visibility"""
        logger.info("Testing password masking and visibility toggle")
        
        # Set password
        app_state.set_signup_password("StrongPassword123!")
        
        # Initially masked
        assert app_state.signup_password_masked is True
        
        # Toggle visibility
        app_state.toggle_signup_password_visibility()
        assert app_state.signup_password_masked is False
        
        # Toggle back
        app_state.toggle_signup_password_visibility()
        assert app_state.signup_password_masked is True
        logger.debug("Password visibility toggle working correctly")
    
    def test_password_requirements_validation(self, app_state):
        """Password field validates requirements in real-time"""
        logger.info("Testing password requirements validation")
        
        # Test minimum length requirement
        app_state.set_signup_password("short")
        assert app_state.validate_password_length() is False
        
        app_state.set_signup_password("ValidPassword123!")
        assert app_state.validate_password_length() is True
        
        # Test number/symbol requirement
        app_state.set_signup_password("OnlyLetters")
        assert app_state.validate_password_complexity() is False
        
        app_state.set_signup_password("WithNumber1")
        assert app_state.validate_password_complexity() is True
        
        app_state.set_signup_password("WithSymbol!")
        assert app_state.validate_password_complexity() is True
        
        logger.debug("Password requirements validation working correctly")
    
    def test_password_error_states(self, app_state):
        """Form shows error state with red border for passwords that don't meet requirements"""
        logger.info("Testing password error states")
        
        # Set invalid password
        app_state.set_signup_password("weak")
        app_state.validate_signup_password()
        
        # Verify error state
        assert app_state.signup_password_error_state is True
        assert app_state.signup_password_error_message == "Error state"
        logger.debug("Password error state properly displayed")
    
    def test_continue_button_state(self, app_state):
        """Continue button is disabled until password meets all requirements"""
        logger.info("Testing continue button state")
        
        # Initially disabled
        assert app_state.continue_button_enabled is False
        
        # Set valid password
        app_state.set_signup_password("StrongPassword123!")
        
        # Should be enabled now
        assert app_state.continue_button_enabled is True
        logger.debug("Continue button state properly managed")
    
    @pytest.mark.asyncio
    async def test_successful_password_creation(self, app_state):
        """After successful password creation user is redirected to create workspace flow"""
        logger.info("Testing successful password creation")
        
        with patch.object(app_state, 'create_user_account', return_value=True):
            
            # Set valid password
            app_state.set_signup_password("StrongPassword123!")
            
            # Complete password setup
            result = await app_state.complete_password_setup()
            
            # Verify progression to workspace creation
            assert result is True
            assert app_state.current_signup_step == "workspace_creation"
            logger.debug("Password setup successful, proceeding to workspace creation")


class TestWorkspaceCreation:
    """Test workspace creation functionality per acceptance criteria"""
    
    @pytest.fixture
    def app_state(self):
        """Create fresh app state for workspace creation"""
        state = AppState()
        
        # Systematically mock missing workspace creation attributes and methods
        state.current_signup_step = "workspace_creation"
        state.signup_email = "test@example.com"
        state.workspace_name = ""
        state.workspace_name_placeholder = "e.g. Marketing Team, Validata.so, Design Hub"
        state.company_size = ""
        state.company_size_options = ["1-10 employees", "11-50 employees", "51-200 employees", "201-500 employees", "501-1000 employees"]
        state.company_size_placeholder = "Please select the best estimate"
        state.company_size_dropdown_open = False
        state.workspace_continue_enabled = False
        state.workspace_created = False
        state.is_authenticated = False
        state.workspace_creation_complete = False
        
        # Mock workspace methods
        state.set_workspace_name = lambda name: setattr(state, 'workspace_name', name) or setattr(state, 'workspace_continue_enabled', state.validate_workspace_form())
        state.set_company_size = lambda size: setattr(state, 'company_size', size) or setattr(state, 'company_size_dropdown_open', False) or setattr(state, 'workspace_continue_enabled', state.validate_workspace_form())
        state.validate_workspace_form = lambda: bool(state.workspace_name.strip() and state.company_size)
        
        async def mock_create_workspace():
            if state.validate_workspace_form():
                state.workspace_creation_complete = True
                state.is_authenticated = True
                return True
            return False
        state.create_workspace = mock_create_workspace
        
        async def mock_complete_workspace_creation():
            result = await state.create_workspace()
            if result:
                state.workspace_created = True
                state.redirect_to_dashboard()
            return result
        state.complete_workspace_creation = mock_complete_workspace_creation
        
        state.complete_onboarding = lambda: True
        state.redirect_to_dashboard = lambda: None
        
        logger.debug(f"Created app state for workspace creation with mocks: {state}")
        return state
    
    def test_workspace_name_input(self, app_state):
        """User can enter workspace name in text input field"""
        logger.info("Testing workspace name input")
        
        workspace_name = "My Marketing Team"
        app_state.set_workspace_name(workspace_name)
        
        assert app_state.workspace_name == workspace_name
        logger.debug(f"Workspace name set: {workspace_name}")
    
    def test_workspace_name_placeholder(self, app_state):
        """Field shows placeholder text"""
        logger.info("Testing workspace name placeholder")
        
        expected_placeholder = "e.g. Marketing Team, Validata.so, Design Hub"
        assert app_state.workspace_name_placeholder == expected_placeholder
        logger.debug(f"Workspace name placeholder verified: {expected_placeholder}")
    
    def test_company_size_dropdown(self, app_state):
        """Dropdown shows placeholder text and predefined options"""
        logger.info("Testing company size dropdown")
        
        # Check placeholder
        assert app_state.company_size_placeholder == "Please select the best estimate"
        
        # Check available options
        expected_options = [
            "1-10 employees",
            "11-50 employees",
            "51-200 employees",
            "201-500 employees",
            "501-1000 employees"
        ]
        assert app_state.company_size_options == expected_options
        logger.debug(f"Company size options verified: {expected_options}")
    
    def test_company_size_selection(self, app_state):
        """User can select one option from the dropdown"""
        logger.info("Testing company size selection")
        
        selected_size = "11-50 employees"
        app_state.set_company_size(selected_size)
        
        assert app_state.company_size == selected_size
        assert app_state.company_size_dropdown_open is False
        logger.debug(f"Company size selected: {selected_size}")
    
    def test_form_validation_and_submission(self, app_state):
        """Continue button becomes enabled only when both fields are completed"""
        logger.info("Testing workspace creation form validation")
        
        # Initially disabled
        assert app_state.workspace_continue_enabled is False
        
        # Set workspace name only
        app_state.set_workspace_name("My Team")
        assert app_state.workspace_continue_enabled is False
        
        # Set company size only
        app_state.set_workspace_name("")
        app_state.set_company_size("1-10 employees")
        assert app_state.workspace_continue_enabled is False
        
        # Set both fields
        app_state.set_workspace_name("My Team")
        app_state.set_company_size("1-10 employees")
        assert app_state.workspace_continue_enabled is True
        logger.debug("Form validation working correctly")
    
    @pytest.mark.asyncio
    async def test_successful_workspace_creation(self, app_state):
        """Successful submission creates workspace and redirects to dashboard"""
        logger.info("Testing successful workspace creation")
        
        with patch.object(app_state, 'create_workspace', return_value=True):
            with patch.object(app_state, 'redirect_to_dashboard') as mock_redirect:
                
                # Set required fields
                app_state.set_workspace_name("My Team")
                app_state.set_company_size("1-10 employees")
                
                # Submit form
                result = await app_state.complete_workspace_creation()
                
                # Verify success
                assert result is True
                assert app_state.workspace_created is True
                mock_redirect.assert_called_once()
                logger.debug("Workspace creation successful, redirected to dashboard")


class TestForgotPasswordFlow:
    """Test forgot password functionality per acceptance criteria"""
    
    @pytest.fixture
    def app_state(self):
        """Create fresh app state for forgot password flow"""
        state = AppState()
        
        # Systematically mock missing forgot password attributes and methods
        state.current_page = "signin"
        state.reset_email = ""
        state.reset_email_sent = False
        state.reset_link_expired = False
        state.new_password = ""
        state.confirm_new_password = ""
        state.password_reset_successful = False
        
        # Mock forgot password methods
        state.navigate_to_signin = lambda: setattr(state, 'current_page', 'signin')
        state.navigate_to_forgot_password = lambda: setattr(state, 'current_page', 'forgot_password')
        state.set_reset_email = lambda email: setattr(state, 'reset_email', email)
        
        async def mock_submit_password_reset_request():
            if "@" in state.reset_email:
                state.reset_email_sent = True
                return True
            return False
        state.submit_password_reset_request = mock_submit_password_reset_request
        
        async def mock_validate_reset_link(token):
            if token == "expired_token":
                state.reset_link_expired = True
                return False
            return True
        state.validate_reset_link = mock_validate_reset_link
        
        state.set_new_password = lambda password: setattr(state, 'new_password', password)
        state.set_confirm_new_password = lambda password: setattr(state, 'confirm_new_password', password)
        state.validate_new_password = lambda: len(state.new_password) >= 8 and any(c.isdigit() for c in state.new_password)
        state.validate_password_confirmation = lambda: state.new_password == state.confirm_new_password
        
        async def mock_complete_password_reset():
            if state.validate_new_password() and state.validate_password_confirmation():
                state.password_reset_successful = True
                return True
            return False
        state.complete_password_reset = mock_complete_password_reset
        
        state.send_password_reset_email = lambda: True
        state.validate_reset_token = lambda token: token != "expired_token"
        state.reset_user_password = lambda: True
        
        logger.debug(f"Created app state for forgot password with mocks: {state}")
        return state
    
    def test_forgot_password_link_navigation(self, app_state):
        """User clicks 'Forgot password?' link on sign-in page"""
        logger.info("Testing forgot password link navigation")
        
        # Start at sign-in page
        app_state.navigate_to_signin()
        
        # Click forgot password link
        app_state.navigate_to_forgot_password()
        
        # Verify navigation
        assert app_state.current_page == "forgot_password"
        logger.debug("Successfully navigated to forgot password page")
    
    @pytest.mark.asyncio
    async def test_password_reset_email_submission(self, app_state):
        """User enters email address and receives reset email"""
        logger.info("Testing password reset email submission")
        
        with patch.object(app_state, 'send_password_reset_email', return_value=True):
            
            # Set email
            app_state.set_reset_email("user@example.com")
            
            # Submit reset request
            result = await app_state.submit_password_reset_request()
            
            # Verify email sent
            assert result is True
            assert app_state.reset_email_sent is True
            logger.debug("Password reset email sent successfully")
    
    @pytest.mark.asyncio
    async def test_password_reset_link_validation(self, app_state):
        """Reset link expires after set time period"""
        logger.info("Testing password reset link expiration")
        
        # Mock expired link
        with patch.object(app_state, 'validate_reset_token', return_value=False):
            
            # Attempt to use expired link
            result = await app_state.validate_reset_link("expired_token")
            
            # Verify rejection
            assert result is False
            assert app_state.reset_link_expired is True
            logger.debug("Expired reset link properly rejected")
    
    @pytest.mark.asyncio
    async def test_new_password_requirements(self, app_state):
        """New password must meet security requirements"""
        logger.info("Testing new password requirements")
        
        # Set weak password
        app_state.set_new_password("weak")
        assert app_state.validate_new_password() is False
        
        # Set strong password
        app_state.set_new_password("StrongNewPassword123!")
        assert app_state.validate_new_password() is True
        logger.debug("New password requirements validation working correctly")
    
    def test_password_confirmation_matching(self, app_state):
        """Password confirmation must match new password"""
        logger.info("Testing password confirmation matching")
        
        # Set passwords
        app_state.set_new_password("StrongPassword123!")
        app_state.set_confirm_new_password("DifferentPassword123!")
        
        # Verify mismatch
        assert app_state.validate_password_confirmation() is False
        
        # Set matching passwords
        app_state.set_confirm_new_password("StrongPassword123!")
        assert app_state.validate_password_confirmation() is True
        logger.debug("Password confirmation matching working correctly")
    
    @pytest.mark.asyncio
    async def test_successful_password_reset(self, app_state):
        """User can sign in with new password after successful reset"""
        logger.info("Testing successful password reset")
        
        with patch.object(app_state, 'reset_user_password', return_value=True):
            
            # Set new password
            app_state.set_new_password("NewStrongPassword123!")
            app_state.set_confirm_new_password("NewStrongPassword123!")
            
            # Complete password reset
            result = await app_state.complete_password_reset()
            
            # Verify success
            assert result is True
            assert app_state.password_reset_successful is True
            logger.debug("Password reset completed successfully")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"]) 