"""Unit tests for Avatar design system component."""

import pytest
import reflex as rx
from unittest.mock import Mock
from reflex.testing import AppHarness

# Import the component we're testing
from surveychat_app.components.design_system.avatar import Avatar


class TestAvatarComponent:
    """Test cases for the Avatar design system component."""

    def test_avatar_creation_basic(self):
        """Test basic avatar creation without errors."""
        try:
            avatar = Avatar()
            assert avatar is not None
            assert isinstance(avatar, rx.Component)
            print("✓ Basic Avatar creation works")
        except Exception as e:
            pytest.fail(f"Avatar creation failed: {e}")

    def test_avatar_with_image_url(self):
        """Test avatar with image URL."""
        try:
            avatar = Avatar(src="https://example.com/avatar.png")
            assert avatar is not None
            print("✓ Avatar with image URL works")
        except Exception as e:
            pytest.fail(f"Avatar with image URL failed: {e}")

    def test_avatar_with_fallback_text(self):
        """Test avatar with fallback text."""
        try:
            avatar = Avatar(fallback="JD")
            assert avatar is not None
            print("✓ Avatar with fallback text works")
        except Exception as e:
            pytest.fail(f"Avatar with fallback text failed: {e}")

    def test_avatar_with_both_src_and_fallback(self):
        """Test avatar with both src and fallback."""
        try:
            avatar = Avatar(
                src="https://example.com/avatar.png",
                fallback="JD"
            )
            assert avatar is not None
            print("✓ Avatar with both src and fallback works")
        except Exception as e:
            pytest.fail(f"Avatar with both src and fallback failed: {e}")

    def test_avatar_with_custom_size(self):
        """Test avatar with custom size."""
        try:
            avatar = Avatar(size="lg")
            assert avatar is not None
            print("✓ Avatar with custom size works")
        except Exception as e:
            pytest.fail(f"Avatar with custom size failed: {e}")

    def test_avatar_with_custom_style(self):
        """Test avatar with custom styling."""
        try:
            avatar = Avatar(
                style={"border": "2px solid blue", "border_radius": "50%"},
                class_name="custom-avatar"
            )
            assert avatar is not None
            print("✓ Avatar with custom style works")
        except Exception as e:
            pytest.fail(f"Avatar with custom style failed: {e}")

    def test_avatar_accessibility(self):
        """Test avatar accessibility features."""
        try:
            avatar = Avatar(
                alt="User profile picture",
                aria_label="John Doe's avatar"
            )
            assert avatar is not None
            print("✓ Avatar accessibility works")
        except Exception as e:
            pytest.fail(f"Avatar accessibility failed: {e}")

    def test_avatar_with_click_handler(self):
        """Test avatar with click event handler."""
        try:
            mock_handler = Mock()
            avatar = Avatar(on_click=mock_handler)
            assert avatar is not None
            print("✓ Avatar with click handler works")
        except Exception as e:
            pytest.fail(f"Avatar with click handler failed: {e}")

    def test_avatar_different_sizes(self):
        """Test avatar with different predefined sizes."""
        try:
            sizes = ["xs", "sm", "md", "lg", "xl"]
            for size in sizes:
                avatar = Avatar(size=size)
                assert avatar is not None
                print(f"✓ Avatar size {size} works")
        except Exception as e:
            pytest.fail(f"Avatar sizes failed: {e}")

    def test_avatar_with_empty_values(self):
        """Test avatar with empty/None values."""
        try:
            # Test with empty string
            avatar_empty = Avatar(src="", fallback="")
            assert avatar_empty is not None

            # Test with None values
            avatar_none = Avatar(src=None, fallback=None)
            assert avatar_none is not None
            
            print("✓ Avatar with empty values works")
        except Exception as e:
            pytest.fail(f"Avatar with empty values failed: {e}")

    def test_avatar_compilation(self):
        """Test that avatar can be compiled without errors."""
        try:
            # Create a simple app with different avatar configurations
            app = rx.App()
            
            @app.add_page(route="/test")
            def test_page():
                return rx.box(
                    Avatar(),
                    Avatar(src="https://example.com/avatar.png"),
                    Avatar(fallback="JD"),
                    Avatar(size="lg"),
                    Avatar(class_name="custom-avatar"),
                )
            
            # Try to compile the component
            with AppHarness(app) as harness:
                # If we can create the harness without exceptions, compilation works
                assert harness is not None
                print("✓ Avatar compilation successful")
        except Exception as e:
            pytest.fail(f"Avatar compilation failed: {e}")


if __name__ == "__main__":
    # Run individual tests for debugging
    test_instance = TestAvatarComponent()
    
    print("Running Avatar component tests...")
    try:
        test_instance.test_avatar_creation_basic()
        test_instance.test_avatar_with_image_url()
        test_instance.test_avatar_with_fallback_text()
        test_instance.test_avatar_with_both_src_and_fallback()
        test_instance.test_avatar_with_custom_size()
        test_instance.test_avatar_with_custom_style()
        test_instance.test_avatar_accessibility()
        test_instance.test_avatar_with_click_handler()
        test_instance.test_avatar_different_sizes()
        test_instance.test_avatar_with_empty_values()
        test_instance.test_avatar_compilation()
        print("\n✅ All Avatar tests passed!")
    except Exception as e:
        print(f"\n❌ Avatar test failed: {e}")
        import traceback
        traceback.print_exc() 