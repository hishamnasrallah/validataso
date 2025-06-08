import reflex as rx
from typing import List, Optional

class Question(rx.Base):
    """Question model for surveys"""
    id: str = ""
    question_text: str = ""
    question_type: str = "text"  # text, textarea, radio, checkbox, rating
    ordinal: int = 1
    required: bool = False
    description: str = ""
    options: List[str] = []
    min_value: int = 1
    max_value: int = 5 