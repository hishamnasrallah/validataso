"""Unit tests for user_service.py - comprehensive coverage with TDD approach."""

import pytest
import uuid
from unittest.mock import Mock, patch, MagicMock
from sqlalchemy.orm import Session
from Validata_app.services.user_service import (
    create_user,
    verify_password,
    get_user_by_email,
    get_or_create_oauth_user,
)
from Validata_app.models.user import User as UserModel
from Validata_app.models.oauth import OAuthAccount
from Validata_app.schemas.user import UserCreate


class TestUserService:
    """Test suite for user service functions."""

    def setup_method(self):
        """Set up test fixtures."""
        self.mock_db = Mock(spec=Session)
        self.sample_user_id = uuid.uuid4()
        self.sample_email = "test@example.com"
        self.sample_password = "ValidPassword123"
        self.sample_user_create = UserCreate(
            email=self.sample_email,
            password=self.sample_password,
            role="Free User"
        )

    @patch('Validata_app.services.user_service.ph')
    def test_create_user_success(self, mock_ph):
        """Test successful user creation."""
        mock_user = Mock(spec=UserModel)
        mock_user.id = self.sample_user_id
        mock_user.email = self.sample_email
        
        self.mock_db.add.return_value = None
        self.mock_db.commit.return_value = None
        self.mock_db.refresh.return_value = None
        
        mock_ph.hash.return_value = "hashed_password"

        with patch('Validata_app.services.user_service.UserModel') as mock_user_class:
            mock_user_class.return_value = mock_user
            
            result = create_user(self.mock_db, self.sample_user_create)

            assert result == mock_user
            mock_ph.hash.assert_called_once_with(self.sample_password)
            self.mock_db.add.assert_called_once()
            self.mock_db.commit.assert_called_once()
            self.mock_db.refresh.assert_called_once_with(mock_user)

    def test_create_user_password_too_short(self):
        """Test create_user with password too short."""
        short_password_data = UserCreate(
            email=self.sample_email,
            password="short",
            role="Free User"
        )

        with pytest.raises(ValueError, match="Password must be at least 8 characters"):
            create_user(self.mock_db, short_password_data)

    def test_create_user_password_no_digit(self):
        """Test create_user with password without digit."""
        no_digit_password_data = UserCreate(
            email=self.sample_email,
            password="NoDigitPassword",
            role="Free User"
        )

        with pytest.raises(ValueError, match="Password must contain at least one digit"):
            create_user(self.mock_db, no_digit_password_data)

    def test_create_user_password_no_alpha(self):
        """Test create_user with password without letters."""
        no_alpha_password_data = UserCreate(
            email=self.sample_email,
            password="12345678",
            role="Free User"
        )

        with pytest.raises(ValueError, match="Password must contain at least one letter"):
            create_user(self.mock_db, no_alpha_password_data)

    @patch('Validata_app.services.user_service.ph')
    def test_verify_password_success(self, mock_ph):
        """Test successful password verification."""
        hashed_password = "hashed_password"
        plain_password = "plain_password"
        
        mock_ph.verify.return_value = True
        
        result = verify_password(plain_password, hashed_password)
        
        assert result is True
        mock_ph.verify.assert_called_once_with(hashed_password, plain_password)

    @patch('Validata_app.services.user_service.ph')
    def test_verify_password_failure(self, mock_ph):
        """Test failed password verification."""
        hashed_password = "hashed_password"
        plain_password = "wrong_password"
        
        mock_ph.verify.side_effect = Exception("Invalid password")
        
        result = verify_password(plain_password, hashed_password)
        
        assert result is False
        mock_ph.verify.assert_called_once_with(hashed_password, plain_password)

    def test_get_user_by_email_success(self):
        """Test successful user retrieval by email."""
        mock_user = Mock(spec=UserModel)
        mock_user.id = self.sample_user_id
        mock_user.email = self.sample_email
        
        mock_query = Mock()
        mock_query.filter.return_value.first.return_value = mock_user
        self.mock_db.query.return_value = mock_query

        result = get_user_by_email(self.mock_db, self.sample_email)

        assert result == mock_user
        self.mock_db.query.assert_called_once_with(UserModel)

    def test_get_user_by_email_not_found(self):
        """Test get_user_by_email with non-existent email."""
        mock_query = Mock()
        mock_query.filter.return_value.first.return_value = None
        self.mock_db.query.return_value = mock_query

        result = get_user_by_email(self.mock_db, "nonexistent@example.com")

        assert result is None
        self.mock_db.query.assert_called_once_with(UserModel)

    def test_get_or_create_oauth_user_existing_oauth_account(self):
        """Test get_or_create_oauth_user with existing OAuth account."""
        provider = "google"
        provider_uid = "google_123"
        access_token = "access_token_123"
        
        mock_oauth_account = Mock(spec=OAuthAccount)
        mock_oauth_account.user_id = self.sample_user_id
        mock_oauth_account.provider = provider
        mock_oauth_account.provider_uid = provider_uid
        mock_oauth_account.access_token = "old_access_token"
        
        mock_user = Mock(spec=UserModel)
        mock_user.id = self.sample_user_id
        mock_user.email = self.sample_email
        
        # Mock OAuth account query
        mock_oauth_query = Mock()
        mock_oauth_query.filter_by.return_value.first.return_value = mock_oauth_account
        
        # Mock user query
        mock_user_query = Mock()
        mock_user_query.filter.return_value.first.return_value = mock_user
        
        def query_side_effect(model):
            if model == OAuthAccount:
                return mock_oauth_query
            elif model == UserModel:
                return mock_user_query
            
        self.mock_db.query.side_effect = query_side_effect
        self.mock_db.commit.return_value = None

        result = get_or_create_oauth_user(
            self.mock_db, provider, provider_uid, self.sample_email, access_token
        )

        assert result == mock_user
        assert mock_oauth_account.access_token == access_token
        self.mock_db.commit.assert_called_once()
