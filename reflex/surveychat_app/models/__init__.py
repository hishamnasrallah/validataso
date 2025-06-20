from .user import User
from .oauth import OAuthAccount
from .subscription import Subscription
from .invoice import Invoice
from .survey import Survey as DBSurvey
from .survey_question import SurveyQuestion
from .survey_response import SurveyResponse
from .chat_session import ChatSession
from .chat_message import ChatMessage
from .event_log import EventLog
from .question import Question

# Import Base for integration tests
from ..db.session import Base

# Prefer DB Survey as default export to avoid confusion in tests
Survey = DBSurvey  # Alias for backward compatibility

# This will make all models available when importing from app.models
__all__ = [
    "Base",
    "User",
    "OAuthAccount",
    "Subscription",
    "Invoice",
    "Survey",
    "DBSurvey",
    "SurveyQuestion",
    "SurveyResponse",
    "ChatSession",
    "ChatMessage",
    "EventLog",
    "Question",
]
