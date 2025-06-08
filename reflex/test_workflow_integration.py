#!/usr/bin/env python3
"""
Test the complete survey workflow integration to identify where things break
"""

def simulate_chat_workflow():
    """Simulate the chat workflow to identify issues"""
    print("🔍 Simulating Complete Chat Workflow\n")
    
    # Step 1: User Input
    user_input = "make a survey about pizza"
    print(f"1. User Input: \"{user_input}\"")
    
    # Step 2: Survey Detection
    survey_keywords = [
        "create survey", "make survey", "generate survey", "build survey",
        "survey about", "questions about", "create questions", "generate questions"
    ]
    detected = any(keyword in user_input.lower() for keyword in survey_keywords)
    print(f"2. Survey Detected: {detected} ✅")
    
    # Step 3: Topic Extraction
    def extract_topic(user_input):
        user_lower = user_input.lower()
        about_patterns = [
            "survey about ", "questions about ", "create survey about ",
            "make survey about ", "generate survey about "
        ]
        for pattern in about_patterns:
            if pattern in user_lower:
                start_idx = user_lower.find(pattern) + len(pattern)
                topic = user_input[start_idx:].strip().rstrip(".,!?;:")
                return topic
        return ""
    
    topic = extract_topic(user_input)
    print(f"3. Topic Extracted: \"{topic}\" ✅")
    
    # Step 4: Question Generation (simulated)
    def create_fallback_questions(topic):
        return [
            {"id": "q_1", "question_text": f"How would you rate your overall experience with {topic}?", "question_type": "rating"},
            {"id": "q_2", "question_text": f"What do you like most about {topic}?", "question_type": "text"},
            {"id": "q_3", "question_text": f"Would you recommend {topic} to others?", "question_type": "yes_no"}
        ]
    
    questions = create_fallback_questions(topic)
    print(f"4. Questions Generated: {len(questions)} questions ✅")
    
    # Step 5: Chat Message Creation (simulated)
    chat_messages = []
    
    # Add intro message
    intro_msg = f"📋 **Survey Questions Generated!** I've created {len(questions)} questions for your survey. Please review each one:"
    chat_messages.append({"role": "assistant", "content": intro_msg, "type": "text"})
    
    # Add each question as separate message
    for i, question in enumerate(questions, 1):
        question_content = f"**Question {i}:** {question['question_text']}"
        question_content += f"\n📊 **Type:** {question['question_type'].replace('_', ' ').title()}"
        
        question_data = {
            "id": question["id"],
            "question_index": i - 1
        }
        
        chat_messages.append({
            "role": "assistant", 
            "content": question_content, 
            "type": "question",
            "question_data": question_data
        })
    
    # Add summary message
    summary_content = f"📋 **Review Complete!** Use the thumbs up/down on each question."
    chat_messages.append({"role": "assistant", "content": summary_content, "type": "question_summary"})
    
    print(f"5. Chat Messages Created: {len(chat_messages)} messages ✅")
    
    # Step 6: Analyze message types
    message_types = [msg["type"] for msg in chat_messages]
    question_messages = [msg for msg in chat_messages if msg["type"] == "question"]
    summary_messages = [msg for msg in chat_messages if msg["type"] == "question_summary"]
    
    print(f"6. Message Analysis:")
    print(f"   - Total messages: {len(chat_messages)}")
    print(f"   - Question messages: {len(question_messages)}")
    print(f"   - Summary messages: {len(summary_messages)}")
    print(f"   - Message types: {message_types}")
    
    # Step 7: Display expected UI structure
    print(f"\n7. Expected UI Structure:")
    for i, msg in enumerate(chat_messages):
        if msg["type"] == "question":
            print(f"   📊 Question Card {i+1}: \"{msg['content'][:50]}...\"")
            print(f"      - Thumbs up/down buttons")
            print(f"      - Question ID: {msg['question_data']['id']}")
        elif msg["type"] == "question_summary":
            print(f"   📋 Summary Card: Bulk approve/reject buttons")
        else:
            print(f"   💬 Regular Message: \"{msg['content'][:50]}...\"")
    
    print(f"\n✅ Workflow simulation complete!")
    print(f"\n🔍 Key Issues to Investigate:")
    print(f"   1. Why aren't questions being detected in live app?")
    print(f"   2. Why isn't the fallback question path working?") 
    print(f"   3. Why aren't question UI elements showing?")
    print(f"   4. Is the chat submit triggering survey detection?")

def test_ai_response_scenarios():
    """Test different AI response scenarios"""
    print(f"\n🧪 Testing AI Response Scenarios\n")
    
    scenarios = [
        {
            "name": "Thinking + Questions",
            "response": """<think>I need to create pizza questions</think>
            
Here are pizza survey questions:
1. How often do you eat pizza?
2. What's your favorite topping?
3. Do you prefer thin or thick crust?""",
            "expected_thinking": True,
            "expected_questions": True
        },
        {
            "name": "JSON Response",
            "response": """[
  {"question_text": "How do you rate pizza?", "question_type": "rating", "required": true},
  {"question_text": "Favorite topping?", "question_type": "text", "required": false}
]""",
            "expected_thinking": False,
            "expected_questions": True
        },
        {
            "name": "Conversational Response",
            "response": """I'd be happy to help you create a pizza survey! Let me think about what questions would be most useful for understanding pizza preferences...""",
            "expected_thinking": False,
            "expected_questions": False
        }
    ]
    
    for scenario in scenarios:
        print(f"📝 Scenario: {scenario['name']}")
        response = scenario["response"]
        
        # Test thinking extraction
        import re
        thinking_pattern = r'<think>(.*?)</think>'
        thinking_matches = re.findall(thinking_pattern, response, re.DOTALL | re.IGNORECASE)
        has_thinking = len(thinking_matches) > 0
        
        # Test JSON detection
        has_json = '[' in response and ']' in response and 'question_text' in response
        
        # Test numbered questions
        lines = response.split('\n')
        numbered_questions = []
        for line in lines:
            line = line.strip()
            if re.match(r'^\d+\.\s+', line):
                numbered_questions.append(line)
        has_numbered = len(numbered_questions) > 0
        
        print(f"   - Thinking content: {has_thinking} (expected: {scenario['expected_thinking']})")
        print(f"   - JSON format: {has_json}")
        print(f"   - Numbered questions: {has_numbered} ({len(numbered_questions)} found)")
        print(f"   - Overall questions detected: {has_json or has_numbered} (expected: {scenario['expected_questions']})")
        
        if thinking_matches:
            print(f"   - Thinking content: \"{thinking_matches[0][:50].strip()}...\"")
        
        if numbered_questions:
            print(f"   - Sample question: \"{numbered_questions[0]}\"")
        
        print()

def main():
    """Run integration tests"""
    simulate_chat_workflow()
    test_ai_response_scenarios()
    
    print(f"\n🎯 Next Steps:")
    print(f"   1. Fix syntax error in state.py")
    print(f"   2. Test actual chat submission -> survey detection flow")
    print(f"   3. Verify question message types are being rendered correctly")
    print(f"   4. Check UI refresh timing in live app")

if __name__ == "__main__":
    main() 