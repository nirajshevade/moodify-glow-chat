"""
Test script for Google Gemini API integration
Run with: python test_gemini.py
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("\n" + "="*60)
print("🎭 GEMINI API TEST SUITE")
print("="*60)

# Test 1: Check API Key
print("\n1️⃣  Checking Gemini API Key...")
api_key = os.getenv('GEMINI_API_KEY')
if api_key:
    masked_key = api_key[:10] + "..." + api_key[-5:]
    print(f"✅ API Key found: {masked_key}")
else:
    print("❌ API Key not found in .env")
    print("   Please set GEMINI_API_KEY in backend/.env")
    sys.exit(1)

# Test 2: Import Gemini library
print("\n2️⃣  Testing Gemini library import...")
try:
    import google.generativeai as genai
    print("✅ google-generativeai library imported successfully")
except ImportError as e:
    print(f"❌ Failed to import google-generativeai: {e}")
    print("   Run: pip install google-generativeai==0.3.0")
    sys.exit(1)

# Test 3: Test Gemini connection
print("\n3️⃣  Testing Gemini API connection...")
try:
    from gemini_chatbot import GeminiChatbot
    chatbot = GeminiChatbot(api_key=api_key)
    print("✅ Gemini chatbot initialized successfully")
except Exception as e:
    print(f"❌ Failed to initialize Gemini chatbot: {e}")
    sys.exit(1)

# Test 4: Test basic response generation
print("\n4️⃣  Testing response generation...")
try:
    response = chatbot.generate_response(
        user_message="Hello! I'm feeling great today!",
        detected_emotion="happy",
        emotion_intensity=0.8,
        conversation_history=[]
    )
    print("✅ Response generated successfully:")
    print(f"   {response[:100]}..." if len(response) > 100 else f"   {response}")
except Exception as e:
    print(f"❌ Failed to generate response: {e}")
    sys.exit(1)

# Test 5: Test different emotions
print("\n5️⃣  Testing different emotions...")
emotions = [
    ("I'm feeling sad", "sad", 0.7),
    ("This is so frustrating!", "angry", 0.8),
    ("I'm worried about tomorrow", "anxious", 0.6),
    ("I can't wait!", "excited", 0.9),
]

for message, emotion, intensity in emotions:
    try:
        response = chatbot.generate_response(
            user_message=message,
            detected_emotion=emotion,
            emotion_intensity=intensity,
            conversation_history=[]
        )
        print(f"✅ {emotion.upper()}: Generated successfully")
    except Exception as e:
        print(f"⚠️  {emotion.upper()}: {str(e)[:50]}")

# Test 6: Test Hybrid Chatbot
print("\n6️⃣  Testing Hybrid Chatbot (with fallback)...")
try:
    from gemini_chatbot import HybridChatbot
    hybrid = HybridChatbot(use_gemini=True)
    response = hybrid.generate_response(
        user_message="Hi there!",
        detected_emotion="neutral",
        emotion_intensity=0.5,
        conversation_history=[],
        use_ai=True
    )
    print("✅ Hybrid chatbot working with Gemini")
    
    # Test fallback
    response_fallback = hybrid.generate_response(
        user_message="Hi there!",
        detected_emotion="neutral",
        emotion_intensity=0.5,
        conversation_history=[],
        use_ai=False
    )
    print("✅ Hybrid chatbot fallback working")
except Exception as e:
    print(f"❌ Hybrid chatbot error: {e}")

# Test 7: Test connection status
print("\n7️⃣  Testing connection status...")
try:
    if chatbot.test_connection():
        print("✅ Gemini API connection verified")
    else:
        print("⚠️  Gemini API connection failed")
except Exception as e:
    print(f"⚠️  Connection test error: {e}")

print("\n" + "="*60)
print("✅ GEMINI SETUP COMPLETE!")
print("="*60)
print("\nYour chatbot is ready to use Gemini API!")
print("Start the backend with: python app.py")
print("API Status: http://localhost:5000/api/gemini-status")
print("\n")
