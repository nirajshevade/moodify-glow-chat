"""
Test suite for Moodify-Glow-Chat Backend
Run with: python -m pytest tests/
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from emotion_detector import EmotionDetector
from chatbot import MoodifyChatbot


class TestEmotionDetector:
    """Test emotion detection functionality"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.detector = EmotionDetector()
    
    def test_happy_detection(self):
        """Test detection of happy emotions"""
        result = self.detector.detect_emotion("I am so happy and excited today!")
        assert result['emotion'] in ['happy', 'excited']
        assert result['intensity'] > 0.5
    
    def test_sad_detection(self):
        """Test detection of sad emotions"""
        result = self.detector.detect_emotion("I feel so sad and lonely today")
        assert result['emotion'] == 'sad'
        assert result['intensity'] > 0.3
    
    def test_angry_detection(self):
        """Test detection of angry emotions"""
        result = self.detector.detect_emotion("I am so angry and frustrated right now!")
        assert result['emotion'] == 'angry'
        assert result['intensity'] > 0.3
    
    def test_neutral_detection(self):
        """Test detection of neutral emotions"""
        result = self.detector.detect_emotion("The weather is okay today")
        assert result['emotion'] == 'neutral'
    
    def test_empty_text(self):
        """Test handling of empty text"""
        result = self.detector.detect_emotion("")
        assert result['emotion'] == 'neutral'
        assert result['intensity'] == 0.5
    
    def test_negation_handling(self):
        """Test negation detection"""
        result = self.detector.detect_emotion("I am not happy at all")
        # Should detect less happiness or opposite emotion
        assert result['sentiment_scores']['happy'] < 0.5
    
    def test_emoji_detection(self):
        """Test emoji-based emotion detection"""
        result = self.detector.detect_emotion("😊 😄 🎉")
        assert result['emotion'] == 'happy'
    
    def test_conversation_analysis(self):
        """Test conversation mood analysis"""
        messages = [
            {'text': 'I am happy today'},
            {'text': 'This is great'},
            {'text': 'I feel amazing'}
        ]
        result = self.detector.analyze_conversation(messages)
        assert result['overall_mood'] == 'happy'
        assert result['total_messages'] == 3


class TestMoodifyChatbot:
    """Test chatbot response generation"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.chatbot = MoodifyChatbot()
    
    def test_happy_response(self):
        """Test response generation for happy emotion"""
        response = self.chatbot.generate_response(
            user_message="I'm so happy!",
            detected_emotion='happy',
            emotion_intensity=0.8
        )
        assert len(response) > 0
        assert isinstance(response, str)
    
    def test_sad_response(self):
        """Test response generation for sad emotion"""
        response = self.chatbot.generate_response(
            user_message="I feel sad",
            detected_emotion='sad',
            emotion_intensity=0.7
        )
        assert len(response) > 0
        assert '💙' in response or 'here' in response.lower()
    
    def test_angry_response(self):
        """Test response generation for angry emotion"""
        response = self.chatbot.generate_response(
            user_message="I'm so angry",
            detected_emotion='angry',
            emotion_intensity=0.9
        )
        assert len(response) > 0
    
    def test_greeting_generation(self):
        """Test greeting message generation"""
        greeting = self.chatbot.get_greeting()
        assert len(greeting) > 0
        assert 'Moodify' in greeting
    
    def test_empathy_response(self):
        """Test empathy response generation"""
        response = self.chatbot.generate_empathy_response('sad', 0.8)
        assert len(response) > 0
        assert isinstance(response, str)
    
    def test_contextual_response(self):
        """Test contextual response with emotion transition"""
        response = self.chatbot.generate_contextual_response(
            user_message="I feel better now",
            detected_emotion='happy',
            previous_emotion='sad'
        )
        assert len(response) > 0


if __name__ == '__main__':
    # Run basic tests
    print("Running Emotion Detector Tests...")
    test_detector = TestEmotionDetector()
    test_detector.setup_method()
    
    print("✓ Testing happy detection...")
    test_detector.test_happy_detection()
    
    print("✓ Testing sad detection...")
    test_detector.test_sad_detection()
    
    print("✓ Testing neutral detection...")
    test_detector.test_neutral_detection()
    
    print("\nRunning Chatbot Tests...")
    test_chatbot = TestMoodifyChatbot()
    test_chatbot.setup_method()
    
    print("✓ Testing happy response...")
    test_chatbot.test_happy_response()
    
    print("✓ Testing greeting...")
    test_chatbot.test_greeting_generation()
    
    print("\n✅ All basic tests passed!")
