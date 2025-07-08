import reflex as rx
from typing import Optional, Callable, Any
from datetime import datetime, date, timedelta
import logging
from .icons import ChevronLeftIcon, ChevronRightIcon

logger = logging.getLogger(__name__)

def Calendar(
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    on_date_range_change: Optional[Callable] = None,
    on_apply: Optional[Callable] = None,
    on_clear: Optional[Callable] = None,
    class_name: str = "",
    **props
) -> rx.Component:
    """Calendar component for date range selection."""
    logger.info(f"Calendar render: start_date={start_date}, end_date={end_date}")
    
    MONTHS = [
        'January', 'February', 'March', 'April', 'May', 'June',
        'July', 'August', 'September', 'October', 'November', 'December'
    ]
    
    DAYS = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
    
    QUICK_FILTERS = [
        {"label": "All time", "value": "all-time"},
        {"label": "Today", "value": "today"},
        {"label": "Last week", "value": "last-week"},
        {"label": "Last month", "value": "last-month"},
        {"label": "Last year", "value": "last-year"},
    ]
    
    def to_datetime(obj):
        if isinstance(obj, datetime):
            return obj
        elif isinstance(obj, date):
            return datetime(obj.year, obj.month, obj.day)
        return obj
    
    def navigate_month(direction: str):
        """Navigate to previous or next month."""
        logger.info(f"Calendar navigate_month: {direction}")
        return rx.noop()
    
    def handle_date_click(date_obj: datetime):
        """Handle date click for selection."""
        logger.info(f"Calendar handle_date_click: {date_obj}")
        if on_date_range_change:
            on_date_range_change(date_obj.date(), None)
        return rx.noop()
    
    def handle_quick_filter_click(filter_value: str):
        """Handle quick filter selection."""
        logger.info(f"Calendar handle_quick_filter_click: {filter_value}")
        today = datetime.now().date()
        
        if filter_value == "today":
            start = today
            end = today
        elif filter_value == "last-week":
            start = today - timedelta(days=7)
            end = today
        elif filter_value == "last-month":
            if today.month == 1:
                start = today.replace(year=today.year - 1, month=12)
            else:
                start = today.replace(month=today.month - 1)
            end = today
        elif filter_value == "last-year":
            start = today.replace(year=today.year - 1)
            end = today
        else:  # all-time
            start = None
            end = None
        
        if on_date_range_change:
            on_date_range_change(start, end)
        return rx.noop()
    
    def handle_clear():
        """Handle clear button click."""
        logger.info("Calendar handle_clear")
        if on_clear:
            on_clear()
        return rx.noop()
    
    def handle_apply():
        """Handle apply button click."""
        logger.info("Calendar handle_apply")
        if on_apply:
            on_apply(start_date, end_date)
        return rx.noop()
    
    def format_date(date_obj: Optional[date]):
        """Format date for display."""
        if not date_obj:
            return ""
        return f"{date_obj.day:02d} / {date_obj.month:02d} / {date_obj.year}"
    
    def render_calendar_month(month: int, year: int):
        """Render a calendar month."""
        first_day = datetime(year, month, 1)
        last_day = datetime(year, month + 1, 1) - timedelta(days=1)
        start_date_cal = first_day - timedelta(days=first_day.weekday())
        
        days = []
        current = start_date_cal
        
        for i in range(42):
            days.append(current)
            current += timedelta(days=1)
        
        def is_date_in_current_month(date_obj: datetime, month: int):
            return date_obj.month == month
        
        def is_date_selected(date_obj: datetime):
            if not start_date and not end_date:
                return False
            date_time = to_datetime(date_obj).timestamp()
            start_time = to_datetime(start_date).timestamp() if start_date else None
            end_time = to_datetime(end_date).timestamp() if end_date else None
            if start_time and end_time:
                return start_time <= date_time <= end_time
            return date_time == start_time or date_time == end_time
        
        def is_date_in_range(date_obj: datetime):
            if not start_date or not end_date:
                return False
            date_time = to_datetime(date_obj).timestamp()
            start_time = to_datetime(start_date).timestamp()
            end_time = to_datetime(end_date).timestamp()
            return start_time < date_time < end_time
        
        return rx.vstack(
            rx.text(f"{MONTHS[month]} {year}", class_name="text-center font-medium text-gray-900 mb-4"),
            rx.hstack(
                *[rx.text(day, class_name="text-center text-sm text-gray-500 py-2") for day in DAYS],
                class_name="grid grid-cols-7 gap-1 mb-2"
            ),
            rx.hstack(
                *[
                    rx.button(
                        str(day_obj.day),
                        on_click=lambda _=None, d=day_obj: handle_date_click(d),
                        disabled=not is_date_in_current_month(day_obj, month),
                        class_name=f"""
                            w-8 h-8 rounded-lg text-sm font-medium transition-colors
                            {'hover:bg-gray-100' if is_date_in_current_month(day_obj, month) else 'text-gray-300 cursor-not-allowed'}
                            {'bg-blue-600 text-white hover:bg-blue-700' if is_date_selected(day_obj) else ''}
                            {'bg-blue-100 text-blue-600' if is_date_in_range(day_obj) else ''}
                            {'bg-gray-900 text-white' if day_obj.date() == datetime.now().date() and not is_date_selected(day_obj) else ''}
                            {'text-gray-300' if not is_date_in_current_month(day_obj, month) and not is_date_selected(day_obj) and not is_date_in_range(day_obj) else ''}
                        """
                    )
                    for day_obj in days
                ],
                class_name="grid grid-cols-7 gap-1"
            ),
            class_name="flex-1"
        )
    
    current_month = datetime.now().month
    current_year = datetime.now().year
    next_month = 1 if current_month == 12 else current_month + 1
    next_year = current_year + 1 if current_month == 12 else current_year
    
    return rx.box(
        rx.hstack(
            # Quick filters sidebar
            rx.vstack(
                *[
                    rx.button(
                        filter_item["label"],
                        on_click=lambda _=None, f=filter_item["value"]: handle_quick_filter_click(f),
                        class_name=f"""
                            w-full text-left px-3 py-2 rounded-lg text-sm font-medium transition-colors
                            {'text-gray-700 hover:bg-gray-100'}
                        """
                    )
                    for filter_item in QUICK_FILTERS
                ],
                class_name="space-y-1",
                width="8rem",
                flex_shrink="0"
            ),
            
            # Calendar content
            rx.vstack(
                # Navigation buttons
                rx.hstack(
                    rx.button(
                        rx.box("icon"),
                        on_click=lambda _=None: navigate_month("prev"),
                        class_name="p-2 hover:bg-gray-100 rounded-lg transition-colors"
                    ),
                    rx.spacer(),
                    rx.button(
                        rx.box("icon"),
                        on_click=lambda _=None: navigate_month("next"),
                        class_name="p-2 hover:bg-gray-100 rounded-lg transition-colors"
                    ),
                    class_name="flex items-center justify-between mb-6"
                ),
                
                # Calendar months
                rx.hstack(
                    render_calendar_month(current_month, current_year),
                    render_calendar_month(next_month, next_year),
                    class_name="flex gap-8"
                ),
                
                # Footer with date display and buttons
                rx.hstack(
                    rx.hstack(
                        rx.hstack(
                            rx.text("Start", class_name="text-sm text-gray-600"),
                            rx.text(format_date(start_date), class_name="text-sm font-medium text-gray-900"),
                            class_name="flex items-center gap-2"
                        ),
                        rx.hstack(
                            rx.text("End", class_name="text-sm text-gray-600"),
                            rx.text(format_date(end_date), class_name="text-sm font-medium text-gray-900"),
                            class_name="flex items-center gap-2"
                        ),
                        class_name="flex items-center gap-4"
                    ),
                    rx.hstack(
                        rx.button(
                            "Clear",
                            on_click=handle_clear,
                            class_name="px-4 py-2 text-sm font-medium text-gray-700 hover:bg-gray-100 rounded-lg transition-colors"
                        ),
                        rx.button(
                            "Apply",
                            on_click=handle_apply,
                            class_name="px-6 py-2 text-sm font-medium bg-gray-900 text-white rounded-lg hover:bg-gray-800 transition-colors"
                        ),
                        class_name="flex gap-3"
                    ),
                    class_name="flex items-center justify-between mt-6 pt-6 border-t border-gray-200"
                ),
                class_name="flex-1"
            ),
            class_name="flex gap-6"
        ),
        class_name=f"bg-white rounded-2xl shadow-lg border border-gray-200 p-6 w-full max-w-4xl {class_name}"
    ) 