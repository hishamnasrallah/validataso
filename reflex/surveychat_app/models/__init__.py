# Import Base for integration tests
from surveychat_app.db.session import Base

from .chat_message import ChatMessage, serialize_chat_message
from .chat_session import ChatSession
from .event_log import EventLog
from .invoice import Invoice
from .oauth import OAuthAccount
from .subscription import Subscription
from .survey import Survey
from .survey_question import SurveyQuestion
from .survey_response import SurveyResponse
from .user import User

# This will make all models available when importing from app.models
__all__ = [
    "Base",
    "ChatMessage",
    "ChatSession",
    "EventLog",
    "Invoice",
    "OAuthAccount",
    "Question",
    "Subscription",
    "Survey",
    "SurveyQuestion",
    "SurveyResponse",
    "User",
    "serialize_chat_message",
]

Question = SurveyQuestion
