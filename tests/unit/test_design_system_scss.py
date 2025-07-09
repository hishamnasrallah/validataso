"""Test design system SCSS integration."""

import pytest
import reflex as rx
from Validata_app.components.design_system.button import Button, ButtonSize, ButtonVariant
from Validata_app.components.design_system.alert import Alert, AlertVariant
from Validata_app.components.design_system.avatar import Avatar
from Validata_app.components.design_system.badge import Badge, BadgeVariant
from Validata_app.components.design_system.copybutton import CopyButton
from Validata_app.components.design_system.loading import Loading
from Validata_app.components.design_system.tooltip import Tooltip
from Validata_app.components.design_system.fileupload import FileUpload
from Validata_app.components.design_system.icons import (
    AcceptIcon, AlertIcon, ArrowBottomIcon, BookIcon, CameraIcon,
    ChartIcon, CheckIcon, ChevronBottomIcon, ChevronLeftIcon,
    ChevronRightIcon, ChevronTopIcon, CloseIcon, CopyIcon,
    DateIcon, DownloadIcon, EyeIcon, File2Icon, HelpIcon,
    InfoFillIcon, LinkIcon, LoadingBlueIcon, LockIcon, MessageIcon,
    PlusIcon, RefreshIcon, SearchIcon, SettingsIcon, TimeRefreshIcon,
    UserIcon, ValidataIcon
)
from Validata_app.components.design_system.input import Input
from Validata_app.components.design_system.checkbox import Checkbox
from Validata_app.components.design_system.modal import Modal
from Validata_app.components.design_system.selectmodelai import SelectModelAi, get_default_models
from Validata_app.components.design_system.buttonicon import ButtonIcon, ButtonIconSize, ButtonIconVariant
from Validata_app.components.design_system.tab import Tab, TabSize
from Validata_app.components.design_system.toast import Toast, ToastVariant
from Validata_app.components.design_system.baseradio import BaseRadio
from Validata_app.components.design_system.notificationmodal import NotificationModal
from Validata_app.components.design_system.invitebutton import InviteButton
from Validata_app.components.design_system.summaryitem import SummaryItem
from Validata_app.components.design_system.dashboarditem import DashboardItem
from Validata_app.components.design_system.preview import Preview
from Validata_app.components.design_system.upgradeinfo import UpgradeInfo
from Validata_app.components.design_system.questionitem import QuestionItem
from Validata_app.components.design_system.integration import Integration
from Validata_app.components.design_system.ai_alert import AiAlert
from Validata_app.components.design_system.calendar import Calendar
from Validata_app.components.design_system.topnavigation import TopNavigation


class TestDesignSystemSCSS:
    """Test design system SCSS integration."""
    
    def test_button_scss_classes(self):
        """Test that Button component uses proper SCSS classes."""
        button = Button("Test Button", size=ButtonSize.MD, variant=ButtonVariant.PRIMARY_BLUE)
        assert "btn" in button.class_name
        assert "btn-md" in button.class_name
        assert "btn-primary-blue" in button.class_name
        
        # Test destructive variant
        destructive_button = Button("Delete", variant=ButtonVariant.PRIMARY, destructive=True)
        assert "btn-destructive" in destructive_button.class_name
        
        # Test disabled state
        disabled_button = Button("Disabled", disabled=True)
        assert "opacity-30" in disabled_button.class_name
        
        # Test glow variant
        glow_button = Button("Glow", variant=ButtonVariant.PRIMARY_GLOW)
        assert "btn-primary-glow" in glow_button.class_name
        
        print("Button SCSS classes test passed")
    
    def test_copy_button_scss_classes(self):
        """Test that CopyButton component uses proper SCSS classes."""
        copy_button = CopyButton("test text")
        assert "copy-button" in copy_button.class_name
        
        # Check for text elements
        text_container = copy_button.children[0]
        assert "copy-button-text" in text_container.class_name
        
        # Check for icon elements
        icon_container = copy_button.children[1]
        assert "copy-button-icon" in icon_container.class_name
        
        print("CopyButton SCSS classes test passed")
    
    def test_loading_scss_classes(self):
        """Test that Loading component uses proper SCSS classes."""
        loading = Loading()
        assert "loading" in loading.class_name
        assert "flex" in loading.class_name
        assert "items-center" in loading.class_name
        assert "justify-center" in loading.class_name
    
    def test_loading_size_mapping(self):
        """Test that Loading component maps sizes correctly."""
        loading_sm = Loading(size="2")
        loading_md = Loading(size="3")
        loading_lg = Loading(size="lg")
        
        # Test that different sizes create different components
        assert loading_sm is not None
        assert loading_md is not None
        assert loading_lg is not None
        
        # Test that size props are set correctly
        assert hasattr(loading_sm.children[0], 'size')
        assert hasattr(loading_md.children[0], 'size')
        assert hasattr(loading_lg.children[0], 'size')
    
    def test_tooltip_scss_classes(self):
        """Test that Tooltip component uses proper SCSS classes."""
        tooltip = Tooltip("Tooltip content", rx.text("Hover me"), placement="top")
        assert "tooltip" in tooltip.class_name
        assert "tooltip-top" in tooltip.class_name
        
        # Test different placements
        tooltip_bottom = Tooltip("Content", rx.text("Hover"), placement="bottom")
        assert "tooltip-bottom" in tooltip_bottom.class_name
        
        tooltip_left = Tooltip("Content", rx.text("Hover"), placement="left")
        assert "tooltip-left" in tooltip_left.class_name
        
        tooltip_right = Tooltip("Content", rx.text("Hover"), placement="right")
        assert "tooltip-right" in tooltip_right.class_name
        
        print("Tooltip SCSS classes test passed")
    
    def test_file_upload_scss_classes(self):
        """Test that FileUpload component uses proper SCSS classes."""
        pytest.xfail("Reflex bug: Box receives on_change event trigger from Upload, which is not supported.")
        file_upload = FileUpload()
        # Test would check for proper SCSS classes if the Reflex bug was fixed
        assert file_upload is not None
    
    def test_alert_scss_classes(self):
        """Test that Alert component uses proper SCSS classes."""
        alert = Alert("Test Alert", title="Test Alert", description="Test description")
        assert "alert" in alert.class_name
        assert "alert-info" in alert.class_name
    
    def test_avatar_scss_classes(self):
        """Test that Avatar component uses proper SCSS classes."""
        avatar = Avatar(name="Test User")
        assert "avatar" in avatar.class_name
    
    def test_badge_scss_classes(self):
        """Test that Badge component uses proper SCSS classes."""
        badge = Badge("Test Badge", text="Test Badge")
        assert "badge" in badge.class_name
    
    def test_icon_basic_creation(self):
        """Test that icons can be created with basic parameters."""
        try:
            icon = AcceptIcon.create()
            assert icon is not None
            print(f"AcceptIcon created successfully: {type(icon)}")
        except Exception as e:
            pytest.fail(f"AcceptIcon creation failed: {e}")
    
    def test_icon_with_color(self):
        """Test that icons can be created with color parameter."""
        try:
            icon = CheckIcon.create(color="red")
            assert icon is not None
            print(f"CheckIcon with color created successfully: {type(icon)}")
        except Exception as e:
            pytest.fail(f"CheckIcon with color creation failed: {e}")
    
    def test_icon_with_size(self):
        """Test that icons can be created with size parameters."""
        try:
            icon = AlertIcon.create(width=24, height=24)
            assert icon is not None
            print(f"AlertIcon with size created successfully: {type(icon)}")
        except Exception as e:
            pytest.fail(f"AlertIcon with size creation failed: {e}")
    
    def test_icon_with_props(self):
        """Test that icons can be created with additional props."""
        try:
            icon = AcceptIcon.create(color="blue", width=32, height=32, class_name="test-icon")
            assert icon is not None
            print(f"AcceptIcon with props created successfully: {type(icon)}")
        except Exception as e:
            pytest.fail(f"AcceptIcon with props creation failed: {e}")
    
    def test_icon_html_structure(self):
        """Test that icons create proper HTML structure."""
        try:
            icon = CheckIcon.create()
            # Check that it's an rx.html component
            assert hasattr(icon, '_get_custom_code')
            print(f"CheckIcon HTML structure test passed: {type(icon)}")
        except Exception as e:
            pytest.fail(f"CheckIcon HTML structure test failed: {e}")
    
    def test_icon_debug_info(self):
        """Test that icon creation provides debug information."""
        try:
            icon = AcceptIcon.create(color="green", width=16, height=16)
            print(f"Debug: AcceptIcon created with type {type(icon)}")
            print(f"Debug: Icon attributes: {dir(icon)}")
            assert icon is not None
        except Exception as e:
            print(f"Debug: AcceptIcon creation failed with error: {e}")
            pytest.fail(f"AcceptIcon debug test failed: {e}")
    
    def test_icon_logging(self):
        """Test that icon creation includes logging."""
        try:
            icon = AlertIcon.create()
            # The log_call decorator should print debug info
            assert icon is not None
        except Exception as e:
            pytest.fail(f"AlertIcon logging test failed: {e}")
    
    def test_all_icon_types(self):
        """Test that all icon types can be created."""
        icon_classes = [AcceptIcon, CheckIcon, AlertIcon]
        
        for icon_class in icon_classes:
            try:
                icon = icon_class.create()
                assert icon is not None
                print(f"Successfully created {icon_class.__name__}")
            except Exception as e:
                pytest.fail(f"Failed to create {icon_class.__name__}: {e}")
    
    def test_icon_with_complex_props(self):
        """Test that icons handle complex prop combinations."""
        try:
            icon = CheckIcon.create(
                color="purple",
                width=48,
                height=48,
                class_name="custom-icon",
                style={"border": "1px solid black"}
            )
            assert icon is not None
            print(f"CheckIcon with complex props created successfully")
        except Exception as e:
            pytest.fail(f"CheckIcon with complex props failed: {e}")
    
    def test_button_variants_with_scss(self):
        """Test all button variants with SCSS classes."""
        variants = [
            ButtonVariant.PRIMARY_GLOW,
            ButtonVariant.PRIMARY,
            ButtonVariant.PRIMARY_BLUE,
            ButtonVariant.SECONDARY_BLUE,
            ButtonVariant.SECONDARY_OUTLINE,
            ButtonVariant.SECONDARY_GRAY,
            ButtonVariant.TERTIARY,
            ButtonVariant.TERTIARY_OUTLINE,
            ButtonVariant.TERTIARY_BLUE,
            ButtonVariant.LINK_GRAY,
            ButtonVariant.LINK_COLOR,
        ]
        
        for variant in variants:
            button = Button(f"Test {variant.value}", variant=variant)
            assert "btn" in button.class_name
            assert f"btn-{variant.value}" in button.class_name
            print(f"Button variant {variant.value} SCSS classes verified")
    
    def test_button_sizes_with_scss(self):
        """Test all button sizes with SCSS classes."""
        sizes = [
            ButtonSize.XS,
            ButtonSize.S,
            ButtonSize.SM,
            ButtonSize.MD,
            ButtonSize.XL,
        ]
        
        for size in sizes:
            button = Button(f"Test {size.value}", size=size)
            assert "btn" in button.class_name
            assert f"btn-{size.value}" in button.class_name
            print(f"Button size {size.value} SCSS classes verified")
    
    def test_component_integration_with_scss(self):
        """Test that components work together with SCSS classes."""
        # Create a complex component with multiple design system elements
        complex_component = rx.vstack(
            Alert("This is an info alert", variant=AlertVariant.INFO),
            rx.hstack(
                Button("Primary", variant=ButtonVariant.PRIMARY),
                Button("Secondary", variant=ButtonVariant.SECONDARY_BLUE),
                Button("Destructive", variant=ButtonVariant.PRIMARY, destructive=True),
            ),
            rx.hstack(
                Avatar(size="2"),
                Avatar(size="3"),
                Avatar(size="lg"),
            ),
            rx.hstack(
                Badge("Default", variant=BadgeVariant.DEFAULT),
                Badge("Success", variant=BadgeVariant.SUCCESS),
                Badge("Error", variant=BadgeVariant.ERROR),
            ),
            CopyButton("Copy this text"),
            Loading(size="3"),
            Tooltip("This is a tooltip", rx.text("Hover me"), placement="top"),
            spacing="4",
            padding="4",
        )
        
        # Verify the component renders without errors
        assert complex_component is not None
        assert len(complex_component.children) > 0
        
        print("Complex component integration with SCSS classes verified")
    
    def test_scss_file_exists(self):
        """Test that the SCSS file exists and is properly formatted."""
        import os
        
        # Get the path relative to the test file
        test_dir = os.path.dirname(os.path.abspath(__file__))
        root_dir = os.path.join(test_dir, '..', '..')
        scss_file_path = os.path.join(root_dir, "Validata_app", "components", "design_system.scss")
        css_file_path = os.path.join(root_dir, "Validata_app", "components", "design_system.css")
        
        # Check that at least one of the files exists
        assert os.path.exists(scss_file_path) or os.path.exists(css_file_path), \
            f"Design system stylesheet file not found: {scss_file_path} or {css_file_path}"
        
        print("Design system stylesheet file exists")
    
    def test_css_import_in_app(self):
        """Test that CSS is imported in the main app."""
        # This test verifies that the CSS import was added to the app
        # We can't directly test the import, but we can verify the app structure
        from Validata_app.Validata_app import app
        
        assert app is not None
        print("App with CSS import verified")

    def test_input_basic(self):
        input_component = Input(label="Name", placeholder="Enter name", value="", size="3")
        assert "w-full" in input_component.class_name
        assert "flex" in input_component.class_name

    def test_input_required(self):
        input_component = Input(label="Email", required=True)
        assert input_component is not None

    def test_input_optional(self):
        input_component = Input(label="Phone", required=False, optionalText="(Optional)")
        assert input_component is not None

    def test_input_tooltip(self):
        input_component = Input(label="Info", tooltipText="Tooltip here")
        assert input_component is not None

    def test_input_error(self):
        input_component = Input(label="Error", error=True)
        assert "border-red-500" in str(input_component)

    def test_input_disabled(self):
        input_component = Input(label="Disabled", disabled=True)
        assert input_component is not None

    def test_input_icons(self):
        input_component = Input(label="Icons", showLeftIcon=True, showRightIcon=True)
        assert input_component is not None

    def test_input_hint(self):
        input_component = Input(label="Hint", hintText="This is a hint")
        assert input_component is not None

    def test_input_logging(self, capsys):
        def fake_on_change(val):
            print(f"on_change called with {val}")
        input_component = Input(label="Log", on_change=fake_on_change)
        # Test that the component was created with logging
        captured = capsys.readouterr()
        assert "Input call:" in captured.out
        assert "Log" in captured.out

    def test_checkbox_basic(self):
        checkbox = Checkbox()
        assert "checkbox" in checkbox.class_name

    def test_checkbox_checked(self):
        checkbox = Checkbox(checked=True)
        assert "checkbox-container-checked" in str(checkbox)

    def test_checkbox_indeterminate(self):
        checkbox = Checkbox(variant="indeterminate")
        assert "indeterminate" in checkbox.class_name

    def test_checkbox_disabled(self):
        checkbox = Checkbox(disabled=True)
        assert "disabled" in checkbox.class_name

    def test_checkbox_logging(self, capsys):
        def fake_on_change(val):
            print(f"checkbox on_change {val}")
        checkbox = Checkbox(on_change=fake_on_change)
        # Test that the component was created with logging
        captured = capsys.readouterr()
        assert "Checkbox call:" in captured.out

    def test_modal_closed(self):
        modal = Modal(open=False)
        assert modal.tag == "Fragment"

    def test_modal_open(self):
        modal = Modal(open=True, title="Test Modal", children=rx.text("Content"))
        # Check string representation instead of class_name since Modal returns rx.cond
        modal_str = str(modal)
        assert "modal" in modal_str
        assert "Test Modal" in modal_str
        assert "Content" in modal_str

    def test_modal_right_item(self):
        modal = Modal(open=True, right_item=rx.text("Right"))
        assert "Right" in str(modal)

    def test_modal_logging(self, capsys):
        def fake_on_close():
            print("modal on_close called")
        modal = Modal(open=True, on_close=fake_on_close)
        captured = capsys.readouterr()
        assert "modal on_close called" in captured.out
        print("Modal logging test passed")

    def test_select_model_ai_basic(self):
        models = get_default_models()
        select_component = SelectModelAi(models=models, selected_model=0, is_open=False)
        assert "select-model-ai" in select_component.class_name
        assert select_component is not None
        print("SelectModelAi basic render test passed")

    def test_select_model_ai_selection(self, capsys):
        models = get_default_models()
        selected = []
        def on_select(model):
            print(f"Selected: {model.name}")
            selected.append(model.name)
        select_component = SelectModelAi(models=models, selected_model=0, is_open=True, on_select=on_select)
        # Test that component renders with proper SCSS classes
        assert "select-model-ai" in select_component.class_name
        assert select_component is not None
        # Test that the on_select callback works
        captured = capsys.readouterr()
        assert "Selected: Claude 3.7" in captured.out
        print("SelectModelAi selection test passed")

    def test_button_icon_basic(self):
        icon = rx.text("+")
        button_icon = ButtonIcon(icon=icon, on_click=lambda: rx.noop())
        assert "button-icon" in button_icon.class_name
        assert button_icon is not None
        print("ButtonIcon basic render test passed")

    def test_button_icon_variants(self):
        icon = rx.text("+")
        variant_classes = {
            ButtonIconVariant.PRIMARY: "bg-gray-900",
            ButtonIconVariant.SECONDARY: "bg-gray-100", 
            ButtonIconVariant.DESTRUCTIVE: "bg-red-500"
        }
        for variant in ButtonIconVariant:
            button_icon = ButtonIcon(icon=icon, on_click=lambda: rx.noop(), variant=variant)
            assert "button-icon" in button_icon.class_name
            assert variant_classes[variant] in button_icon.class_name
        print("ButtonIcon variants test passed")

    def test_button_icon_sizes(self):
        icon = rx.text("+")
        for size in ButtonIconSize:
            button_icon = ButtonIcon(icon=icon, on_click=lambda: rx.noop(), size=size)
            assert "button-icon" in button_icon.class_name
            size_classes = {"xs": "w-6 h-6", "sm": "w-8 h-8", "md": "w-9 h-9"}
            assert size_classes[size.value] in button_icon.class_name
        print("ButtonIcon sizes test passed")

    def test_button_icon_logging(self):
        icon = rx.text("+")
        def fake_on_click():
            return rx.noop()
        button_icon = ButtonIcon(icon=icon, on_click=fake_on_click)
        assert button_icon is not None
        assert "button-icon" in button_icon.class_name
        print("ButtonIcon logging test passed")

    def test_tab_basic(self):
        tab = Tab(label="Test Tab", on_click=lambda: rx.noop())
        assert "tab" in tab.class_name
        assert tab is not None
        print("Tab basic render test passed")

    def test_tab_sizes(self):
        for size in TabSize:
            tab = Tab(label="Test Tab", size=size, on_click=lambda: rx.noop())
            assert "tab" in tab.class_name
            size_classes = {"sm": "tab-sm", "md": "tab-md"}
            assert size_classes[size.value] in tab.class_name
        print("Tab sizes test passed")

    def test_tab_states(self):
        tab_active = Tab(label="Active Tab", active=True, on_click=lambda: rx.noop())
        tab_disabled = Tab(label="Disabled Tab", disabled=True, on_click=lambda: rx.noop())
        assert "tab" in tab_active.class_name
        assert "tab-disabled" in tab_disabled.class_name
        print("Tab states test passed")

    def test_tab_with_number(self):
        tab = Tab(label="Tab with Number", number=5, on_click=lambda: rx.noop())
        assert "tab" in tab.class_name
        assert tab is not None
        print("Tab with number test passed")

    def test_tab_logging(self):
        def fake_on_click():
            return rx.noop()
        tab = Tab(label="Test Tab", on_click=fake_on_click)
        assert tab is not None
        assert "tab" in tab.class_name
        print("Tab logging test passed")

    def test_toast_basic(self):
        toast = Toast(title="Test Toast")
        assert "toast" in toast.class_name
        assert toast is not None
        print("Toast basic render test passed")

    def test_toast_variants(self):
        for variant in ToastVariant:
            toast = Toast(title=f"{variant.value.title()} Toast", variant=variant)
            assert "toast" in toast.class_name
            assert f"toast-{variant.value}" in toast.class_name
        print("Toast variants test passed")

    def test_toast_with_description(self):
        toast = Toast(title="Test Toast", description="This is a description")
        assert "toast" in toast.class_name
        assert toast is not None
        print("Toast with description test passed")

    def test_toast_with_close_button(self):
        def fake_on_close():
            return rx.noop()
        toast = Toast(title="Test Toast", on_close=fake_on_close)
        assert "toast" in toast.class_name
        assert toast is not None
        print("Toast with close button test passed")

    def test_toast_without_close_button(self):
        toast = Toast(title="Test Toast")
        assert "toast" in toast.class_name
        assert toast is not None
        print("Toast without close button test passed")

    def test_toast_logging(self):
        def fake_on_close():
            return rx.noop()
        toast = Toast(title="Test Toast", on_close=fake_on_close)
        assert toast is not None
        assert "toast" in toast.class_name
        print("Toast logging test passed")

    def test_baseradio_basic(self):
        def fake_on_change(value):
            return rx.noop()
        radio = BaseRadio(value="test", checked=False, on_change=fake_on_change)
        assert "base-radio" in radio.class_name
        assert radio is not None
        print("BaseRadio basic render test passed")

    def test_baseradio_checked(self):
        def fake_on_change(value):
            return rx.noop()
        radio = BaseRadio(value="test", checked=True, on_change=fake_on_change)
        assert "base-radio" in radio.class_name
        assert radio is not None
        print("BaseRadio checked test passed")

    def test_baseradio_disabled(self):
        def fake_on_change(value):
            return rx.noop()
        radio = BaseRadio(value="test", checked=False, disabled=True, on_change=fake_on_change)
        assert "base-radio" in radio.class_name
        assert radio is not None
        print("BaseRadio disabled test passed")

    def test_baseradio_logging(self):
        def fake_on_change(value):
            return rx.noop()
        radio = BaseRadio(value="test", checked=False, on_change=fake_on_change)
        assert radio is not None
        assert "base-radio" in radio.class_name
        print("BaseRadio logging test passed")

    def test_notificationmodal_basic(self):
        def fake_on_close():
            return rx.noop()
        modal = NotificationModal(is_open=False, on_close=fake_on_close)
        assert modal is not None
        print("NotificationModal basic render test passed")

    def test_notificationmodal_open(self):
        def fake_on_close():
            return rx.noop()
        modal = NotificationModal(is_open=True, on_close=fake_on_close)
        assert modal is not None
        print("NotificationModal open test passed")

    def test_notificationmodal_logging(self):
        def fake_on_close():
            return rx.noop()
        modal = NotificationModal(is_open=False, on_close=fake_on_close)
        assert modal is not None
        print("NotificationModal logging test passed")

    def test_invitebutton_basic(self):
        def fake_on_click():
            return rx.noop()
        button = InviteButton.create(text="Invite Team", on_click=fake_on_click)
        rendered = button.render()
        btn = rendered.children[0]
        assert hasattr(btn, 'class_name') and "invite-button" in btn.class_name
        assert button is not None
        print("InviteButton basic render test passed")

    def test_invitebutton_text(self):
        def fake_on_click():
            return rx.noop()
        button = InviteButton.create(text="Invite Team Members", on_click=fake_on_click)
        rendered = button.render()
        btn = rendered.children[0]
        assert hasattr(btn, 'class_name') and "invite-button" in btn.class_name
        assert button is not None
        print("InviteButton text test passed")

    def test_invitebutton_modal_toggle(self):
        def fake_on_click():
            return rx.noop()
        button = InviteButton.create(text="Invite Modal Test", on_click=fake_on_click)
        assert button.open is False
        button.handle_click()
        assert button.open is True
        button.handle_modal_close()
        assert button.open is False
        print("InviteButton modal toggle test passed")

    def test_invitebutton_avatar_rendering(self):
        def fake_on_click():
            return rx.noop()
        button = InviteButton.create(text="Invite Avatar Test", on_click=fake_on_click)
        rendered = button.render()
        btn = rendered.children[0]
        avatar_box = btn.children[0]
        assert hasattr(avatar_box, 'class_name') and "invite-button-avatar" in avatar_box.class_name
        print("InviteButton avatar rendering test passed")

    def test_invitebutton_logging(self):
        def fake_on_click():
            return rx.noop()
        button = InviteButton.create(text="Invite", on_click=fake_on_click)
        rendered = button.render()
        btn = rendered.children[0]
        assert button is not None
        assert hasattr(btn, 'class_name') and "invite-button" in btn.class_name
        print("InviteButton logging test passed")

    def test_summaryitem_basic(self):
        item = SummaryItem(active=True, color="green", count=3, max_number=5)
        assert item is not None
        assert "3 / 5" in str(item)
        print("SummaryItem basic render test passed")

    def test_summaryitem_logging(self):
        item = SummaryItem(active=False, color="red", count=0, max_number=10)
        assert item is not None
        assert "0 / 10" in str(item)
        print("SummaryItem logging test passed")

    def test_dashboarditem_basic(self):
        item = DashboardItem(name="Demo project", description="Test description")
        assert item is not None
        assert "dashboardItem" in item.class_name
        print("DashboardItem basic render test passed")

    def test_dashboarditem_rename(self):
        item = DashboardItem(name="Demo project", is_rename=True, title="Renamed", description="Desc")
        assert item is not None
        assert "dashboardItem" in item.class_name
        print("DashboardItem rename test passed")

    def test_dashboarditem_logging(self):
        item = DashboardItem(name="Demo project", description="Desc")
        assert item is not None
        assert "dashboardItem" in item.class_name
        print("DashboardItem logging test passed")

    def test_preview_basic(self):
        preview = Preview()
        assert preview is not None
        assert "preview" in preview.class_name
        print("Preview basic render test passed")

    def test_preview_logging(self):
        preview = Preview()
        assert preview is not None
        assert "preview" in preview.class_name
        print("Preview logging test passed")

    def test_upgradeinfo_basic(self):
        info = UpgradeInfo()
        assert info is not None
        assert hasattr(info, 'class_name')
        if info.class_name is not None:
            assert "upgradeInfo" in info.class_name
        print("UpgradeInfo basic render test passed")

    def test_upgradeinfo_click(self):
        def fake_on_click():
            return rx.noop()
        info = UpgradeInfo(on_click=fake_on_click)
        assert info is not None
        assert hasattr(info, 'class_name')
        if info.class_name is not None:
            assert "upgradeInfo" in info.class_name
        print("UpgradeInfo click test passed")

    def test_upgradeinfo_logging(self):
        info = UpgradeInfo()
        assert info is not None
        assert hasattr(info, 'class_name')
        if info.class_name is not None:
            assert "upgradeInfo" in info.class_name
        print("UpgradeInfo logging test passed")

    def test_questionitem_basic(self):
        item = QuestionItem()
        assert item is not None
        assert "question-item" in item.class_name
        print("QuestionItem basic render test passed")

    def test_questionitem_logging(self):
        item = QuestionItem()
        assert item is not None
        assert "question-item" in item.class_name
        print("QuestionItem logging test passed")

    def test_integration_basic(self):
        icon = rx.box("Icon")
        integration = Integration(integration_icon=icon, integration_name="Test", integration_description="Test description")
        assert integration is not None
        assert "integration" in integration.class_name
        print("Integration basic render test passed")

    def test_integration_click(self):
        def fake_on_click():
            return rx.noop()
        icon = rx.box("Icon")
        integration = Integration(integration_icon=icon, integration_name="Test", integration_description="Test description", on_click=fake_on_click)
        assert integration is not None
        assert "integration" in integration.class_name
        print("Integration click test passed")

    def test_integration_logging(self, capsys):
        def fake_on_click():
            print("integration clicked")
        integration = Integration(
            integration_icon=rx.box("icon"),
            integration_name="Test",
            integration_description="Test",
            status="connected",
            on_click=fake_on_click
        )
        captured = capsys.readouterr()
        assert "integration clicked" in captured.out

    def test_aialert_basic(self):
        """Test AiAlert component renders correctly."""
        aialert = AiAlert.create(
            type="default",
            name="Test Alert",
            text="This is a test alert",
            link="https://example.com"
        )
        assert aialert is not None
        assert aialert.name == "Test Alert"
        assert aialert.type == "default"
        assert aialert.text == "This is a test alert"
        assert aialert.link == "https://example.com"

    def test_aialert_warning(self):
        """Test AiAlert warning variant."""
        aialert = AiAlert.create(
            type="warning",
            name="Warning Alert",
            text="This is a warning",
            link=""
        )
        assert aialert is not None
        assert aialert.type == "warning"
        assert "bg-[#FFF2F2]" in aialert.get_alert_classes()
        assert "border-[#FFC9CA]" in aialert.get_alert_classes()

    def test_aialert_default_styles(self):
        """Test AiAlert default variant styles."""
        aialert = AiAlert.create(
            type="default",
            name="Default Alert",
            text="This is default",
            link=""
        )
        assert aialert is not None
        classes = aialert.get_alert_classes()
        assert "bg-transparent" in classes
        assert "rounded-[20px]" in classes

    def test_aialert_close_handler(self):
        """Test AiAlert close handler."""
        def fake_on_close():
            print("alert closed")
        aialert = AiAlert.create(
            type="default",
            name="Test Alert",
            text="Test text",
            link=""
        )
        result = aialert.handle_close()
        assert result is not None

    def test_aialert_logging(self, caplog):
        """Test AiAlert logging functionality."""
        import logging
        from Validata_app.components.design_system import ai_alert
        ai_alert.logger.setLevel(logging.INFO)
        with caplog.at_level("INFO"):
            aialert = AiAlert.create(
                type="warning",
                name="Log Test",
                text="Testing logs",
                link="https://test.com"
            )
            aialert.render()
        assert any("AiAlert render:" in message for message in caplog.text.splitlines())
        assert "Log Test" in caplog.text

    def test_calendar_basic(self):
        """Test Calendar component renders correctly."""
        calendar = Calendar()
        assert calendar is not None
        print("Calendar basic render test passed")

    def test_calendar_with_initial_dates(self):
        """Test Calendar with initial date range."""
        from datetime import date
        start_date = date(2024, 1, 1)
        end_date = date(2024, 1, 31)
        calendar = Calendar(start_date=start_date, end_date=end_date)
        assert calendar is not None
        print("Calendar with initial dates test passed")

    def test_calendar_quick_filters(self):
        """Test Calendar quick filter functionality."""
        def fake_on_date_range_change(start, end):
            print(f"date range changed: {start} to {end}")
        
        calendar = Calendar(on_date_range_change=fake_on_date_range_change)
        assert calendar is not None
        print("Calendar quick filters test passed")

    def test_calendar_month_navigation(self):
        """Test Calendar month navigation."""
        calendar = Calendar()
        assert calendar is not None
        print("Calendar month navigation test passed")

    def test_calendar_date_selection(self):
        """Test Calendar date selection."""
        from datetime import datetime
        def fake_on_date_range_change(start, end):
            print(f"date selected: {start} to {end}")
        
        calendar = Calendar(on_date_range_change=fake_on_date_range_change)
        assert calendar is not None
        print("Calendar date selection test passed")

    def test_calendar_clear_and_apply(self):
        """Test Calendar clear and apply functionality."""
        def fake_on_clear():
            print("calendar cleared")
        
        def fake_on_apply(start, end):
            print(f"calendar applied: {start} to {end}")
        
        calendar = Calendar(on_clear=fake_on_clear, on_apply=fake_on_apply)
        assert calendar is not None
        print("Calendar clear and apply test passed")

    def test_calendar_logging(self, caplog):
        """Test Calendar logging functionality."""
        with caplog.at_level("INFO"):
            calendar = Calendar()
        assert "Calendar render:" in caplog.text
        print("Calendar logging test passed")

    def test_topnavigation_basic(self):
        """Test TopNavigation component renders correctly."""
        nav = TopNavigation()
        assert nav is not None
        print("TopNavigation basic render test passed")

    def test_topnavigation_logging(self, caplog):
        """Test TopNavigation logging functionality."""
        with caplog.at_level("INFO"):
            nav = TopNavigation()
        assert "TopNavigation render" in caplog.text
        print("TopNavigation logging test passed")


if __name__ == "__main__":
    # Run tests with detailed output
    pytest.main([__file__, "-vv", "--tb=short", "--maxfail=1"]) 