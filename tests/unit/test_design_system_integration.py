"""Test design system integration from Storybook into Reflex application."""

import inspect
import sys
from pathlib import Path
from typing import Dict, Any

import reflex as rx

sys.path.insert(0, str(Path(__file__).parent.parent.parent / "reflex"))

from surveychat_app.components.design_system import Button, ButtonSize, ButtonVariant


class TestDesignSystemButtonComponent:
    """Test the Button component from the design system."""

    def test_button_component_exists(self) -> None:
        """Test that Button component can be imported and instantiated."""
        assert Button is not None, "Button component should be available"
        assert callable(Button), "Button should be callable"

    def test_button_component_renders_with_default_props(self) -> None:
        """Test that Button component renders with default properties."""
        button = Button("Test Button")
        component_str = str(button)
        
        assert "button" in component_str.lower(), "Button should render as button element"
        assert "Test Button" in component_str, "Button should contain the provided text"

    def test_button_component_renders_with_custom_props(self) -> None:
        """Test that Button component renders with custom properties."""
        button = Button(
            "Custom Button",
            size=ButtonSize.MD,
            variant=ButtonVariant.PRIMARY_BLUE,
            disabled=True
        )
        component_str = str(button)
        
        assert "button" in component_str.lower(), "Button should render as button element"
        assert "Custom Button" in component_str, "Button should contain the provided text"
        assert "disabled" in component_str.lower(), "Button should have disabled attribute"

    def test_button_size_variants_exist(self) -> None:
        """Test that all button size variants are defined."""
        expected_sizes = ["xs", "s", "sm", "md", "xl"]
        
        for size in expected_sizes:
            assert hasattr(ButtonSize, size.upper()), f"ButtonSize should have {size.upper()} variant"

    def test_button_variants_exist(self) -> None:
        """Test that all button variants are defined."""
        expected_variants = [
            "primary_glow", "primary", "primary_blue", "secondary_blue",
            "secondary_outline", "secondary_gray", "tertiary", "tertiary_outline",
            "tertiary_blue", "link_gray", "link_color"
        ]
        
        for variant in expected_variants:
            assert hasattr(ButtonVariant, variant.upper()), f"ButtonVariant should have {variant.upper()} variant"

    def test_button_with_icons_renders_correctly(self) -> None:
        """Test that Button component renders with icons."""
        # Create a simple icon component
        icon = rx.icon("star")
        
        button = Button(
            "Button with Icon",
            left_icon=icon,
            size=ButtonSize.SM
        )
        component_str = str(button)
        
        assert "button" in component_str.lower(), "Button should render as button element"
        assert "Button with Icon" in component_str, "Button should contain the provided text"

    def test_button_styles_are_applied(self) -> None:
        """Test that Button component applies correct CSS classes."""
        button = Button(
            "Styled Button",
            variant=ButtonVariant.PRIMARY_BLUE,
            size=ButtonSize.MD
        )
        component_str = str(button)
        
        # Check for Tailwind classes that should be applied
        assert "inline-flex" in component_str, "Button should have inline-flex class"
        assert "items-center" in component_str, "Button should have items-center class"
        assert "gap-1" in component_str, "Button should have gap-1 class"


class TestDesignSystemIntegration:
    """Test integration of design system components into the main application."""

    def test_design_system_components_are_importable(self) -> None:
        """Test that design system components can be imported."""
        try:
            from surveychat_app.components.design_system import Button
            assert Button is not None, "Button should be importable"
        except ImportError as e:
            assert False, f"Design system components should be importable: {e}"

    def test_design_system_components_are_used_in_app(self) -> None:
        """Test that design system components are used in the main application."""
        # This test will be expanded as we integrate more components
        assert True, "Design system integration test placeholder"


class TestDesignSystemStyling:
    """Test that design system styling is properly applied."""

    def test_button_primary_blue_styling(self) -> None:
        """Test that primary blue button has correct styling."""
        button = Button("Primary Blue", variant=ButtonVariant.PRIMARY_BLUE)
        component_str = str(button)
        
        # Check for primary blue specific classes
        assert "bg-[#155DFC]" in component_str, "Primary blue button should have correct background color"

    def test_button_secondary_outline_styling(self) -> None:
        """Test that secondary outline button has correct styling."""
        button = Button("Secondary Outline", variant=ButtonVariant.SECONDARY_OUTLINE)
        component_str = str(button)
        
        # Check for secondary outline specific classes
        assert "bg-[#ffffff]" in component_str, "Secondary outline button should have white background"
        assert "border-color-[#DFE1E6]" in component_str, "Secondary outline button should have border"

    def test_button_sizes_have_correct_styling(self) -> None:
        """Test that different button sizes have correct styling."""
        sizes_and_classes = {
            ButtonSize.XS: "h-[22px]",
            ButtonSize.S: "h-[28px]", 
            ButtonSize.SM: "h-[32px]",
            ButtonSize.MD: "h-[36px]",
            ButtonSize.XL: "h-[44px]"
        }
        
        for size, expected_class in sizes_and_classes.items():
            button = Button("Test", size=size)
            component_str = str(button)
            assert expected_class in component_str, f"Button size {size} should have {expected_class} class"


class TestDesignSystemAccessibility:
    """Test accessibility features of design system components."""

    def test_button_has_proper_accessibility_attributes(self) -> None:
        """Test that Button component has proper accessibility attributes."""
        button = Button("Accessible Button")
        component_str = str(button)
        
        assert "button" in component_str.lower(), "Button should be a button element"
        # Additional accessibility checks can be added here

    def test_disabled_button_has_proper_attributes(self) -> None:
        """Test that disabled button has proper attributes."""
        button = Button("Disabled Button", disabled=True)
        component_str = str(button)
        
        assert "disabled" in component_str.lower(), "Disabled button should have disabled attribute"


class TestDesignSystemAlertComponent:
    """Test the Alert component from the design system."""

    def test_alert_component_exists(self) -> None:
        """Test that Alert component can be imported and instantiated."""
        from surveychat_app.components.design_system import Alert, AlertVariant
        assert Alert is not None, "Alert component should be available"
        assert callable(Alert), "Alert should be callable"

    def test_alert_component_renders_with_default_props(self) -> None:
        """Test that Alert component renders with default properties."""
        from surveychat_app.components.design_system import Alert
        alert = Alert("Test Alert")
        component_str = str(alert)
        assert "alert" in component_str.lower(), "Alert should render as alert element"
        assert "Test Alert" in component_str, "Alert should contain the provided text"

    def test_alert_variants_exist(self) -> None:
        """Test that all alert variants are defined."""
        from surveychat_app.components.design_system import AlertVariant
        expected_variants = ["info", "success", "warning", "error"]
        for variant in expected_variants:
            assert hasattr(AlertVariant, variant.upper()), f"AlertVariant should have {variant.upper()} variant"

    def test_alert_component_renders_with_variant(self) -> None:
        """Test that Alert component renders with a specific variant."""
        from surveychat_app.components.design_system import Alert, AlertVariant
        alert = Alert("Success Alert", variant=AlertVariant.SUCCESS)
        component_str = str(alert)
        assert "Success Alert" in component_str, "Alert should contain the provided text"
        assert "success" in component_str.lower(), "Alert should have success styling"


class TestDesignSystemAvatarComponent:
    """Test the Avatar component from the design system."""

    def test_avatar_component_exists(self) -> None:
        """Test that Avatar component can be imported and instantiated."""
        from surveychat_app.components.design_system import Avatar
        assert Avatar is not None, "Avatar component should be available"
        assert callable(Avatar), "Avatar should be callable"

    def test_avatar_component_renders_with_default_props(self) -> None:
        """Test that Avatar component renders with default properties."""
        from surveychat_app.components.design_system import Avatar
        avatar = Avatar()
        component_str = str(avatar)
        assert "avatar" in component_str.lower(), "Avatar should render as avatar element"

    def test_avatar_component_renders_with_image(self) -> None:
        """Test that Avatar component renders with an image source."""
        from surveychat_app.components.design_system import Avatar
        avatar = Avatar(src="https://example.com/avatar.png")
        component_str = str(avatar)
        assert "avatar" in component_str.lower(), "Avatar should render as avatar element"
        assert "example.com/avatar.png" in component_str, "Avatar should contain the image src"

    def test_avatar_component_renders_with_fallback(self) -> None:
        """Test that Avatar component renders with fallback initials or icon if no image."""
        from surveychat_app.components.design_system import Avatar
        avatar = Avatar(fallback="AB")
        component_str = str(avatar)
        assert "avatar" in component_str.lower(), "Avatar should render as avatar element"
        assert "AB" in component_str, "Avatar should contain the fallback text"


class TestDesignSystemBadgeComponent:
    """Test the Badge component from the design system."""

    def test_badge_component_exists(self) -> None:
        """Test that Badge component can be imported and instantiated."""
        from surveychat_app.components.design_system import Badge, BadgeVariant
        assert Badge is not None, "Badge component should be available"
        assert callable(Badge), "Badge should be callable"

    def test_badge_component_renders_with_default_props(self) -> None:
        """Test that Badge component renders with default properties."""
        from surveychat_app.components.design_system import Badge
        badge = Badge("Test Badge")
        component_str = str(badge)
        assert "badge" in component_str.lower(), "Badge should render as badge element"
        assert "Test Badge" in component_str, "Badge should contain the provided text"

    def test_badge_variants_exist(self) -> None:
        """Test that all badge variants are defined."""
        from surveychat_app.components.design_system import BadgeVariant
        expected_variants = ["default", "success", "info", "warning", "error", "outline"]
        for variant in expected_variants:
            assert hasattr(BadgeVariant, variant.upper()), f"BadgeVariant should have {variant.upper()} variant"

    def test_badge_component_renders_with_variant(self) -> None:
        """Test that Badge component renders with a specific variant."""
        from surveychat_app.components.design_system import Badge, BadgeVariant
        badge = Badge("Success Badge", variant=BadgeVariant.SUCCESS)
        component_str = str(badge)
        assert "Success Badge" in component_str, "Badge should contain the provided text"
        assert "success" in component_str.lower(), "Badge should have success styling"

    def test_badge_renders_in_app(self) -> None:
        """Test that Badge component can be rendered in a Reflex page (integration)."""
        import reflex as rx
        from surveychat_app.components.design_system import Badge
        def demo_page():
            return rx.box(Badge("Demo Badge"), class_name="demo-badge-container")
        component_str = str(demo_page())
        assert "badge" in component_str.lower(), "Badge should render in the app context"
        assert "Demo Badge" in component_str, "Badge should be present in the app context"


class TestDesignSystemCopyButtonComponent:
    """Test the CopyButton component from the design system."""

    def test_copybutton_component_exists(self) -> None:
        """Test that CopyButton component can be imported and instantiated."""
        from surveychat_app.components.design_system import CopyButton
        assert CopyButton is not None, "CopyButton component should be available"
        assert callable(CopyButton), "CopyButton should be callable"

    def test_copybutton_component_renders_with_default_props(self) -> None:
        """Test that CopyButton component renders with default properties."""
        from surveychat_app.components.design_system import CopyButton
        button = CopyButton(text="copy me")
        component_str = str(button)
        assert "copy" in component_str.lower(), "CopyButton should render as copy element"
        assert "copy me" in component_str, "CopyButton should contain the text to copy"

    def test_copybutton_component_renders_with_children(self) -> None:
        """Test that CopyButton component renders with children label or icon."""
        from surveychat_app.components.design_system import CopyButton
        button = CopyButton(text="copy this", children="Copy Label")
        component_str = str(button)
        assert "Copy Label" in component_str, "CopyButton should render the provided label"

    def test_copybutton_renders_in_app(self) -> None:
        """Test that CopyButton component can be rendered in a Reflex page (integration)."""
        import reflex as rx
        from surveychat_app.components.design_system import CopyButton
        def demo_page():
            return rx.box(CopyButton(text="demo copy", children="Copy!"), class_name="demo-copybutton-container")
        component_str = str(demo_page())
        assert "copy" in component_str.lower(), "CopyButton should render in the app context"


class TestDesignSystemFileUploadComponent:
    """Test the FileUpload component from the design system."""

    def test_fileupload_component_exists(self) -> None:
        """Test that FileUpload component can be imported and instantiated."""
        from surveychat_app.components.design_system import FileUpload
        assert FileUpload is not None, "FileUpload component should be available"
        assert callable(FileUpload), "FileUpload should be callable"

    def test_fileupload_component_renders_with_default_props(self) -> None:
        """Test that FileUpload component renders with default properties."""
        from surveychat_app.components.design_system import FileUpload
        upload = FileUpload()
        component_str = str(upload)
        assert "file" in component_str.lower() or "upload" in component_str.lower(), "FileUpload should render as file upload element"

    def test_fileupload_component_renders_with_accept(self) -> None:
        """Test that FileUpload component renders with accept prop."""
        from surveychat_app.components.design_system import FileUpload
        upload = FileUpload(accept=".pdf,.doc,.docx")
        component_str = str(upload)
        assert "pdf" in component_str.lower() or "doc" in component_str.lower(), "FileUpload should have accept attribute"

    def test_fileupload_component_renders_with_multiple(self) -> None:
        """Test that FileUpload component renders with multiple prop."""
        from surveychat_app.components.design_system import FileUpload
        upload = FileUpload(multiple=True)
        component_str = str(upload)
        assert "multiple" in component_str.lower(), "FileUpload should have multiple attribute when specified"

    def test_fileupload_renders_in_app(self) -> None:
        """Test that FileUpload component can be rendered in a Reflex page (integration)."""
        import reflex as rx
        from surveychat_app.components.design_system import FileUpload
        def demo_page():
            return rx.box(FileUpload(accept=".txt"), class_name="demo-fileupload-container")
        component_str = str(demo_page())
        assert "file" in component_str.lower() or "upload" in component_str.lower(), "FileUpload should render in the app context"


class TestDesignSystemLoadingComponent:
    """Test the Loading component from the design system."""

    def test_loading_component_exists(self) -> None:
        """Test that Loading component can be imported and instantiated."""
        from surveychat_app.components.design_system import Loading
        assert Loading is not None, "Loading component should be available"
        assert callable(Loading), "Loading should be callable"

    def test_loading_component_renders_with_default_props(self) -> None:
        """Test that Loading component renders with default properties."""
        from surveychat_app.components.design_system import Loading
        loading = Loading()
        component_str = str(loading)
        assert "loading" in component_str.lower(), "Loading should render as loading element"

    def test_loading_component_renders_with_size(self) -> None:
        """Test that Loading component renders with size prop."""
        from surveychat_app.components.design_system import Loading
        loading = Loading(size="lg")
        component_str = str(loading)
        assert "lg" in component_str.lower() or "large" in component_str.lower(), "Loading should have size attribute"

    def test_loading_renders_in_app(self) -> None:
        """Test that Loading component can be rendered in a Reflex page (integration)."""
        import reflex as rx
        from surveychat_app.components.design_system import Loading
        def demo_page():
            return rx.box(Loading(), class_name="demo-loading-container")
        component_str = str(demo_page())
        assert "loading" in component_str.lower(), "Loading should render in the app context"


class TestDesignSystemTooltipComponent:
    """Test the Tooltip component from the design system."""

    def test_tooltip_component_exists(self) -> None:
        """Test that Tooltip component can be imported and instantiated."""
        from surveychat_app.components.design_system import Tooltip
        assert Tooltip is not None, "Tooltip component should be available"
        assert callable(Tooltip), "Tooltip should be callable"

    def test_tooltip_component_renders_with_default_props(self) -> None:
        """Test that Tooltip component renders with default properties."""
        from surveychat_app.components.design_system import Tooltip
        tooltip = Tooltip(content="Tooltip text", children="Hover me")
        component_str = str(tooltip)
        assert "tooltip" in component_str.lower(), "Tooltip should render as tooltip element"
        assert "Tooltip text" in component_str, "Tooltip should contain the provided content"

    def test_tooltip_component_renders_with_placement(self) -> None:
        """Test that Tooltip component renders with placement prop."""
        from surveychat_app.components.design_system import Tooltip
        tooltip = Tooltip(content="Tooltip text", children="Hover me", placement="top")
        component_str = str(tooltip)
        assert "top" in component_str.lower(), "Tooltip should have placement attribute"

    def test_tooltip_renders_in_app(self) -> None:
        """Test that Tooltip component can be rendered in a Reflex page (integration)."""
        import reflex as rx
        from surveychat_app.components.design_system import Tooltip
        def demo_page():
            return rx.box(Tooltip(content="Demo tooltip", children="Hover here"), class_name="demo-tooltip-container")
        component_str = str(demo_page())
        assert "tooltip" in component_str.lower(), "Tooltip should render in the app context"
        assert "Demo tooltip" in component_str, "Tooltip should be present in the app context" 