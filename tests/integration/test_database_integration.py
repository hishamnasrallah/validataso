import pytest
import asyncio
from sqlalchemy import create_engine, event, Integer, text
from sqlalchemy.engine import Engine
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import sessionmaker, Session
import os
from datetime import datetime, timedelta
from typing import List, Dict, Any
import uuid

@event.listens_for(Engine, "connect")
def disable_insertmanyvalues(dbapi_connection, connection_record):
    dbapi_connection.execute("PRAGMA foreign_keys=ON")
    dbapi_connection.execute("PRAGMA journal_mode=WAL")

@pytest.fixture(scope="session")
def engine():
    """Create database engine for testing"""
    DATABASE_URL = os.getenv('DATABASE_URL', 'postgresql+psycopg2://postgres:postgres@db:5432/surveychat')

    return create_engine(DATABASE_URL, echo=False, connect_args={"check_same_thread": False}, execution_options={"insertmanyvalues": False})

@pytest.fixture(scope="session")
def tables(engine):
    """Create all tables for testing"""
    # Import models to ensure they're registered
    from surveychat_app.models import Base
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def db_session(engine, tables):
    """Create a database session for each test"""
    connection = engine.connect()
    transaction = connection.begin()
    SessionLocal = sessionmaker(bind=connection, expire_on_commit=False)
    session = SessionLocal()
    
    yield session
    
    session.close()
    transaction.rollback()
    connection.close()

class TestUserIntegration:
    """Test user-related database operations"""
    
    def test_create_user(self, db_session):
        """Test creating a new user"""
        from surveychat_app.models.user import User
        
        user = User(
            id=uuid.uuid4(),
            email="test@example.com",
            hashed_password="hashed_password_123",
            role="user"
        )
        
        db_session.add(user)
        db_session.commit()
        
        # Verify user was created
        saved_user = db_session.query(User).filter_by(email="test@example.com").first()
        assert saved_user is not None
        assert saved_user.email == "test@example.com"
        assert saved_user.role == "user"
    
    def test_unique_email_constraint(self, db_session):
        """Test that email uniqueness is enforced"""
        from surveychat_app.models.user import User
        
        # Create first user
        user1 = User(
            id=uuid.uuid4(),
            email="duplicate@example.com",
            hashed_password="password1",
            role="user"
        )
        db_session.add(user1)
        db_session.commit()
        
        # Try to create second user with same email
        user2 = User(
            id=uuid.uuid4(),
            email="duplicate@example.com",
            hashed_password="password2",
            role="user"
        )
        db_session.add(user2)
        
        with pytest.raises(IntegrityError):
            db_session.commit()
    
    def test_user_timestamps(self, db_session):
        """Test that timestamps are automatically set"""
        from surveychat_app.models.user import User
        
        user = User(
            id=uuid.uuid4(),
            email="timestamp@example.com",
            hashed_password="password",
            role="user"
        )
        
        db_session.add(user)
        db_session.commit()
        
        assert user.created_at is not None
        assert isinstance(user.created_at, datetime)
        
        # Update user
        original_created = user.created_at
        user.role = "admin"
        db_session.commit()
        
        assert user.created_at == original_created
        assert user.updated_at is not None
        assert user.updated_at >= user.created_at

class TestSurveyIntegration:
    """Test survey-related database operations"""
    
    @pytest.fixture
    def test_user(self, db_session):
        """Create a test user for survey tests"""
        from surveychat_app.models.user import User
        
        user = User(
            id=uuid.uuid4(),
            email="survey_owner@example.com",
            hashed_password="password",
            role="user"
        )
        db_session.add(user)
        db_session.commit()
        return user
    
    def test_create_survey(self, db_session, test_user):
        """Test creating a survey with questions"""
        from surveychat_app.models.survey import Survey
        
        survey = Survey(
            id=uuid.uuid4(),
            user_id=test_user.id,
            title="Integration Test Survey",
            description="Testing database integration",
            status="draft",
            questions=[
                {
                    "id": "q1",
                    "text": "How satisfied are you?",
                    "type": "rating",
                    "required": True,
                    "min_value": 1,
                    "max_value": 5
                },
                {
                    "id": "q2",
                    "text": "Any comments?",
                    "type": "text",
                    "required": False
                }
            ]
        )
        
        db_session.add(survey)
        db_session.commit()
        
        # Verify survey was created
        saved_survey = db_session.query(Survey).filter_by(id=survey.id).first()
        assert saved_survey is not None
        assert saved_survey.title == "Integration Test Survey"
        assert len(saved_survey.questions) == 2
        assert saved_survey.user_id == test_user.id
    
    def test_survey_status_transitions(self, db_session, test_user):
        """Test survey status transitions"""
        from surveychat_app.models.survey import Survey
        
        survey = Survey(
            id=uuid.uuid4(),
            user_id=test_user.id,
            title="Status Test Survey",
            status="draft"
        )
        
        db_session.add(survey)
        db_session.commit()
        
        # Draft -> Published
        survey.status = "published"
        survey.is_published = True
        db_session.commit()
        
        assert survey.status == "published"
        assert survey.is_published is True
        
        # Published -> Closed
        survey.status = "closed"
        db_session.commit()
        
        assert survey.status == "closed"
    
    def test_survey_response_relationship(self, db_session, test_user):
        """Test survey-response relationships"""
        from surveychat_app.models.survey import Survey
        from surveychat_app.models.survey_response import SurveyResponse
        
        # Create survey
        survey = Survey(
            id=uuid.uuid4(),
            user_id=test_user.id,
            title="Response Test Survey",
            status="published",
            is_published=True,
            questions=[
                {
                    "id": "q1",
                    "text": "Test question?",
                    "type": "text", "required": False
                }
            ]
        )
        db_session.add(survey)
        db_session.flush()

        assert survey.id is not None, "Survey ID was not assigned; check model or flush timing"

        responses = []

        # Create responses
        for i in range(3):
            response = SurveyResponse(
                id=uuid.uuid4(),
                survey_id=survey.id,
                respondent_email=f"respondent{i}@example.com",
                responses=[{"question_id": "q1", "value": f"Answer {i}"}],
            )
            responses.append(response)
    
        db_session.add_all(responses)
        db_session.flush()

        # Query responses through relationship
        #responses = db_session.query(SurveyResponse).filter_by(survey_id=survey.id).all()
        #assert len(responses) == 3
        
        # Verify cascade delete
        db_session.delete(survey)
        db_session.commit()
        
        remaining_responses = db_session.query(SurveyResponse).filter_by(survey_id=survey.id).all()
        assert len(remaining_responses) == 0

class TestTransactionIntegration:
    """Test database transactions and rollbacks"""
    
    def test_transaction_rollback(self, db_session):
        """Test that transactions can be rolled back"""
        from surveychat_app.models.user import User
        
        # Create user in transaction
        user = User(
            id=uuid.uuid4(),
            email="rollback@example.com",
            hashed_password="password",
            role="user"
        )
        db_session.add(user)
        
        # Don't commit, just rollback
        db_session.rollback()
        
        # Verify user was not saved
        saved_user = db_session.query(User).filter_by(email="rollback@example.com").first()
        assert saved_user is None
    
    def test_nested_transactions(self, db_session):
        """Test nested transaction behavior"""
        from surveychat_app.models.user import User
        from surveychat_app.models.survey import Survey
        
        # Create user
        user = User(
            id=uuid.uuid4(),
            email="nested@example.com",
            hashed_password="password",
            role="user"
        )
        db_session.add(user)
        db_session.commit()
        
        # Start savepoint
        savepoint = db_session.begin_nested()
        
        try:
            # Create survey
            survey = Survey(
                id=uuid.uuid4(),
                user_id=user.id,
                title="Nested Transaction Survey",
                status="draft"
            )
            db_session.add(survey)
            
            # Force an error
            survey.user_id = "invalid-user-id"
            db_session.commit()
        except:
            savepoint.rollback()
        
        # User should still exist
        assert db_session.query(User).filter_by(id=user.id).first() is not None
        # Survey should not exist
        assert db_session.query(Survey).filter_by(title="Nested Transaction Survey").first() is None

class TestQueryPerformance:
    """Test query performance and optimization"""
    
    def test_bulk_insert_performance(self, db_session):
        """Test bulk insert operations"""
        from surveychat_app.models.user import User
        import time
        
        users = []
        for i in range(100):
            users.append(User(
                id=uuid.uuid4(),
                email=f"bulk{i}@example.com",
                hashed_password="password",
                role="user"
            ))
        
        start_time = time.time()
        db_session.bulk_save_objects(users)
        db_session.commit()
        elapsed_time = time.time() - start_time
        
        # Should complete in reasonable time
        assert elapsed_time < 1.0
        
        # Verify all users were created
        count = db_session.query(User).filter(User.email.like("bulk%@example.com")).count()
        assert count == 100
    
    def test_query_with_joins(self, db_session):
        """Test complex queries with joins"""
        from surveychat_app.models.user import User
        from surveychat_app.models.survey import Survey
        from surveychat_app.models.survey_response import SurveyResponse
        from sqlalchemy import func
        
        # Create test data
        user = User(
            id=uuid.uuid4(),
            email="join_test@example.com",
            hashed_password="password",
            role="user"
        )
        db_session.add(user)
        db_session.flush()
        
        for i in range(5):
            survey = Survey(
                id=uuid.uuid4(),
                user_id=user.id,
                title=f"Survey {i}",
                status="published" if i % 2 == 0 else "draft"
            )
            db_session.add(survey)
        
        db_session.commit()
        
        # Query with join and aggregation
        result = db_session.query(
            User.email,
            func.count(Survey.id).label("survey_count"),
            func.sum(func.cast(Survey.status == "published", Integer)).label("published_count")
        ).join(Survey).group_by(User.id).first()
        
        assert result.email == "join_test@example.com"
        assert result.survey_count == 5
        assert result.published_count == 3

@pytest.mark.asyncio
class TestAsyncDatabaseOperations:
    """Test asynchronous database operations"""
    
    async def test_concurrent_inserts(self, db_session):
        """Test concurrent insert operations"""
        from surveychat_app.models.user import User
        
        async def create_user(index):
            user = User(
                id=uuid.uuid4(),
                email=f"async{index}@example.com",
                hashed_password="password",
                role="user"
            )
            db_session.add(user)
            return user
        
        # Create users concurrently
        tasks = [create_user(i) for i in range(10)]
        users = await asyncio.gather(*tasks)
        
        db_session.commit()
        
        # Verify all users were created
        count = db_session.query(User).filter(User.email.like("async%@example.com")).count()
        assert count == 10 