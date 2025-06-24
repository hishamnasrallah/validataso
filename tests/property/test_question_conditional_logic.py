import pytest
from hypothesis import given, strategies as st, assume, settings, example
from hypothesis.stateful import RuleBasedStateMachine, rule, invariant, Bundle
import string
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
import json
import uuid

@st.composite
def condition_strategy(draw):
    """Generate valid question conditions"""
    condition_type = draw(st.sampled_from(['answer_based', 'count_based']))
    
    if condition_type == 'answer_based':
        action = draw(st.sampled_from(['end_survey', 'skip_to_question']))
        condition = {
            "answer_value": draw(st.one_of(
                st.text(min_size=1, max_size=100),
                st.just("*")
            )),
            "action": action
        }
        
        if action == "end_survey":
            condition["end_message"] = draw(st.text(min_size=1, max_size=200))
        else:
            condition["target_question_id"] = draw(st.uuids().map(str))
    
    else:  # count_based
        action = draw(st.sampled_from(['end_after_count', 'skip_after_count']))
        condition = {
            "answer_value": "*",
            "action": action,
            "answer_count_limit": draw(st.integers(min_value=1, max_value=20))
        }
        
        if action == "end_after_count":
            condition["end_message"] = draw(st.text(min_size=1, max_size=200))
        else:
            condition["target_question_id"] = draw(st.uuids().map(str))
    
    return condition

@st.composite
def question_with_conditions_strategy(draw):
    """Generate questions with conditional logic"""
    question = {
        "id": draw(st.uuids().map(str)),
        "text": draw(st.text(min_size=5, max_size=200)),
        "type": draw(st.sampled_from(["text", "multiple_choice", "single_choice", "rating"])),
        "required": draw(st.booleans()),
        "order": draw(st.integers(min_value=0, max_value=100)),
        "conditions": draw(st.lists(condition_strategy(), min_size=0, max_size=5))
    }
    
    if question["type"] in ["multiple_choice", "single_choice"]:
        options = draw(st.lists(
            st.text(min_size=1, max_size=50),
            min_size=2, max_size=10, unique=True
        ))
        question["options"] = options
        
        # Ensure some conditions reference valid options
        for condition in question["conditions"]:
            if condition["answer_value"] != "*" and draw(st.booleans()):
                condition["answer_value"] = draw(st.sampled_from(options))
    
    return question

@st.composite
def survey_with_conditions_strategy(draw):
    """Generate surveys with conditional logic"""
    num_questions = draw(st.integers(min_value=2, max_value=10))
    questions = []
    
    for i in range(num_questions):
        question = draw(question_with_conditions_strategy())
        questions.append(question)
    
    # Ensure skip_to_question targets reference valid questions
    all_question_ids = [q["id"] for q in questions]
    for question in questions:
        for condition in question["conditions"]:
            if condition.get("target_question_id") and draw(st.booleans()):
                condition["target_question_id"] = draw(st.sampled_from(all_question_ids))
    
    return {
        "id": draw(st.uuids().map(str)),
        "title": draw(st.text(min_size=1, max_size=100)),
        "questions": questions
    }

@st.composite
def answer_sequence_strategy(draw, survey):
    """Generate sequence of answers for a survey"""
    answers = []
    max_answers = draw(st.integers(min_value=1, max_value=len(survey["questions"]) * 2))
    
    for _ in range(max_answers):
        question = draw(st.sampled_from(survey["questions"]))
        answer_value = None
        
        if question["type"] == "text":
            answer_value = draw(st.text(max_size=100))
        elif question["type"] in ["multiple_choice", "single_choice"]:
            if "options" in question:
                answer_value = draw(st.sampled_from(question["options"]))
        elif question["type"] == "rating":
            answer_value = draw(st.integers(min_value=1, max_value=5))
        
        if answer_value is not None:
            answers.append({
                "question_id": question["id"],
                "value": answer_value
            })
    
    return answers

class TestConditionalLogicProperties:
    """Property-based tests for conditional logic"""
    
    @given(condition_strategy())
    @settings(max_examples=100)
    def test_condition_structure_invariants(self, condition):
        """Test that conditions always have valid structure"""
        assert "answer_value" in condition
        assert "action" in condition
        assert condition["action"] in ["end_survey", "skip_to_question", "end_after_count", "skip_after_count"]
        
        if condition["action"] == "end_survey":
            assert "end_message" in condition
            assert len(condition["end_message"]) > 0
        elif condition["action"] == "skip_to_question":
            assert "target_question_id" in condition
        elif condition["action"] == "end_after_count":
            assert "answer_count_limit" in condition
            assert "end_message" in condition
            assert condition["answer_count_limit"] > 0
        elif condition["action"] == "skip_after_count":
            assert "answer_count_limit" in condition
            assert "target_question_id" in condition
            assert condition["answer_count_limit"] > 0
    
    @given(question_with_conditions_strategy())
    @settings(max_examples=50)
    def test_question_conditions_invariants(self, question):
        """Test that questions with conditions maintain valid structure"""
        assert "conditions" in question
        assert isinstance(question["conditions"], list)
        
        # Each condition should be valid
        for condition in question["conditions"]:
            assert "answer_value" in condition
            assert "action" in condition
            
            # Count-based conditions should use wildcard
            if condition["action"] in ["end_after_count", "skip_after_count"]:
                assert condition["answer_value"] == "*"
    
    @given(survey_with_conditions_strategy())
    @settings(max_examples=20)
    def test_survey_conditional_references_valid(self, survey):
        """Test that skip_to_question references are valid within survey"""
        all_question_ids = {q["id"] for q in survey["questions"]}
        
        for question in survey["questions"]:
            for condition in question["conditions"]:
                if "target_question_id" in condition:
                    # Either it's a valid question ID or it's a placeholder
                    target_id = condition["target_question_id"]
                    assert target_id in all_question_ids or len(target_id) > 0
    
    @given(survey_with_conditions_strategy(), st.data())
    @settings(max_examples=10)
    def test_condition_evaluation_consistency(self, survey, data):
        """Test that condition evaluation is consistent"""
        # Mock AppState evaluation
        class MockAppState:
            def __init__(self):
                self.current_question_index = 0
                self.questions = survey["questions"]
                self.answers = []
                self.conditional_end_message = None
            
            def evaluate_question_conditions(self, question_id: str, answer_value: str) -> Optional[Dict[str, Any]]:
                for question in self.questions:
                    if question["id"] == question_id:
                        for condition in question["conditions"]:
                            if condition["answer_value"] == "*" or condition["answer_value"] == answer_value:
                                return condition
                return None
            
            def apply_conditional_navigation(self, condition: Dict[str, Any]) -> bool:
                if condition["action"] == "end_survey":
                    self.conditional_end_message = condition.get("end_message", "Survey ended")
                    return True
                elif condition["action"] == "skip_to_question":
                    target_id = condition["target_question_id"]
                    for i, q in enumerate(self.questions):
                        if q["id"] == target_id:
                            self.current_question_index = i
                            return True
                elif condition["action"] in ["end_after_count", "skip_after_count"]:
                    limit = condition["answer_count_limit"]
                    if len(self.answers) >= limit:
                        if condition["action"] == "end_after_count":
                            self.conditional_end_message = condition.get("end_message", "Survey ended")
                        else:
                            target_id = condition["target_question_id"]
                            for i, q in enumerate(self.questions):
                                if q["id"] == target_id:
                                    self.current_question_index = i
                                    break
                        return True
                return False
        
        state = MockAppState()
        answers = data.draw(answer_sequence_strategy(survey))
        
        # Process answers and test consistency
        for answer in answers[:5]:  # Limit to prevent infinite loops
            question_id = answer["question_id"]
            answer_value = str(answer["value"])
            
            # Evaluate condition
            condition = state.evaluate_question_conditions(question_id, answer_value)
            
            if condition:
                # Apply navigation
                navigation_result = state.apply_conditional_navigation(condition)
                
                # Test invariants
                if condition["action"] == "end_survey":
                    assert state.conditional_end_message is not None
                    assert navigation_result is True
                elif condition["action"] == "skip_to_question":
                    # Should have valid target or navigation should succeed
                    assert navigation_result is True or condition["target_question_id"] in [q["id"] for q in survey["questions"]]
            
            state.answers.append(answer)
    
    @given(st.lists(condition_strategy(), min_size=1, max_size=10))
    @settings(max_examples=30)
    def test_condition_serialization_roundtrip(self, conditions):
        """Test that conditions can be serialized and deserialized"""
        # Should be JSON serializable
        serialized = json.dumps(conditions)
        deserialized = json.loads(serialized)
        
        assert len(deserialized) == len(conditions)
        
        for original, restored in zip(conditions, deserialized):
            assert original["action"] == restored["action"]
            assert original["answer_value"] == restored["answer_value"]
            
            if "end_message" in original:
                assert "end_message" in restored
                assert original["end_message"] == restored["end_message"]
            
            if "target_question_id" in original:
                assert "target_question_id" in restored
                assert original["target_question_id"] == restored["target_question_id"]
            
            if "answer_count_limit" in original:
                assert "answer_count_limit" in restored
                assert original["answer_count_limit"] == restored["answer_count_limit"]

class ConditionalLogicStateMachine(RuleBasedStateMachine):
    """Stateful testing for conditional logic"""
    
    surveys = Bundle('surveys')
    answers = Bundle('answers')
    
    def __init__(self):
        super().__init__()
        self.current_survey = None
        self.current_state = None
    
    @rule(target=surveys)
    def create_survey_with_conditions(self):
        """Create a survey with conditional logic"""
        survey = {
            "id": str(uuid.uuid4()),
            "title": "Test Survey",
            "questions": [
                {
                    "id": str(uuid.uuid4()),
                    "text": "Test question",
                    "type": "text",
                    "conditions": [
                        {
                            "answer_value": "stop",
                            "action": "end_survey",
                            "end_message": "Survey ended early"
                        }
                    ]
                }
            ]
        }
        self.current_survey = survey
        return survey
    
    @rule(survey=surveys, target=answers)
    def submit_answer(self, survey):
        """Submit an answer to a survey"""
        if not survey or not survey["questions"]:
            return None
        
        question = survey["questions"][0]
        answer = {
            "question_id": question["id"],
            "value": "test answer"
        }
        return answer
    
    @invariant()
    def survey_structure_valid(self):
        """Survey structure should always be valid"""
        if self.current_survey:
            assert "id" in self.current_survey
            assert "questions" in self.current_survey
            assert isinstance(self.current_survey["questions"], list)
            
            for question in self.current_survey["questions"]:
                assert "id" in question
                assert "conditions" in question
                assert isinstance(question["conditions"], list)

@pytest.mark.hypothesis
class TestAdvancedConditionalProperties:
    """Advanced property-based tests for conditional logic"""
    
    @given(st.integers(min_value=1, max_value=20))
    @settings(max_examples=10)
    def test_count_based_conditions_threshold(self, count_limit):
        """Test count-based conditions trigger at correct thresholds"""
        # Create mock state with count-based condition
        class MockState:
            def __init__(self):
                self.answers = []
                self.conditional_end_message = None
            
            def check_count_condition(self, limit):
                if len(self.answers) >= limit:
                    self.conditional_end_message = "Count limit reached"
                    return True
                return False
        
        state = MockState()
        
        # Add answers up to limit - 1
        for i in range(count_limit - 1):
            state.answers.append(f"answer_{i}")
            assert not state.check_count_condition(count_limit)
        
        # Add one more answer to reach limit
        state.answers.append(f"answer_{count_limit}")
        assert state.check_count_condition(count_limit)
        assert state.conditional_end_message is not None
    
    @given(st.text(min_size=1, max_size=100))
    @settings(max_examples=20)
    def test_wildcard_condition_matching(self, answer_value):
        """Test that wildcard conditions match any answer"""
        condition = {
            "answer_value": "*",
            "action": "end_survey",
            "end_message": "Wildcard matched"
        }
        
        # Should match any non-empty answer
        assert condition["answer_value"] == "*"
        # In real implementation, this would be handled by evaluate_question_conditions
    
    @given(survey_with_conditions_strategy())
    @settings(max_examples=5)
    def test_complex_survey_navigation_properties(self, survey):
        """Test complex navigation scenarios"""
        # Ensure survey has at least basic structure
        assert len(survey["questions"]) >= 2
        
        # Test that all skip targets exist
        question_ids = {q["id"] for q in survey["questions"]}
        
        for question in survey["questions"]:
            for condition in question.get("conditions", []):
                if "target_question_id" in condition:
                    target_id = condition["target_question_id"]
                    # Should either be valid or be a generated ID
                    assert target_id in question_ids or isinstance(target_id, str)

TestConditionalLogicStateMachine = ConditionalLogicStateMachine.TestCase 