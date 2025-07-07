"""Unit tests for Badge design system component."""

import pytest
import reflex as rx
from unittest.mock import Mock
from reflex.testing import AppHarness

# Import the component we're testing
from surveychat_app.components.design_system.badge import Badge


class TestBadgeComponent:
    """Test cases for the Badge design system component."""

    def test_badge_creation_basic(self):
        """Test basic badge creation without errors."""
        try:
            badge = Badge("Test Badge")
            assert badge is not None
            assert isinstance(badge, rx.Component)
            print("✓ Basic Badge creation works")
        except Exception as e:
            pytest.fail(f"Badge creation failed: {e}")

    def test_badge_with_different_variants(self):
        """Test badge with different style variants."""
        try:
            variants = ["primary", "secondary", "success", "warning", "danger", "info"]
            for variant in variants:
                badge = Badge("Test", variant=variant)
                assert badge is not None
                print(f"✓ Badge variant {variant} works")
        except Exception as e:
            pytest.fail(f"Badge variants failed: {e}")

    def test_badge_with_different_sizes(self):
        """Test badge with different sizes."""
        try:
            sizes = ["sm", "md", "lg"]
            for size in sizes:
                badge = Badge("Test", size=size)
                assert badge is not None
                print(f"✓ Badge size {size} works")
        except Exception as e:
            pytest.fail(f"Badge sizes failed: {e}")

    def test_badge_with_custom_style(self):
        """Test badge with custom styling."""
        try:
            badge = Badge(
                "Custom Badge",
                style={"background_color": "blue", "color": "white"},
                class_name="custom-badge"
            )
            assert badge is not None
            print("✓ Badge with custom style works")
        except Exception as e:
            pytest.fail(f"Badge with custom style failed: {e}")

    def test_badge_with_icon(self):
        """Test badge with icon."""
        try:
            icon = rx.icon("star")
            badge = Badge("Starred", icon=icon)
            assert badge is not None
            print("✓ Badge with icon works")
        except Exception as e:
            pytest.fail(f"Badge with icon failed: {e}")

    def test_badge_with_click_handler(self):
        """Test badge with click event handler."""
        try:
            mock_handler = Mock()
            badge = Badge("Clickable", on_click=mock_handler)
            assert badge is not None
            print("✓ Badge with click handler works")
        except Exception as e:
            pytest.fail(f"Badge with click handler failed: {e}")

    def test_badge_with_empty_text(self):
        """Test badge with empty text."""
        try:
            badge = Badge("")
            assert badge is not None
            print("✓ Badge with empty text works")
        except Exception as e:
            pytest.fail(f"Badge with empty text failed: {e}")

    def test_badge_with_long_text(self):
        """Test badge with long text."""
        try:
            long_text = "This is a very long badge text that should be handled properly"
            badge = Badge(long_text)
            assert badge is not None
            print("✓ Badge with long text works")
        except Exception as e:
            pytest.fail(f"Badge with long text failed: {e}")

    def test_badge_rounded_variants(self):
        """Test badge with rounded variants."""
        try:
            badge_rounded = Badge("Rounded", rounded=True)
            badge_not_rounded = Badge("Not Rounded", rounded=False)
            assert badge_rounded is not None
            assert badge_not_rounded is not None
            print("✓ Badge rounded variants work")
        except Exception as e:
            pytest.fail(f"Badge rounded variants failed: {e}")

    def test_badge_with_number_content(self):
        """Test badge with numeric content."""
        try:
            badge = Badge("42")
            assert badge is not None
            print("✓ Badge with number content works")
        except Exception as e:
            pytest.fail(f"Badge with number content failed: {e}")

    def test_badge_accessibility(self):
        """Test badge accessibility features."""
        try:
            badge = Badge(
                "Accessible Badge",
                aria_label="Status indicator",
                role="status"
            )
            assert badge is not None
            print("✓ Badge accessibility works")
        except Exception as e:
            pytest.fail(f"Badge accessibility failed: {e}")

    def test_badge_compilation(self):
        """Test that badge can be compiled without errors."""
        try:
            # Create a simple app with different badge configurations
            app = rx.App()
            
            @app.add_page(route="/test")
            def test_page():
                return rx.box(
                    Badge("Default"),
                    Badge("Primary", variant="primary"),
                    Badge("Large", size="lg"),
                    Badge("With Icon", icon=rx.icon("star")),
                    Badge("Custom", class_name="custom-badge"),
                )
            
            # Try to compile the component
            with AppHarness(app) as harness:
                # If we can create the harness without exceptions, compilation works
                assert harness is not None
                print("✓ Badge compilation successful")
        except Exception as e:
            pytest.fail(f"Badge compilation failed: {e}")


if __name__ == "__main__":
    # Run individual tests for debugging
    test_instance = TestBadgeComponent()
    
    print("Running Badge component tests...")
    try:
        test_instance.test_badge_creation_basic()
        test_instance.test_badge_with_different_variants()
        test_instance.test_badge_with_different_sizes()
        test_instance.test_badge_with_custom_style()
        test_instance.test_badge_with_icon()
        test_instance.test_badge_with_click_handler()
        test_instance.test_badge_with_empty_text()
        test_instance.test_badge_with_long_text()
        test_instance.test_badge_rounded_variants()
        test_instance.test_badge_with_number_content()
        test_instance.test_badge_accessibility()
        test_instance.test_badge_compilation()
        print("\n✅ All Badge tests passed!")
    except Exception as e:
        print(f"\n❌ Badge test failed: {e}")
        import traceback
        traceback.print_exc() 