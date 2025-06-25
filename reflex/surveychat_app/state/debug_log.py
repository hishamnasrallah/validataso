from pydantic import BaseModel


class DebugLog(BaseModel):
    """Debug log entry."""

    timestamp: str
    message: str
    data: dict | None = None
