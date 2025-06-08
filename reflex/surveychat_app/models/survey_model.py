import reflex as rx
from typing import List, Optional

class Survey(rx.Base):
    """Survey model for Reflex state"""
    id: str = ""
    title: str = ""
    description: str = ""
    welcome_title: str = ""
    welcome_message: str = ""
    thank_you_message: str = ""
    topic: str = ""
    is_published: bool = False
    created_at: str = "" 