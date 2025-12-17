"""
Moodify-Glow-Chat Backend
A Flask API for emotion-aware chatbot with mood detection
Supports both traditional chatbot and Google Gemini API
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import logging
import os
from dotenv import load_dotenv

from emotion_detector import EmotionDetector
from chatbot import MoodifyChatbot
from gemini_chatbot import HybridChatbot
from models import Message, ChatResponse

# Load environment variables from .env file
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for frontend communication

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize components
emotion_detector = EmotionDetector()

# Determine which chatbot to use
use_gemini = os.getenv('USE_GEMINI', 'true').lower() == 'true'
try:
    if use_gemini:
        chatbot = HybridChatbot(use_gemini=True)
        logger.info("Using Gemini-powered hybrid chatbot")
    else:
        chatbot = MoodifyChatbot()
        logger.info("Using template-based chatbot")
except Exception as e:
    logger.warning(f"Could not initialize Gemini chatbot: {str(e)}. Falling back to template chatbot.")
    chatbot = MoodifyChatbot()

@app.route('/', methods=['GET'])
def index():
    """Root endpoint: show basic service info and available routes"""
    return jsonify({
        'service': 'Moodify-Glow-Chat Backend',
        'status': 'running',
        'chatbot_type': 'Gemini (Hybrid)' if isinstance(chatbot, HybridChatbot) else 'Template-based',
        'endpoints': {
            'health': '/health',
            'gemini_status': '/api/gemini-status',
            'chat': {
                'method': 'POST',
                'path': '/api/chat',
                'body': {
                    'message': 'string',
                    'conversation_history': 'Message[] (optional)'
                }
            },
            'analyze_emotion': {
                'method': 'POST',
                'path': '/api/analyze-emotion',
                'body': {
                    'text': 'string'
                }
            },
            'conversation_summary': {
                'method': 'POST',
                'path': '/api/conversation-summary',
                'body': {
                    'messages': 'Array<{ text: string, emotion?: string }>'
                }
            }
        },
        'timestamp': datetime.now().isoformat()
    })

@app.route('/favicon.ico', methods=['GET'])
def favicon():
    """Avoid 404 noise for browser favicon requests"""
    return "", 204

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    gemini_available = False
    if hasattr(chatbot, 'test_gemini'):
        gemini_available = chatbot.test_gemini()
    
    return jsonify({
        'status': 'healthy',
        'service': 'Moodify-Glow-Chat Backend',
        'chatbot_type': 'Gemini (Hybrid)' if isinstance(chatbot, HybridChatbot) else 'Template-based',
        'gemini_available': gemini_available,
        'timestamp': datetime.now().isoformat()
    })


@app.route('/api/gemini-status', methods=['GET'])
def gemini_status():
    """Check Gemini API status"""
    gemini_available = False
    api_key_set = bool(os.getenv('GEMINI_API_KEY'))
    
    if hasattr(chatbot, 'test_gemini'):
        try:
            gemini_available = chatbot.test_gemini()
        except:
            gemini_available = False
    
    return jsonify({
        'gemini_api_available': gemini_available,
        'gemini_api_key_set': api_key_set,
        'chatbot_type': 'Gemini (Hybrid)' if isinstance(chatbot, HybridChatbot) else 'Template-based',
        'fallback_available': True,  # Always true
        'timestamp': datetime.now().isoformat()
    })



@app.route('/api/chat', methods=['POST'])
def chat():
    """
    Main chat endpoint - Gemini handles BOTH emotion detection AND response generation
    Expects: { "message": "user message text", "conversation_history": [] }
    Returns: { "response": "bot response", "emotion": "detected_emotion", "intensity": 0.8, "explanation": "..." }
    """
    try:
        data = request.get_json()
        user_message = data.get('message', '')
        conversation_history = data.get('conversation_history', [])
        
        if not user_message:
            return jsonify({'error': 'Message is required'}), 400
        
        logger.info(f"Received message: {user_message}")
        
        # Use Gemini to detect emotion AND generate response in one call
        if isinstance(chatbot, HybridChatbot):
            result = chatbot.generate_response_with_emotion(
                user_message=user_message,
                conversation_history=conversation_history
            )
            
            # Gemini returns: {emotion, intensity, explanation, response}
            emotion = result.get('emotion', 'neutral')
            intensity = result.get('intensity', 0.5)
            bot_response = result.get('response', 'I hear you.')
            explanation = result.get('explanation', '')
            
            logger.info(f"Gemini detected: emotion={emotion}, intensity={intensity}")
            
        else:
            # Fallback to old method if using basic chatbot
            emotion_result = emotion_detector.detect_emotion(user_message)
            emotion = emotion_result['emotion']
            intensity = emotion_result['intensity']
            explanation = 'Using basic emotion detector'
            
            bot_response = chatbot.generate_response(
                user_message=user_message,
                detected_emotion=emotion,
                emotion_intensity=intensity,
                conversation_history=conversation_history
            )
        
        # Prepare response
        response_data = {
            'response': bot_response,
            'emotion': emotion,
            'intensity': intensity,
            'explanation': explanation,
            'sentiment_scores': {
                'happy': 0.8 if emotion == 'happy' else 0.2,
                'sad': 0.8 if emotion == 'sad' else 0.2,
                'angry': 0.8 if emotion == 'angry' else 0.2,
                'anxious': 0.8 if emotion == 'anxious' else 0.2,
                'excited': 0.8 if emotion == 'excited' else 0.2,
                'neutral': 0.8 if emotion == 'neutral' else 0.2,
            },
            'timestamp': datetime.now().isoformat()
        }
        
        logger.info(f"Response generated: emotion={emotion}, intensity={intensity}")
        
        return jsonify(response_data)
    
    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}")
        return jsonify({'error': 'Internal server error', 'details': str(e)}), 500


@app.route('/api/analyze-emotion', methods=['POST'])
def analyze_emotion():
    """
    Standalone emotion analysis endpoint
    Expects: { "text": "text to analyze" }
    Returns: { "emotion": "happy", "intensity": 0.85, "sentiment_scores": {...} }
    """
    try:
        data = request.get_json()
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        # Detect emotion
        result = emotion_detector.detect_emotion(text)
        
        return jsonify(result)
    
    except Exception as e:
        logger.error(f"Error in analyze-emotion endpoint: {str(e)}")
        return jsonify({'error': 'Internal server error', 'details': str(e)}), 500


@app.route('/api/conversation-summary', methods=['POST'])
def conversation_summary():
    """
    Analyze overall mood from conversation history
    Expects: { "messages": [{"text": "...", "emotion": "..."}] }
    Returns: { "overall_mood": "positive", "dominant_emotions": [], "mood_timeline": [] }
    """
    try:
        data = request.get_json()
        messages = data.get('messages', [])
        
        if not messages:
            return jsonify({'error': 'Messages are required'}), 400
        
        # Analyze conversation
        summary = emotion_detector.analyze_conversation(messages)
        
        return jsonify(summary)
    
    except Exception as e:
        logger.error(f"Error in conversation-summary endpoint: {str(e)}")
        return jsonify({'error': 'Internal server error', 'details': str(e)}), 500


@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    logger.info("Starting Moodify-Glow-Chat Backend...")
    app.run(host='0.0.0.0', port=5000, debug=True, use_reloader=False)
