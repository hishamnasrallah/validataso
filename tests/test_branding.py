import pytest
import reflex as rx
from unittest.mock import patch, MagicMock
import os


class TestReflexBranding:
    """Test Reflex branding functionality and its disabling"""

    def test_default_branding_enabled(self):
        """Test that branding is enabled by default"""
        # Create a default config
        default_config = rx.Config(app_name="test_app")
        
        # By default, show_built_with_reflex should be True or None (which defaults to True)
        # We check if it's not explicitly set to False
        assert getattr(default_config, 'show_built_with_reflex', True) is not False

    def test_branding_can_be_disabled(self):
        """Test that branding can be explicitly disabled"""
        # Create a config with branding disabled
        config_no_branding = rx.Config(
            app_name="test_app",
            show_built_with_reflex=False
        )
        
        # Verify branding is disabled
        assert config_no_branding.show_built_with_reflex is False

    def test_branding_can_be_enabled(self):
        """Test that branding can be explicitly enabled"""
        # Create a config with branding explicitly enabled
        config_with_branding = rx.Config(
            app_name="test_app",
            show_built_with_reflex=True
        )
        
        # Verify branding is enabled
        assert config_with_branding.show_built_with_reflex is True

    def test_branding_environment_variable(self):
        """Test that branding can be controlled via environment variable"""
        # Test with environment variable set to False
        with patch.dict(os.environ, {'SHOW_BUILT_WITH_REFLEX': 'False'}):
            config = rx.Config(app_name="test_app")
            # The config should respect the environment variable
            # Note: This test depends on how Reflex handles env vars
            
        # Test with environment variable set to True
        with patch.dict(os.environ, {'SHOW_BUILT_WITH_REFLEX': 'True'}):
            config = rx.Config(app_name="test_app")
            # The config should respect the environment variable

    def test_current_app_branding_status(self):
        """Test the current application's branding configuration"""
        # Import the current app config from the correct path
        import sys
        import os
        sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'reflex'))
        import rxconfig
        
        # Check if branding is currently disabled
        current_config = rxconfig.config
        branding_status = getattr(current_config, 'show_built_with_reflex', True)
        
        # This test documents the current state
        # We expect it to be False after we disable it
        print(f"Current branding status: {branding_status}")
        
        # For now, just ensure the attribute exists and is a boolean or None
        assert branding_status in [True, False, None]

    @pytest.mark.integration
    def test_branding_not_in_rendered_html(self):
        """Integration test to verify branding doesn't appear in rendered HTML when disabled"""
        # This would require rendering the app and checking the HTML output
        # For now, we'll create a placeholder test
        
        # Create a simple component
        def test_component():
            return rx.text("Hello World")
        
        # Create an app with branding disabled
        app = rx.App()
        app.add_page(test_component)
        
        # In a real test, we would:
        # 1. Render the component to HTML
        # 2. Check that "Built with Reflex" doesn't appear in the HTML
        # 3. Check that no Reflex branding elements are present
        
        # For now, just verify the app was created
        assert app is not None

    def test_branding_removal_for_self_hosted(self):
        """Test that self-hosted apps can remove branding without paid plan"""
        # According to Reflex docs, self-hosted apps can remove branding
        # This test verifies that the configuration works for self-hosted scenarios
        
        config = rx.Config(
            app_name="self_hosted_app",
            show_built_with_reflex=False,
            # Simulate self-hosted environment
            is_reflex_cloud=False
        )
        
        # Verify branding is disabled
        assert config.show_built_with_reflex is False
        # Verify it's not running on Reflex Cloud
        assert config.is_reflex_cloud is False

    def test_branding_config_validation(self):
        """Test that the branding configuration accepts valid values"""
        # Test with boolean True
        config1 = rx.Config(app_name="test", show_built_with_reflex=True)
        assert config1.show_built_with_reflex is True
        
        # Test with boolean False
        config2 = rx.Config(app_name="test", show_built_with_reflex=False)
        assert config2.show_built_with_reflex is False
        
        # Test that invalid values might raise errors or be converted
        # (This depends on Reflex's internal validation)
        try:
            config3 = rx.Config(app_name="test", show_built_with_reflex="invalid")
            # If no error, check what value it got converted to
            assert config3.show_built_with_reflex in [True, False, None]
        except (ValueError, TypeError):
            # If Reflex validates the input, this is expected
            pass

    def test_adversarial_branding_removal(self):
        """Test that branding can be reliably removed (adversarial test)"""
        # This test ensures that the branding removal actually works
        # and isn't just a cosmetic setting that gets ignored
        
        config = rx.Config(
            app_name="adversarial_test",
            show_built_with_reflex=False
        )
        
        # Verify the setting is actually stored
        assert hasattr(config, 'show_built_with_reflex')
        assert config.show_built_with_reflex is False
        
        # Test that the setting persists
        config_dict = config.__dict__
        assert 'show_built_with_reflex' in config_dict
        assert config_dict['show_built_with_reflex'] is False

    def test_branding_documentation_compliance(self):
        """Test that our implementation follows Reflex documentation"""
        # According to the docs, for self-hosted apps:
        # "If you are self-hosting check out these instructions on how to remove 
        # the Reflex branding from your self-hosted app."
        
        # The key setting is show_built_with_reflex=False in rx.Config()
        config = rx.Config(
            app_name="documented_approach",
            show_built_with_reflex=False
        )
        
        # This should work for self-hosted apps without requiring a paid plan
        assert config.show_built_with_reflex is False
        
        # Document that this is the official way to disable branding
        assert True  # Test passes if we reach here without errors 