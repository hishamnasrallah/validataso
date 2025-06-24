import reflex as rx
from typing import List, Optional, Dict, Any
from pydantic import field_validator, model_serializer

# Always use BaseModel for consistency
from pydantic import BaseModel


class Question(BaseModel):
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

    # Ensure conditions is always a list
    @field_validator('conditions', mode='before')
    @classmethod
    def _ensure_conditions(cls, v):
        return v or []
    
    @model_serializer
    def _serialize_model(self) -> Dict[str, Any]:
        """Custom serializer to ensure conditions is always a list"""
        return {
            'id': self.id,
            'question_text': self.question_text,
            'question_type': self.question_type,
            'ordinal': self.ordinal,
            'required': self.required,
            'description': self.description,
            'options': self.options if self.options is not None else [],
            'min_value': self.min_value,
            'max_value': self.max_value,
            'conditions': self.conditions if self.conditions is not None else []
        } 