#!/usr/bin/env python3
"""
Basic logic tests for survey workflow without importing state.py
"""

def test_survey_detection():
    """Test survey detection logic"""
    test_cases = [
        ("make a survey about pizza", True),
        ("create a survey about customer satisfaction", True), 
        ("generate questions about employee feedback", True),
        ("build survey for product feedback", True),
        ("survey about pizza preferences", True),
        ("just chatting about pizza", False),
    ]
    
    survey_keywords = [
        "create survey", "make survey", "generate survey", "build survey",
        "survey about", "questions about", "create questions", "generate questions"
    ]
    
    print("🔍 Testing Survey Detection Logic:")
    
    for user_input, should_detect in test_cases:
        user_lower = user_input.lower()
        detected = any(keyword in user_lower for keyword in survey_keywords)
        status = "✅" if detected == should_detect else "❌"
        print(f"{status} \"{user_input}\" -> Detected: {detected} (Expected: {should_detect})")
        
        # Use assert instead of returning boolean
        assert detected == should_detect, f"Survey detection failed for '{user_input}': expected {should_detect}, got {detected}"

def test_topic_extraction():
    """Test topic extraction logic"""
    
    def extract_topic(user_input):
        user_lower = user_input.lower()
        about_patterns = [
            "survey about ",
            "questions about ",
            "create survey about ",
            "make survey about ",
            "generate survey about "
        ]
        
        for pattern in about_patterns:
            if pattern in user_lower:
                start_idx = user_lower.find(pattern) + len(pattern)
                topic = user_input[start_idx:].strip()
                topic = topic.rstrip(".,!?;:")
                return topic
        return ""
    
    test_cases = [
        ("make a survey about pizza", "pizza"),
        ("create survey about customer satisfaction", "customer satisfaction"),
        ("survey about movies and entertainment", "movies and entertainment"),
        ("generate questions about employee feedback", "employee feedback"),
        ("create a survey", ""),  # No topic specified
    ]
    
    print("\n🔍 Testing Topic Extraction Logic:")
    
    for user_input, expected_topic in test_cases:
        extracted_topic = extract_topic(user_input)
        status = "✅" if extracted_topic == expected_topic else "❌"
        print(f"{status} \"{user_input}\" -> Topic: \"{extracted_topic}\" (Expected: \"{expected_topic}\")")
        
        # Use assert instead of returning boolean
        assert extracted_topic == expected_topic, f"Topic extraction failed for '{user_input}': expected '{expected_topic}', got '{extracted_topic}'"

def test_fallback_questions():
    """Test fallback question generation logic"""
    
    def create_fallback_questions(topic):
        """Simulate the fallback question creation"""
        return [
            {
                "id": "q_1",
                "question_text": f"How would you rate your overall experience with {topic}?",
                "question_type": "rating",
                "description": "Rate from 1 (very poor) to 5 (excellent)",
                "min_value": 1,
                "max_value": 5,
                "required": True
            },
            {
                "id": "q_2", 
                "question_text": f"What do you like most about {topic}?",
                "question_type": "text",
                "description": "Please share your thoughts",
                "required": False
            },
            {
                "id": "q_3",
                "question_text": f"Would you recommend {topic} to others?",
                "question_type": "yes_no",
                "required": True
            }
        ]
    
    print("\n🔍 Testing Fallback Question Generation:")
    topics = ["pizza", "customer satisfaction", "employee feedback"]
    
    for topic in topics:
        questions = create_fallback_questions(topic)
        print(f"\nFallback questions for '{topic}':")
        
        # Use assert instead of returning boolean
        assert len(questions) == 3, f"Expected 3 questions for '{topic}', got {len(questions)}"
            
        for i, question in enumerate(questions, 1):
            print(f"  {i}. {question['question_text']} ({question['question_type']})")
            
            assert question['question_text'], f"Question {i} for '{topic}' has empty text"
            assert question['id'], f"Question {i} for '{topic}' has no ID"
        
        print(f"✅ Generated 3 valid fallback questions for '{topic}'")

def main():
    """Run all basic logic tests"""
    print("🧪 Running Basic Survey Logic Tests\n")
    
    tests = [
        ("Survey Detection", test_survey_detection),
        ("Topic Extraction", test_topic_extraction),
        ("Fallback Questions", test_fallback_questions),
    ]
    
    all_passed = True
    
    for test_name, test_func in tests:
        try:
            test_func()
            print(f"\n✅ {test_name} - ALL TESTS PASSED")
        except AssertionError as e:
            print(f"\n❌ {test_name} - TEST FAILED: {e}")
            all_passed = False
        print("-" * 50)
    
    if all_passed:
        print("\n🎉 ALL BASIC LOGIC TESTS PASSED!")
        print("Issue is likely in the AI response processing or UI refresh.")
    else:
        print("\n⚠️ SOME BASIC LOGIC TESTS FAILED!")
        print("Need to fix basic logic before testing AI integration.")

if __name__ == "__main__":
    main() 