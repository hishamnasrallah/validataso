"""DebugState class for AppState."""

import datetime
from typing import ClassVar

from pydantic import BaseModel

MAX_LOG_ENTRIES = 50


class DebugLog(BaseModel):
    """Debug log entry."""

    timestamp: str
    message: str
    data: dict | None = None


class DebugState:
    """Provides debugging state for the app."""

    debug_logs: ClassVar[list[DebugLog]] = []
    show_debug: bool = False

    def log_info(self, message: str, data: dict | None = None) -> None:
        """Add info log entry."""
        # Initialize debug_logs if None
        if self.debug_logs is None:
            self.debug_logs = []

        timestamp = datetime.datetime.now(tz=datetime.UTC).strftime("%H:%M:%S.%f")[:-3]
        log_entry = DebugLog(timestamp=timestamp, message=f"INFO: {message}", data=data)
        self.debug_logs.append(log_entry)

        # Keep only last 50 logs
        if len(self.debug_logs) > MAX_LOG_ENTRIES:
            self.debug_logs = self.debug_logs[-MAX_LOG_ENTRIES:]

    def log_error(self, message: str, data: dict | None = None) -> None:
        """Add error log entry."""
        # Initialize debug_logs if None
        if self.debug_logs is None:
            self.debug_logs = []

        timestamp = datetime.datetime.now(tz=datetime.UTC).strftime("%H:%M:%S.%f")[:-3]
        log_entry = DebugLog(timestamp=timestamp, message=f"ERROR: {message}", data=data)
        self.debug_logs.append(log_entry)

        # Keep only last 50 logs
        if len(self.debug_logs) > MAX_LOG_ENTRIES:
            self.debug_logs = self.debug_logs[-MAX_LOG_ENTRIES:]

    def log_warning(self, message: str, data: dict | None = None) -> None:
        """Add warning log entry."""
        # Initialize debug_logs if None
        if self.debug_logs is None:
            self.debug_logs = []

        timestamp = datetime.datetime.now(tz=datetime.UTC).strftime("%H:%M:%S.%f")[:-3]
        log_entry = DebugLog(timestamp=timestamp, message=f"WARNING: {message}", data=data)
        self.debug_logs.append(log_entry)

        # Keep only last 50 logs
        if len(self.debug_logs) > MAX_LOG_ENTRIES:
            self.debug_logs = self.debug_logs[-MAX_LOG_ENTRIES:]
