"""
Quick test script to verify backend functionality
Run with: python quick_test.py
"""

from emotion_detector import EmotionDetector
from chatbot import MoodifyChatbot

def test_emotion_detection():
    """Test emotion detection with sample messages"""
    print("=" * 60)
    print("TESTING EMOTION DETECTION")
    print("=" * 60)
    
    detector = EmotionDetector()
    
    test_messages = [
        "I'm so happy and excited today! 🎉",
        "I feel really sad and lonely right now 😢",
        "This is so frustrating, I'm really angry!",
        "I'm worried about tomorrow, feeling anxious",
        "The weather is okay today",
    ]
    
    for message in test_messages:
        result = detector.detect_emotion(message)
        print(f"\nMessage: '{message}'")
        print(f"Detected Emotion: {result['emotion']}")
        print(f"Intensity: {result['intensity']}")
        print(f"Scores: {result['sentiment_scores']}")


def test_chatbot_responses():
    """Test chatbot response generation"""
    print("\n" + "=" * 60)
    print("TESTING CHATBOT RESPONSES")
    print("=" * 60)
    
    chatbot = MoodifyChatbot()
    detector = EmotionDetector()
    
    test_conversations = [
        "I'm feeling great today!",
        "I'm so sad and down",
        "This makes me so angry",
        "I'm really anxious about this",
    ]
    
    for message in test_conversations:
        emotion_result = detector.detect_emotion(message)
        response = chatbot.generate_response(
            user_message=message,
            detected_emotion=emotion_result['emotion'],
            emotion_intensity=emotion_result['intensity']
        )
        
        print(f"\nUser: {message}")
        print(f"Emotion: {emotion_result['emotion']} (intensity: {emotion_result['intensity']})")
        print(f"Bot: {response}")


def test_conversation_analysis():
    """Test conversation mood analysis"""
    print("\n" + "=" * 60)
    print("TESTING CONVERSATION ANALYSIS")
    print("=" * 60)
    
    detector = EmotionDetector()
    
    conversation = [
        {'text': 'I had a great day today!'},
        {'text': 'Everything went perfectly'},
        {'text': 'I feel so blessed and grateful'},
    ]
    
    result = detector.analyze_conversation(conversation)
    
    print(f"\nConversation with {result['total_messages']} messages:")
    print(f"Overall Mood: {result['overall_mood']}")
    print(f"Dominant Emotions: {result['dominant_emotions']}")
    print(f"Average Intensity: {result['average_intensity']}")
    print(f"Emotion Distribution: {result['emotion_distribution']}")


if __name__ == '__main__':
    print("\n🎭 MOODIFY-GLOW-CHAT BACKEND TEST SUITE 🎭\n")
    
    try:
        test_emotion_detection()
        test_chatbot_responses()
        test_conversation_analysis()
        
        print("\n" + "=" * 60)
        print("✅ ALL TESTS COMPLETED SUCCESSFULLY!")
        print("=" * 60)
        print("\nBackend is ready to use! Start the Flask server with:")
        print("  python app.py")
        print("\n")
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        print("\nMake sure all dependencies are installed:")
        print("  pip install -r requirements.txt")
