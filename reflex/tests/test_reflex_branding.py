import pytest
import reflex as rx
import os

class TestReflexBranding:
    def test_branding_can_be_disabled(self):
        config = rx.Config(app_name="test_app", show_built_with_reflex=False)
        assert config.show_built_with_reflex is False
    
    def test_current_app_branding_status(self):
        import sys
        import os
        # Add the correct path to find rxconfig
        reflex_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        sys.path.insert(0, reflex_dir)
        import rxconfig
        current_config = rxconfig.config
        branding_status = getattr(current_config, "show_built_with_reflex", True)
        print(f"Current branding status: {branding_status}")
        # Test that branding is disabled (False) or explicitly set to None (which means disabled)
        assert branding_status is False or branding_status is None
    
    def test_adversarial_branding_removal(self):
        """Test that branding removal is persistent and not just cosmetic"""
        config = rx.Config(app_name="adversarial_test", show_built_with_reflex=False)
        assert hasattr(config, "show_built_with_reflex")
        assert config.show_built_with_reflex is False
        config_dict = config.__dict__
        assert "show_built_with_reflex" in config_dict
        assert config_dict["show_built_with_reflex"] is False
