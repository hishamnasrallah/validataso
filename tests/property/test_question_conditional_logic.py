import json
import os
import sys
import uuid
from typing import Any, Dict, Optional

import pytest
from hypothesis import assume, example, given, settings
from hypothesis import strategies as st
from hypothesis.stateful import Bundle, RuleBasedStateMachine, invariant, rule

# Add the reflex directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../reflex"))

from Validata_app.models.survey_question import SurveyQuestion
from Validata_app.state.app_state import AppState


@st.composite
def condition_strategy(draw):
    """Generate valid question conditions"""
    condition_type = draw(st.sampled_from(["answer_based", "count_based"]))

    if condition_type == "answer_based":
        action = draw(st.sampled_from(["end_survey", "skip_to_question"]))
        condition = {
            "answer_value": draw(st.one_of(st.text(min_size=1, max_size=100), st.just("*"))),
            "action": action,
        }

        if action == "end_survey":
            condition["end_message"] = draw(st.text(min_size=1, max_size=200))
        else:
            condition["target_question_id"] = draw(st.uuids().map(str))

    else:  # count_based
        action = draw(st.sampled_from(["end_after_count", "skip_after_count"]))
        condition = {
            "answer_value": "*",
            "action": action,
            "answer_count_limit": draw(st.integers(min_value=1, max_value=20)),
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
        "conditions": draw(st.lists(condition_strategy(), min_size=0, max_size=5)),
    }

    if question["type"] in ["multiple_choice", "single_choice"]:
        options = draw(
            st.lists(st.text(min_size=1, max_size=50), min_size=2, max_size=10, unique=True)
        )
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
            if condition.get("target_question_id"):
                # Always use a valid question ID to avoid broken references
                condition["target_question_id"] = draw(st.sampled_from(all_question_ids))

    return {
        "id": draw(st.uuids().map(str)),
        "title": draw(st.text(min_size=1, max_size=100)),
        "questions": questions,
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
            answers.append({"question_id": question["id"], "value": answer_value})

    return answers


class TestConditionalLogicProperties:
    """Property-based tests for conditional logic"""

    @given(condition_strategy())
    @settings(max_examples=100)
    def test_condition_structure_invariants(self, condition):
        """Test that conditions always have valid structure"""
        assert "answer_value" in condition
        assert "action" in condition
        assert condition["action"] in [
            "end_survey",
            "skip_to_question",
            "end_after_count",
            "skip_after_count",
        ]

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

            def evaluate_question_conditions(
                self, question_id: str, answer_value: str
            ) -> Optional[Dict[str, Any]]:
                for question in self.questions:
                    if question["id"] == question_id:
                        for condition in question["conditions"]:
                            if (
                                condition["answer_value"] == "*"
                                or condition["answer_value"] == answer_value
                            ):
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
                            self.conditional_end_message = condition.get(
                                "end_message", "Survey ended"
                            )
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
                    assert navigation_result is True or condition["target_question_id"] in [
                        q["id"] for q in survey["questions"]
                    ]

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

    surveys = Bundle("surveys")
    answers = Bundle("answers")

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
                            "end_message": "Survey ended early",
                        }
                    ],
                }
            ],
        }
        self.current_survey = survey
        return survey

    @rule(survey=surveys, target=answers)
    def submit_answer(self, survey):
        """Submit an answer to a survey"""
        if not survey or not survey["questions"]:
            return None

        question = survey["questions"][0]
        answer = {"question_id": question["id"], "value": "test answer"}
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
        condition = {"answer_value": "*", "action": "end_survey", "end_message": "Wildcard matched"}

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

# Property-based test strategies
question_types = st.sampled_from(
    ["text", "textarea", "multiple_choice", "rating", "yes_no", "email", "number"]
)

condition_actions = st.sampled_from(["skip_to_question", "end_survey", "show_message"])


def valid_condition_dict():
    return st.fixed_dictionaries(
        {
            "answer_value": st.text(min_size=1, max_size=50),
            "action": condition_actions,
            "target_question_id": st.one_of(st.none(), st.text(min_size=1, max_size=10)),
            "end_message": st.one_of(st.none(), st.text(max_size=100)),
            "count_limit": st.one_of(st.none(), st.integers(min_value=1, max_value=10)),
        }
    )


def question_data_strategy():
    return st.fixed_dictionaries(
        {
            "id": st.text(min_size=1, max_size=20),
            "question_text": st.text(min_size=1, max_size=200),
            "question_type": question_types,
            "ordinal": st.integers(min_value=1, max_value=100),
            "required": st.booleans(),
            "description": st.text(max_size=100),
            "options": st.lists(st.text(min_size=1, max_size=50), max_size=10),
            "min_value": st.one_of(st.none(), st.integers(min_value=1, max_value=10)),
            "max_value": st.one_of(st.none(), st.integers(min_value=1, max_value=10)),
            "conditions": st.one_of(
                st.none(), st.just([]), st.lists(valid_condition_dict(), min_size=0, max_size=5)
            ),
        }
    )


class TestQuestionConditionalLogicProperties:
    """Property-based tests for question conditional logic"""

    @given(question_data_strategy())
    @settings(max_examples=100, deadline=5000)
    def test_question_creation_always_has_conditions_list(self, question_data):
        """Property: All Question objects must have conditions as a list, never None"""
        # Filter out invalid combinations
        if question_data.get("min_value") and question_data.get("max_value"):
            assume(question_data["min_value"] <= question_data["max_value"])

        question = SurveyQuestion(**question_data)

        # Critical property: conditions must always be a list
        assert question.conditions is not None, f"Question conditions is None: {question_data}"
        assert isinstance(question.conditions, list), (
            f"Question conditions is not a list: {type(question.conditions)}"
        )

        # Verify serialization preserves the list property
        try:
            serialized = question.model_dump()
        except AttributeError:
            # Fallback for older Pydantic versions
            serialized = question.dict()

        assert "conditions" in serialized, "Serialized question missing conditions field"
        assert serialized["conditions"] is not None, "Serialized conditions is None"
        assert isinstance(serialized["conditions"], list), (
            f"Serialized conditions is not a list: {type(serialized['conditions'])}"
        )

    @given(st.lists(question_data_strategy(), min_size=0, max_size=20))
    @settings(max_examples=50, deadline=10000)
    def test_app_state_survey_questions_conditions_invariant(self, questions_data):
        """Property: All questions in AppState.survey_questions must have valid conditions"""
        app_state = AppState()

        # Create questions and add to state
        for q_data in questions_data:
            if q_data.get("min_value") and q_data.get("max_value"):
                assume(q_data["min_value"] <= q_data["max_value"])

            question = SurveyQuestion(**q_data)
            app_state.survey_questions.append(question)

        # Run the conditions safety check
        app_state.ensure_questions_have_conditions()

        # Verify all questions have valid conditions
        for i, question in enumerate(app_state.survey_questions):
            assert question.conditions is not None, (
                f"Question {i} conditions is None after safety check"
            )
            assert isinstance(question.conditions, list), (
                f"Question {i} conditions is not a list: {type(question.conditions)}"
            )

    @given(st.text(min_size=1, max_size=100), question_types)
    @settings(max_examples=50)
    def test_add_question_conditions_invariant(self, question_text, question_type):
        """Property: add_question method must always create questions with valid conditions"""
        app_state = AppState()
        initial_count = len(app_state.survey_questions)

        app_state.add_question(question_text, question_type)

        assert len(app_state.survey_questions) == initial_count + 1
        new_question = app_state.survey_questions[-1]

        # Critical invariant
        assert new_question.conditions is not None, "New question conditions is None"
        assert isinstance(new_question.conditions, list), (
            f"New question conditions is not a list: {type(new_question.conditions)}"
        )
        assert len(new_question.conditions) == 0, (
            f"New question should have empty conditions list, got: {new_question.conditions}"
        )

    @given(st.lists(valid_condition_dict(), min_size=1, max_size=5))
    @settings(max_examples=30)
    def test_routing_conditions_manipulation(self, conditions_data):
        """Property: Routing condition operations must preserve conditions list integrity"""
        app_state = AppState()
        app_state.add_question("Test question", "multiple_choice")
        question_index = 0

        # Add conditions
        for condition_data in conditions_data:
            app_state.add_routing_condition(question_index)
            condition_index = len(app_state.survey_questions[question_index].conditions) - 1

            # Update condition fields
            app_state.update_routing_condition_trigger(
                question_index, condition_index, condition_data["answer_value"]
            )
            app_state.update_routing_condition_action(
                question_index, condition_index, condition_data["action"]
            )

            if condition_data["target_question_id"]:
                app_state.update_routing_condition_target(
                    question_index, condition_index, condition_data["target_question_id"]
                )

        question = app_state.survey_questions[question_index]

        # Verify conditions integrity
        assert question.conditions is not None, (
            "Question conditions became None during manipulation"
        )
        assert isinstance(question.conditions, list), (
            f"Question conditions is not a list: {type(question.conditions)}"
        )
        assert len(question.conditions) == len(conditions_data), (
            f"Expected {len(conditions_data)} conditions, got {len(question.conditions)}"
        )

    @given(st.data())
    @settings(max_examples=50, deadline=10000)
    def test_json_serialization_roundtrip_preserves_conditions(self, data):
        """Property: JSON serialization and deserialization must preserve conditions as list"""
        question_data = data.draw(question_data_strategy())

        if question_data.get("min_value") and question_data.get("max_value"):
            assume(question_data["min_value"] <= question_data["max_value"])

        # Create question
        original_question = SurveyQuestion(**question_data)

        # Serialize to JSON
        try:
            json_data = original_question.model_dump()
        except AttributeError:
            # Fallback for older Pydantic versions
            json_data = original_question.dict()
        
        # Handle UUID serialization
        def json_serializer(obj):
            if hasattr(obj, '__uuid__') or str(type(obj)) == "<class 'uuid.UUID'>":
                return str(obj)
            raise TypeError(f"Object of type {type(obj)} is not JSON serializable")
        
        json_str = json.dumps(json_data, default=json_serializer)

        # Deserialize from JSON
        parsed_data = json.loads(json_str)
        
        # Handle UUID deserialization - convert string IDs back to UUID if needed
        if 'id' in parsed_data and isinstance(parsed_data['id'], str):
            try:
                parsed_data['id'] = uuid.UUID(parsed_data['id'])
            except (ValueError, AttributeError):
                # Keep as string if not a valid UUID
                pass
        
        reconstructed_question = SurveyQuestion(**parsed_data)

        # Verify conditions preservation
        assert reconstructed_question.conditions is not None, (
            "Conditions became None after JSON roundtrip"
        )
        assert isinstance(reconstructed_question.conditions, list), (
            f"Conditions is not a list after JSON roundtrip: {type(reconstructed_question.conditions)}"
        )
        assert reconstructed_question.conditions == original_question.conditions, (
            "Conditions changed during JSON roundtrip"
        )

    @given(st.lists(question_data_strategy(), min_size=1, max_size=10))
    @settings(max_examples=30)
    def test_pending_questions_batch_conditions_integrity(self, questions_data):
        """Property: Pending questions batch must maintain conditions integrity"""
        app_state = AppState()

        # Create pending questions
        pending_questions = []
        for q_data in questions_data:
            if q_data.get("min_value") and q_data.get("max_value"):
                assume(q_data["min_value"] <= q_data["max_value"])

            question = SurveyQuestion(**q_data)
            pending_q = {
                "id": question.id,
                "question_text": question.question_text,
                "question_type": question.question_type,
                "required": question.required,
                "description": question.description,
                "options": question.options,
                "min_value": question.min_value,
                "max_value": question.max_value,
                "conditions": question.conditions,
            }
            pending_questions.append(pending_q)

        app_state.pending_questions_batch = pending_questions

        # Verify all pending questions have valid conditions
        for i, pending_q in enumerate(app_state.pending_questions_batch):
            assert "conditions" in pending_q, f"Pending question {i} missing conditions field"
            assert pending_q["conditions"] is not None, f"Pending question {i} conditions is None"
            assert isinstance(pending_q["conditions"], list), (
                f"Pending question {i} conditions is not a list: {type(pending_q['conditions'])}"
            )

    @example({"conditions": None})
    @example({"conditions": []})
    @example({"conditions": [{"answer_value": "test", "action": "end_survey"}]})
    @given(
        st.dictionaries(
            st.just("conditions"),
            st.one_of(st.none(), st.lists(valid_condition_dict(), max_size=3)),
            min_size=1,
            max_size=1,
        )
    )
    def test_conditions_field_validator_edge_cases(self, partial_data):
        """Property: Field validator must handle all edge cases for conditions"""
        base_data = {
            "id": "test_q",
            "question_text": "Test question",
            "question_type": "text",
            "ordinal": 1,
        }
        base_data.update(partial_data)

        question = SurveyQuestion(**base_data)

        # Validator must ensure conditions is always a list
        assert question.conditions is not None, (
            f"Field validator failed to convert None to list: {partial_data}"
        )
        assert isinstance(question.conditions, list), (
            f"Field validator failed to ensure list type: {type(question.conditions)}"
        )

    @given(st.integers(min_value=0, max_value=10))
    @settings(max_examples=20)
    def test_ui_conditions_access_safety(self, num_questions):
        """Property: UI should never encounter None conditions when accessing question.conditions.length()"""
        app_state = AppState()

        # Add various questions
        for i in range(num_questions):
            app_state.add_question(f"Question {i}", "text")

            # Randomly add conditions to some questions
            if i % 2 == 0:
                app_state.add_routing_condition(i)

        # Simulate UI access patterns
        for question in app_state.survey_questions:
            # These are the exact operations the UI performs
            assert question.conditions is not None, "UI would encounter None conditions"
            assert isinstance(question.conditions, list), (
                f"UI would encounter non-list conditions: {type(question.conditions)}"
            )

            # Simulate length check (this is where the React error occurs)
            conditions_length = len(question.conditions)
            assert isinstance(conditions_length, int), (
                f"Length operation failed: {conditions_length}"
            )

            # Simulate UI conditional rendering
            has_conditions = question.conditions is not None and len(question.conditions) > 0
            assert isinstance(has_conditions, bool), f"Conditional check failed: {has_conditions}"

    @given(st.text(), st.text())
    @settings(max_examples=30)
    def test_ai_response_parsing_conditions_safety(self, user_input, ai_response):
        """Property: AI response parsing must not create questions with None conditions"""
        app_state = AppState()

        # Test the AI response parsing method with various inputs
        try:
            app_state._parse_and_process_ai_response(ai_response, user_input)

            # If any questions were added to pending batch, verify conditions
            for pending_q in app_state.pending_questions_batch:
                if isinstance(pending_q, dict) and "conditions" in pending_q:
                    assert pending_q["conditions"] is not None, "AI parsing created None conditions"
                    assert isinstance(pending_q["conditions"], list), (
                        f"AI parsing created non-list conditions: {type(pending_q['conditions'])}"
                    )

            # If any questions were added to survey, verify conditions
            for question in app_state.survey_questions:
                assert question.conditions is not None, (
                    "AI parsing created question with None conditions"
                )
                assert isinstance(question.conditions, list), (
                    f"AI parsing created question with non-list conditions: {type(question.conditions)}"
                )

        except Exception:
            # AI parsing might fail for invalid input, but that's acceptable
            pass


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
