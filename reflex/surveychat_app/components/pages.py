import reflex as rx

from surveychat_app.models import Survey
from surveychat_app.state import AppState


def surveys_page() -> rx.Component:
    """Get survey management page."""
    return rx.vstack(
        # Header
        rx.hstack(
            rx.heading("📝 My Surveys", size="6"),
            rx.spacer(),
            rx.button(
                rx.icon("plus", size=16),
                "New Survey",
                                    on_click=AppState.reset_survey,
                color_scheme="blue",
                size="2",
            ),
            width="100%",
            align_items="center",
            margin_bottom="2rem",
        ),
        # Survey grid
        rx.cond(
            AppState.saved_surveys.length() > 0,
            rx.grid(
                rx.foreach(
                    AppState.saved_surveys.to(list[Survey]),
                    lambda survey, idx: survey_card(survey),
                ),
                columns="3",
                spacing="4",
                width="100%",
            ),
            rx.box(
                rx.vstack(
                    rx.icon("file-text", size=48, color=rx.color("gray", 8)),
                    rx.heading("No surveys yet", size="4", color=rx.color("gray", 10)),
                    rx.text("Create your first survey to get started", color=rx.color("gray", 9)),
                    rx.button(
                        "Create Survey",
                        on_click=AppState.reset_survey,
                        color_scheme="blue",
                        size="3",
                    ),
                    spacing="3",
                    align_items="center",
                ),
                padding="4rem",
                text_align="center",
                width="100%",
            ),
        ),
        width="100%",
        padding="2rem",
        spacing="4",
    )


def survey_card(survey: Survey) -> rx.Component:
    """Get an individual survey card."""
    return rx.card(
        rx.vstack(
            # Header
            rx.hstack(
                rx.badge(
                    rx.cond(survey.is_published, "Published", "Draft"),
                    color_scheme=rx.cond(survey.is_published, "green", "orange"),
                    variant="soft",
                ),
                rx.spacer(),
                rx.menu.root(
                    rx.menu.trigger(
                        rx.button(
                            rx.icon("ellipsis", size=16),
                            variant="ghost",
                            size="1",
                        ),
                    ),
                    rx.menu.content(
                        rx.menu.item("Edit", on_click=AppState.edit_survey(survey.id)),
                        rx.menu.item("Duplicate", on_click=AppState.duplicate_survey(survey.id)),
                        rx.menu.separator(),
                        rx.menu.item(
                            "Delete", color="red", on_click=AppState.delete_survey(survey.id)
                        ),
                    ),
                ),
                width="100%",
                align_items="start",
            ),
            # Content
            rx.vstack(
                rx.heading(survey.title, size="3", line_height="1.2"),
                rx.text(survey.description, color=rx.color("gray", 11), size="2"),
                rx.text(f"Created {survey.created_at}", color=rx.color("gray", 9), size="1"),
                spacing="2",
                align_items="start",
                width="100%",
            ),
            # Actions
            rx.hstack(
                rx.button(
                    "View Responses",
                    variant="outline",
                    size="1",
                    on_click=AppState.view_survey_responses(survey.id),
                ),
                rx.button(
                    "Edit",
                    size="1",
                    on_click=AppState.edit_survey(survey.id),
                ),
                width="100%",
                justify="end",
                spacing="2",
            ),
            width="100%",
            spacing="3",
        ),
        padding="1.5rem",
        height="200px",
    )


def responses_page() -> rx.Component:
    """Get a survey responses page."""
    return rx.vstack(
        # Header
        rx.hstack(
            rx.heading("💬 Survey Responses", size="6"),
            rx.spacer(),
            rx.select(
                ["All Surveys", "Customer Satisfaction Survey", "Employee Engagement Survey"],
                placeholder="Select survey",
                size="2",
            ),
            width="100%",
            align_items="center",
            margin_bottom="2rem",
        ),
        # Responses table
        rx.cond(
            AppState.response_data.length() > 0,
            rx.box(
                rx.table.root(
                    rx.table.header(
                        rx.table.row(
                            rx.table.column_header_cell("Response ID"),
                            rx.table.column_header_cell("Submitted"),
                            rx.table.column_header_cell("Status"),
                            rx.table.column_header_cell("Actions"),
                        ),
                    ),
                    rx.table.body(
                        rx.foreach(
                            AppState.response_data.to(list[dict]),
                            lambda response, idx: rx.table.row(
                                rx.table.row_header_cell(response["id"]),
                                rx.table.cell(response["submitted_at"]),
                                rx.table.cell(
                                    rx.badge("Complete", color_scheme="green", variant="soft"),
                                ),
                                rx.table.cell(
                                    rx.button(
                                        "View",
                                        size="1",
                                        variant="outline",
                                        on_click=AppState.view_response_details(response["id"]),
                                    ),
                                ),
                            ),
                        ),
                    ),
                    width="100%",
                ),
                border=f"1px solid {rx.color('gray', 6)}",
                border_radius="8px",
                overflow="hidden",
            ),
            rx.box(
                rx.vstack(
                    rx.icon("message-square", size=48, color=rx.color("gray", 8)),
                    rx.heading("No responses yet", size="4", color=rx.color("gray", 10)),
                    rx.text(
                        "Responses will appear here once surveys are submitted",
                        color=rx.color("gray", 9),
                    ),
                    spacing="3",
                    align_items="center",
                ),
                padding="4rem",
                text_align="center",
                width="100%",
            ),
        ),
        width="100%",
        padding="2rem",
        spacing="4",
    )


def analysis_page() -> rx.Component:
    """Get a survey analysis and dashboard page."""
    return rx.vstack(
        # Header
        rx.heading("📊 Survey Analysis", size="6", margin_bottom="2rem"),
        # Stats cards
        rx.grid(
            # Total surveys
            stats_card(
                "Total Surveys", AppState.saved_surveys.length(), "file-text", "blue"
            ),
            # Total responses
            stats_card(
                "Total Responses",
                AppState.response_data.length(),
                "message-square",
                "green",
            ),
            # Response rate - calculate from real data or show 0
            stats_card(
                "Response Rate",
                rx.cond(
                    AppState.saved_surveys.length() > 0,
                    rx.cond(
                        AppState.response_data.length() > 0,
                        "Calculating...",  # Would calculate real percentage in production
                        "0%",
                    ),
                    "0%",
                ),
                "trending-up",
                "purple",
            ),
            # Completion rate - calculate from real data or show 0
            stats_card(
                "Completion Rate",
                rx.cond(
                    AppState.response_data.length() > 0,
                    "Calculating...",  # Would calculate real completion rate in production
                    "0%",
                ),
                "check",
                "orange",
            ),
            columns="4",
            spacing="4",
            width="100%",
            margin_bottom="2rem",
        ),
        # Charts placeholder
        rx.grid(
            # Chart 1
            rx.card(
                rx.vstack(
                    rx.heading("Response Trends", size="4", margin_bottom="1rem"),
                    rx.box(
                        rx.text(
                            "📈 Chart visualization would go here",
                            color=rx.color("gray", 10),
                            text_align="center",
                            padding="4rem",
                            font_size="1rem",
                            line_height="1.5",
                        ),
                        width="100%",
                        height="300px",
                        background_color=rx.color("gray", 2),
                        border_radius="8px",
                        display="flex",
                        align_items="center",
                        justify_content="center",
                        overflow="hidden",
                    ),
                    spacing="0",
                    width="100%",
                    height="100%",
                ),
                padding="1.5rem",
                height="400px",
                overflow="hidden",
            ),
            # Chart 2
            rx.card(
                rx.vstack(
                    rx.heading("Question Analysis", size="4", margin_bottom="1rem"),
                    rx.box(
                        rx.text(
                            "📊 Question breakdown would go here",
                            color=rx.color("gray", 10),
                            text_align="center",
                            padding="4rem",
                            font_size="1rem",
                            line_height="1.5",
                        ),
                        width="100%",
                        height="300px",
                        background_color=rx.color("gray", 2),
                        border_radius="8px",
                        display="flex",
                        align_items="center",
                        justify_content="center",
                        overflow="hidden",
                    ),
                    spacing="0",
                    width="100%",
                    height="100%",
                ),
                padding="1.5rem",
                height="400px",
                overflow="hidden",
            ),
            columns="2",
            spacing="4",
            width="100%",
        ),
        width="100%",
        padding="1rem",
        spacing="3",
    )


def stats_card(title: str, value: str, icon: str, color: str) -> rx.Component:
    """Statistics card component"""
    return rx.card(
        rx.hstack(
            rx.box(
                rx.icon(icon, size=24, color=rx.color(color, 11)),
                padding="0.75rem",
                background_color=rx.color(color, 3),
                border_radius="8px",
            ),
            rx.vstack(
                rx.heading(value, size="5", color=rx.color(color, 11)),
                rx.text(title, size="2", color=rx.color("gray", 11)),
                spacing="1",
                align_items="start",
            ),
            width="100%",
            align_items="center",
            spacing="3",
        ),
        padding="1.5rem",
    )


def settings_page() -> rx.Component:
    """User settings page"""
    return rx.vstack(
        # Header
        rx.heading("⚙️ Settings", size="6", margin_bottom="2rem"),
        # Settings sections
        rx.vstack(
            # General settings
            settings_section(
                "🎨 Appearance",
                [
                    setting_item(
                        "Theme",
                        rx.select(
                            ["Light", "Dark", "System"],
                            value=AppState.theme_preference,
                            on_change=AppState.set_theme_preference,
                            size="2",
                        ),
                    ),
                    setting_item(
                        "Accent Color",
                        rx.select(
                            ["Blue", "Green", "Purple", "Orange", "Red"],
                            value=AppState.accent_color,
                            on_change=AppState.set_accent_color,
                            size="2",
                        ),
                    ),
                    setting_item(
                        "Compact Mode",
                        rx.switch(
                            checked=AppState.compact_mode, on_change=AppState.set_compact_mode
                        ),
                    ),
                ],
            ),
            # Functionality settings
            settings_section(
                "🔧 Functionality",
                [
                    setting_item(
                        "Auto-save",
                        rx.switch(
                            checked=AppState.auto_save_enabled,
                            on_change=AppState.set_auto_save_enabled,
                        ),
                    ),
                    setting_item(
                        "Chat History",
                        rx.switch(
                            checked=AppState.save_chat_history,
                            on_change=AppState.set_save_chat_history,
                        ),
                    ),
                    setting_item(
                        "Default Survey Type",
                        rx.select(
                            [
                                "Customer Satisfaction",
                                "Employee Feedback",
                                "Product Review",
                                "Market Research",
                                "Event Feedback",
                            ],
                            value=AppState.default_survey_type,
                            on_change=AppState.set_default_survey_type,
                            size="2",
                        ),
                    ),
                ],
            ),
            # Notification settings
            settings_section(
                "🔔 Notifications",
                [
                    setting_item(
                        "Email Notifications",
                        rx.switch(
                            checked=AppState.email_notifications,
                            on_change=AppState.set_email_notifications,
                        ),
                    ),
                    setting_item(
                        "Response Alerts",
                        rx.switch(
                            checked=AppState.response_alerts, on_change=AppState.set_response_alerts
                        ),
                    ),
                    setting_item(
                        "Weekly Summary",
                        rx.switch(
                            checked=AppState.weekly_summary, on_change=AppState.set_weekly_summary
                        ),
                    ),
                ],
            ),
            # Account settings
            settings_section(
                "👤 Account",
                [
                    setting_item(
                        "Email",
                        rx.input(value=AppState.user_email, disabled=True, size="2", width="250px"),
                    ),
                    setting_item(
                        "Display Name",
                        rx.input(
                            value=AppState.user_display_name,
                            placeholder="Enter your display name",
                            on_change=AppState.set_user_display_name,
                            size="2",
                            width="250px",
                        ),
                    ),
                    setting_item(
                        "Language",
                        rx.select(
                            ["English", "Spanish", "French", "German"],
                            value=AppState.language_preference,
                            on_change=AppState.set_language_preference,
                            size="2",
                        ),
                    ),
                ],
            ),
            # Privacy & Security
            settings_section(
                "🔒 Privacy & Security",
                [
                    setting_item(
                        "Two-Factor Auth",
                        rx.hstack(
                            rx.switch(checked=AppState.two_factor_enabled),
                            rx.button("Configure", variant="outline", size="1"),
                            spacing="2",
                        ),
                    ),
                    setting_item(
                        "Data Sharing",
                        rx.switch(
                            checked=AppState.data_sharing_enabled,
                            on_change=AppState.set_data_sharing_enabled,
                        ),
                    ),
                    setting_item(
                        "Analytics",
                        rx.switch(
                            checked=AppState.analytics_enabled,
                            on_change=AppState.set_analytics_enabled,
                        ),
                    ),
                ],
            ),
            # Data Management
            settings_section(
                "💾 Data Management",
                [
                    setting_item(
                        "Export Format",
                        rx.select(
                            ["JSON", "CSV", "Excel"],
                            value=AppState.export_format,
                            on_change=AppState.set_export_format,
                            size="2",
                        ),
                    ),
                    setting_item(
                        "Backup Frequency",
                        rx.select(
                            ["Daily", "Weekly", "Monthly", "Never"],
                            value=AppState.backup_frequency,
                            on_change=AppState.set_backup_frequency,
                            size="2",
                        ),
                    ),
                    setting_item(
                        "",
                        rx.hstack(
                            rx.button(
                                "Export All Data",
                                on_click=AppState.export_user_data,
                                variant="outline",
                                size="2",
                                color_scheme="blue",
                            ),
                            rx.button(
                                "Clear Cache",
                                on_click=AppState.clear_cache,
                                variant="outline",
                                size="2",
                                color_scheme="orange",
                            ),
                            spacing="2",
                        ),
                    ),
                ],
            ),
            # Danger Zone
            settings_section(
                "⚠️ Danger Zone",
                [
                    setting_item(
                        "Reset Settings",
                        rx.button(
                            "Reset to Defaults",
                            on_click=AppState.reset_settings,
                            color_scheme="orange",
                            variant="outline",
                            size="2",
                        ),
                    ),
                    setting_item(
                        "Delete Account",
                        rx.button(
                            "Delete Account",
                            on_click=AppState.confirm_delete_account,
                            color_scheme="red",
                            variant="outline",
                            size="2",
                        ),
                    ),
                ],
            ),
            width="100%",
            max_width="800px",
            spacing="8",
        ),
        # Save button
        rx.hstack(
            rx.spacer(),
            rx.button(
                "Save Settings",
                on_click=AppState.save_all_settings,
                color_scheme="blue",
                size="3",
            ),
            width="100%",
            max_width="800px",
            margin_top="2rem",
        ),
        width="100%",
        padding="1rem",
        align_items="center",
        spacing="3",
    )


def settings_section(title: str, items: list[rx.Component]) -> rx.Component:
    """Settings section with title and items"""
    return rx.vstack(
        rx.heading(title, size="4", color=rx.color("gray", 12)),
        rx.vstack(
            *items,
            width="100%",
            spacing="4",
        ),
        width="100%",
        spacing="3",
    )


def setting_item(label: str, control: rx.Component) -> rx.Component:
    """Individual setting item"""
    return rx.hstack(
        rx.text(label, size="3", weight="medium", width="150px"),
        control,
        width="100%",
        align_items="center",
        justify="between",
    )


def profile_page() -> rx.Component:
    """User profile page"""
    return rx.vstack(
        # Header
        rx.heading("👤 Profile", size="6", margin_bottom="2rem"),
        # Profile card
        rx.card(
            rx.vstack(
                # Avatar section
                rx.hstack(
                    rx.avatar(
                        src="",
                        fallback=rx.cond(
                            AppState.user_email != "", AppState.user_email[:2].upper(), "U"
                        ),
                        size="8",
                    ),
                    rx.vstack(
                        rx.cond(
                            AppState.profile_edit_mode,
                            # Edit mode
                            rx.vstack(
                                rx.input(
                                    value=AppState.user_display_name,
                                    placeholder="Enter your display name",
                                    on_change=AppState.set_user_display_name,
                                    size="3",
                                    width="250px",
                                ),
                                rx.hstack(
                                    rx.button(
                                        "Save",
                                        on_click=AppState.save_profile_changes,
                                        color_scheme="green",
                                        size="2",
                                    ),
                                    rx.button(
                                        "Cancel",
                                        on_click=AppState.cancel_profile_edit,
                                        variant="outline",
                                        size="2",
                                    ),
                                    spacing="2",
                                ),
                                spacing="2",
                                align_items="start",
                            ),
                            # Display mode
                            rx.vstack(
                                rx.heading(
                                    rx.cond(
                                        AppState.user_display_name != "",
                                        AppState.user_display_name,
                                        AppState.user_email,
                                    ),
                                    size="5",
                                ),
                                rx.text(AppState.user_email, color=rx.color("gray", 11), size="3"),
                                rx.text("Survey Creator", color=rx.color("gray", 11)),
                                rx.badge("Pro", color_scheme="blue", variant="soft"),
                                spacing="2",
                                align_items="start",
                            ),
                        ),
                        spacing="2",
                        align_items="start",
                    ),
                    width="100%",
                    align_items="center",
                    spacing="4",
                ),
                rx.divider(margin="1rem 0"),
                # Stats
                rx.grid(
                    profile_stat("Surveys Created", AppState.saved_surveys.length()),
                    profile_stat("Total Responses", AppState.response_data.length()),
                    profile_stat(
                        "Published Surveys",
                        rx.cond(
                            AppState.saved_surveys.length() > 0,
                            # Count published surveys from real data
                            "Calculating...",  # Would count published surveys in production
                            "0",
                        ),
                    ),
                    profile_stat(
                        "Member Since",
                        rx.cond(
                            AppState.user_email != "",
                            "2024",  # Could be calculated from user creation date
                            "Unknown",
                        ),
                    ),
                    columns="4",
                    spacing="4",
                    width="100%",
                ),
                rx.divider(margin="1rem 0"),
                # Actions
                rx.hstack(
                    rx.cond(
                        ~AppState.profile_edit_mode,
                        rx.button(
                            "Edit Profile",
                            on_click=AppState.enable_profile_edit,
                            variant="outline",
                            size="2",
                        ),
                        rx.fragment(),
                    ),
                    rx.button("Change Password", variant="outline", size="2"),
                    rx.button(
                        "Export Data",
                        on_click=AppState.export_user_data,
                        variant="outline",
                        size="2",
                        color_scheme="blue",
                    ),
                    spacing="3",
                ),
                width="100%",
                spacing="4",
            ),
            padding="2rem",
            max_width="800px",
        ),
        # Account activity section
        rx.card(
            rx.vstack(
                rx.heading("📊 Activity Summary", size="4", margin_bottom="1rem"),
                rx.grid(
                    activity_stat("This Month", "12 surveys", "📝"),
                    activity_stat("Last 30 Days", "456 responses", "💬"),
                    activity_stat("Top Survey", "Customer Satisfaction", "🏆"),
                    activity_stat("Avg Response Time", "2.3 minutes", "⏱️"),
                    columns="4",
                    spacing="4",
                    width="100%",
                ),
                spacing="3",
            ),
            padding="2rem",
            max_width="800px",
            margin_top="2rem",
        ),
        # Recent surveys section
        rx.card(
            rx.vstack(
                rx.hstack(
                    rx.heading("📋 Recent Surveys", size="4"),
                    rx.spacer(),
                    rx.button(
                        "View All",
                        variant="outline",
                        size="1",
                        on_click=lambda: AppState.navigate_to("surveys"),
                    ),
                    width="100%",
                    align_items="center",
                ),
                rx.cond(
                    AppState.saved_surveys.length() > 0,
                    rx.vstack(
                        rx.foreach(
                            AppState.saved_surveys.to(list[Survey]),  # Show all surveys instead of slice
                            lambda survey: recent_survey_item(survey),
                        ),
                        spacing="2",
                        width="100%",
                    ),
                    rx.text(
                        "No surveys created yet", color=rx.color("gray", 9), text_align="center"
                    ),
                ),
                spacing="3",
                width="100%",
            ),
            padding="2rem",
            max_width="800px",
            margin_top="2rem",
        ),
        width="100%",
        padding="1rem",
        align_items="center",
        spacing="3",
    )


def profile_stat(label: str, value: str) -> rx.Component:
    """Profile statistics item"""
    return rx.vstack(
        rx.heading(value, size="4", color=rx.color("blue", 11)),
        rx.text(label, size="2", color=rx.color("gray", 11)),
        spacing="1",
        align_items="center",
        text_align="center",
    )


def activity_stat(label: str, value: str, icon: str) -> rx.Component:
    """Activity statistics item with icon"""
    return rx.vstack(
        rx.text(icon, size="6"),
        rx.heading(value, size="3", color=rx.color("blue", 11)),
        rx.text(label, size="2", color=rx.color("gray", 11)),
        spacing="1",
        align_items="center",
        text_align="center",
    )


def recent_survey_item(survey) -> rx.Component:
    """Recent survey item for profile page"""
    return rx.hstack(
        rx.vstack(
            rx.text(survey.title, size="3", weight="medium"),
            rx.text(f"Created {survey.created_at}", size="2", color=rx.color("gray", 9)),
            spacing="1",
            align_items="start",
            flex="1",
        ),
        rx.badge(
            rx.cond(survey.is_published, "Published", "Draft"),
            color_scheme=rx.cond(survey.is_published, "green", "orange"),
        ),
        rx.button(
            "Edit",
            size="1",
            variant="outline",
            on_click=AppState.edit_survey(survey.id),
        ),
        width="100%",
        align_items="center",
        spacing="3",
        padding="0.75rem",
        border=f"1px solid {rx.color('gray', 6)}",
        border_radius="8px",
    )
