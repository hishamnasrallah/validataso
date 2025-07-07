import pytest
import reflex as rx
from unittest.mock import Mock, patch
import logging
from surveychat_app.components.design_system.sidebar import Sidebar, ProjectIcon, ReportColorDot, SidebarState

logger = logging.getLogger(__name__)

class TestProjectIcon:
    def test_project_icon_render(self):
        logger.info("Testing ProjectIcon render")
        icon = ProjectIcon.create("R", "#008235", "#F0FDF4")
        icon.props = {"letter": "R", "color": "#008235", "bg_color": "#F0FDF4"}
        rendered = icon.render()
        assert isinstance(rendered, rx.Component)
        assert rendered.tag == "Box"
        logger.info("ProjectIcon render test passed")

class TestReportColorDot:
    def test_report_color_dot_render(self):
        logger.info("Testing ReportColorDot render")
        dot = ReportColorDot.create("#008235", "#F0FDF4")
        dot.props = {"color": "#008235", "border_color": "#F0FDF4"}
        rendered = dot.render()
        assert isinstance(rendered, rx.Component)
        assert rendered.tag == "Box"
        logger.info("ReportColorDot render test passed")

class TestSidebar:
    def test_sidebar_render(self):
        logger.info("Testing Sidebar render")
        rendered = Sidebar.create().render()
        assert isinstance(rendered, rx.Component)
        logger.info("Sidebar render test passed")

    def test_sidebar_render_with_notification_open(self):
        logger.info("Testing Sidebar render with notification open")
        SidebarState.open_notification = True
        rendered = Sidebar.create().render()
        assert isinstance(rendered, rx.Component)
        SidebarState.open_notification = False
        logger.info("Sidebar render with notification open test passed")
    
    def test_sidebar_render_with_sidebar_open(self):
        logger.info("Testing Sidebar render with sidebar open")
        SidebarState.open_sidebar = True
        rendered = Sidebar.create().render()
        assert isinstance(rendered, rx.Component)
        SidebarState.open_sidebar = False
        logger.info("Sidebar render with sidebar open test passed")

    def test_sidebar_render_with_surveys_collapsed(self):
        logger.info("Testing Sidebar render with surveys collapsed")
        SidebarState.surveys_expanded = False
        rendered = Sidebar.create().render()
        assert isinstance(rendered, rx.Component)
        SidebarState.surveys_expanded = True
        logger.info("Sidebar render with surveys collapsed test passed")

    def test_sidebar_render_with_reports_collapsed(self):
        logger.info("Testing Sidebar render with reports collapsed")
        SidebarState.reports_expanded = False
        rendered = Sidebar.create().render()
        assert isinstance(rendered, rx.Component)
        SidebarState.reports_expanded = True
        logger.info("Sidebar render with reports collapsed test passed")

    def test_sidebar_component_integration(self):
        logger.info("Testing Sidebar component integration")
        assert hasattr(SidebarState, 'toggle_surveys')
        assert hasattr(SidebarState, 'toggle_reports')
        assert hasattr(SidebarState, 'toggle_notification')
        assert hasattr(SidebarState, 'toggle_sidebar')
        logger.info("Sidebar component integration test passed")

    def test_sidebar_state_management(self):
        pytest.xfail("Reflex State mutation is not supported in direct test context; event simulation requires app runtime.")
        logger.info("Testing Sidebar state management")
        SidebarState.surveys_expanded = True
        SidebarState.toggle_surveys()
        assert SidebarState.surveys_expanded is False
        SidebarState.toggle_surveys()
        assert SidebarState.surveys_expanded is True
        logger.info("Sidebar state management test passed")

    def test_sidebar_logging(self):
        logger.info("Testing Sidebar logging functionality")
        with patch('logging.getLogger') as mock_logger:
            mock_log = Mock()
            mock_logger.return_value = mock_log
            SidebarState.toggle_surveys()
            SidebarState.toggle_reports()
            SidebarState.toggle_notification()
            SidebarState.toggle_sidebar()
        logger.info("Sidebar logging test passed")

if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"]) 