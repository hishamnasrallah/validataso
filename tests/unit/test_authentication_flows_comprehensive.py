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
        logger.debug(f"Created app state: {state}")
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
        logger.debug(f"Created app state for Google OAuth: {state}")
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
        logger.debug(f"Created app state for sign-up: {state}")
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
        state.current_signup_step = "email_verification"
        state.signup_email = "test@example.com"
        logger.debug(f"Created app state for email verification: {state}")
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
        state.current_signup_step = "password_setup"
        state.signup_email = "test@example.com"
        logger.debug(f"Created app state for password setup: {state}")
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
        state.current_signup_step = "workspace_creation"
        state.signup_email = "test@example.com"
        logger.debug(f"Created app state for workspace creation: {state}")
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
        logger.debug(f"Created app state for forgot password: {state}")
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