import pytest
import sys
from pathlib import Path
from unittest.mock import Mock, patch, MagicMock
import logging

# Add the reflex directory to the path before importing Validata_app modules
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "reflex"))

from Validata_app.components.design_system.input import Input
from Validata_app.components.design_system.button import Button
from Validata_app.components.design_system.modal import Modal
from Validata_app.components.design_system.alert import Alert
from Validata_app.components.design_system.badge import Badge
from Validata_app.components.design_system.loading import Loading
from Validata_app.components.design_system.toast import Toast
from Validata_app.state.app_state import AppState

# Configure logging for tests
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

class TestAuthenticationInputComponents:
    """Test authentication input components use design system components"""
    
    @pytest.fixture
    def app_state(self):
        """Create fresh app state for each test"""
        state = AppState()
        logger.debug(f"Created app state for input components: {state}")
        return state
    
    def test_email_input_component(self, app_state):
        """Email input uses design system Input component"""
        logger.info("Testing email input component")
        
        # Create email input component
        email_input = Input(
            placeholder="Enter your email",
            type="email",
            value=app_state.signin_email,
            on_change=app_state.set_signin_email,
            error_state=app_state.email_validation_error != "",
            error_message=app_state.email_validation_error
        )
        
        # Verify component properties
        assert email_input.placeholder == "Enter your email"
        assert email_input.type == "email"
        assert email_input.on_change == app_state.set_signin_email
        logger.debug("Email input component properly configured")
    
    def test_password_input_component(self, app_state):
        """Password input uses design system Input component with visibility toggle"""
        logger.info("Testing password input component")
        
        # Create password input component
        password_input = Input(
            placeholder="Enter your password",
            type="password" if app_state.password_masked else "text",
            value=app_state.signin_password,
            on_change=app_state.set_signin_password,
            show_password_toggle=True,
            on_toggle_visibility=app_state.toggle_password_visibility,
            error_state=app_state.password_validation_error != "",
            error_message=app_state.password_validation_error
        )
        
        # Verify component properties
        assert password_input.placeholder == "Enter your password"
        assert password_input.type == "password"
        assert password_input.show_password_toggle is True
        assert password_input.on_toggle_visibility == app_state.toggle_password_visibility
        logger.debug("Password input component properly configured")
    
    def test_verification_code_input_component(self, app_state):
        """Verification code input uses design system Input component with numeric validation"""
        logger.info("Testing verification code input component")
        
        # Create verification code input component
        verification_input = Input(
            placeholder="Enter 6-digit code",
            type="text",
            value=app_state.verification_code,
            on_change=app_state.set_verification_code,
            max_length=6,
            pattern="[0-9]*",
            inputmode="numeric",
            error_state=app_state.verification_error_state,
            error_message=app_state.verification_error_message
        )
        
        # Verify component properties
        assert verification_input.placeholder == "Enter 6-digit code"
        assert verification_input.max_length == 6
        assert verification_input.pattern == "[0-9]*"
        assert verification_input.inputmode == "numeric"
        logger.debug("Verification code input component properly configured")
    
    def test_workspace_name_input_component(self, app_state):
        """Workspace name input uses design system Input component"""
        logger.info("Testing workspace name input component")
        
        # Create workspace name input component
        workspace_input = Input(
            placeholder="e.g. Marketing Team, Validata.so, Design Hub",
            type="text",
            value=app_state.workspace_name,
            on_change=app_state.set_workspace_name,
            required=True
        )
        
        # Verify component properties
        assert workspace_input.placeholder == "e.g. Marketing Team, Validata.so, Design Hub"
        assert workspace_input.type == "text"
        assert workspace_input.required is True
        logger.debug("Workspace name input component properly configured")


class TestAuthenticationButtonComponents:
    """Test authentication button components use design system components"""
    
    @pytest.fixture
    def app_state(self):
        """Create fresh app state for each test"""
        state = AppState()
        logger.debug(f"Created app state for button components: {state}")
        return state
    
    def test_signin_button_component(self, app_state):
        """Sign-in button uses design system Button component"""
        logger.info("Testing sign-in button component")
        
        # Create sign-in button component
        signin_button = Button(
            text="Log in",
            variant="primary",
            size="large",
            on_click=app_state.submit_signin_form,
            disabled=not app_state.signin_form_valid,
            loading=app_state.signin_loading
        )
        
        # Verify component properties
        assert signin_button.text == "Log in"
        assert signin_button.variant == "primary"
        assert signin_button.size == "large"
        assert signin_button.on_click == app_state.submit_signin_form
        logger.debug("Sign-in button component properly configured")
    
    def test_google_oauth_button_component(self, app_state):
        """Google OAuth button uses design system Button component"""
        logger.info("Testing Google OAuth button component")
        
        # Create Google OAuth button component
        google_button = Button(
            text="Sign in with Google",
            variant="outline",
            size="large",
            icon="google",
            on_click=app_state.initiate_google_oauth,
            disabled=not app_state.google_oauth_enabled
        )
        
        # Verify component properties
        assert google_button.text == "Sign in with Google"
        assert google_button.variant == "outline"
        assert google_button.icon == "google"
        assert google_button.on_click == app_state.initiate_google_oauth
        logger.debug("Google OAuth button component properly configured")
    
    def test_continue_with_email_button_component(self, app_state):
        """Continue with email button uses design system Button component"""
        logger.info("Testing continue with email button component")
        
        # Create continue with email button component
        continue_button = Button(
            text="Continue with Email",
            variant="primary",
            size="large",
            on_click=app_state.continue_with_email,
            disabled=not app_state.validate_signup_email()
        )
        
        # Verify component properties
        assert continue_button.text == "Continue with Email"
        assert continue_button.variant == "primary"
        assert continue_button.size == "large"
        assert continue_button.on_click == app_state.continue_with_email
        logger.debug("Continue with email button component properly configured")
    
    def test_resend_code_button_component(self, app_state):
        """Resend code button uses design system Button component"""
        logger.info("Testing resend code button component")
        
        # Create resend code button component
        resend_button = Button(
            text="Click here to receive a new code",
            variant="link",
            size="small",
            on_click=app_state.resend_verification_code,
            disabled=app_state.resend_cooldown_active
        )
        
        # Verify component properties
        assert resend_button.text == "Click here to receive a new code"
        assert resend_button.variant == "link"
        assert resend_button.size == "small"
        assert resend_button.on_click == app_state.resend_verification_code
        logger.debug("Resend code button component properly configured")
    
    def test_workspace_continue_button_component(self, app_state):
        """Workspace continue button uses design system Button component"""
        logger.info("Testing workspace continue button component")
        
        # Create workspace continue button component
        workspace_button = Button(
            text="Continue",
            variant="primary",
            size="large",
            on_click=app_state.complete_workspace_creation,
            disabled=not app_state.workspace_continue_enabled
        )
        
        # Verify component properties
        assert workspace_button.text == "Continue"
        assert workspace_button.variant == "primary"
        assert workspace_button.size == "large"
        assert workspace_button.on_click == app_state.complete_workspace_creation
        logger.debug("Workspace continue button component properly configured")


class TestAuthenticationAlertComponents:
    """Test authentication alert components use design system components"""
    
    @pytest.fixture
    def app_state(self):
        """Create fresh app state for each test"""
        state = AppState()
        logger.debug(f"Created app state for alert components: {state}")
        return state
    
    def test_signin_error_alert_component(self, app_state):
        """Sign-in error alert uses design system Alert component"""
        logger.info("Testing sign-in error alert component")
        
        # Set error state
        app_state.signin_error_message = "Invalid credentials"
        
        # Create error alert component
        error_alert = Alert(
            title="Sign-in Error",
            message=app_state.signin_error_message,
            variant="error",
            dismissible=True,
            on_dismiss=app_state.clear_signin_error
        )
        
        # Verify component properties
        assert error_alert.title == "Sign-in Error"
        assert error_alert.message == "Invalid credentials"
        assert error_alert.variant == "error"
        assert error_alert.dismissible is True
        assert error_alert.on_dismiss == app_state.clear_signin_error
        logger.debug("Sign-in error alert component properly configured")
    
    def test_verification_success_alert_component(self, app_state):
        """Verification success alert uses design system Alert component"""
        logger.info("Testing verification success alert component")
        
        # Set success state
        app_state.verification_success_state = True
        
        # Create success alert component
        success_alert = Alert(
            title="Email Verified",
            message="Your email has been successfully verified!",
            variant="success",
            icon="check",
            auto_dismiss=True,
            auto_dismiss_delay=3000
        )
        
        # Verify component properties
        assert success_alert.title == "Email Verified"
        assert success_alert.message == "Your email has been successfully verified!"
        assert success_alert.variant == "success"
        assert success_alert.icon == "check"
        assert success_alert.auto_dismiss is True
        assert success_alert.auto_dismiss_delay == 3000
        logger.debug("Verification success alert component properly configured")
    
    def test_password_requirements_alert_component(self, app_state):
        """Password requirements alert uses design system Alert component"""
        logger.info("Testing password requirements alert component")
        
        # Create password requirements alert component
        requirements_alert = Alert(
            "Password must be at least 8 characters long and include at least one number or symbol",
            title="Password Requirements",
            variant="info",
            icon="info",
            dismissible=False
        )
        
        # Verify component properties
        assert requirements_alert.title == "Password Requirements"
        assert requirements_alert.variant == "info"
        assert requirements_alert.icon == "info"
        assert requirements_alert.dismissible is False
        logger.debug("Password requirements alert component properly configured")


class TestAuthenticationModalComponents:
    """Test authentication modal components use design system components"""
    
    @pytest.fixture
    def app_state(self):
        """Create fresh app state for each test"""
        state = AppState()
        logger.debug(f"Created app state for modal components: {state}")
        return state
    
    def test_signup_modal_component(self, app_state):
        """Sign-up modal uses design system Modal component"""
        logger.info("Testing sign-up modal component")
        
        # Create sign-up modal component
        signup_modal = Modal(
            title="Create your free account",
            open=app_state.show_signup_modal,
            on_close=app_state.close_signup_modal,
            size="medium",
            closable=True
        )
        
        # Verify component properties
        assert signup_modal.title == "Create your free account"
        assert signup_modal.on_close == app_state.close_signup_modal
        assert signup_modal.size == "medium"
        assert signup_modal.closable is True
        logger.debug("Sign-up modal component properly configured")
    
    def test_verification_modal_component(self, app_state):
        """Email verification modal uses design system Modal component"""
        logger.info("Testing verification modal component")
        
        # Create verification modal component
        verification_modal = Modal(
            title="Email Verification",
            open=app_state.show_verification_modal,
            on_close=app_state.close_verification_modal,
            size="small",
            closable=False,
            persistent=True
        )
        
        # Verify component properties
        assert verification_modal.title == "Email Verification"
        assert verification_modal.on_close == app_state.close_verification_modal
        assert verification_modal.size == "small"
        assert verification_modal.closable is False
        assert verification_modal.persistent is True
        logger.debug("Verification modal component properly configured")
    
    def test_password_reset_modal_component(self, app_state):
        """Password reset modal uses design system Modal component"""
        logger.info("Testing password reset modal component")
        
        # Create password reset modal component
        reset_modal = Modal(
            title="Reset Password",
            open=app_state.show_password_reset_modal,
            on_close=app_state.close_password_reset_modal,
            size="medium",
            closable=True
        )
        
        # Verify component properties
        assert reset_modal.title == "Reset Password"
        assert reset_modal.on_close == app_state.close_password_reset_modal
        assert reset_modal.size == "medium"
        assert reset_modal.closable is True
        logger.debug("Password reset modal component properly configured")


class TestAuthenticationLoadingComponents:
    """Test authentication loading components use design system components"""
    
    @pytest.fixture
    def app_state(self):
        """Create fresh app state for each test"""
        state = AppState()
        logger.debug(f"Created app state for loading components: {state}")
        return state
    
    def test_signin_loading_component(self, app_state):
        """Sign-in loading uses design system Loading component"""
        logger.info("Testing sign-in loading component")
        
        # Set loading state
        app_state.signin_loading = True
        
        # Create loading component
        signin_loading = Loading(
            show=app_state.signin_loading,
            text="Signing in...",
            size="small",
            variant="spinner"
        )
        
        # Verify component properties
        assert signin_loading.show is True
        assert signin_loading.text == "Signing in..."
        assert signin_loading.size == "small"
        assert signin_loading.variant == "spinner"
        logger.debug("Sign-in loading component properly configured")
    
    def test_verification_loading_component(self, app_state):
        """Email verification loading uses design system Loading component"""
        logger.info("Testing verification loading component")
        
        # Set loading state
        app_state.verification_loading = True
        
        # Create verification loading component
        verification_loading = Loading(
            show=app_state.verification_loading,
            text="Verifying code...",
            size="small",
            variant="dots"
        )
        
        # Verify component properties
        assert verification_loading.show is True
        assert verification_loading.text == "Verifying code..."
        assert verification_loading.size == "small"
        assert verification_loading.variant == "dots"
        logger.debug("Verification loading component properly configured")
    
    def test_workspace_creation_loading_component(self, app_state):
        """Workspace creation loading uses design system Loading component"""
        logger.info("Testing workspace creation loading component")
        
        # Set loading state
        app_state.workspace_creation_loading = True
        
        # Create workspace creation loading component
        workspace_loading = Loading(
            show=app_state.workspace_creation_loading,
            text="Creating workspace...",
            size="medium",
            variant="spinner"
        )
        
        # Verify component properties
        assert workspace_loading.show is True
        assert workspace_loading.text == "Creating workspace..."
        assert workspace_loading.size == "medium"
        assert workspace_loading.variant == "spinner"
        logger.debug("Workspace creation loading component properly configured")


class TestAuthenticationToastComponents:
    """Test authentication toast components use design system components"""
    
    @pytest.fixture
    def app_state(self):
        """Create fresh app state for each test"""
        state = AppState()
        logger.debug(f"Created app state for toast components: {state}")
        return state
    
    def test_success_toast_component(self, app_state):
        """Success toast uses design system Toast component"""
        logger.info("Testing success toast component")
        
        # Create success toast component
        success_toast = Toast(
            title="Account created successfully!",
            variant="success",
            duration=4000,
            position="top-right",
            dismissible=True,
            on_dismiss=app_state.clear_success_toast
        )
        
        # Verify component properties
        assert success_toast.title == "Account created successfully!"
        assert success_toast.variant == "success"
        assert success_toast.duration == 4000
        assert success_toast.position == "top-right"
        assert success_toast.dismissible is True
        assert success_toast.on_dismiss == app_state.clear_success_toast
        logger.debug("Success toast component properly configured")
    
    def test_error_toast_component(self, app_state):
        """Error toast uses design system Toast component"""
        logger.info("Testing error toast component")
        
        # Create error toast component
        error_toast = Toast(
            title="Failed to create account. Please try again.",
            variant="error",
            duration=5000,
            position="top-right",
            dismissible=True,
            on_dismiss=app_state.clear_error_toast
        )
        
        # Verify component properties
        assert error_toast.title == "Failed to create account. Please try again."
        assert error_toast.variant == "error"
        assert error_toast.duration == 5000
        assert error_toast.position == "top-right"
        assert error_toast.dismissible is True
        assert error_toast.on_dismiss == app_state.clear_error_toast
        logger.debug("Error toast component properly configured")
    
    def test_info_toast_component(self, app_state):
        """Info toast uses design system Toast component"""
        logger.info("Testing info toast component")
        
        # Create info toast component
        info_toast = Toast(
            title="Verification code sent to your email",
            variant="info",
            duration=3000,
            position="top-center",
            dismissible=False
        )
        
        # Verify component properties
        assert info_toast.title == "Verification code sent to your email"
        assert info_toast.variant == "info"
        assert info_toast.duration == 3000
        assert info_toast.position == "top-center"
        assert info_toast.dismissible is False
        logger.debug("Info toast component properly configured")


class TestAuthenticationBadgeComponents:
    """Test authentication badge components use design system components"""
    
    @pytest.fixture
    def app_state(self):
        """Create fresh app state for each test"""
        state = AppState()
        logger.debug(f"Created app state for badge components: {state}")
        return state
    
    def test_verification_status_badge_component(self, app_state):
        """Verification status badge uses design system Badge component"""
        logger.info("Testing verification status badge component")
        
        # Create verification status badge component
        verification_badge = Badge(
            text="Verified" if app_state.email_verified else "Unverified",
            variant="success" if app_state.email_verified else "warning",
            size="small",
            icon="check" if app_state.email_verified else "warning"
        )
        
        # Verify component properties
        assert verification_badge.text == "Unverified"  # Default state
        assert verification_badge.variant == "warning"
        assert verification_badge.size == "small"
        assert verification_badge.icon == "warning"
        logger.debug("Verification status badge component properly configured")
    
    def test_password_strength_badge_component(self, app_state):
        """Password strength badge uses design system Badge component"""
        logger.info("Testing password strength badge component")
        
        # Set password to calculate strength
        app_state.set_signup_password("StrongPassword123!")
        strength = app_state.calculate_password_strength()
        
        # Create password strength badge component
        strength_badge = Badge(
            text=f"Password Strength: {strength}",
            variant="success" if strength == "Strong" else "warning",
            size="small"
        )
        
        # Verify component properties
        assert "Password Strength:" in strength_badge.text
        assert strength_badge.size == "small"
        logger.debug("Password strength badge component properly configured")


class TestAuthenticationComponentIntegration:
    """Test integration of authentication components with design system"""
    
    @pytest.fixture
    def app_state(self):
        """Create fresh app state for each test"""
        state = AppState()
        logger.debug(f"Created app state for component integration: {state}")
        return state
    
    def test_signin_form_component_integration(self, app_state):
        """Sign-in form integrates all design system components properly"""
        logger.info("Testing sign-in form component integration")
        
        # Create complete sign-in form with design system components
        signin_form_components = {
            "email_input": Input(
                placeholder="Enter your email",
                type="email",
                value=app_state.signin_email,
                on_change=app_state.set_signin_email,
                error_state=app_state.email_validation_error != "",
                error_message=app_state.email_validation_error
            ),
            "password_input": Input(
                placeholder="Enter your password",
                type="password" if app_state.password_masked else "text",
                value=app_state.signin_password,
                on_change=app_state.set_signin_password,
                show_password_toggle=True,
                on_toggle_visibility=app_state.toggle_password_visibility
            ),
            "signin_button": Button(
                text="Log in",
                variant="primary",
                size="large",
                on_click=app_state.submit_signin_form,
                disabled=not app_state.signin_form_valid,
                loading=app_state.signin_loading
            ),
            "google_button": Button(
                text="Sign in with Google",
                variant="outline",
                size="large",
                icon="google",
                on_click=app_state.initiate_google_oauth
            )
        }
        
        # Verify all components are properly configured
        assert len(signin_form_components) == 4
        assert signin_form_components["email_input"].type == "email"
        assert signin_form_components["password_input"].show_password_toggle is True
        assert signin_form_components["signin_button"].variant == "primary"
        assert signin_form_components["google_button"].icon == "google"
        logger.debug("Sign-in form component integration successful")
    
    def test_signup_form_component_integration(self, app_state):
        """Sign-up form integrates all design system components properly"""
        logger.info("Testing sign-up form component integration")
        
        # Create complete sign-up form with design system components
        signup_form_components = {
            "email_input": Input(
                placeholder="Enter your email",
                type="email",
                value=app_state.signup_email,
                on_change=app_state.set_signup_email,
                error_state=app_state.signup_email_error != "",
                error_message=app_state.signup_email_error
            ),
            "continue_button": Button(
                text="Continue with Email",
                variant="primary",
                size="large",
                on_click=app_state.continue_with_email,
                disabled=not app_state.validate_signup_email()
            ),
            "google_button": Button(
                text="Sign in with Google",
                variant="outline",
                size="large",
                icon="google",
                on_click=app_state.initiate_google_oauth
            ),
            "modal": Modal(
                title="Create your free account",
                open=app_state.show_signup_modal,
                on_close=app_state.close_signup_modal,
                size="medium",
                closable=True
            )
        }
        
        # Verify all components are properly configured
        assert len(signup_form_components) == 4
        assert signup_form_components["email_input"].type == "email"
        assert signup_form_components["continue_button"].variant == "primary"
        assert signup_form_components["google_button"].icon == "google"
        assert signup_form_components["modal"].title == "Create your free account"
        logger.debug("Sign-up form component integration successful")
    
    def test_verification_form_component_integration(self, app_state):
        """Email verification form integrates all design system components properly"""
        logger.info("Testing verification form component integration")
        
        # Create complete verification form with design system components
        verification_form_components = {
            "code_input": Input(
                placeholder="Enter 6-digit code",
                type="text",
                value=app_state.verification_code,
                on_change=app_state.set_verification_code,
                max_length=6,
                pattern="[0-9]*",
                inputmode="numeric",
                error_state=app_state.verification_error_state
            ),
            "resend_button": Button(
                text="Click here to receive a new code",
                variant="link",
                size="small",
                on_click=app_state.resend_verification_code,
                disabled=app_state.resend_cooldown_active
            ),
            "success_alert": Alert(
                title="Email Verified",
                message="Your email has been successfully verified!",
                variant="success",
                icon="check",
                auto_dismiss=True
            ),
            "loading": Loading(
                show=app_state.verification_loading,
                text="Verifying code...",
                size="small",
                variant="dots"
            )
        }
        
        # Verify all components are properly configured
        assert len(verification_form_components) == 4
        assert verification_form_components["code_input"].max_length == 6
        assert verification_form_components["resend_button"].variant == "link"
        assert verification_form_components["success_alert"].variant == "success"
        assert verification_form_components["loading"].variant == "dots"
        logger.debug("Verification form component integration successful")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"]) 