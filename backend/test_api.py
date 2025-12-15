"""
Quick API test script
"""

import requests
import json

BASE_URL = "http://localhost:5000"

print("\n" + "="*60)
print("🎭 MOODIFY-GLOW-CHAT API TEST")
print("="*60)

# Test 1: Health Check
print("\n1️⃣  Testing /health endpoint...")
try:
    r = requests.get(f"{BASE_URL}/health")
    print(f"Status: {r.status_code}")
    print(json.dumps(r.json(), indent=2))
except Exception as e:
    print(f"❌ Error: {e}")

# Test 2: Emotion Analysis
print("\n2️⃣  Testing /api/analyze-emotion endpoint...")
try:
    payload = {"text": "I'm so happy and excited today! 🎉"}
    r = requests.post(f"{BASE_URL}/api/analyze-emotion", json=payload)
    print(f"Status: {r.status_code}")
    print(json.dumps(r.json(), indent=2))
except Exception as e:
    print(f"❌ Error: {e}")

# Test 3: Chat
print("\n3️⃣  Testing /api/chat endpoint...")
try:
    payload = {
        "message": "I'm feeling really sad today 😢",
        "conversation_history": []
    }
    r = requests.post(f"{BASE_URL}/api/chat", json=payload)
    print(f"Status: {r.status_code}")
    print(json.dumps(r.json(), indent=2))
except Exception as e:
    print(f"❌ Error: {e}")

# Test 4: Conversation Summary
print("\n4️⃣  Testing /api/conversation-summary endpoint...")
try:
    payload = {
        "messages": [
            {"text": "I'm happy!"},
            {"text": "This is great!"},
            {"text": "I love this!"}
        ]
    }
    r = requests.post(f"{BASE_URL}/api/conversation-summary", json=payload)
    print(f"Status: {r.status_code}")
    print(json.dumps(r.json(), indent=2))
except Exception as e:
    print(f"❌ Error: {e}")

print("\n" + "="*60)
print("✅ ALL TESTS COMPLETED!")
print("="*60 + "\n")
