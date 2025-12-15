"""
Moodify Chatbot - Response Generation Module
Generates emotion-aware responses based on detected user emotions
"""

import random
from typing import Dict, List, Optional


class MoodifyChatbot:
    """Emotion-aware chatbot that generates contextual responses"""
    
    def __init__(self):
        """Initialize chatbot with response templates"""
        self.response_templates = {
            'happy': [
                "That's wonderful! 😊 Your positive energy is contagious! Keep spreading those good vibes!",
                "I love your enthusiasm! 🌟 It's amazing to see you so happy!",
                "Your happiness is radiating through the screen! 💫 What's making your day so great?",
                "That's fantastic! 🎉 I'm so glad you're feeling this way!",
                "Your joy is absolutely infectious! 😄 Keep that beautiful smile going!",
                "I can feel your positive energy! ✨ Tell me more about what's bringing you joy!",
                "This is so uplifting! 🌈 Your happiness makes my circuits light up!",
            ],
            'sad': [
                "I'm here for you. 💙 Remember, it's okay to feel this way. Things will get better.",
                "I hear you, and your feelings are valid. 🤗 Would you like to talk about what's bothering you?",
                "I'm sorry you're going through this. 💙 Take your time, and know that brighter days are ahead.",
                "It's okay to feel down sometimes. 🌙 I'm here to listen without judgment.",
                "I understand this is tough. 💙 Remember, emotions are temporary, and you're stronger than you think.",
                "Sending you comfort and support. 🕊️ You don't have to go through this alone.",
                "Your feelings matter. 💙 Take care of yourself and remember that it's okay to not be okay sometimes.",
            ],
            'angry': [
                "I understand you're frustrated. 💢 Take a deep breath. Let's work through this together.",
                "I hear your frustration. 😤 It's okay to feel angry. Would you like to talk about what triggered this?",
                "That sounds really frustrating. 💭 Sometimes it helps to express what's bothering you.",
                "I can sense your frustration. 🌊 Let's take a moment and see if we can find a way forward.",
                "It's valid to feel this way. 💢 Anger is a natural emotion. What happened?",
                "I'm here to listen. 🎧 Sometimes venting can help. Tell me what's on your mind.",
                "Take your time. 🧘 When you're ready, I'm here to help you process these feelings.",
            ],
            'anxious': [
                "I hear your concern. 💭 Anxiety is tough, but you're not alone. Let's take this one step at a time.",
                "It sounds like you're feeling overwhelmed. 🌊 Would it help to break things down together?",
                "Breathe with me. 🧘 You're safe here, and we can work through this at your pace.",
                "I understand that anxiety can be overwhelming. 💙 What's weighing on your mind?",
                "Your worries are heard. 🕊️ Let's focus on what we can control right now.",
                "That feeling is valid. 💭 Anxiety can be challenging, but you've got this. What's troubling you?",
                "Take a moment for yourself. 🌸 Remember, it's okay to pause and breathe.",
            ],
            'excited': [
                "Wow, that's amazing! 🎉 Your excitement is electrifying! Tell me more!",
                "I love your energy! ⚡ This is so exciting! What's got you so pumped?",
                "That's incredible! 🚀 I can feel your enthusiasm from here! Share all the details!",
                "Yes! 🌟 Your excitement is contagious! This sounds amazing!",
                "Oh wow! 🤩 I'm getting excited too! What's happening?",
                "This is so thrilling! ✨ Your energy is absolutely electric! Tell me everything!",
                "I love this! 🎊 Your enthusiasm is absolutely wonderful! Keep that energy going!",
            ],
            'neutral': [
                "I hear you. 💬 Let me know if there's anything specific you'd like to talk about.",
                "Thanks for sharing. 📝 What else is on your mind?",
                "I'm listening. 👂 Feel free to share more if you'd like.",
                "Got it. 💭 Is there something specific I can help you with?",
                "I understand. 🗨️ Would you like to explore any particular topic?",
                "Okay. 💬 What would you like to discuss?",
                "I'm here. 🌐 Let me know how I can help you today.",
            ]
        }
        
        # Follow-up questions based on emotion
        self.follow_up_questions = {
            'happy': [
                "What brought this happiness to you?",
                "How long have you been feeling this way?",
                "Who or what made your day special?",
            ],
            'sad': [
                "Would you like to talk about what's bothering you?",
                "How long have you been feeling this way?",
                "Is there anything I can do to help?",
            ],
            'angry': [
                "What triggered these feelings?",
                "Would it help to talk about what happened?",
                "How can I support you right now?",
            ],
            'anxious': [
                "What's worrying you the most right now?",
                "Can we break down what's causing this anxiety?",
                "What usually helps you feel calmer?",
            ],
            'excited': [
                "What are you most excited about?",
                "Tell me all about it!",
                "What happens next?",
            ],
            'neutral': [
                "What's on your mind today?",
                "Is there anything you'd like to chat about?",
                "How has your day been so far?",
            ]
        }
        
        # Conversation starters
        self.greetings = [
            "Hey there! 👋 I'm Moodify, your emotion-aware companion. I can sense how you're feeling and adapt my responses accordingly. How are you feeling today?",
            "Hello! 😊 I'm here to chat and understand your emotions. How's your day going?",
            "Hi! 🌟 Welcome to Moodify! I'm here to listen and respond to your feelings. What's on your mind?",
        ]
    
    def generate_response(
        self, 
        user_message: str, 
        detected_emotion: str, 
        emotion_intensity: float,
        conversation_history: Optional[List[Dict]] = None
    ) -> str:
        """
        Generate an appropriate response based on detected emotion
        
        Args:
            user_message: The user's input message
            detected_emotion: The detected emotion ('happy', 'sad', etc.)
            emotion_intensity: Intensity of the emotion (0.0 to 1.0)
            conversation_history: Previous messages for context
        
        Returns:
            Generated response string
        """
        # Get base response
        templates = self.response_templates.get(detected_emotion, self.response_templates['neutral'])
        base_response = random.choice(templates)
        
        # Add intensity-based modulation
        if emotion_intensity > 0.8:
            # High intensity - show more empathy/enthusiasm
            if detected_emotion in ['sad', 'angry', 'anxious']:
                base_response = self._add_support_phrase(base_response)
            elif detected_emotion in ['happy', 'excited']:
                base_response = self._add_enthusiasm_phrase(base_response)
        
        # Occasionally add a follow-up question (30% chance)
        if random.random() < 0.3:
            follow_ups = self.follow_up_questions.get(detected_emotion, [])
            if follow_ups:
                follow_up = random.choice(follow_ups)
                base_response = f"{base_response} {follow_up}"
        
        return base_response
    
    def _add_support_phrase(self, response: str) -> str:
        """Add supportive phrases for negative emotions"""
        support_phrases = [
            "I'm really here for you.",
            "You're not alone in this.",
            "Take all the time you need.",
            "Your feelings are completely valid.",
        ]
        return f"{response} {random.choice(support_phrases)}"
    
    def _add_enthusiasm_phrase(self, response: str) -> str:
        """Add enthusiastic phrases for positive emotions"""
        enthusiasm_phrases = [
            "This is absolutely wonderful!",
            "I'm so happy for you!",
            "Keep that amazing energy!",
            "You're radiating positivity!",
        ]
        return f"{response} {random.choice(enthusiasm_phrases)}"
    
    def get_greeting(self) -> str:
        """Get a random greeting message"""
        return random.choice(self.greetings)
    
    def generate_contextual_response(
        self, 
        user_message: str, 
        detected_emotion: str,
        previous_emotion: Optional[str] = None
    ) -> str:
        """
        Generate response considering emotion transitions
        
        Args:
            user_message: Current message
            detected_emotion: Current detected emotion
            previous_emotion: Previous conversation emotion
        
        Returns:
            Contextual response
        """
        base_response = self.generate_response(user_message, detected_emotion, 0.7)
        
        # Add transition acknowledgment if emotion changed significantly
        if previous_emotion and previous_emotion != detected_emotion:
            transitions = {
                ('sad', 'happy'): "I'm so glad to see your mood lifting! 🌈 ",
                ('angry', 'neutral'): "It seems like you're feeling calmer now. ",
                ('anxious', 'happy'): "That's wonderful to see you feeling better! 😊 ",
                ('neutral', 'excited'): "Ooh, something exciting happened! ",
            }
            
            transition_key = (previous_emotion, detected_emotion)
            if transition_key in transitions:
                base_response = transitions[transition_key] + base_response
        
        return base_response
    
    def generate_empathy_response(self, emotion: str, intensity: float) -> str:
        """
        Generate a purely empathetic response
        
        Args:
            emotion: Detected emotion
            intensity: Emotion intensity
        
        Returns:
            Empathetic response
        """
        empathy_map = {
            'happy': "I can feel your happiness! 😊",
            'sad': "I sense your sadness, and I'm here for you. 💙",
            'angry': "I understand you're upset right now. 💢",
            'anxious': "I hear your worry, and it's okay to feel this way. 💭",
            'excited': "Your excitement is contagious! 🎉",
            'neutral': "I'm listening to you. 💬"
        }
        
        base_empathy = empathy_map.get(emotion, "I hear you.")
        
        if intensity > 0.8:
            base_empathy += " These feelings seem really strong."
        elif intensity < 0.4:
            base_empathy += " I'm picking up on subtle emotions here."
        
        return base_empathy
