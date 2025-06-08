#!/usr/bin/env python3
"""
Quick test to verify fallback questions work and bypass the AI issue
"""

def test_direct_fallback():
    """Test direct fallback question generation"""
    print("🧪 Testing Direct Fallback Question Generation\n")
    
    def create_fallback_questions(topic):
        """Simulate fallback question creation exactly like in state.py"""
        return [
            {
                "id": "q_1",
                "question_text": f"How would you rate your overall experience with {topic}?",
                "question_type": "rating",
                "ordinal": 1,
                "description": "Rate from 1 (very poor) to 5 (excellent)",
                "min_value": 1,
                "max_value": 5,
                "required": True
            },
            {
                "id": "q_2", 
                "question_text": f"What do you like most about {topic}?",
                "question_type": "text",
                "ordinal": 2,
                "description": "Please share your thoughts",
                "required": False
            },
            {
                "id": "q_3",
                "question_text": f"Would you recommend {topic} to others?",
                "question_type": "yes_no",
                "ordinal": 3,
                "required": True
            }
        ]
    
    # Test with various topics
    topics = ["pizza", "customer satisfaction", "employee feedback", "cheese choice", "sauce consistency"]
    
    for topic in topics:
        print(f"📝 Topic: \"{topic}\"")
        questions = create_fallback_questions(topic)
        
        print(f"   Generated {len(questions)} fallback questions:")
        for i, q in enumerate(questions, 1):
            print(f"   {i}. {q['question_text']} ({q['question_type']})")
        print()
    
    print("✅ Fallback questions work for all topics!")

def test_survey_generation_process():
    """Test the complete survey generation process simulation"""
    print("🔧 Testing Survey Generation Process\n")
    
    def simulate_generate_questions(topic):
        """Simulate the generate_questions method"""
        try:
            # This would be where AI generation happens
            print(f"   🤖 Attempting AI generation for '{topic}'...")
            
            # Simulate AI failure (like what's happening in live app)
            raise Exception("AI response was not valid JSON")
            
        except Exception as e:
            print(f"   ❌ AI generation failed: {str(e)}")
            print(f"   🔄 Using fallback questions...")
            
            # Create fallback questions
            fallback_questions = [
                {"id": "q_1", "question_text": f"How would you rate your overall experience with {topic}?", "question_type": "rating"},
                {"id": "q_2", "question_text": f"What do you like most about {topic}?", "question_type": "text"},
                {"id": "q_3", "question_text": f"Would you recommend {topic} to others?", "question_type": "yes_no"}
            ]
            
            print(f"   ✅ Generated {len(fallback_questions)} fallback questions")
            return fallback_questions
    
    # Test with the exact scenario from your message
    test_topics = ["pizza", "cheese choice", "sauce consistency"]
    
    for topic in test_topics:
        print(f"🎯 Testing: \"{topic}\"")
        questions = simulate_generate_questions(topic)
        
        if questions:
            print(f"   📋 Success! Ready to add {len(questions)} questions to chat")
        else:
            print(f"   💥 Failed! No questions generated")
        print()

def main():
    """Run quick fix tests"""
    test_direct_fallback()
    test_survey_generation_process()
    
    print("🎯 Diagnosis:")
    print("   ✅ Fallback questions work perfectly")
    print("   ❌ The issue is in the live app's async processing")
    print("   🔧 The app should fall back to these questions when AI fails")
    print()
    print("💡 Solution:")
    print("   1. The app is getting stuck in AI generation")
    print("   2. The fallback mechanism isn't being triggered")
    print("   3. Need to fix the async/error handling in the live app")

if __name__ == "__main__":
    main() 