# Google Gemini API Setup Guide

This guide will help you set up Google Gemini API for the Moodify-Glow-Chat backend.

## What is Google Gemini?

Google Gemini is Google's advanced AI model that can understand and generate text. It's free to use with some rate limits, making it perfect for powering intelligent chatbot responses.

## Step 1: Get Your Gemini API Key

### Option A: Using Google AI Studio (Recommended)

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account (create one if needed)
3. Click "Create API Key"
4. Copy the API key generated

### Option B: Using Google Cloud Console

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable the "Generative Language API"
4. Create an API key in the "Credentials" section
5. Copy the API key

## Step 2: Add to .env File

Create or edit the `.env` file in the `backend/` directory:

```env
GEMINI_API_KEY=your_gemini_api_key_here
USE_GEMINI=true
```

Example:
```env
GEMINI_API_KEY=AIzaSyDx1234567890abc...
USE_GEMINI=true
```

## Step 3: Install Required Package

The package is already in `requirements.txt`, but you can install it manually:

```powershell
cd backend
.\venv\Scripts\Activate
pip install google-generativeai==0.3.0
```

## Step 4: Test Gemini Connection

### Test Script

Run the included test script:

```powershell
cd backend
.\venv\Scripts\python.exe test_gemini.py
```

### Manual Test

```python
import os
from gemini_chatbot import GeminiChatbot

try:
    chatbot = GeminiChatbot(api_key="your_api_key")
    response = chatbot.generate_response(
        user_message="Hello!",
        detected_emotion="neutral",
        emotion_intensity=0.5
    )
    print("✓ Gemini is working!")
    print(response)
except Exception as e:
    print(f"✗ Error: {e}")
```

## Step 5: Configure Backend

The backend automatically uses Gemini if:
1. `USE_GEMINI=true` in `.env`
2. `GEMINI_API_KEY` is set
3. Gemini is available

If Gemini fails, it automatically falls back to template-based responses.

## Troubleshooting

### Issue: "GEMINI_API_KEY not found"

**Solution:**
- Ensure `.env` file exists in the `backend/` directory
- Check that `GEMINI_API_KEY=your_key` is set correctly
- No spaces around the `=` sign

### Issue: "API key not valid" or "403 Forbidden"

**Solution:**
- Copy your API key exactly as shown in Google AI Studio
- Make sure you haven't added extra spaces or quotes
- Regenerate the key if needed

### Issue: "Quota exceeded"

**Solution:**
- Free Gemini API has rate limits
- Wait a few minutes before making more requests
- Consider upgrading to a paid plan for higher limits

### Issue: Gemini returns empty responses

**Solution:**
- This can happen with certain prompts
- The system will automatically fall back to template responses
- Check backend logs for details

## Fallback Behavior

If Gemini is unavailable, the backend automatically uses pre-written response templates. Your chatbot will still work perfectly!

### To Force Template Mode:

Edit `.env`:
```env
USE_GEMINI=false
```

This is useful for:
- Testing without API keys
- Development environments
- Reducing API costs
- Offline development

## API Usage & Limits

### Free Tier (Google AI Studio)
- **Rate limit**: 60 requests per minute
- **Daily quota**: Limited
- **Cost**: Free
- **Models**: Gemini 1.5 Pro, Pro Vision

### Paid Tier (Google Cloud)
- **Rate limit**: Configurable
- **Cost**: $0.075 per 1M input tokens, $0.30 per 1M output tokens
- **Models**: Same as free tier + additional models

## How Gemini Improves Your Chatbot

### With Gemini:
✅ Natural, context-aware responses
✅ Better understanding of nuance
✅ Emotion-specific reply generation
✅ Conversation memory
✅ Creative and varied responses

### Without Gemini (Templates):
✅ Faster responses
✅ Predictable behavior
✅ No API calls needed
✅ Zero latency
✅ Cost-free

## Environment Variables Reference

```env
# Enable/disable Gemini
USE_GEMINI=true                    # Set to 'false' to use templates only

# Google Gemini API
GEMINI_API_KEY=your_key_here       # Required if USE_GEMINI=true

# Other settings
FLASK_ENV=development              # 'development' or 'production'
FLASK_DEBUG=True                   # 'True' or 'False'
PORT=5000                          # Port to run server
```

## API Endpoints with Gemini

### Health Check
```bash
GET http://localhost:5000/health
```

Response includes:
- `chatbot_type`: "Gemini (Hybrid)" or "Template-based"
- `gemini_available`: true/false

### Gemini Status
```bash
GET http://localhost:5000/api/gemini-status
```

Response:
```json
{
  "gemini_api_available": true,
  "gemini_api_key_set": true,
  "chatbot_type": "Gemini (Hybrid)",
  "fallback_available": true
}
```

### Chat with Gemini
```bash
POST http://localhost:5000/api/chat
Content-Type: application/json

{
  "message": "I'm feeling great!",
  "conversation_history": [],
  "use_ai": true
}
```

## Switching Between Gemini and Templates

### Runtime Switch (in code):

```python
from gemini_chatbot import HybridChatbot

# Initialize chatbot
chatbot = HybridChatbot(use_gemini=True)

# Generate with Gemini
response_ai = chatbot.generate_response(
    message, emotion, intensity,
    use_ai=True  # Use Gemini
)

# Generate with templates (fallback)
response_template = chatbot.generate_response(
    message, emotion, intensity,
    use_ai=False  # Use templates
)
```

## Performance Tips

1. **Reduce API calls**: Cache responses for similar queries
2. **Batch requests**: Group requests when possible
3. **Use templates for**: Low-importance responses
4. **Use Gemini for**: Complex, emotional interactions
5. **Monitor logs**: Check for API errors and timeouts

## Security Best Practices

⚠️ **Important Security Notes:**

1. **Never commit .env to Git:**
   ```bash
   git add .env
   # .env is already in .gitignore
   ```

2. **Use environment variables in production:**
   - Set `GEMINI_API_KEY` as environment variable
   - Don't hardcode keys

3. **Rotate API keys regularly:**
   - Delete old keys in Google AI Studio
   - Create new ones

4. **Monitor API usage:**
   - Check your API calls in Google Cloud Console
   - Set up alerts for unusual activity

## Next Steps

1. ✅ Get your Gemini API key
2. ✅ Add it to `.env`
3. ✅ Restart the backend server
4. ✅ Test with `/api/gemini-status`
5. ✅ Start chatting!

## Support

If you encounter issues:
1. Check the logs in the backend terminal
2. Visit [Gemini API Docs](https://ai.google.dev/)
3. Check [Google AI Forum](https://groups.google.com/g/google-ai-studio-waitlist)
4. Ensure your API key is valid

---

**Congratulations!** Your chatbot is now powered by Google Gemini! 🚀
