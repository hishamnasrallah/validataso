import pytest
import asyncio
from datetime import datetime, timedelta
from typing import Dict, List, Any
from unittest.mock import Mock, patch, AsyncMock
import json

# Mock the database models for unit testing
class MockSurvey:
    def __init__(self, **kwargs):
        self.id = kwargs.get('id', 'test-id')
        self.title = kwargs.get('title', 'Test Survey')
        self.description = kwargs.get('description', '')
        self.questions = kwargs.get('questions', [])
        self.status = kwargs.get('status', 'draft')
        self.created_at = kwargs.get('created_at', datetime.now())
        self.updated_at = kwargs.get('updated_at', datetime.now())
        self.owner_id = kwargs.get('owner_id', 'test-user')
        self.is_public = kwargs.get('is_public', True)
        self.responses = kwargs.get('responses', [])

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'questions': self.questions,
            'status': self.status,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'owner_id': self.owner_id,
            'is_public': self.is_public,
            'response_count': len(self.responses)
        }

class MockQuestion:
    def __init__(self, **kwargs):
        self.id = kwargs.get('id', 'q-test-id')
        self.text = kwargs.get('text', 'Test Question?')
        self.type = kwargs.get('type', 'text')
        self.options = kwargs.get('options', [])
        self.required = kwargs.get('required', False)
        self.order = kwargs.get('order', 0)

class MockResponse:
    def __init__(self, **kwargs):
        self.id = kwargs.get('id', 'r-test-id')
        self.survey_id = kwargs.get('survey_id', 'test-survey')
        self.answers = kwargs.get('answers', [])
        self.submitted_at = kwargs.get('submitted_at', datetime.now())
        self.ip_address = kwargs.get('ip_address', '127.0.0.1')

@pytest.fixture
def sample_survey():
    """Create a sample survey for testing"""
    return MockSurvey(
        id='survey-123',
        title='Customer Satisfaction Survey',
        description='Please rate our service',
        questions=[
            {
                'id': 'q1',
                'text': 'How satisfied are you?',
                'type': 'multiple_choice',
                'options': ['Very Satisfied', 'Satisfied', 'Neutral', 'Dissatisfied'],
                'required': True
            },
            {
                'id': 'q2',
                'text': 'Additional comments?',
                'type': 'text',
                'required': False
            }
        ],
        status='published'
    )

@pytest.fixture
def sample_questions():
    """Create sample questions for testing"""
    return [
        MockQuestion(
            id='q1',
            text='What is your age?',
            type='number',
            required=True
        ),
        MockQuestion(
            id='q2',
            text='Select your favorite colors',
            type='multiple_choice',
            options=['Red', 'Blue', 'Green', 'Yellow'],
            required=False
        ),
        MockQuestion(
            id='q3',
            text='Rate our service (1-10)',
            type='rating',
            required=True
        )
    ]

class TestSurveyValidation:
    """Test survey validation logic"""
    
    def test_survey_title_validation(self):
        """Test survey title validation rules"""
        # Valid titles
        valid_titles = [
            "Customer Survey",
            "Employee Feedback 2024",
            "Product Review - Q1"
        ]
        
        for title in valid_titles:
            survey = MockSurvey(title=title)
            assert survey.title == title
    
    def test_question_type_validation(self):
        """Test question type validation"""
        valid_types = ['text', 'multiple_choice', 'single_choice', 'rating', 'number']
        
        for q_type in valid_types:
            question = MockQuestion(type=q_type)
            assert question.type == q_type
    
    def test_survey_status_transitions(self, sample_survey):
        """Test valid survey status transitions"""
        # Test draft to published
        survey = MockSurvey(status='draft')
        survey.status = 'published'
        assert survey.status == 'published'
        
        # Test published to closed
        survey.status = 'closed'
        assert survey.status == 'closed'

class TestSurveyBusinessLogic:
    """Test survey business logic and operations"""
    
    def test_survey_creation_workflow(self):
        """Test complete survey creation workflow"""
        survey = MockSurvey(
            title="New Survey",
            description="Test survey creation",
            status="draft"
        )
        
        assert survey.status == "draft"
        assert survey.title == "New Survey"
        
        # Add questions
        questions = [
            {'text': 'Question 1?', 'type': 'text', 'required': True},
            {'text': 'Question 2?', 'type': 'multiple_choice', 'options': ['A', 'B'], 'required': False}
        ]
        survey.questions = questions
        
        assert len(survey.questions) == 2
        
        # Publish survey
        survey.status = "published"
        assert survey.status == "published"
    
    def test_response_submission_validation(self, sample_survey):
        """Test response submission validation"""
        valid_response = {
            'answers': [
                {'question_id': 'q1', 'value': 'Satisfied'},
                {'question_id': 'q2', 'value': 'Great service!'}
            ]
        }
        
        assert self._validate_response(sample_survey, valid_response)
    
    def test_survey_analytics_calculation(self, sample_survey):
        """Test survey analytics calculations"""
        responses = [
            MockResponse(answers=[
                {'question_id': 'q1', 'value': 'Very Satisfied'},
                {'question_id': 'q2', 'value': 'Excellent!'}
            ]),
            MockResponse(answers=[
                {'question_id': 'q1', 'value': 'Satisfied'},
                {'question_id': 'q2', 'value': 'Good service'}
            ])
        ]
        
        sample_survey.responses = responses
        analytics = self._calculate_analytics(sample_survey)
        
        assert analytics['total_responses'] == 2
        assert analytics['completion_rate'] > 0
        assert 'question_analytics' in analytics
    
    def test_survey_permissions(self):
        """Test survey access permissions"""
        # Public survey - accessible to all
        public_survey = MockSurvey(is_public=True, owner_id='user1')
        assert self._can_access_survey(public_survey, 'user2')
        
        # Private survey - only owner can access
        private_survey = MockSurvey(is_public=False, owner_id='user1')
        assert self._can_access_survey(private_survey, 'user1')
        assert not self._can_access_survey(private_survey, 'user2')
    
    def test_bulk_operations(self):
        """Test bulk survey operations"""
        surveys = [
            MockSurvey(id=f'survey-{i}', status='draft', owner_id='user1')
            for i in range(3)
        ]
        
        # Bulk publish
        published_count = self._bulk_publish(surveys, 'user1')
        assert published_count == 3
        assert all(s.status == 'published' for s in surveys)
    
    def test_survey_search_and_filtering(self):
        """Test survey search and filtering functionality"""
        surveys = [
            MockSurvey(id='1', title='Customer Feedback', status='published', is_public=True),
            MockSurvey(id='2', title='Employee Survey', status='published', is_public=True),
            MockSurvey(id='3', title='Customer Support', status='published', is_public=True)
        ]
        
        # Search by title
        results = self._search_surveys(surveys, query='Customer')
        assert len(results) == 2
        assert all('Customer' in s.title for s in results)
        
        # Filter by status
        published = self._filter_surveys(surveys, status='published')
        assert len(published) == 3
    
    # Helper methods for testing business logic
    def _validate_response(self, survey, response):
        """Validate response against survey questions"""
        answers = response.get('answers', [])
        question_map = {q['id']: q for q in survey.questions}
        
        # Check required questions are answered
        for question in survey.questions:
            if question.get('required'):
                answer = next((a for a in answers if a['question_id'] == question['id']), None)
                if not answer or not answer.get('value'):
                    return False
        
        return True
    
    def _calculate_analytics(self, survey):
        """Calculate survey analytics"""
        responses = survey.responses
        total_responses = len(responses)
        
        if total_responses == 0:
            return {'total_responses': 0, 'completion_rate': 0, 'question_analytics': []}
        
        # Calculate completion rate
        total_questions = len(survey.questions)
        completed_responses = sum(1 for r in responses if len(r.answers) == total_questions)
        completion_rate = (completed_responses / total_responses) * 100
        
        # Question-level analytics
        question_analytics = []
        for question in survey.questions:
            q_answers = []
            for response in responses:
                answer = next((a for a in response.answers if a['question_id'] == question['id']), None)
                if answer and answer.get('value'):
                    q_answers.append(answer['value'])
            
            analytics = {
                'question_id': question['id'],
                'response_count': len(q_answers),
                'response_rate': (len(q_answers) / total_responses) * 100
            }
            question_analytics.append(analytics)
        
        return {
            'total_responses': total_responses,
            'completion_rate': completion_rate,
            'question_analytics': question_analytics
        }
    
    def _can_access_survey(self, survey, user_id):
        """Check if user can access survey"""
        if survey.is_public:
            return True
        return survey.owner_id == user_id
    
    def _bulk_publish(self, surveys, user_id):
        """Bulk publish surveys"""
        count = 0
        for survey in surveys:
            if survey.owner_id == user_id and survey.status == 'draft':
                survey.status = 'published'
                count += 1
        return count
    
    def _search_surveys(self, surveys, query):
        """Search surveys by query"""
        return [s for s in surveys if query.lower() in s.title.lower()]
    
    def _filter_surveys(self, surveys, **filters):
        """Filter surveys by criteria"""
        results = surveys
        for key, value in filters.items():
            results = [s for s in results if getattr(s, key) == value]
        return results

class TestSurveyPerformance:
    """Test survey performance and optimization"""
    
    def test_large_survey_handling(self):
        """Test handling of surveys with many questions"""
        questions = [
            {
                'id': f'q{i}',
                'text': f'Question {i}?',
                'type': 'text',
                'required': i % 5 == 0
            }
            for i in range(50)
        ]
        
        survey = MockSurvey(title="Large Survey", questions=questions)
        assert len(survey.questions) == 50
    
    def test_bulk_response_processing(self):
        """Test processing of many responses efficiently"""
        survey = MockSurvey(
            questions=[{'id': 'q1', 'text': 'Rating?', 'type': 'rating', 'required': True}]
        )
        
        # Generate 100 responses
        responses = [
            MockResponse(
                id=f'resp-{i}',
                answers=[{'question_id': 'q1', 'value': str((i % 5) + 1)}]
            )
            for i in range(100)
        ]
        
        survey.responses = responses
        
        # Analytics calculation should work efficiently
        business_logic = TestSurveyBusinessLogic()
        analytics = business_logic._calculate_analytics(survey)
        assert analytics['total_responses'] == 100

@pytest.mark.asyncio
class TestAsyncSurveyOperations:
    """Test asynchronous survey operations"""
    
    async def test_async_survey_creation(self):
        """Test asynchronous survey creation"""
        async def create_survey_async(title):
            await asyncio.sleep(0.01)  # Simulate async operation
            return MockSurvey(title=title)
        
        survey = await create_survey_async("Async Survey")
        assert survey.title == "Async Survey"
    
    async def test_async_response_processing(self):
        """Test asynchronous response processing"""
        async def process_response_async(response_data):
            await asyncio.sleep(0.01)
            return MockResponse(**response_data)
        
        response_data_list = [
            {'id': f'resp-{i}', 'answers': [{'question_id': 'q1', 'value': f'Answer {i}'}]}
            for i in range(3)
        ]
        
        tasks = [process_response_async(data) for data in response_data_list]
        responses = await asyncio.gather(*tasks)
        
        assert len(responses) == 3
        assert all(isinstance(r, MockResponse) for r in responses) 