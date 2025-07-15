"""Unit tests for admin_service.py - comprehensive coverage with TDD approach."""

import logging
import pytest
import uuid
from typing import Any, List
from unittest.mock import Mock, patch, MagicMock
from sqlalchemy.orm import Session

from Validata_app.services.admin_service import (
    list_users,
    list_surveys,
)
from Validata_app.models.user import User
from Validata_app.models.survey import Survey

logger = logging.getLogger(__name__)


class TestAdminService:
    """Test suite for admin service functions."""

    def setup_method(self) -> None:
        """Set up test fixtures."""
        self.mock_db = Mock(spec=Session)
        self.sample_user_id = uuid.uuid4()
        self.sample_email = "test@example.com"
        logger.debug(f"Setup test fixtures - user_id: {self.sample_user_id}")

    def test_list_users_default_pagination(self) -> None:
        """Test list_users with default pagination."""
        mock_users = [
            Mock(spec=User, id=uuid.uuid4(), email="user1@example.com"),
            Mock(spec=User, id=uuid.uuid4(), email="user2@example.com"),
            Mock(spec=User, id=uuid.uuid4(), email="user3@example.com"),
        ]
        
        mock_result = Mock()
        mock_result.scalars.return_value.all.return_value = mock_users
        self.mock_db.execute.return_value = mock_result

        result = list_users(self.mock_db)

        assert result == mock_users
        assert len(result) == 3
        self.mock_db.execute.assert_called_once()
        logger.debug(f"Test passed: list_users returned {len(result)} users")

    def test_list_users_with_email_filter(self) -> None:
        """Test list_users with email filter."""
        mock_users = [
            Mock(spec=User, id=uuid.uuid4(), email="john@example.com"),
            Mock(spec=User, id=uuid.uuid4(), email="johnny@example.com"),
        ]
        
        mock_result = Mock()
        mock_result.scalars.return_value.all.return_value = mock_users
        self.mock_db.execute.return_value = mock_result

        result = list_users(self.mock_db, email_filter="john")

        assert result == mock_users
        assert len(result) == 2
        self.mock_db.execute.assert_called_once()
        logger.debug(f"Test passed: list_users with filter returned {len(result)} users")

    def test_list_surveys_default_pagination(self) -> None:
        """Test list_surveys with default pagination."""
        mock_surveys = [
            Mock(spec=Survey, id=uuid.uuid4(), user_id=uuid.uuid4()),
            Mock(spec=Survey, id=uuid.uuid4(), user_id=uuid.uuid4()),
            Mock(spec=Survey, id=uuid.uuid4(), user_id=uuid.uuid4()),
        ]
        
        mock_result = Mock()
        mock_result.scalars.return_value.unique.return_value.all.return_value = mock_surveys
        self.mock_db.execute.return_value = mock_result

        result = list_surveys(self.mock_db)

        assert result == mock_surveys
        assert len(result) == 3
        self.mock_db.execute.assert_called_once()
        logger.debug(f"Test passed: list_surveys returned {len(result)} surveys")

    def test_list_surveys_with_user_filter(self) -> None:
        """Test list_surveys with user_id filter."""
        filter_user_id = uuid.uuid4()
        mock_surveys = [
            Mock(spec=Survey, id=uuid.uuid4(), user_id=filter_user_id),
            Mock(spec=Survey, id=uuid.uuid4(), user_id=filter_user_id),
        ]
        
        mock_result = Mock()
        mock_result.scalars.return_value.unique.return_value.all.return_value = mock_surveys
        self.mock_db.execute.return_value = mock_result

        result = list_surveys(self.mock_db, user_id_filter=filter_user_id)

        assert result == mock_surveys
        assert len(result) == 2
        self.mock_db.execute.assert_called_once()
        logger.debug(f"Test passed: list_surveys with user filter returned {len(result)} surveys")
