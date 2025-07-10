import os
import sys

from Validata_app.state.app_state import AppState
from Validata_app.models.survey_question import SurveyQuestion

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))


class TestSurveyWorkflowDebug:
    """Debug tests for the survey generation workflow"""

    def test_survey_detection_keywords(self):
        """Test if survey generation keywords are detected correctly"""
        app_state = AppState()

        test_cases = [
            ("make a survey about pizza", True),
            ("create a survey about customer satisfaction", True),
            ("generate questions about employee feedback", True),
            ("build survey for product feedback", True),
            ("I want a survey about movies", True),  # This should trigger survey generation.
            ("survey about pizza preferences", True),
            ("just chatting about pizza", False),
        ]

        for user_input, should_detect in test_cases:
            user_lower = user_input.lower()
            survey_keywords = [
                "create survey",
                "make survey",
                "generate survey",
                "build survey",
                "survey about",
                "questions about",
                "create questions",
                "generate questions",
            ]

            detected = any(keyword in user_lower for keyword in survey_keywords)
            print(f"Input: '{user_input}' -> Detected: {detected} (Expected: {should_detect})")
            assert detected == should_detect, f"Failed for: {user_input}"

    def test_topic_extraction(self):
        """Test topic extraction from user input"""
        app_state = AppState()

        test_cases = [
            ("make a survey about pizza", "pizza"),
            ("create survey about customer satisfaction", "customer satisfaction"),
            ("generate questions about employee feedback", "employee feedback"),
            ("survey about movies and entertainment", "movies and entertainment"),
            ("create a survey", ""),  # No topic specified
        ]

        for user_input, expected_topic in test_cases:
            extracted_topic = app_state._extract_topic_from_input(user_input)
            print(
                f"Input: '{user_input}' -> Topic: '{extracted_topic}' (Expected: '{expected_topic}')"
            )
            assert extracted_topic == expected_topic, f"Failed for: {user_input}"

    def test_fallback_question_generation(self):
        """Test fallback question generation works correctly"""
        app_state = AppState()

        topics = ["pizza", "customer satisfaction", "employee feedback"]

        for topic in topics:
            questions = app_state._create_fallback_questions(topic)

            print(f"\nFallback questions for '{topic}':")
            assert len(questions) == 3, (
                f"Should generate 3 fallback questions, got {len(questions)}"
            )

            for i, question in enumerate(questions, 1):
                print(f"  {i}. {question.question_text} ({question.question_type})")
                assert question.question_text != "", "Question text should not be empty"
                assert question.id is not None, "Question should have an ID"
                assert question.ordinal == i, f"Question ordinal should be {i}"

    def test_add_questions_to_chat_structure(self):
        """Test that questions are added as individual chat messages"""
        app_state = AppState()

        # Create test questions
        questions = [
            SurveyQuestion(
                id="q1",
                question_text="How do you like pizza?",
                question_type="rating",
                min_value=1,
                max_value=5,
            ),
            SurveyQuestion(
                id="q2",
                question_text="What's your favorite topping?",
                question_type="multiple_choice",
                options=["Pepperoni", "Cheese", "Veggie"],
            ),
            SurveyQuestion(id="q3", question_text="Any other comments?", question_type="text"),
        ]

        initial_count = len(app_state.chat_history)
        app_state.add_questions_to_chat(questions)

        # Should add: 1 intro + 3 questions + 1 summary = 5 messages
        expected_count = initial_count + 5
        actual_count = len(app_state.chat_history)

        print(f"Initial messages: {initial_count}")
        print(f"After adding questions: {actual_count}")
        print(f"Expected: {expected_count}")

        assert actual_count == expected_count, (
            f"Expected {expected_count} messages, got {actual_count}"
        )

        # Check message types
        message_types = [msg.message_type for msg in app_state.chat_history]
        question_messages = [
            msg for msg in app_state.chat_history if msg.message_type == "question"
        ]
        summary_messages = [
            msg for msg in app_state.chat_history if msg.message_type == "question_summary"
        ]

        print(f"Message types: {message_types}")
        print(f"Question messages: {len(question_messages)}")
        print(f"Summary messages: {len(summary_messages)}")

        assert len(question_messages) == 3, (
            f"Should have 3 question messages, got {len(question_messages)}"
        )
        assert len(summary_messages) == 1, (
            f"Should have 1 summary message, got {len(summary_messages)}"
        )

        # Check question data
        for i, msg in enumerate(question_messages):
            assert msg.question_data is not None, f"Question {i + 1} should have question_data"
            assert "id" in msg.question_data, f"Question {i + 1} should have id in question_data"
            print(f"Question {i + 1} data: {msg.question_data}")

    def test_survey_generation_process(self):
        """Test the complete survey generation process"""
        app_state = AppState()

        user_input = "make a survey about pizza"

        # Test 1: Topic extraction
        topic = app_state._extract_topic_from_input(user_input)
        print(f"Step 1 - Extracted topic: '{topic}'")
        assert topic == "pizza", f"Expected 'pizza', got '{topic}'"

        # Test 2: Question generation (should fall back to fallback questions)
        questions = app_state.generate_questions(topic)
        print(f"Step 2 - Generated {len(questions)} questions")
        assert len(questions) > 0, "Should generate at least some questions"

        # Test 3: Add to chat
        initial_chat_count = len(app_state.chat_history)
        app_state.add_questions_to_chat(questions)

        final_chat_count = len(app_state.chat_history)
        added_messages = final_chat_count - initial_chat_count
        expected_messages = 1 + len(questions) + 1  # intro + questions + summary

        print(f"Step 3 - Added {added_messages} messages (expected {expected_messages})")
        assert added_messages == expected_messages, (
            f"Expected {expected_messages} messages, got {added_messages}"
        )

        # Test 4: Survey state
        app_state.survey_questions = questions
        assert app_state.current_survey.topic == topic, "Survey topic should be set"
        assert len(app_state.survey_questions) == len(questions), (
            "Survey questions should be stored"
        )

        print("✅ Complete survey generation process works!")

    def test_ai_response_parsing_workflow(self):
        """Test the AI response parsing workflow"""
        app_state = AppState()

        # Test with a mock AI response that includes thinking tags and questions
        mock_ai_response = """<think>
        I need to create questions about pizza. Let me think about different aspects.
        </think>
        
        Here are some pizza survey questions:
        
        1. How often do you eat pizza?
        2. What's your favorite pizza topping?
        3. Do you prefer thin or thick crust?
        
        These should give good insights!"""

        user_input = "create a survey about pizza"

        # Test the parsing
        app_state._parse_and_process_ai_response(mock_ai_response, user_input)

        # Check results
        thinking_messages = [
            msg for msg in app_state.chat_history if msg.message_type == "thinking"
        ]
        question_messages = [
            msg for msg in app_state.chat_history if msg.message_type == "question"
        ]
        regular_messages = [msg for msg in app_state.chat_history if msg.message_type == "text"]

        print(f"Thinking messages: {len(thinking_messages)}")
        print(f"Question messages: {len(question_messages)}")
        print(f"Regular messages: {len(regular_messages)}")

        # Should extract thinking content
        assert len(thinking_messages) == 1, (
            f"Should have 1 thinking message, got {len(thinking_messages)}"
        )

        # Should extract questions or add as regular message
        total_content_messages = len(question_messages) + len(regular_messages)
        assert total_content_messages > 0, "Should have some content messages"

        print("✅ AI response parsing workflow works!")

    def test_question_approval_workflow(self):
        """Test the question approval workflow"""
        app_state = AppState()

        # Add some questions
        questions = app_state._create_fallback_questions("pizza")
        app_state.survey_questions = questions

        question_id = questions[0].id

        # Test approval
        assert app_state.get_approval_status(question_id) is None, "Initially should be None"

        app_state.approve_question(question_id)
        assert app_state.get_approval_status(question_id) == True, "Should be approved"

        app_state.reject_question(question_id)
        assert app_state.get_approval_status(question_id) == False, "Should be rejected"

        # Test bulk operations
        app_state.approve_all_questions()
        for q in questions:
            assert app_state.get_approval_status(q.id) == True, (
                f"Question {q.id} should be approved"
            )

        print("✅ Question approval workflow works!")


def run_debug_tests():
    """Run all debug tests"""
    test_suite = TestSurveyWorkflowDebug()

    tests = [
        ("Survey Detection", test_suite.test_survey_detection_keywords),
        ("Topic Extraction", test_suite.test_topic_extraction),
        ("Fallback Questions", test_suite.test_fallback_question_generation),
        ("Chat Message Structure", test_suite.test_add_questions_to_chat_structure),
        ("Complete Survey Process", test_suite.test_survey_generation_process),
        ("AI Response Parsing", test_suite.test_ai_response_parsing_workflow),
        ("Question Approval", test_suite.test_question_approval_workflow),
    ]

    print("🔍 Running Survey Workflow Debug Tests\n")

    for test_name, test_func in tests:
        try:
            print(f"🧪 {test_name}...")
            test_func()
            print(f"✅ {test_name} PASSED\n")
        except Exception as e:
            print(f"❌ {test_name} FAILED: {str(e)}\n")
            import traceback

            traceback.print_exc()


if __name__ == "__main__":
    run_debug_tests()
