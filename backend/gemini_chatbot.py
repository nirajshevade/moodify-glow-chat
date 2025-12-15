"""
Gemini-powered Chatbot Module
Uses Google Gemini API for intelligent conversation responses
"""

import os
import logging
from typing import Optional, List, Dict
import google.generativeai as genai

logger = logging.getLogger(__name__)


class GeminiChatbot:
    """Chatbot powered by Google Gemini API"""
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize Gemini chatbot
        
        Args:
            api_key: Google Gemini API key (from env if not provided)
        """
        self.api_key = api_key or os.getenv('GEMINI_API_KEY')
        
        if not self.api_key:
            logger.warning("GEMINI_API_KEY not found in environment variables")
            raise ValueError(
                "GEMINI_API_KEY not set. Please set it in .env file or pass it directly."
            )
        
        # Configure Gemini API
        genai.configure(api_key=self.api_key)
        
        # Initialize model - using gemini-2.0-flash which is the latest model
        self.model = genai.GenerativeModel('gemini-2.0-flash')
        self.conversation_history = []
        
        logger.info("Gemini chatbot initialized successfully")
    
    def generate_response(
        self,
        user_message: str,
        detected_emotion: str,
        emotion_intensity: float,
        conversation_history: Optional[List[Dict]] = None
    ) -> str:
        """
        Generate response using Gemini API
        
        Args:
            user_message: User's input message
            detected_emotion: Detected emotion from sentiment analysis
            emotion_intensity: Intensity of the emotion (0.0 - 1.0)
            conversation_history: Previous messages for context
        
        Returns:
            Generated response from Gemini
        """
        try:
            # Create a system prompt that makes Gemini emotion-aware
            system_prompt = self._create_system_prompt(
                detected_emotion,
                emotion_intensity
            )
            
            # Build conversation context
            context = self._build_context(conversation_history)
            
            # Combine prompts
            full_prompt = f"{system_prompt}\n\n{context}\nUser message: {user_message}\n\nRespond empathetically and appropriately:"
            
            # Generate response
            response = self.model.generate_content(full_prompt)
            
            if response and response.text:
                return response.text.strip()
            else:
                logger.warning("Empty response from Gemini")
                return self._get_fallback_response(detected_emotion, emotion_intensity)
        
        except Exception as e:
            logger.error(f"Error generating response with Gemini: {str(e)}")
            return self._get_fallback_response(detected_emotion, emotion_intensity)
    
    def _create_system_prompt(self, emotion: str, intensity: float) -> str:
        """Create emotion-aware system prompt for Gemini"""
        
        intensity_level = "very strong" if intensity > 0.8 else "moderate" if intensity > 0.5 else "mild"
        
        emotion_prompts = {
            'happy': f"The user is feeling {intensity_level} happiness/joy. Celebrate with them, be enthusiastic and encouraging. Use positive language and emojis.",
            'sad': f"The user is feeling {intensity_level} sadness/grief. Be compassionate, supportive, and validating. Offer comfort and hope.",
            'angry': f"The user is feeling {intensity_level} anger/frustration. Acknowledge their feelings, be calm and understanding. Help them process emotions.",
            'anxious': f"The user is feeling {intensity_level} anxiety/worry. Be reassuring and grounding. Help them feel safe and supported.",
            'excited': f"The user is feeling {intensity_level} excitement/enthusiasm. Match their energy, be upbeat and encouraging. Share their enthusiasm.",
            'neutral': f"The user is in a neutral/calm state. Engage them naturally in conversation. Be friendly and helpful."
        }
        
        return emotion_prompts.get(emotion, emotion_prompts['neutral'])
    
    def _build_context(self, conversation_history: Optional[List[Dict]]) -> str:
        """Build conversation context from history"""
        if not conversation_history:
            return "This is the start of the conversation."
        
        context_lines = ["Recent conversation context:"]
        for msg in conversation_history[-3:]:  # Last 3 messages for context
            if isinstance(msg, dict):
                text = msg.get('text', '')
                is_user = msg.get('isUser', True)
                emotion = msg.get('emotion', '')
                speaker = "User" if is_user else "Assistant"
                context_lines.append(f"{speaker}: {text}")
                if emotion and not is_user:
                    context_lines.append(f"  (detected emotion: {emotion})")
        
        return "\n".join(context_lines)
    
    def _get_fallback_response(self, emotion: str, intensity: float) -> str:
        """Provide fallback response if Gemini fails"""
        fallback_responses = {
            'happy': "That's wonderful! 😊 Your positive energy is contagious! Keep spreading those good vibes!",
            'sad': "I'm here for you. 💙 Remember, it's okay to feel this way. Things will get better.",
            'angry': "I understand you're frustrated. 💢 Take a deep breath. Let's work through this together.",
            'anxious': "I hear your concern. 💭 Anxiety is tough, but you're not alone. Let's take this one step at a time.",
            'excited': "Wow, that's amazing! 🎉 Your excitement is electrifying! Tell me more!",
            'neutral': "I hear you. 💬 Let me know if there's anything specific you'd like to talk about."
        }
        
        return fallback_responses.get(emotion, fallback_responses['neutral'])
    
    def test_connection(self) -> bool:
        """Test if Gemini API connection is working"""
        try:
            response = self.model.generate_content("Hello, respond with 'Hello'")
            return bool(response and response.text)
        except Exception as e:
            logger.error(f"Gemini API connection test failed: {str(e)}")
            return False


class HybridChatbot:
    """
    Hybrid chatbot that uses Gemini for complex responses
    and fallback templates for quick responses
    """
    
    def __init__(self, use_gemini: bool = True):
        """
        Initialize hybrid chatbot
        
        Args:
            use_gemini: Whether to use Gemini API (falls back to templates if False)
        """
        self.use_gemini = use_gemini
        self.gemini_chatbot = None
        
        if use_gemini:
            try:
                self.gemini_chatbot = GeminiChatbot()
            except Exception as e:
                logger.warning(f"Could not initialize Gemini: {str(e)}. Using fallback responses.")
                self.use_gemini = False
        
        # Fallback templates
        self.response_templates = {
            'happy': [
                "That's wonderful! 😊 Your positive energy is contagious! Keep spreading those good vibes!",
                "I love your enthusiasm! 🌟 It's amazing to see you so happy!",
                "Your happiness is radiating through! 💫 What's making your day so great?",
                "That's fantastic! 🎉 I'm so glad you're feeling this way!",
            ],
            'sad': [
                "I'm here for you. 💙 Remember, it's okay to feel this way. Things will get better.",
                "I hear you, and your feelings are valid. 🤗 Would you like to talk about what's bothering you?",
                "I'm sorry you're going through this. 💙 Take your time, and know that brighter days are ahead.",
                "It's okay to feel down sometimes. 🌙 I'm here to listen without judgment.",
            ],
            'angry': [
                "I understand you're frustrated. 💢 Take a deep breath. Let's work through this together.",
                "I hear your frustration. 😤 It's okay to feel angry. Would you like to talk about what triggered this?",
                "That sounds really frustrating. 💭 Sometimes it helps to express what's bothering you.",
                "I can sense your frustration. 🌊 Let's take a moment and see if we can find a way forward.",
            ],
            'anxious': [
                "I hear your concern. 💭 Anxiety is tough, but you're not alone. Let's take this one step at a time.",
                "It sounds like you're feeling overwhelmed. 🌊 Would it help to break things down together?",
                "Breathe with me. 🧘 You're safe here, and we can work through this at your pace.",
                "Your worries are heard. 🕊️ Let's focus on what we can control right now.",
            ],
            'excited': [
                "Wow, that's amazing! 🎉 Your excitement is electrifying! Tell me more!",
                "I love your energy! ⚡ This is so exciting! What's got you so pumped?",
                "That's incredible! 🚀 I can feel your enthusiasm from here! Share all the details!",
                "Yes! 🌟 Your excitement is absolutely wonderful! Keep that energy going!",
            ],
            'neutral': [
                "I hear you. 💬 Let me know if there's anything specific you'd like to talk about.",
                "Thanks for sharing. 📝 What else is on your mind?",
                "I'm listening. 👂 Feel free to share more if you'd like.",
                "Got it. 💭 Is there something specific I can help you with?",
            ]
        }
    
    def generate_response(
        self,
        user_message: str,
        detected_emotion: str,
        emotion_intensity: float,
        conversation_history: Optional[List[Dict]] = None,
        use_ai: bool = True
    ) -> str:
        """
        Generate response - tries Gemini first, falls back to templates
        
        Args:
            user_message: User's message
            detected_emotion: Detected emotion
            emotion_intensity: Emotion intensity
            conversation_history: Previous messages
            use_ai: Whether to try using Gemini
        
        Returns:
            Generated response
        """
        # Try Gemini if available and enabled
        if use_ai and self.use_gemini and self.gemini_chatbot:
            try:
                return self.gemini_chatbot.generate_response(
                    user_message,
                    detected_emotion,
                    emotion_intensity,
                    conversation_history
                )
            except Exception as e:
                logger.warning(f"Gemini generation failed, using fallback: {str(e)}")
        
        # Fall back to templates
        import random
        templates = self.response_templates.get(detected_emotion, self.response_templates['neutral'])
        return random.choice(templates)
    
    def test_gemini(self) -> bool:
        """Test if Gemini is available and working"""
        if self.gemini_chatbot:
            return self.gemini_chatbot.test_connection()
        return False
