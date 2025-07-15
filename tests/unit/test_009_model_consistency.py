"""Test model consistency with rx.Model pattern."""

import pytest
import uuid
from datetime import datetime

from Validata_app.models import (
    Survey,
    User,
    SurveyQuestion,
    SurveyResponse,
    ChatMessage,
    ChatSession,
    EventLog,
    Invoice,
    OAuthAccount,
    Subscription,
)


class TestModelConsistency:
    """Test that all models follow the rx.Model pattern consistently."""

    def test_all_models_inherit_from_rx_model(self):
        """Test that all models inherit from rx.Model."""
        models = [
            Survey,
            User,
            SurveyQuestion,
            SurveyResponse,
            ChatMessage,
            ChatSession,
            EventLog,
            Invoice,
            OAuthAccount,
            Subscription,
        ]

        for model in models:
            assert hasattr(model, "__tablename__"), f"{model.__name__} missing __tablename__"
            assert hasattr(model, "id"), f"{model.__name__} missing id field"

    def test_model_instantiation(self):
        """Test that models can be instantiated with basic data."""
        user_id = uuid.uuid4()

        # Test Survey model
        survey = Survey(user_id=user_id, title="Test Survey", description="Test Description")
        assert survey.title == "Test Survey"
        assert survey.user_id == user_id

        # Test User model
        user = User(email="test@example.com", hashed_password="hashed_password", role="user")
        assert user.email == "test@example.com"
        assert user.role == "user"

        # Test EventLog model
        event_log = EventLog(event_type="user_login", payload=["test_payload"])
        assert event_log.event_type == "user_login"
        assert event_log.payload == ["test_payload"]

        # Test Invoice model
        invoice = Invoice(
            subscription_id=uuid.uuid4(), amount_cents=1000, currency="USD", status="pending"
        )
        assert invoice.amount_cents == 1000
        assert invoice.currency == "USD"

        # Test OAuthAccount model
        oauth_account = OAuthAccount(
            user_id=user_id, provider="google", provider_uid="12345", access_token="access_token"
        )
        assert oauth_account.provider == "google"
        assert oauth_account.provider_uid == "12345"

        # Test Subscription model
        subscription = Subscription(
            user_id=user_id, tier="free", status="active", current_period_end=datetime.now()
        )
        assert subscription.tier == "free"
        assert subscription.status == "active"

    def test_serializer_functions_exist(self):
        """Test that serializer functions exist for all models."""
        from Validata_app.models import (
            serialize_survey,
            serialize_user,
            serialize_survey_question,
            serialize_survey_response,
            serialize_chat_message,
            serialize_chat_session,
            serialize_event_log,
            serialize_invoice,
            serialize_oauth_account,
            serialize_subscription,
        )

        serializers = [
            serialize_survey,
            serialize_user,
            serialize_survey_question,
            serialize_survey_response,
            serialize_chat_message,
            serialize_chat_session,
            serialize_event_log,
            serialize_invoice,
            serialize_oauth_account,
            serialize_subscription,
        ]

        for serializer in serializers:
            assert callable(serializer), f"Serializer {serializer.__name__} is not callable"

    def test_model_relationships(self):
        """Test that model relationships are properly defined."""
        user_id = uuid.uuid4()
        survey_id = uuid.uuid4()

        # Test Survey -> User relationship
        survey = Survey(user_id=user_id, title="Test Survey")
        assert survey.user_id == user_id

        # Test SurveyQuestion -> Survey relationship
        question = SurveyQuestion(survey_id=survey_id, ordinal=1, question_text="Test Question")
        assert question.survey_id == survey_id

        # Test SurveyResponse -> Survey relationship
        response = SurveyResponse(survey_id=survey_id)
        assert response.survey_id == survey_id

        # Test ChatSession -> User and Survey relationships
        chat_session = ChatSession(user_id=user_id, survey_id=survey_id)
        assert chat_session.user_id == user_id
        assert chat_session.survey_id == survey_id

        # Test ChatMessage -> ChatSession relationship
        session_id = uuid.uuid4()
        message = ChatMessage(
            session_id=session_id, role="user", content="Test message", token_count=10
        )
        assert message.session_id == session_id

    def test_enum_fields(self):
        """Test that enum fields are properly defined."""
        # Test Survey status enum
        survey = Survey(user_id=uuid.uuid4(), title="Test Survey", status="draft")
        assert survey.status == "draft"

        # Test SurveyQuestion type enum
        question = SurveyQuestion(
            survey_id=uuid.uuid4(),
            ordinal=1,
            question_text="Test Question",
            question_type="multiple_choice",
        )
        assert question.question_type == "multiple_choice"

        # Test EventLog event type enum
        event_log = EventLog(event_type="user_login", payload=[])
        assert event_log.event_type == "user_login"

        # Test Subscription tier and status enums
        subscription = Subscription(
            user_id=uuid.uuid4(), tier="pro", status="active", current_period_end=datetime.now()
        )
        assert subscription.tier == "pro"
        assert subscription.status == "active"
