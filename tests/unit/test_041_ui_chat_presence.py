"""Test user interface chat presence."""

import inspect
import sys
from pathlib import Path

from surveychat_app.components.chat import chat_interface
from surveychat_app.components.pages import analysis_page, profile_page, settings_page
from surveychat_app.surveychat_app import main_app

sys.path.insert(0, str(Path(__file__).parent.parent.parent / "reflex"))

COMPONENTS_RENDER_COUNT = 100
COMPONENTS_TEST_COUNT = 4


class TestUIChatPresence:
    """Test that all views correctly show the chat UI in the right panel."""

    def test_chat_interface_can_be_rendered(self) -> None:
        """Test that chat_interface component can be rendered successfully."""
        chat_component = chat_interface()
        component_str = str(chat_component)

        assert "chat" in component_str.lower() or "message" in component_str.lower(), (
            "Chat interface should contain chat-related elements"
        )

    def test_page_components_can_be_rendered(self) -> None:
        """Test that all page components can be rendered without errors."""
        pages = {"analysis": analysis_page, "settings": settings_page, "profile": profile_page}

        for page_name, page_func in pages.items():
            component = page_func()
            component_str = str(component)

            assert len(component_str) > COMPONENTS_RENDER_COUNT, (
                f"{page_name} page should render with substantial content"
            )
            assert "jsx" in component_str, f"{page_name} page should render as valid JSX"


class TestUILayoutStructure:
    """Test the layout structure by examining the main app file directly."""

    def test_analysis_page_has_hstack_layout_in_code(self) -> None:
        """Test that analysis page uses hstack layout by checking the source code."""
        source = inspect.getsource(main_app)

        assert "analysis" in source, "Main app should handle analysis page"
        assert "hstack" in source, "Main app should use hstack layout"
        assert "chat_interface" in source, "Main app should include chat interface"

    def test_settings_page_has_hstack_layout_in_code(self) -> None:
        """Test that settings page uses hstack layout by checking the source code."""
        source = inspect.getsource(main_app)

        assert "settings" in source, "Main app should handle settings page"
        assert "hstack" in source, "Main app should use hstack layout"
        assert "chat_interface" in source, "Main app should include chat interface"

    def test_profile_page_has_hstack_layout_in_code(self) -> None:
        """Test that profile page uses hstack layout by checking the source code."""
        source = inspect.getsource(main_app)

        assert "profile" in source, "Main app should handle profile page"
        assert "hstack" in source, "Main app should use hstack layout"
        assert "chat_interface" in source, "Main app should include chat interface"


class TestUICodeImplementation:
    """Test implementation by checking the actual code structure."""

    def test_all_pages_have_consistent_chat_layout_in_code(self) -> None:
        """Test that all pages have consistent chat layout by examining the source."""
        source = inspect.getsource(main_app)

        hstack_count = source.count("rx.hstack(")
        chat_interface_count = source.count("chat_interface()")

        msg = "Should have at least 4 hstack layouts (surveys, responses, "
        msg += f"analysis, settings, profile), found {hstack_count}"

        assert hstack_count >= COMPONENTS_TEST_COUNT, msg

        assert chat_interface_count >= COMPONENTS_TEST_COUNT, (
            f"Should have at least 4 chat interfaces, found {chat_interface_count}"
        )

    def test_pages_have_consistent_flex_properties_in_code(self) -> None:
        """Test that pages have consistent flex properties in the code."""
        source = inspect.getsource(main_app)

        assert 'flex="1"' in source, "Should have flex=1 properties"
        assert 'min_width="400px"' in source, "Should have min_width=400px for content areas"
        assert 'max_width="60%"' in source, "Should have max_width=60% for content areas"
        assert 'min_width="350px"' in source, "Should have min_width=350px for chat areas"

    def test_border_separation_between_content_and_chat(self) -> None:
        """Test that there's visual separation between content and chat areas."""
        source = inspect.getsource(main_app)

        border_count = source.count("border_right=")
        assert border_count >= COMPONENTS_TEST_COUNT, (
            f"Should have border_right for visual separation, found {border_count}"
        )


# TODO(chelsea): move this to integration tests
class TestUIIntegration:
    """Test integration aspects of the UI."""

    def test_imports_are_correct(self) -> None:
        """Test that all necessary imports are available."""
        assert callable(chat_interface), "chat_interface should be callable"
        assert callable(analysis_page), "analysis_page should be callable"
        assert callable(settings_page), "settings_page should be callable"
        assert callable(profile_page), "profile_page should be callable"
        assert callable(main_app), "main_app should be callable"
