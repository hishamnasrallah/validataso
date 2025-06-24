import pytest
import reflex as rx
import sys
import os
import inspect

# Add the reflex directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../reflex'))

from surveychat_app.components.chat import chat_interface
from surveychat_app.components.pages import analysis_page, settings_page, profile_page


class TestUIChatPresence:
    """Test that all views correctly show the chat UI in the right panel"""
    
    def test_chat_interface_can_be_rendered(self):
        """Test that chat_interface component can be rendered successfully"""
        # This ensures the chat component itself is working
        chat_component = chat_interface()
        component_str = str(chat_component)
        
        # Should contain chat-related elements
        assert "chat" in component_str.lower() or "message" in component_str.lower(), "Chat interface should contain chat-related elements"
    
    def test_page_components_can_be_rendered(self):
        """Test that all page components can be rendered without errors"""
        # Test each page component individually
        pages = {
            "analysis": analysis_page,
            "settings": settings_page, 
            "profile": profile_page
        }
        
        for page_name, page_func in pages.items():
            component = page_func()
            component_str = str(component)
            
            # Should render without errors and contain some content
            assert len(component_str) > 100, f"{page_name} page should render with substantial content"
            assert "jsx" in component_str, f"{page_name} page should render as valid JSX"


class TestUILayoutStructure:
    """Test the layout structure by examining the main app file directly"""
    
    def test_analysis_page_has_hstack_layout_in_code(self):
        """Test that analysis page uses hstack layout by checking the source code"""
        from surveychat_app.surveychat_app import main_app
        
        # Get the source code of main_app function
        source = inspect.getsource(main_app)
        
        # Should contain hstack layout for analysis page
        assert "analysis" in source, "Main app should handle analysis page"
        assert "hstack" in source, "Main app should use hstack layout"
        assert "chat_interface" in source, "Main app should include chat interface"
    
    def test_settings_page_has_hstack_layout_in_code(self):
        """Test that settings page uses hstack layout by checking the source code"""
        from surveychat_app.surveychat_app import main_app
        
        # Get the source code of main_app function
        source = inspect.getsource(main_app)
        
        # Should contain hstack layout for settings page
        assert "settings" in source, "Main app should handle settings page"
        assert "hstack" in source, "Main app should use hstack layout"
        assert "chat_interface" in source, "Main app should include chat interface"
    
    def test_profile_page_has_hstack_layout_in_code(self):
        """Test that profile page uses hstack layout by checking the source code"""
        from surveychat_app.surveychat_app import main_app
        
        # Get the source code of main_app function
        source = inspect.getsource(main_app)
        
        # Should contain hstack layout for profile page
        assert "profile" in source, "Main app should handle profile page"
        assert "hstack" in source, "Main app should use hstack layout"
        assert "chat_interface" in source, "Main app should include chat interface"


class TestUICodeImplementation:
    """Test implementation by checking the actual code structure"""
    
    def test_all_pages_have_consistent_chat_layout_in_code(self):
        """Test that all pages have consistent chat layout by examining the source"""
        from surveychat_app.surveychat_app import main_app
        
        source = inspect.getsource(main_app)
        
        # Count occurrences of hstack with chat_interface
        hstack_count = source.count("rx.hstack(")
        chat_interface_count = source.count("chat_interface()")
        
        # We should have multiple hstack layouts for different pages
        assert hstack_count >= 4, f"Should have at least 4 hstack layouts (surveys, responses, analysis, settings, profile), found {hstack_count}"
        
        # We should have multiple chat_interface calls
        assert chat_interface_count >= 4, f"Should have at least 4 chat interfaces, found {chat_interface_count}"
    
    def test_pages_have_consistent_flex_properties_in_code(self):
        """Test that pages have consistent flex properties in the code"""
        from surveychat_app.surveychat_app import main_app
        
        source = inspect.getsource(main_app)
        
        # Should have consistent flex properties
        assert 'flex="1"' in source, "Should have flex=1 properties"
        assert 'min_width="400px"' in source, "Should have min_width=400px for content areas"
        assert 'max_width="60%"' in source, "Should have max_width=60% for content areas"
        assert 'min_width="350px"' in source, "Should have min_width=350px for chat areas"
    
    def test_border_separation_between_content_and_chat(self):
        """Test that there's visual separation between content and chat areas"""
        from surveychat_app.surveychat_app import main_app
        
        source = inspect.getsource(main_app)
        
        # Should have border separation
        border_count = source.count("border_right=")
        assert border_count >= 4, f"Should have border_right for visual separation, found {border_count}"


class TestUIIntegration:
    """Test integration aspects of the UI"""
    
    def test_imports_are_correct(self):
        """Test that all necessary imports are available"""
        # Test imports work correctly
        from surveychat_app.components.chat import chat_interface
        from surveychat_app.components.pages import analysis_page, settings_page, profile_page
        from surveychat_app.surveychat_app import main_app
        
        # Should be callable
        assert callable(chat_interface), "chat_interface should be callable"
        assert callable(analysis_page), "analysis_page should be callable"
        assert callable(settings_page), "settings_page should be callable"
        assert callable(profile_page), "profile_page should be callable"
        assert callable(main_app), "main_app should be callable" 