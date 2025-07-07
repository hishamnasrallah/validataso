import reflex as rx
from ..state import AppState
from surveychat_app.components.design_system import Button, Input, Alert, Badge
import logging
logger = logging.getLogger(__name__)

def auth_page() -> rx.Component:
    """Authentication page with login and register forms"""
    logger.info("Rendering auth page")
    return rx.center(
        rx.vstack(
            rx.heading("📝 surveychat", size="9", margin_bottom="2rem"),
            rx.text("Chat to create and refine surveys in real-time", 
                   color=rx.color("gray", 11), margin_bottom="2rem"),
            
            rx.cond(
                AppState.auth_error != "",
                Alert(
                    AppState.auth_error,
                    variant="error"
                )
            ),
            
            rx.tabs.root(
                rx.tabs.list(
                    rx.tabs.trigger("Login", value="login"),
                    rx.tabs.trigger("Register", value="register"),
                ),
                rx.tabs.content(
                    login_form(),
                    value="login",
                ),
                rx.tabs.content(
                    register_form(),
                    value="register",
                ),
                default_value="login",
                width="100%",
            ),
            
            rx.divider(margin="2rem 0"),
            
            Button(
                "Continue with Google",
                on_click=lambda _: (logger.info("Google login clicked"), AppState.google_login()),
                variant="outline",
                size="3",
                width="100%",
            ),
            
            rx.divider(margin="2rem 0"),
            
            # rx.button(
            #     "🔍 DEBUG: Investigate Execution Context",
            #     on_click=AppState.debug_execution_context,
            #     variant="ghost",
            #     size="2",
            #     width="100%",
            #     color_scheme="orange",
            # ),
            
            max_width="400px",
            spacing="4",
            padding="2rem",
        ),
        height="100vh",
        background=rx.color("gray", 1),
    )

def handle_login_submit(form_data):
    """Handle login form submission"""
    logger.info(f"Login form submitted: {form_data}")
    return AppState.login(form_data)

def handle_register_submit(form_data):
    """Handle register form submission"""
    logger.info(f"Register form submitted: {form_data}")
    return AppState.register(form_data)

def login_form() -> rx.Component:
    """Login form component"""
    logger.info("Rendering login form")
    return rx.form(
        rx.vstack(
            Input(
                placeholder="Email",
                name="email",
                type="email",
                required=True,
                size="3",
            ),
            Input(
                placeholder="Password",
                name="password",
                type="password",
                required=True,
                size="3",
            ),
            Button(
                "Login",
                type="submit",
                size="3",
                width="100%",
            ),
            spacing="3",
        ),
        on_submit=handle_login_submit,
        reset_on_submit=True,
    )

def register_form() -> rx.Component:
    """Register form component"""
    logger.info("Rendering register form")
    return rx.form(
        rx.vstack(
            Input(
                placeholder="Email",
                name="email",
                type="email",
                required=True,
                size="3",
            ),
            Input(
                placeholder="Password",
                name="password",
                type="password",
                required=True,
                size="3",
            ),
            Input(
                placeholder="Confirm Password",
                name="confirm_password",
                type="password",
                required=True,
                size="3",
            ),
            Button(
                "Register",
                type="submit",
                size="3",
                width="100%",
            ),
            spacing="3",
        ),
        on_submit=handle_register_submit,
        reset_on_submit=True,
    ) 
