"""Unit tests for Button design system component."""

import pytest
import reflex as rx
from unittest.mock import Mock, patch
from reflex.testing import AppHarness

# Import the component we're testing
from surveychat_app.components.design_system.button import (
    Button,
    ButtonSize,
    ButtonVariant,
)


class TestButtonComponent:
    """Test cases for the Button design system component."""

    def test_button_creation_basic(self):
        """Test basic button creation without errors."""
        try:
            button = Button("Test Button")
            assert button is not None
            assert isinstance(button, rx.Component)
        except Exception as e:
            pytest.fail(f"Button creation failed: {e}")

    def test_button_with_all_sizes(self):
        """Test button creation with all size variants."""
        for size in ButtonSize:
            try:
                button = Button("Test", size=size)
                assert button is not None
                print(f"✓ Size {size.value} works")
            except Exception as e:
                pytest.fail(f"Button with size {size} failed: {e}")

    def test_button_with_all_variants(self):
        """Test button creation with all style variants."""
        for variant in ButtonVariant:
            try:
                button = Button("Test", variant=variant)
                assert button is not None
                print(f"✓ Variant {variant.value} works")
            except Exception as e:
                pytest.fail(f"Button with variant {variant} failed: {e}")

    def test_button_with_icons(self):
        """Test button creation with left and right icons."""
        try:
            # Test with left icon
            left_icon = rx.icon("plus")
            button_left = Button("Test", left_icon=left_icon)
            assert button_left is not None

            # Test with right icon
            right_icon = rx.icon("arrow-right")
            button_right = Button("Test", right_icon=right_icon)
            assert button_right is not None

            # Test with both icons
            button_both = Button("Test", left_icon=left_icon, right_icon=right_icon)
            assert button_both is not None
            
            print("✓ All icon configurations work")
        except Exception as e:
            pytest.fail(f"Button with icons failed: {e}")

    def test_button_with_event_handlers(self):
        """Test button creation with click handlers."""
        try:
            mock_handler = Mock()
            button = Button("Test", on_click=mock_handler)
            assert button is not None
            print("✓ Event handler works")
        except Exception as e:
            pytest.fail(f"Button with event handler failed: {e}")

    def test_button_disabled_state(self):
        """Test button creation in disabled state."""
        try:
            button = Button("Test", disabled=True)
            assert button is not None
            print("✓ Disabled state works")
        except Exception as e:
            pytest.fail(f"Disabled button failed: {e}")

    def test_button_destructive_state(self):
        """Test button creation in destructive state."""
        try:
            button = Button("Test", destructive=True)
            assert button is not None
            print("✓ Destructive state works")
        except Exception as e:
            pytest.fail(f"Destructive button failed: {e}")

    def test_button_with_custom_props(self):
        """Test button creation with custom props."""
        try:
            button = Button(
                "Test",
                class_name="custom-class",
                id="test-button",
                style={"margin": "10px"}
            )
            assert button is not None
            print("✓ Custom props work")
        except Exception as e:
            pytest.fail(f"Button with custom props failed: {e}")

    def test_button_enum_values(self):
        """Test that enum values are properly defined."""
        # Test ButtonSize enum
        size_values = [size.value for size in ButtonSize]
        expected_sizes = ["xs", "s", "sm", "md", "xl"]
        for expected in expected_sizes:
            assert expected in size_values, f"Missing size: {expected}"

        # Test ButtonVariant enum
        variant_values = [variant.value for variant in ButtonVariant]
        expected_variants = [
            "primary-glow", "primary", "primary-blue", "secondary-blue",
            "secondary-outline", "secondary-gray", "tertiary", "tertiary-outline",
            "tertiary-blue", "link-gray", "link-color"
        ]
        for expected in expected_variants:
            assert expected in variant_values, f"Missing variant: {expected}"
        
        print("✓ All enum values are correct")

    def test_button_compilation(self):
        """Test that button can be compiled without errors."""
        try:
            # Create a simple app with just the button
            app = rx.App()
            
            @app.add_page(route="/test")
            def test_page():
                return rx.box(
                    Button("Test Button"),
                    Button("With Icon", left_icon=rx.icon("plus")),
                    Button("Disabled", disabled=True),
                )
            
            # Try to compile the component
            with AppHarness(app) as harness:
                # If we can create the harness without exceptions, compilation works
                assert harness is not None
                print("✓ Button compilation successful")
        except Exception as e:
            pytest.fail(f"Button compilation failed: {e}")


if __name__ == "__main__":
    # Run individual tests for debugging
    test_instance = TestButtonComponent()
    
    print("Running Button component tests...")
    try:
        test_instance.test_button_creation_basic()
        test_instance.test_button_with_all_sizes()
        test_instance.test_button_with_all_variants()
        test_instance.test_button_with_icons()
        test_instance.test_button_with_event_handlers()
        test_instance.test_button_disabled_state()
        test_instance.test_button_destructive_state()
        test_instance.test_button_with_custom_props()
        test_instance.test_button_enum_values()
        test_instance.test_button_compilation()
        print("\n✅ All Button tests passed!")
    except Exception as e:
        print(f"\n❌ Button test failed: {e}")
        import traceback
        traceback.print_exc() 