# 🎭 Moodify-Glow-Chat - Complete Setup Guide

Welcome! This guide will help you set up the complete Moodify-Glow-Chat application with the Python backend.

## 📋 Prerequisites

- **Node.js** 16+ (for frontend)
- **Python** 3.8+ (for backend)
- **Git** (optional, for version control)

## 🚀 Complete Setup (Step-by-Step)

### Step 1: Install Backend Dependencies

Open PowerShell in the project root directory:

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate
pip install -r requirements.txt
python -c "import nltk; nltk.download('brown'); nltk.download('punkt')"
```

**Or use the automated setup script:**

```powershell
cd backend
.\setup.ps1
```

### Step 2: Configure Backend

Create `.env` file in the `backend` directory:

```powershell
cd backend
copy .env.example .env
```

Edit `.env` if needed (default values work for local development).

### Step 3: Test Backend

```powershell
cd backend
python quick_test.py
```

You should see emotion detection tests passing.

### Step 4: Start Backend Server

```powershell
cd backend
.\venv\Scripts\Activate  # If not already activated
python app.py
```

Server will run at **http://localhost:5000**

Keep this terminal open!

### Step 5: Install Frontend Dependencies

Open a **new PowerShell window** in the project root:

```powershell
npm install
```

### Step 6: Configure Frontend

Create `.env.local` in the project root:

```
VITE_API_URL=http://localhost:5000/api
```

### Step 7: Start Frontend

```powershell
npm run dev
```

Frontend will run at **http://localhost:5173**

### Step 8: Test the Application

1. Open http://localhost:5173 in your browser
2. Type: "I'm feeling so happy today! 🎉"
3. The chatbot should respond with emotion-aware messages
4. Try different emotions: sad, angry, excited, anxious

## 🎯 Quick Start (For Next Time)

Once everything is set up, you only need:

**Terminal 1 - Backend:**
```powershell
cd backend
.\venv\Scripts\Activate
python app.py
```

**Terminal 2 - Frontend:**
```powershell
npm run dev
```

## ✅ Verification Checklist

- [ ] Backend server running at http://localhost:5000
- [ ] Visit http://localhost:5000/health - should return `{"status": "healthy"}`
- [ ] Frontend running at http://localhost:5173
- [ ] Chat messages get emotion-aware responses
- [ ] Mood background changes based on detected emotion

## 🎨 Features to Try

1. **Happy Messages**: "I'm so excited and happy today!"
2. **Sad Messages**: "I feel lonely and sad"
3. **Angry Messages**: "This is so frustrating!"
4. **Anxious Messages**: "I'm worried about tomorrow"
5. **Mixed Emotions**: Watch how the bot adapts

## 🔧 Troubleshooting

### Backend Issues

**Error: Module not found**
```powershell
cd backend
.\venv\Scripts\Activate
pip install -r requirements.txt --upgrade
```

**Error: Port 5000 already in use**
```powershell
# Check what's using the port
Get-Process -Id (Get-NetTCPConnection -LocalPort 5000).OwningProcess
# Kill the process or change PORT in backend/.env
```

**Error: NLTK data not found**
```powershell
python -m textblob.download_corpora
```

### Frontend Issues

**Error: Cannot connect to backend**
- Ensure backend is running
- Check `.env.local` has correct API URL
- Verify http://localhost:5000/health works

**Error: CORS policy**
- Update `CORS_ORIGINS` in `backend/.env`
- Add your frontend URL

### Common Fixes

**Clear everything and start fresh:**
```powershell
# Backend
cd backend
Remove-Item -Recurse -Force venv
python -m venv venv
.\venv\Scripts\Activate
pip install -r requirements.txt

# Frontend
npm clean-cache --force
Remove-Item -Recurse -Force node_modules
npm install
```

## 📊 API Endpoints Reference

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/health` | GET | Health check |
| `/api/chat` | POST | Send message, get response |
| `/api/analyze-emotion` | POST | Analyze text emotion |
| `/api/conversation-summary` | POST | Get conversation analysis |

## 🎭 Emotion Types

The backend detects 6 emotions:

- 😊 **Happy**: Joy, contentment, pleasure
- 😢 **Sad**: Sorrow, disappointment, loneliness
- 😠 **Angry**: Frustration, irritation, rage
- 😰 **Anxious**: Worry, nervousness, stress
- 🎉 **Excited**: Enthusiasm, anticipation, thrill
- 😐 **Neutral**: Calm, balanced state

## 📈 Advanced Features

### Conversation Analysis

Access emotion timeline and mood patterns:
```typescript
import { getConversationSummary } from '@/services/api';

const summary = await getConversationSummary(messages);
console.log(summary.overall_mood);
console.log(summary.dominant_emotions);
```

### Real-time Emotion Detection

Detect emotion as user types:
```typescript
import { analyzeEmotion } from '@/services/api';

const result = await analyzeEmotion(inputText);
setCurrentEmotion(result.emotion);
```

## 🚀 Deployment

### Backend Deployment (Production)

1. **Update configuration**:
   ```env
   FLASK_ENV=production
   FLASK_DEBUG=False
   CORS_ORIGINS=https://your-frontend-url.com
   ```

2. **Use production server** (e.g., Gunicorn):
   ```powershell
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

3. **Deploy to**:
   - Heroku
   - Railway
   - Render
   - AWS/Azure/GCP

### Frontend Deployment

1. **Build production version**:
   ```powershell
   npm run build
   ```

2. **Update API URL** in `.env.production`:
   ```
   VITE_API_URL=https://your-backend-url.com/api
   ```

3. **Deploy to**:
   - Vercel
   - Netlify
   - GitHub Pages
   - Cloudflare Pages

## 📚 Project Structure

```
moodify-glow-chat/
├── backend/                  # Python backend
│   ├── app.py               # Flask application
│   ├── emotion_detector.py  # Emotion detection
│   ├── chatbot.py          # Response generation
│   ├── models.py           # Data models
│   ├── config.py           # Configuration
│   ├── utils.py            # Utilities
│   ├── requirements.txt    # Dependencies
│   └── tests/              # Test suite
├── src/                     # React frontend
│   ├── components/         # UI components
│   ├── services/           # API services
│   └── pages/              # Page components
└── public/                  # Static assets
```

## 🤝 Contributing

Contributions are welcome! Areas for improvement:

- [ ] Add more emotions
- [ ] Improve emotion detection accuracy
- [ ] Add user authentication
- [ ] Store conversation history
- [ ] Multi-language support
- [ ] Voice input support

## 📖 Further Reading

- [Flask Documentation](https://flask.palletsprojects.com/)
- [TextBlob Guide](https://textblob.readthedocs.io/)
- [React Query Docs](https://tanstack.com/query/latest)

## 💡 Tips for Best Results

1. **Be expressive**: Use descriptive words and emojis
2. **Provide context**: Longer messages help detection
3. **Be natural**: Chat like you normally would
4. **Try variations**: Same emotion, different words

## 🎉 You're All Set!

Your emotion-aware chatbot is ready! Start chatting and watch the magic happen!

**Need help?** Check:
- `backend/README.md` for backend details
- `BACKEND_INTEGRATION.md` for integration guide
- `backend/quick_test.py` for examples

---

**Made with ❤️ for Moodify-Glow-Chat**

Happy Coding! 🚀✨
