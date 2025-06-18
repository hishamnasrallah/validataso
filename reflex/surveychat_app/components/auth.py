import reflex as rx
from ..state import AppState

def auth_page() -> rx.Component:
    """Authentication page with login and register forms"""
    return rx.center(
        rx.vstack(
            rx.heading("📝 surveychat", size="9", margin_bottom="2rem"),
            rx.text("Chat to create and refine surveys in real-time", 
                   color=rx.color("gray", 11), margin_bottom="2rem"),
            
            rx.cond(
                AppState.auth_error != "",
                rx.callout(
                    AppState.auth_error,
                    icon="triangle_alert",
                    color_scheme="red",
                    margin_bottom="1rem"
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
            
            rx.button(
                "Continue with Google",
                on_click=AppState.google_login,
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

def login_form() -> rx.Component:
    """Login form component"""
    return rx.form(
        rx.vstack(
            rx.input(
                placeholder="Email",
                name="email",
                type="email",
                required=True,
                size="3",
            ),
            rx.input(
                placeholder="Password",
                name="password",
                type="password",
                required=True,
                size="3",
            ),
            rx.button(
                "Login",
                type="submit",
                size="3",
                width="100%",
            ),
            spacing="3",
        ),
        on_submit=AppState.login,
        reset_on_submit=True,
    )

def register_form() -> rx.Component:
    """Register form component"""
    return rx.form(
        rx.vstack(
            rx.input(
                placeholder="Email",
                name="email",
                type="email",
                required=True,
                size="3",
            ),
            rx.input(
                placeholder="Password",
                name="password",
                type="password",
                required=True,
                size="3",
            ),
            rx.input(
                placeholder="Confirm Password",
                name="confirm_password",
                type="password",
                required=True,
                size="3",
            ),
            rx.button(
                "Register",
                type="submit",
                size="3",
                width="100%",
            ),
            spacing="3",
        ),
        on_submit=AppState.register,
        reset_on_submit=True,
    ) 
