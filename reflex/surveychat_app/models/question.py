import reflex as rx
from typing import List, Optional, Dict, Any

# Fallback if reflex.Base is not available (e.g., newer Reflex versions)
try:
    _Base = rx.Base  # type: ignore[attr-defined]
except AttributeError:  # pragma: no cover
    from pydantic import BaseModel as _Base  # type: ignore


class Question(_Base):
    """Question model for surveys"""
    id: str = ""
    question_text: str = ""
    question_type: str = "text"  # text, textarea, radio, checkbox, rating
    ordinal: int = 1
    required: bool = False
    description: str = ""
    options: List[str] = []
    min_value: Optional[int] = 1
    max_value: Optional[int] = 5
    conditions: Optional[List[Dict[str, Any]]] = None 