# Backend Integration Guide

This guide will help you integrate the Python backend with your React frontend.

## Quick Setup (5 minutes)

### 1. Install Backend Dependencies

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate
pip install -r requirements.txt
python -c "import nltk; nltk.download('brown'); nltk.download('punkt')"
```

### 2. Start the Backend Server

```powershell
cd backend
python app.py
```

Server will run at `http://localhost:5000`

### 3. Update Frontend to Use Backend

The API service is already created at `src/services/api.ts`. Now update your `ChatInterface.tsx`:

```typescript
import { chatWithBot } from '@/services/api';

// In your handleSend function:
const handleSend = async () => {
  if (!input.trim()) return;

  const userMessage: Message = {
    id: Date.now().toString(),
    text: input,
    isUser: true,
    timestamp: new Date(),
  };

  setMessages((prev) => [...prev, userMessage]);
  setInput("");

  try {
    // Call Python backend
    const response = await chatWithBot(input, messages.map(m => ({ 
      text: m.text, 
      emotion: m.emotion 
    })));
    
    const botMessage: Message = {
      id: (Date.now() + 1).toString(),
      text: response.response,
      isUser: false,
      emotion: response.emotion,
      timestamp: new Date(),
    };

    setMessages((prev) => [...prev, botMessage]);
    setCurrentEmotion(response.emotion);
    setEmotionIntensity(response.intensity);
  } catch (error) {
    console.error('Error calling chatbot:', error);
    // Fallback to local detection if backend is unavailable
    const emotion = detectEmotion(input);
    // ... handle fallback
  }
};
```

### 4. Add Environment Variable

Create `.env.local` in your project root:

```
VITE_API_URL=http://localhost:5000/api
```

### 5. Start Frontend

```powershell
npm run dev
```

## Testing

1. Open http://localhost:5173 (your frontend)
2. Type a message like "I'm so happy today!"
3. The backend should detect the emotion and respond appropriately

## Troubleshooting

### Backend not responding
- Check if `python app.py` is running
- Visit http://localhost:5000/health to verify

### CORS errors
- Ensure Flask-CORS is installed
- Check backend/.env for correct CORS_ORIGINS

### Wrong emotions detected
- The backend uses NLP - it learns from context
- Try more descriptive messages
- Check backend logs for debugging

## Features You Get

✅ Advanced emotion detection (6 emotions)
✅ Emotion intensity measurement
✅ Context-aware responses
✅ Conversation mood analysis
✅ Real-time sentiment scoring

Enjoy your emotion-aware chatbot! 🎭💬
