import pytest
import reflex as rx
from unittest.mock import Mock, patch
import logging
from Validata_app.components.design_system.sidebar import Sidebar

logger = logging.getLogger(__name__)

class TestSidebar:
    def test_sidebar_render(self):
        logger.info("Testing Sidebar render")
        rendered = Sidebar()
        logger.info(f"Sidebar render output: {rendered}")
        assert isinstance(rendered, rx.Component)
        logger.info("Sidebar render test passed")

if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"]) 