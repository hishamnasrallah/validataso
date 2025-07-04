"""Components for the LLM chat in reflex."""

import reflex as rx

from surveychat_app.models import ChatMessage
from surveychat_app.state import ChatState, QuestionGenerationState


def get_chat_message(message: ChatMessage) -> rx.Component:
    """Get individual chat message component."""
    return rx.cond(
        # User message (right aligned)
        getattr(message, "role", None) == "user",
        rx.hstack(
            rx.spacer(),
            rx.box(
                rx.vstack(
                    rx.text("You", size="1", color="white", weight="medium", opacity="0.8"),
                    rx.markdown(
                        message.content,
                        color="white",
                    ),
                    spacing="1",
                    align_items="start",
                ),
                background=rx.color("blue", 9),
                color="white",
                padding="0.75rem 1rem",
                border_radius="16px 16px 4px 16px",
                max_width="85%",
                position="relative",
                word_break="break-word",
                overflow_wrap="break-word",
            ),
            width="100%",
            max_width="100%",
            align_items="end",
        ),
        # Assistant message (left aligned) - check for message type
        rx.cond(
            message.message_type == "question",
            # Question message with special styling and voting buttons
            get_question_card(message),
            rx.cond(
                message.message_type == "question_summary",
                # Summary message with bulk approve/reject buttons
                question_summary_card(message),
                rx.cond(
                    message.message_type == "thinking",
                    # Thinking message with collapsible content
                    thinking_message(message),
                    rx.cond(
                        message.message_type == "streaming",
                        # Streaming message with typing indicator
                        streaming_message(message),
                        # Regular assistant message
                        rx.hstack(
                            rx.box(
                                rx.vstack(
                                    rx.hstack(
                                        rx.icon("bot", size=14, color=rx.color("blue", 11)),
                                        rx.text(
                                            "Assistant",
                                            size="1",
                                            color=rx.color("gray", 11),
                                            weight="medium",
                                        ),
                                        spacing="1",
                                        align_items="center",
                                    ),
                                    rx.markdown(
                                        message.content,
                                        color=rx.color("gray", 12),
                                    ),
                                    spacing="2",
                                    align_items="start",
                                ),
                                background=rx.color("gray", 2),
                                border=f"1px solid {rx.color('gray', 6)}",
                                color=rx.color("gray", 12),
                                padding="0.75rem 1rem",
                                border_radius="16px 16px 16px 4px",
                                max_width="85%",
                                position="relative",
                                word_break="break-word",
                                overflow_wrap="break-word",
                            ),
                            rx.spacer(),
                            width="100%",
                            max_width="100%",
                            align_items="start",
                        ),
                    ),
                ),
            ),
        ),
    )


def chat_interface() -> rx.Component:
    """Get component for chat interface with message history and input."""
    return rx.vstack(
        rx.box(
            rx.scroll_area(
                rx.cond(
                    ChatState.chat_history,
                    rx.vstack(
                        rx.foreach(
                            iterable=ChatState.chat_history,
                            render_fn=lambda message: get_chat_message(message.to(ChatMessage)),
                        ),
                        spacing="3",
                        width="100%",
                        padding="0.5rem",
                        max_width="100%",
                    ),
                    # Empty state when no messages
                    rx.vstack(
                        rx.icon("message-circle", size=48, color=rx.color("gray", 8)),
                        rx.text(
                            "Start a conversation",
                            size="4",
                            color=rx.color("gray", 9),
                            weight="medium",
                        ),
                        rx.text(
                            "Type a message below to begin creating your survey",
                            size="2",
                            color=rx.color("gray", 8),
                        ),
                        spacing="3",
                        align_items="center",
                        padding="3rem 1rem",
                    ),
                ),
                type="auto",
                scrollbars="vertical",
                style={"height": "100%"},
            ),
            border=f"1px solid {rx.color('gray', 6)}",
            border_radius="12px",
            background=rx.color("gray", 1),
            flex="1",
            min_height="400px",
            overflow="hidden",
            width="100%",
            max_width="100%",
        ),
        # Chat input - fixed at bottom
        rx.vstack(
            rx.input(
                placeholder="Type your message here... (Press Enter to send)",
                value=ChatState.current_message,
                on_change=ChatState.set_current_message,
                on_key_up=lambda key: ChatState.handle_keyup(key),
                size="3",
                width="100%",
                max_width="100%",
                autocomplete="off",
                disabled=ChatState.processing,
                auto_focus=True,
                type="text",
                name="chat_message",
                data_form_type="other",
                data_lpignore="true",
                spellcheck="true",
            ),
            rx.hstack(
                rx.hstack(
                    rx.badge(
                        rx.cond(ChatState.processing, "Thinking...", "Ready"),
                        color_scheme=rx.cond(ChatState.processing, "orange", "green"),
                        variant="soft",
                    ),
                    rx.text(
                        f"{ChatState.chat_history.length()} messages",
                        size="1",
                        color=rx.color("gray", 9),
                    ),
                    spacing="2",
                    flex_shrink="1",
                    overflow="hidden",
                ),
                rx.spacer(),
                rx.hstack(
                    rx.button(
                        rx.icon("copy", size=14),
                        "Copy Last",
                        variant="outline",
                        size="2",
                        disabled=ChatState.chat_history.length() == 0,
                    ),
                    rx.button(
                        rx.icon("trash-2", size=14),
                        "Clear Chat",
                        variant="outline",
                        size="2",
                        color_scheme="red",
                        on_click=ChatState.clear_chat_history,
                        disabled=ChatState.chat_history.length() == 0,
                    ),
                    rx.button(
                        rx.cond(
                            ChatState.processing,
                            rx.icon("square", size=16),
                            rx.icon("send", size=16),
                        ),
                        rx.cond(ChatState.processing, "Stop", "Send"),
                        on_click=ChatState.handle_chat_submit,
                        loading=ChatState.processing,
                        disabled=rx.cond(
                            ChatState.current_message.strip().length() == 0,
                            True,
                            ChatState.processing,
                        ),
                        size="2",
                        color_scheme="blue",
                    ),
                    spacing="2",
                    flex_shrink="0",
                ),
                width="100%",
                max_width="100%",
                align_items="center",
            ),
            spacing="2",
            width="100%",
            max_width="100%",
        ),
        # Model selector at bottom
        model_selector(),
        spacing="0",
        height="100%",
        width="100%",
        max_width="100%",
        flex="1",
        overflow="hidden",
    )


def get_question_card(message: ChatMessage) -> rx.Component:
    """Get survey questions with voting buttons component."""
    question_id = message.question_data.get("id", "")

    return rx.hstack(
        rx.card(
            rx.vstack(
                # Question header with icon and voting status
                rx.hstack(
                    rx.icon("circle-help", size=16, color=rx.color("blue", 11)),
                    rx.text(
                        "Survey Question",
                        size="1",
                        color=rx.color("blue", 11),
                        weight="medium",
                    ),
                    rx.spacer(),
                    rx.hstack(
                        rx.badge(
                            rx.cond(
                                message.question_data.get("question_type", ""),
                                message.question_data.get("question_type", ""),
                                "Question",
                            ),
                            color_scheme="blue",
                            variant="soft",
                            size="1",
                        ),
                        # Approval status badge
                        rx.cond(
                            QuestionGenerationState.get_approval_status(
                                question_id=question_id.to(str),
                            )
                            == "approved",
                            rx.badge("✅ Approved", color_scheme="green", variant="soft", size="1"),
                            rx.cond(
                                QuestionGenerationState.get_approval_status(
                                    question_id=question_id.to(str),
                                )
                                == "rejected",
                                rx.badge(
                                    "❌ Rejected",
                                    color_scheme="red",
                                    variant="soft",
                                    size="1",
                                ),
                                rx.badge(
                                    "⏳ Pending",
                                    color_scheme="gray",
                                    variant="soft",
                                    size="1",
                                ),
                            ),
                        ),
                        spacing="2",
                        flex_shrink="0",
                    ),
                    width="100%",
                    max_width="100%",
                    align_items="center",
                ),
                # Question content
                rx.markdown(
                    message.content,
                    color=rx.color("gray", 12),
                ),
                # Question voting and actions
                rx.hstack(
                    rx.cond(
                        message.question_data.get("required", True),
                        rx.badge("Required", color_scheme="red", variant="soft", size="1"),
                        rx.badge("Optional", color_scheme="gray", variant="soft", size="1"),
                    ),
                    rx.spacer(),
                    # Voting buttons
                    rx.hstack(
                        rx.button(
                            rx.icon("thumbs-up", size=14),
                            variant=rx.cond(
                                QuestionGenerationState.get_approval_status(
                                    question_id=question_id.to(str),
                                )
                                == "approved",
                                "solid",
                                "outline",
                            ),
                            color_scheme="green",
                            size="1",
                            on_click=lambda: QuestionGenerationState.approve_question(question_id),
                        ),
                        rx.button(
                            rx.icon("thumbs-down", size=14),
                            variant=rx.cond(
                                QuestionGenerationState.get_approval_status(
                                    question_id=question_id.to(str),
                                )
                                == "rejected",
                                "outline",
                                "solid",
                            ),
                            color_scheme="red",
                            size="1",
                            on_click=lambda: QuestionGenerationState.reject_question(question_id),
                        ),
                        rx.button(
                            rx.icon("pencil", size=12),
                            "Edit",
                            size="1",
                            variant="outline",
                            on_click=lambda: ChatState.navigate_to("surveys"),
                        ),
                        spacing="2",
                    ),
                    width="100%",
                    max_width="100%",
                    align_items="center",
                ),
                spacing="3",
                align_items="start",
                width="100%",
                max_width="100%",
            ),
            padding="1rem",
            background=rx.cond(
                QuestionGenerationState.get_approval_status(
                    question_id=question_id.to(str),
                )
                == "approved",
                rx.color("green", 1),
                rx.cond(
                    QuestionGenerationState.get_approval_status(
                        question_id=question_id.to(str),
                    )
                    != "approved",
                    rx.color("red", 1),
                    rx.color("blue", 1),
                ),
            ),
            border=rx.cond(
                QuestionGenerationState.get_approval_status(
                    question_id=question_id.to(str),
                )
                == "approved",
                f"1px solid {rx.color('green', 6)}",
                rx.cond(
                    QuestionGenerationState.get_approval_status(
                        question_id=question_id.to(str),
                    )
                    != "approved",
                    f"1px solid {rx.color('red', 6)}",
                    f"1px solid {rx.color('blue', 6)}",
                ),
            ),
            border_radius="12px",
            width="100%",
            max_width="90%",
        ),
        rx.spacer(),
        width="100%",
        max_width="100%",
        align_items="start",
    )


def question_summary_card(message: ChatMessage) -> rx.Component:
    """Get summary card with bulk approve/reject buttons."""
    return rx.hstack(
        rx.card(
            rx.vstack(
                # Summary header
                rx.hstack(
                    rx.icon("clipboard-check", size=16, color=rx.color("purple", 11)),
                    rx.text(
                        "Question Review",
                        size="1",
                        color=rx.color("purple", 11),
                        weight="medium",
                    ),
                    rx.spacer(),
                    rx.badge(
                        f"{message.question_data.get('total_questions', 0)} Questions",
                        color_scheme="purple",
                        variant="soft",
                        size="1",
                    ),
                    width="100%",
                    align_items="center",
                ),
                # Summary content
                rx.markdown(
                    message.content,
                    color=rx.color("gray", 12),
                ),
                # Bulk action buttons
                rx.hstack(
                    rx.button(
                        rx.icon("circle-check", size=16),
                        "Approve All",
                        on_click=QuestionGenerationState.approve_all_questions,
                        color_scheme="green",
                        size="2",
                        flex="1",
                    ),
                    rx.button(
                        rx.icon("circle-x", size=16),
                        "Reject All",
                        on_click=QuestionGenerationState.reject_all_questions,
                        color_scheme="red",
                        variant="outline",
                        size="2",
                        flex="1",
                    ),
                    spacing="3",
                    width="100%",
                ),
                # Additional actions
                rx.hstack(
                    rx.button(
                        rx.icon("trash-2", size=14),
                        "Remove Rejected",
                        on_click=QuestionGenerationState.remove_rejected_questions,
                        color_scheme="orange",
                        variant="outline",
                        size="1",
                        flex="1",
                    ),
                    rx.button(
                        rx.icon("pencil", size=14),
                        "Go to Survey Builder",
                        on_click=lambda: ChatState.navigate_to("surveys"),
                        color_scheme="blue",
                        variant="outline",
                        size="1",
                        flex="1",
                    ),
                    spacing="2",
                    width="100%",
                    margin_top="0.5rem",
                ),
                spacing="3",
                align_items="start",
                width="100%",
                max_width="100%",
            ),
            padding="1.25rem",
            background=rx.color("purple", 1),
            border=f"1px solid {rx.color('purple', 6)}",
            border_radius="12px",
            width="100%",
            max_width="90%",
        ),
        rx.spacer(),
        width="100%",
        max_width="100%",
        align_items="start",
    )


def thinking_message(message: ChatMessage) -> rx.Component:
    """Style the 'thinking' message type with collapsible content."""
    return rx.hstack(
        rx.card(
            rx.vstack(
                # Thinking header
                rx.hstack(
                    rx.icon("brain", size=16, color=rx.color("purple", 11)),
                    rx.text(
                        "AI Thinking Process",
                        size="1",
                        color=rx.color("purple", 11),
                        weight="medium",
                    ),
                    width="100%",
                    align_items="center",
                ),
                # Thinking content
                rx.box(
                    rx.markdown(
                        message.content,
                        color=rx.color("gray", 11),
                        font_size="0.875rem",
                    ),
                    background=rx.color("purple", 1),
                    padding="0.75rem",
                    border_radius="8px",
                    border=f"1px solid {rx.color('purple', 3)}",
                    margin_top="0.5rem",
                    width="100%",
                ),
                spacing="2",
                align_items="start",
                width="100%",
            ),
            background=rx.color("purple", 1),
            border=f"1px solid {rx.color('purple', 4)}",
            padding="1rem",
            border_radius="12px",
            width="100%",
            max_width="90%",
        ),
        rx.spacer(),
        width="100%",
        max_width="100%",
        align_items="start",
    )


def streaming_message(message: ChatMessage) -> rx.Component:
    """Style the 'streaming' message type with typing indicator."""
    return rx.hstack(
        rx.box(
            rx.vstack(
                rx.hstack(
                    rx.icon("bot", size=14, color=rx.color("blue", 11)),
                    rx.text("Assistant", size="1", color=rx.color("blue", 11), weight="medium"),
                    rx.icon("loader", size=12, color=rx.color("blue", 9)),
                    spacing="1",
                    align_items="center",
                ),
                rx.cond(
                    message.content != "",
                    rx.markdown(
                        message.content,
                        color=rx.color("gray", 12),
                    ),
                    rx.text(
                        "Thinking...",
                        size="2",
                        color=rx.color("gray", 9),
                        style={"font-style": "italic"},
                    ),
                ),
                spacing="2",
                align_items="start",
            ),
            background=rx.color("blue", 1),
            border=f"1px solid {rx.color('blue', 4)}",
            color=rx.color("gray", 12),
            padding="0.75rem 1rem",
            border_radius="16px 16px 16px 4px",
            max_width="85%",
            position="relative",
            word_break="break-word",
            overflow_wrap="break-word",
        ),
        rx.spacer(),
        width="100%",
        max_width="100%",
        align_items="start",
    )


def model_selector() -> rx.Component:
    """Style model selector at bottom of chat."""
    return rx.box(
        # Main selector button
        rx.button(
            rx.hstack(
                rx.icon("brain-circuit", size=16),
                rx.vstack(
                    rx.text(
                        ChatState.current_model,
                        size="2",
                        weight="medium",
                        color=rx.color("gray", 12),
                    ),
                    rx.text(
                        ChatState.current_ai_provider,
                        size="1",
                        color=rx.color("gray", 10),
                    ),
                    spacing="0",
                    align_items="start",
                ),
                rx.spacer(),
                rx.cond(
                    ChatState.model_selector_open,
                    rx.icon("chevron-up", size=14),
                    rx.icon("chevron-down", size=14),
                ),
                spacing="2",
                align_items="center",
                width="100%",
            ),
            variant="soft",
            color_scheme="gray",
            size="3",
            width="100%",
            on_click=ChatState.toggle_model_selector,
            style={
                "border": f"1px solid {rx.color('gray', 6)}",
                "border_radius": "8px",
                "padding": "8px 12px",
            },
        ),
        # Dropdown menu
        rx.cond(
            ChatState.model_selector_open,
            rx.box(
                rx.vstack(
                    # Provider tabs
                    rx.hstack(
                        rx.button(
                            "Ollama (Local)",
                            variant=rx.cond(
                                ChatState.current_ai_provider == "ollama",
                                "solid",
                                "outline",
                            ),
                            color_scheme=rx.cond(
                                ChatState.current_ai_provider == "ollama",
                                "blue",
                                "gray",
                            ),
                            size="1",
                            on_click=lambda: ChatState.set_ai_provider("ollama"),
                        ),
                        rx.button(
                            "OpenAI",
                            variant=rx.cond(
                                ChatState.current_ai_provider == "openai",
                                "solid",
                                "outline",
                            ),
                            color_scheme=rx.cond(
                                ChatState.current_ai_provider == "openai",
                                "blue",
                                "gray",
                            ),
                            size="1",
                            on_click=lambda: ChatState.set_ai_provider("openai"),
                        ),
                        rx.button(
                            "Anthropic",
                            variant=rx.cond(
                                ChatState.current_ai_provider == "anthropic",
                                "solid",
                                "outline",
                            ),
                            color_scheme=rx.cond(
                                ChatState.current_ai_provider == "anthropic",
                                "blue",
                                "gray",
                            ),
                            size="1",
                            on_click=lambda: ChatState.set_ai_provider("anthropic"),
                        ),
                        rx.button(
                            "Custom API",
                            variant=rx.cond(
                                ChatState.current_ai_provider == "custom",
                                "solid",
                                "outline",
                            ),
                            color_scheme=rx.cond(
                                ChatState.current_ai_provider == "custom",
                                "blue",
                                "gray",
                            ),
                            size="1",
                            on_click=lambda: ChatState.set_ai_provider("custom"),
                        ),
                        spacing="1",
                        width="100%",
                        margin_bottom="8px",
                    ),
                    # Models for current provider
                    rx.vstack(
                        # Ollama models
                        rx.cond(
                            ChatState.current_ai_provider == "ollama",
                            rx.vstack(
                                rx.button(
                                    rx.hstack(
                                        rx.text(
                                            "DeepSeek R1",
                                            size="2",
                                            weight=rx.cond(
                                                ChatState.current_model == "deepseek-r1:latest",
                                                "medium",
                                                "normal",
                                            ),
                                        ),
                                        rx.spacer(),
                                        rx.cond(
                                            ChatState.current_model == "deepseek-r1:latest",
                                            rx.icon("check", size=14, color=rx.color("green", 11)),
                                            rx.box(),
                                        ),
                                        width="100%",
                                        align_items="center",
                                    ),
                                    variant="ghost",
                                    width="100%",
                                    justify_content="start",
                                    on_click=lambda: ChatState.set_model("deepseek-r1:latest"),
                                    style={
                                        "background": rx.cond(
                                            ChatState.current_model == "deepseek-r1:latest",
                                            rx.color("blue", 3),
                                            "transparent",
                                        ),
                                        "border": "none",
                                    },
                                ),
                                rx.button(
                                    rx.hstack(
                                        rx.text(
                                            "Llama 3.2",
                                            size="2",
                                            weight=rx.cond(
                                                ChatState.current_model == "llama3.2:latest",
                                                "medium",
                                                "normal",
                                            ),
                                        ),
                                        rx.spacer(),
                                        rx.cond(
                                            ChatState.current_model == "llama3.2:latest",
                                            rx.icon("check", size=14, color=rx.color("green", 11)),
                                            rx.box(),
                                        ),
                                        width="100%",
                                        align_items="center",
                                    ),
                                    variant="ghost",
                                    width="100%",
                                    justify_content="start",
                                    on_click=lambda: ChatState.set_model("llama3.2:latest"),
                                    style={
                                        "background": rx.cond(
                                            ChatState.current_model == "llama3.2:latest",
                                            rx.color("blue", 3),
                                            "transparent",
                                        ),
                                        "border": "none",
                                    },
                                ),
                                rx.button(
                                    rx.hstack(
                                        rx.text(
                                            "Qwen 2.5",
                                            size="2",
                                            weight=rx.cond(
                                                ChatState.current_model == "qwen2.5:latest",
                                                "medium",
                                                "normal",
                                            ),
                                        ),
                                        rx.spacer(),
                                        rx.cond(
                                            ChatState.current_model == "qwen2.5:latest",
                                            rx.icon("check", size=14, color=rx.color("green", 11)),
                                            rx.box(),
                                        ),
                                        width="100%",
                                        align_items="center",
                                    ),
                                    variant="ghost",
                                    width="100%",
                                    justify_content="start",
                                    on_click=lambda: ChatState.set_model("qwen2.5:latest"),
                                    style={
                                        "background": rx.cond(
                                            ChatState.current_model == "qwen2.5:latest",
                                            rx.color("blue", 3),
                                            "transparent",
                                        ),
                                        "border": "none",
                                    },
                                ),
                                spacing="1",
                                width="100%",
                            ),
                            # OpenAI models
                            rx.cond(
                                ChatState.current_ai_provider == "openai",
                                rx.vstack(
                                    rx.button(
                                        rx.hstack(
                                            rx.text(
                                                "GPT-4o",
                                                size="2",
                                                weight=rx.cond(
                                                    ChatState.current_model == "gpt-4o",
                                                    "medium",
                                                    "normal",
                                                ),
                                            ),
                                            rx.spacer(),
                                            rx.cond(
                                                ChatState.current_model == "gpt-4o",
                                                rx.icon(
                                                    "check",
                                                    size=14,
                                                    color=rx.color("green", 11),
                                                ),
                                                rx.box(),
                                            ),
                                            width="100%",
                                            align_items="center",
                                        ),
                                        variant="ghost",
                                        width="100%",
                                        justify_content="start",
                                        on_click=lambda: ChatState.set_model("gpt-4o"),
                                        style={
                                            "background": rx.cond(
                                                ChatState.current_model == "gpt-4o",
                                                rx.color("blue", 3),
                                                "transparent",
                                            ),
                                            "border": "none",
                                        },
                                    ),
                                    rx.button(
                                        rx.hstack(
                                            rx.text(
                                                "GPT-4o Mini",
                                                size="2",
                                                weight=rx.cond(
                                                    ChatState.current_model == "gpt-4o-mini",
                                                    "medium",
                                                    "normal",
                                                ),
                                            ),
                                            rx.spacer(),
                                            rx.cond(
                                                ChatState.current_model == "gpt-4o-mini",
                                                rx.icon(
                                                    "check",
                                                    size=14,
                                                    color=rx.color("green", 11),
                                                ),
                                                rx.box(),
                                            ),
                                            width="100%",
                                            align_items="center",
                                        ),
                                        variant="ghost",
                                        width="100%",
                                        justify_content="start",
                                        on_click=lambda: ChatState.set_model("gpt-4o-mini"),
                                        style={
                                            "background": rx.cond(
                                                ChatState.current_model == "gpt-4o-mini",
                                                rx.color("blue", 3),
                                                "transparent",
                                            ),
                                            "border": "none",
                                        },
                                    ),
                                    rx.button(
                                        rx.hstack(
                                            rx.text(
                                                "O1 Preview",
                                                size="2",
                                                weight=rx.cond(
                                                    ChatState.current_model == "o1-preview",
                                                    "medium",
                                                    "normal",
                                                ),
                                            ),
                                            rx.spacer(),
                                            rx.cond(
                                                ChatState.current_model == "o1-preview",
                                                rx.icon(
                                                    "check",
                                                    size=14,
                                                    color=rx.color("green", 11),
                                                ),
                                                rx.box(),
                                            ),
                                            width="100%",
                                            align_items="center",
                                        ),
                                        variant="ghost",
                                        width="100%",
                                        justify_content="start",
                                        on_click=lambda: ChatState.set_model("o1-preview"),
                                        style={
                                            "background": rx.cond(
                                                ChatState.current_model == "o1-preview",
                                                rx.color("blue", 3),
                                                "transparent",
                                            ),
                                            "border": "none",
                                        },
                                    ),
                                    spacing="1",
                                    width="100%",
                                ),
                                # Anthropic models
                                rx.cond(
                                    ChatState.current_ai_provider == "anthropic",
                                    rx.vstack(
                                        rx.button(
                                            rx.hstack(
                                                rx.text(
                                                    "Claude 3.5 Sonnet",
                                                    size="2",
                                                    weight=rx.cond(
                                                        ChatState.current_model
                                                        == "claude-3-5-sonnet-20241022",
                                                        "medium",
                                                        "normal",
                                                    ),
                                                ),
                                                rx.spacer(),
                                                rx.cond(
                                                    ChatState.current_model
                                                    == "claude-3-5-sonnet-20241022",
                                                    rx.icon(
                                                        "check",
                                                        size=14,
                                                        color=rx.color("green", 11),
                                                    ),
                                                    rx.box(),
                                                ),
                                                width="100%",
                                                align_items="center",
                                            ),
                                            variant="ghost",
                                            width="100%",
                                            justify_content="start",
                                            on_click=lambda: ChatState.set_model(
                                                "claude-3-5-sonnet-20241022",
                                            ),
                                            style={
                                                "background": rx.cond(
                                                    ChatState.current_model
                                                    == "claude-3-5-sonnet-20241022",
                                                    rx.color("blue", 3),
                                                    "transparent",
                                                ),
                                                "border": "none",
                                            },
                                        ),
                                        rx.button(
                                            rx.hstack(
                                                rx.text(
                                                    "Claude 3.5 Haiku",
                                                    size="2",
                                                    weight=rx.cond(
                                                        ChatState.current_model
                                                        == "claude-3-5-haiku-20241022",
                                                        "medium",
                                                        "normal",
                                                    ),
                                                ),
                                                rx.spacer(),
                                                rx.cond(
                                                    ChatState.current_model
                                                    == "claude-3-5-haiku-20241022",
                                                    rx.icon(
                                                        "check",
                                                        size=14,
                                                        color=rx.color("green", 11),
                                                    ),
                                                    rx.box(),
                                                ),
                                                width="100%",
                                                align_items="center",
                                            ),
                                            variant="ghost",
                                            width="100%",
                                            justify_content="start",
                                            on_click=lambda: ChatState.set_model(
                                                "claude-3-5-haiku-20241022",
                                            ),
                                            style={
                                                "background": rx.cond(
                                                    ChatState.current_model
                                                    == "claude-3-5-haiku-20241022",
                                                    rx.color("blue", 3),
                                                    "transparent",
                                                ),
                                                "border": "none",
                                            },
                                        ),
                                        spacing="1",
                                        width="100%",
                                    ),
                                    # Custom models placeholder
                                    rx.vstack(
                                        rx.text(
                                            "Configure custom models in settings",
                                            size="2",
                                            color=rx.color("gray", 9),
                                        ),
                                        spacing="1",
                                        width="100%",
                                    ),
                                ),
                            ),
                        ),
                        spacing="1",
                        width="100%",
                        max_height="200px",
                        overflow_y="auto",
                    ),
                    # API Key section
                    rx.cond(
                        ChatState.current_ai_provider != "ollama",
                        rx.vstack(
                            rx.separator(margin="8px 0"),
                            rx.hstack(
                                rx.switch(
                                    checked=ChatState.use_own_api_key,
                                    on_change=ChatState.toggle_use_own_api_key,
                                    size="1",
                                ),
                                rx.text("Use own API key", size="2"),
                                spacing="2",
                                align_items="center",
                            ),
                            rx.cond(
                                ChatState.use_own_api_key,
                                rx.vstack(
                                    rx.cond(
                                        ChatState.current_ai_provider == "openai",
                                        rx.input(
                                            placeholder="sk-...",
                                            type="password",
                                            value=ChatState.openai_api_key,
                                            on_change=ChatState.set_openai_api_key,
                                            size="2",
                                            width="100%",
                                        ),
                                        rx.cond(
                                            ChatState.current_ai_provider == "anthropic",
                                            rx.input(
                                                placeholder="sk-ant-...",
                                                type="password",
                                                value=ChatState.anthropic_api_key,
                                                on_change=ChatState.set_anthropic_api_key,
                                                size="2",
                                                width="100%",
                                            ),
                                            rx.cond(
                                                ChatState.current_ai_provider == "custom",
                                                rx.vstack(
                                                    rx.input(
                                                        placeholder="https://api.example.com/v1",
                                                        value=ChatState.custom_api_endpoint,
                                                        on_change=ChatState.set_custom_api_endpoint,
                                                        size="2",
                                                        width="100%",
                                                    ),
                                                    rx.input(
                                                        placeholder="API Key",
                                                        type="password",
                                                        value=ChatState.custom_api_key,
                                                        on_change=ChatState.set_custom_api_key,
                                                        size="2",
                                                        width="100%",
                                                    ),
                                                    spacing="2",
                                                    width="100%",
                                                ),
                                                rx.box(),
                                            ),
                                        ),
                                    ),
                                    spacing="2",
                                    width="100%",
                                    margin_top="4px",
                                ),
                                rx.box(),
                            ),
                            spacing="2",
                            width="100%",
                        ),
                        rx.box(),
                    ),
                    spacing="2",
                    width="100%",
                    padding="12px",
                ),
                position="absolute",
                bottom="100%",
                left="0",
                right="0",
                background=rx.color("gray", 1),
                border=f"1px solid {rx.color('gray', 6)}",
                border_radius="8px",
                box_shadow="0 4px 12px rgba(0, 0, 0, 0.1)",
                z_index="10",
                margin_bottom="4px",
            ),
            rx.box(),
        ),
        position="relative",
        width="100%",
    )
