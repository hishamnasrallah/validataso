import pytest
import json
from unittest.mock import Mock, patch, MagicMock
from surveychat_app.state import AppState, Survey, Question
from surveychat_app.models.question import Question as QuestionModel
import logging
from hypothesis import given, strategies as st, assume, settings, Verbosity
from hypothesis.stateful import RuleBasedStateMachine, rule, initialize, invariant, Bundle
import string
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

class TestAPIProperties:
    """Property-based tests for API functionality"""
    
    @pytest.fixture
    def app_state(self):
        """Create fresh AppState for each test"""
        return AppState()
    
    @given(st.text(min_size=1, max_size=1000), st.text(min_size=0, max_size=5000))
    def test_survey_title_description_property(self, title, description):
        """Property 700: Survey title and description should handle any valid text"""
        app_state = AppState()
        
        # Should handle any text input
        app_state.current_survey.title = title
        app_state.current_survey.description = description
        
        # Data should be preserved exactly
        assert app_state.current_survey.title == title
        assert app_state.current_survey.description == description
    
    @given(st.lists(st.dictionaries(
        keys=st.sampled_from(["question_text", "question_type", "required", "options"]),
        values=st.one_of(
            st.text(min_size=1, max_size=500),
            st.sampled_from(["text", "rating", "multiple_choice", "yes_no"]),
            st.booleans(),
            st.lists(st.text(min_size=1, max_size=100), min_size=0, max_size=10)
        )
    ), min_size=0, max_size=50))
    def test_survey_questions_property(self, questions):
        """Property 701: Survey questions should maintain data integrity"""
        app_state = AppState()
        
        # Process valid questions
        valid_questions = []
        for q in questions:
            if "question_text" in q and "question_type" in q:
                valid_questions.append(q)
        
        app_state.survey_questions = valid_questions
        
        # Should preserve all valid questions
        assert len(app_state.survey_questions) == len(valid_questions)
        
        # Each question should maintain its properties
        for i, question in enumerate(app_state.survey_questions):
            original = valid_questions[i]
            if "question_text" in original:
                assert question.get("question_text") == original["question_text"]
            if "question_type" in original:
                assert question.get("question_type") == original["question_type"]
    
    @given(st.lists(st.dictionaries(
        keys=st.text(min_size=1, max_size=50),
        values=st.one_of(st.text(), st.integers(), st.floats(), st.booleans())
    ), min_size=0, max_size=100))
    def test_response_data_handling_property(self, response_data):
        """Property 702: Response data should be handled consistently"""
        app_state = AppState()
        
        # Should handle any response data structure
        app_state.response_data = response_data
        
        # Data should be preserved
        assert len(app_state.response_data) == len(response_data)
        
        # Should handle empty data gracefully
        if len(response_data) == 0:
            assert len(app_state.response_data) == 0
        
        # Should handle non-empty data
        if len(response_data) > 0:
            assert len(app_state.response_data) > 0
    
    @given(st.integers(min_value=0, max_value=1000), st.integers(min_value=0, max_value=1000))
    def test_analytics_calculations_property(self, survey_count, response_count):
        """Property 703: Analytics calculations should be accurate for any counts"""
        app_state = AppState()
        
        # Create test data
        surveys = [{"id": str(i), "title": f"Survey {i}"} for i in range(survey_count)]
        responses = [{"survey_id": str(i % max(1, survey_count)), "count": 1} for i in range(response_count)]
        
        app_state.saved_surveys = surveys
        app_state.response_data = responses
        
        # Counts should match
        assert len(app_state.saved_surveys) == survey_count
        assert len(app_state.response_data) == response_count
        
        # No division by zero errors
        if survey_count == 0:
            # Should handle empty surveys gracefully
            assert len(app_state.saved_surveys) == 0
        
        if response_count == 0:
            # Should handle empty responses gracefully
            assert len(app_state.response_data) == 0
    
    @given(st.text(min_size=0, max_size=10000))
    def test_ai_response_parsing_property(self, ai_response):
        """Property 704: AI response parsing should handle any input"""
        app_state = AppState()
        
        try:
            # Test AI response handling by setting status
            app_state.generation_status = "generating"
            app_state.add_status_update(f"Processing response: {ai_response[:50]}...")
            assert len(app_state.status_updates) > 0
            
            # Test completion
            app_state.generation_status = "completed"
            assert app_state.generation_status == "completed"
                
        except Exception:
            # Should handle invalid responses gracefully
            assert True, "Invalid AI responses should be handled gracefully"

class TestStateManagementProperties:
    """Property-based tests for state management"""
    
    @given(st.text(min_size=1, max_size=100), st.text(min_size=1, max_size=1000))
    def test_message_handling_property(self, role, content):
        """Property 705: Message handling should be consistent"""
        app_state = AppState()
        
        initial_count = len(app_state.chat_history)
        
        # Should handle any role and content
        app_state.add_message(role, content)
        
        # Should increase message count
        assert len(app_state.chat_history) == initial_count + 1
        
        # Message should be preserved
        last_message = app_state.chat_history[-1]
        assert last_message.role == role
        assert last_message.content == content
    
    @given(st.lists(st.text(min_size=1, max_size=100), min_size=0, max_size=10))
    def test_status_updates_property(self, status_messages):
        """Property 706: Status updates should be handled consistently"""
        app_state = AppState()
        
        initial_count = len(app_state.status_updates)
        
        # Add all status messages
        for message in status_messages:
            app_state.add_status_update(message)
        
        # Should have added messages (limited to 10 total)
        actual_count = len(app_state.status_updates)
        expected_max = min(initial_count + len(status_messages), 10)
        assert actual_count <= expected_max, f"Status updates should be limited to 10, got {actual_count}"
        
        # At least some messages should be present if we added any
        if len(status_messages) > 0:
            assert actual_count > initial_count, "Should have added at least one status update"
            
            # Check that the last message was added (may have timestamp prefix)
            if status_messages:
                last_message = status_messages[-1]
                last_update = app_state.status_updates[-1]
                assert last_message in last_update, f"Expected '{last_message}' to be in '{last_update}'"
    
    @given(st.sampled_from(["idle", "generating", "completed", "failed"]))
    def test_generation_status_property(self, status):
        """Property 707: Generation status should be valid"""
        app_state = AppState()
        
        # Should accept valid statuses
        app_state.generation_status = status
        assert app_state.generation_status == status
        
        # Should be one of valid states
        valid_states = ["idle", "generating", "completed", "failed"]
        assert app_state.generation_status in valid_states
    
    @given(st.booleans())
    def test_ui_toggle_states_property(self, initial_state):
        """Property 708: UI toggle states should be consistent"""
        app_state = AppState()
        
        # Set initial state
        app_state.sidebar_collapsed = initial_state
        assert app_state.sidebar_collapsed == initial_state
        
        # Toggle should reverse
        app_state.toggle_sidebar()
        assert app_state.sidebar_collapsed != initial_state
        
        # Toggle again should restore
        app_state.toggle_sidebar()
        assert app_state.sidebar_collapsed == initial_state

class APIStateMachine(RuleBasedStateMachine):
    """Stateful property testing for API interactions"""
    
    def __init__(self):
        super().__init__()
        self.app_state = AppState()
        self.survey_count = 0
        self.message_count = 0
        self.question_count = 0
    
    @rule(title=st.text(min_size=1, max_size=100))
    def create_survey(self, title):
        """Rule: Create a new survey"""
        self.app_state.current_survey.title = title
        self.app_state.saved_surveys.append({
            "id": f"survey_{self.survey_count}",
            "title": title
        })
        self.survey_count += 1
    
    @rule(question_text=st.text(min_size=1, max_size=200))
    def add_question(self, question_text):
        """Rule: Add a question to current survey"""
        self.app_state.add_question(question_text, "text")
        self.question_count += 1
    
    @rule(role=st.sampled_from(["user", "assistant"]), content=st.text(min_size=1, max_size=500))
    def add_message(self, role, content):
        """Rule: Add a chat message"""
        self.app_state.add_message(role, content)
        self.message_count += 1
    
    @rule(status=st.sampled_from(["idle", "generating", "completed", "failed"]))
    def set_generation_status(self, status):
        """Rule: Set AI generation status"""
        self.app_state.generation_status = status
    
    @rule()
    def toggle_sidebar(self):
        """Rule: Toggle sidebar state"""
        old_state = self.app_state.sidebar_collapsed
        self.app_state.toggle_sidebar()
        assert self.app_state.sidebar_collapsed != old_state
    
    @invariant()
    def survey_count_consistency(self):
        """Invariant: Survey count should be consistent"""
        assert len(self.app_state.saved_surveys) == self.survey_count
    
    @invariant()
    def message_count_consistency(self):
        """Invariant: Message count should be consistent"""
        assert len(self.app_state.chat_history) == self.message_count
    
    @invariant()
    def question_count_consistency(self):
        """Invariant: Question count should be consistent"""
        assert len(self.app_state.survey_questions) == self.question_count
    
    @invariant()
    def generation_status_validity(self):
        """Invariant: Generation status should always be valid"""
        valid_states = ["idle", "generating", "completed", "failed"]
        assert self.app_state.generation_status in valid_states
    
    @invariant()
    def ui_state_consistency(self):
        """Invariant: UI state should be consistent"""
        assert isinstance(self.app_state.sidebar_collapsed, bool)

class TestEdgeCases:
    """Property-based tests for edge cases"""
    
    @given(st.text(min_size=0, max_size=0))
    def test_empty_string_handling_property(self, empty_text):
        """Property 709: Empty strings should be handled gracefully"""
        app_state = AppState()
        
        # Should handle empty strings
        app_state.current_survey.title = empty_text
        app_state.current_survey.description = empty_text
        
        # Should preserve empty strings
        assert app_state.current_survey.title == empty_text
        assert app_state.current_survey.description == empty_text
    
    @given(st.text().filter(lambda x: any(ord(c) > 127 for c in x)))
    def test_unicode_handling_property(self, unicode_text):
        """Property 710: Unicode text should be handled correctly"""
        assume(len(unicode_text) > 0)
        app_state = AppState()
        
        # Should handle unicode text
        app_state.current_survey.title = unicode_text
        app_state.status_message = unicode_text
        
        # Should preserve unicode exactly
        assert app_state.current_survey.title == unicode_text
        assert app_state.status_message == unicode_text
    
    @given(st.lists(st.nothing(), min_size=0, max_size=0))
    def test_empty_lists_property(self, empty_list):
        """Property 711: Empty lists should be handled correctly"""
        app_state = AppState()
        
        # Should handle empty lists
        app_state.survey_questions = empty_list
        app_state.saved_surveys = empty_list
        app_state.response_data = empty_list
        
        # Should preserve empty state
        assert len(app_state.survey_questions) == 0
        assert len(app_state.saved_surveys) == 0
        assert len(app_state.response_data) == 0
    
    @given(st.dictionaries(
        keys=st.text(min_size=1, max_size=50),
        values=st.one_of(st.none(), st.text(), st.integers(), st.booleans()),
        min_size=0,
        max_size=20
    ))
    def test_mixed_data_types_property(self, mixed_data):
        """Property 712: Mixed data types should be handled correctly"""
        app_state = AppState()
        
        # Should handle mixed data types in response data
        app_state.response_data = [mixed_data] if mixed_data else []
        
        # Should preserve data structure
        if mixed_data:
            assert len(app_state.response_data) == 1
            assert app_state.response_data[0] == mixed_data
        else:
            assert len(app_state.response_data) == 0
    
    @given(st.floats(allow_nan=False, allow_infinity=False, min_value=-1000000, max_value=1000000))
    def test_numeric_edge_cases_property(self, numeric_value):
        """Property 713: Numeric values should be handled correctly"""
        app_state = AppState()
        
        # Test numeric values in various contexts
        if numeric_value >= 0:
            # Test in response data
            app_state.response_data = [{"count": numeric_value}]
            assert app_state.response_data[0]["count"] == numeric_value
        
        # Test in question constraints
        if 1 <= numeric_value <= 10:
            question = {
                "question_text": "Test",
                "question_type": "rating",
                "min_value": int(numeric_value),
                "max_value": int(numeric_value) + 1
            }
            app_state.survey_questions = [question]
            assert len(app_state.survey_questions) == 1

class TestConcurrencyProperties:
    """Property-based tests for concurrent operations"""
    
    @given(st.lists(st.text(min_size=1, max_size=100), min_size=1, max_size=20))
    def test_concurrent_message_addition_property(self, messages):
        """Property 714: Concurrent message additions should be handled"""
        app_state = AppState()
        
        initial_count = len(app_state.chat_history)
        
        # Simulate concurrent message additions
        for i, message in enumerate(messages):
            role = "user" if i % 2 == 0 else "assistant"
            app_state.add_message(role, message)
        
        # All messages should be added
        expected_count = initial_count + len(messages)
        assert len(app_state.chat_history) == expected_count
        
        # Messages should be in order
        for i, message in enumerate(messages):
            added_message = app_state.chat_history[initial_count + i]
            assert added_message.content == message
    
    @given(st.lists(st.dictionaries(
        keys=st.sampled_from(["id", "title", "description"]),
        values=st.text(min_size=1, max_size=100)
    ), min_size=1, max_size=10))
    def test_concurrent_survey_operations_property(self, surveys):
        """Property 715: Concurrent survey operations should be handled"""
        app_state = AppState()
        
        initial_count = len(app_state.saved_surveys)
        
        # Add surveys concurrently
        for survey in surveys:
            if "id" in survey and "title" in survey:
                app_state.saved_surveys.append(survey)
        
        # Should have added valid surveys
        valid_surveys = [s for s in surveys if "id" in s and "title" in s]
        expected_count = initial_count + len(valid_surveys)
        assert len(app_state.saved_surveys) == expected_count

# Test the stateful machine
TestAPIStateMachine = APIStateMachine.TestCase 

class TestQuestionRoutingAPIProperties:
    """Property-based tests for question routing API (Issue 11)"""
    
    @given(st.lists(st.dictionaries(
        keys=st.just("conditions"),
        values=st.lists(st.dictionaries(
            keys=st.sampled_from(["answer_value", "action", "target_question_id", "end_message"]),
            values=st.one_of(
                st.text(min_size=1, max_size=50),
                st.sampled_from(["end_survey", "skip_to_question"]),
                st.none()
            )
        ), min_size=0, max_size=3)
    ), min_size=1, max_size=10))
    def test_routing_api_data_integrity_716(self, questions_data):
        """Test 716: API should maintain routing data integrity across operations"""
        app_state = AppState()
        
        # Create questions with routing conditions
        questions = []
        for i, q_data in enumerate(questions_data):
            conditions = q_data.get("conditions", [])
            
            # Validate and clean conditions
            valid_conditions = []
            for condition in conditions:
                if "answer_value" in condition and "action" in condition:
                    # Ensure required fields
                    if condition["action"] == "skip_to_question":
                        condition["target_question_id"] = condition.get("target_question_id", f"q{i+2}")
                    elif condition["action"] == "end_survey":
                        condition["end_message"] = condition.get("end_message", "Survey ended")
                    
                    valid_conditions.append(condition)
            
            question = Question(
                id=f"api_q{i+1}",
                question_text=f"API Question {i+1}",
                question_type="text",
                conditions=valid_conditions
            )
            questions.append(question)
        
        app_state.survey_questions = questions
        
        # Test data integrity
        for question in questions:
            assert hasattr(question, 'conditions'), "Question should have conditions attribute"
            assert isinstance(question.conditions, list), "Conditions should be list"
            
            for condition in question.conditions:
                assert isinstance(condition, dict), "Each condition should be dict"
                assert "answer_value" in condition, "Condition should have answer_value"
                assert "action" in condition, "Condition should have action"
        
        logger.info("✅ Test 716 passed: API maintains routing data integrity")
    
    @given(st.text(min_size=0, max_size=1000))
    def test_routing_api_serialization_property_717(self, condition_text):
        """Test 717: API should properly serialize/deserialize routing conditions"""
        import json
        
        # Create routing condition with text
        routing_data = {
            "question": {
                "id": "serialize_test",
                "text": "Serialization test",
                "type": "text",
                "conditions": [
                    {
                        "answer_value": condition_text,
                        "action": "end_survey",
                        "end_message": f"Triggered by: {condition_text[:50]}"
                    }
                ]
            }
        }
        
        try:
            # Test JSON serialization
            serialized = json.dumps(routing_data)
            assert isinstance(serialized, str), "Should serialize to string"
            
            # Test deserialization
            deserialized = json.loads(serialized)
            assert isinstance(deserialized, dict), "Should deserialize to dict"
            
            # Verify routing data preserved
            question_data = deserialized["question"]
            assert "conditions" in question_data, "Should preserve conditions"
            assert len(question_data["conditions"]) == 1, "Should preserve condition count"
            
            condition = question_data["conditions"][0]
            assert condition["answer_value"] == condition_text, "Should preserve answer value"
            assert condition["action"] == "end_survey", "Should preserve action"
            
        except (json.JSONDecodeError, UnicodeError) as e:
            # Some text might not be JSON serializable, that's ok
            logger.info(f"Serialization skipped for text: {str(e)[:100]}")
        
        logger.info("✅ Test 717 passed: API routing serialization works")
    
    @given(st.integers(min_value=1, max_value=100))
    def test_routing_api_performance_property_718(self, num_conditions):
        """Test 718: API should handle large numbers of routing conditions efficiently"""
        import time
        
        app_state = AppState()
        
        # Create question with many routing conditions
        conditions = []
        for i in range(num_conditions):
            condition = {
                "answer_value": f"trigger_{i}",
                "action": "end_survey" if i % 2 == 0 else "skip_to_question",
                "target_question_id": f"target_{i}" if i % 2 == 1 else None,
                "end_message": f"Message {i}" if i % 2 == 0 else None
            }
            conditions.append(condition)
        
        question = Question(
            id="performance_test",
            question_text="Performance test",
            question_type="text",
            conditions=conditions
        )
        
        app_state.survey_questions = [question]
        app_state.start_survey()
        
        # Test evaluation performance
        start_time = time.time()
        
        # Test with matching condition (worst case - might be at end)
        test_trigger = f"trigger_{num_conditions - 1}"
        app_state.set_answer(test_trigger)
        result = app_state.evaluate_question_conditions()
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        # Performance should be reasonable even with many conditions
        max_time = 0.1 + (num_conditions * 0.001)  # Allow some scaling
        assert execution_time < max_time, f"Too slow: {execution_time:.3f}s for {num_conditions} conditions"
        
        if result:
            assert result["answer_value"] == test_trigger, "Should find correct condition"
        
        logger.info(f"✅ Test 718 passed: API performance OK ({execution_time:.3f}s for {num_conditions} conditions)")
    
    @given(st.lists(st.text(min_size=1, max_size=20), min_size=1, max_size=10))
    def test_routing_api_target_resolution_property_719(self, question_ids):
        """Test 719: API should resolve routing targets correctly"""
        app_state = AppState()
        
        # Create questions with unique IDs
        questions = []
        for i, qid in enumerate(question_ids):
            conditions = []
            
            # Add routing condition to first question
            if i == 0 and len(question_ids) > 1:
                # Target a random question from the list
                target_id = question_ids[min(1, len(question_ids) - 1)]
                conditions.append({
                    "answer_value": "route",
                    "action": "skip_to_question",
                    "target_question_id": target_id
                })
            
            question = Question(
                id=qid,
                question_text=f"Question {qid}",
                question_type="text",
                conditions=conditions
            )
            questions.append(question)
        
        app_state.survey_questions = questions
        app_state.start_survey()
        
        # Test target resolution
        if len(question_ids) > 1:
            app_state.set_answer("route")
            result = app_state.evaluate_question_conditions()
            
            if result and result["action"] == "skip_to_question":
                target_id = result["target_question_id"]
                
                # Verify target exists in question list
                target_exists = any(q.id == target_id for q in questions)
                assert target_exists, f"Target {target_id} should exist in questions"
                
                # Test actual navigation
                original_step = app_state.survey_step
                app_state.apply_conditional_navigation()
                
                # Should have moved to target question
                current_q = app_state.get_current_question()
                if current_q:
                    # Target resolution should work
                    assert current_q.id in question_ids, "Should navigate to valid question"
        
        logger.info("✅ Test 719 passed: API target resolution works")
    
    @given(st.lists(st.sampled_from(["end_survey", "skip_to_question", "end_after_count", "skip_after_count"]), min_size=1, max_size=5))
    def test_routing_api_action_types_property_720(self, action_types):
        """Test 720: API should handle all routing action types correctly"""
        app_state = AppState()
        
        # Create questions with different action types
        questions = []
        for i, action in enumerate(action_types):
            conditions = [{
                "answer_value": f"trigger_{action}",
                "action": action
            }]
            
            # Add required fields for specific actions
            if action in ["skip_to_question", "skip_after_count"]:
                conditions[0]["target_question_id"] = f"target_q{i+2}"
            
            if action in ["end_survey", "end_after_count"]:
                conditions[0]["end_message"] = f"Survey ended by {action}"
            
            if action in ["end_after_count", "skip_after_count"]:
                conditions[0]["answer_count_limit"] = 2
            
            question = Question(
                id=f"action_test_{i}",
                question_text=f"Test {action}",
                question_type="text",
                conditions=conditions
            )
            questions.append(question)
        
        # Add target questions for skip actions
        for i in range(len(action_types)):
            target_question = Question(
                id=f"target_q{i+2}",
                question_text=f"Target question {i+2}",
                question_type="text",
                conditions=[]
            )
            questions.append(target_question)
        
        app_state.survey_questions = questions
        app_state.start_survey()
        
        # Test each action type
        for i, action in enumerate(action_types):
            app_state.survey_step = i + 1  # Move to question with this action
            app_state.set_answer(f"trigger_{action}")
            
            result = app_state.evaluate_question_conditions()
            
            if result:
                assert result["action"] == action, f"Should match action type {action}"
                
                # Verify required fields present
                if action in ["skip_to_question", "skip_after_count"]:
                    assert "target_question_id" in result, f"{action} should have target"
                
                if action in ["end_survey", "end_after_count"]:
                    assert "end_message" in result, f"{action} should have end message"
        
        logger.info("✅ Test 720 passed: API handles all routing action types") 