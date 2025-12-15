# MOODIFY-GLOW-CHAT 🎭💬

An emotion-aware chatbot that detects user emotions in real-time and provides empathetic, context-aware responses. The app features dynamic mood-based backgrounds, emotion tracking, and intelligent conversation analysis.

![Moodify Demo](https://img.shields.io/badge/Status-Active-success) ![Python](https://img.shields.io/badge/Python-3.8+-blue) ![React](https://img.shields.io/badge/React-18+-blue) ![TypeScript](https://img.shields.io/badge/TypeScript-5+-blue)

## ✨ Features

- 🎭 **Real-time Emotion Detection** - Detects 6 emotions (happy, sad, angry, anxious, excited, neutral)
- 💬 **Intelligent Responses** - Context-aware replies based on detected emotions
- 🌈 **Dynamic Mood Backgrounds** - Visual atmosphere changes with emotional state
- 📊 **Emotion Intensity Tracking** - Measures the strength of emotions (0.0 - 1.0)
- 📈 **Conversation Analysis** - Tracks mood patterns over time
- 🎨 **Beautiful UI** - Modern, responsive design with smooth animations
- 🧠 **NLP-Powered** - Uses TextBlob for advanced sentiment analysis

## 🚀 Quick Start

### Prerequisites

- **Node.js** 16+ and npm
- **Python** 3.8+
- Git (optional)

### Complete Setup (5 minutes)

**1. Clone the repository**
```sh
git clone <YOUR_GIT_URL>
cd moodify-glow-chat
```

**2. Setup Backend**
```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate
pip install -r requirements.txt
python -c "import nltk; nltk.download('brown'); nltk.download('punkt')"
```

**3. Setup Frontend**
```sh
npm install
```

**4. Start Both Servers**

Terminal 1 (Backend):
```powershell
cd backend
.\venv\Scripts\Activate
python app.py
```

Terminal 2 (Frontend):
```sh
npm run dev
```

**5. Open the App**
- Frontend: http://localhost:5173
- Backend API: http://localhost:5000
- Health Check: http://localhost:5000/health

## 🎯 Usage

1. Open the app in your browser
2. Type a message expressing an emotion: "I'm so happy today! 🎉"
3. Watch the chatbot detect your emotion and respond empathetically
4. Notice the background and mood meter change based on your emotions
5. Continue chatting to see emotion tracking in action

### Example Messages to Try

- **Happy**: "I'm feeling amazing today!"
- **Sad**: "I feel lonely and down"
- **Angry**: "This is so frustrating!"
- **Anxious**: "I'm worried about tomorrow"
- **Excited**: "I can't wait for this! 🚀"

## 🏗️ Architecture

### Frontend (React + TypeScript)
- **Framework**: Vite + React 18
- **UI Components**: shadcn/ui with Tailwind CSS
- **State Management**: React hooks
- **API Client**: Fetch API with TypeScript types
- **Routing**: React Router

### Backend (Python + Flask)
- **Framework**: Flask 3.0
- **NLP**: TextBlob for sentiment analysis
- **Emotion Detection**: Custom algorithm with keyword matching
- **API**: RESTful endpoints with CORS support
- **Data Processing**: NumPy for numerical operations

## 📁 Project Structure

```
moodify-glow-chat/
├── backend/                     # Python backend
│   ├── app.py                  # Flask application
│   ├── emotion_detector.py     # Emotion detection engine
│   ├── chatbot.py              # Response generator
│   ├── models.py               # Data models
│   ├── config.py               # Configuration
│   ├── utils.py                # Helper functions
│   ├── requirements.txt        # Python dependencies
│   ├── setup.ps1               # Automated setup script
│   └── tests/                  # Test suite
├── src/                         # React frontend
│   ├── components/             # UI components
│   │   ├── ChatInterface.tsx   # Main chat component
│   │   ├── MoodBackground.tsx  # Dynamic background
│   │   ├── MoodMeter.tsx       # Emotion intensity meter
│   │   ├── EmotionTimeline.tsx # Emotion history
│   │   └── ui/                 # shadcn/ui components
│   ├── services/               # API services
│   │   └── api.ts              # Backend API client
│   ├── utils/                  # Utility functions
│   └── pages/                  # Page components
├── public/                      # Static assets
├── SETUP_GUIDE.md              # Detailed setup instructions
├── BACKEND_INTEGRATION.md      # Integration guide
└── README.md                   # This file
```

## 🛠️ Technologies

### Frontend
- **Vite** - Fast build tool
- **React** - UI library
- **TypeScript** - Type safety
- **shadcn/ui** - Component library
- **Tailwind CSS** - Styling
- **Lucide React** - Icons

### Backend
- **Flask** - Web framework
- **TextBlob** - NLP and sentiment analysis
- **NumPy** - Data processing
- **Flask-CORS** - Cross-origin support
- **Python-dotenv** - Environment management

## 📡 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Health check |
| `/api/chat` | POST | Send message, get response |
| `/api/analyze-emotion` | POST | Analyze text emotion |
| `/api/conversation-summary` | POST | Get conversation analysis |

See [backend/README.md](backend/README.md) for detailed API documentation.

## 🎭 Emotion Detection

The backend detects 6 primary emotions:

| Emotion | Description | Visual Cue |
|---------|-------------|------------|
| 😊 Happy | Joy, contentment | Yellow/Gold background |
| 😢 Sad | Sorrow, loneliness | Blue background |
| 😠 Angry | Frustration, irritation | Red background |
| 😰 Anxious | Worry, nervousness | Purple background |
| 🎉 Excited | Enthusiasm, anticipation | Pink/Orange background |
| 😐 Neutral | Calm, balanced | Gray background |

### Detection Features
- Keyword matching (200+ emotion-specific words)
- Emoji recognition
- Sentiment analysis (polarity & subjectivity)
- Negation handling ("not happy" → detected correctly)
- Intensity measurement (0.0 - 1.0 scale)

## 🧪 Testing

### Frontend
```sh
npm run build      # Build for production
npm run preview    # Preview production build
npm run lint       # Lint code
```

### Backend
```powershell
cd backend
python quick_test.py           # Quick functionality test
python -m pytest tests/        # Full test suite
```

## 📚 Documentation

- **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Comprehensive setup instructions
- **[backend/README.md](backend/README.md)** - Backend documentation
- **[BACKEND_INTEGRATION.md](BACKEND_INTEGRATION.md)** - Integration guide
- **[backend/QUICK_REFERENCE.md](backend/QUICK_REFERENCE.md)** - Quick reference

## 🐛 Troubleshooting

### Backend not responding
- Ensure `python app.py` is running
- Visit http://localhost:5000/health
- Check for port conflicts

### CORS errors
- Verify Flask-CORS is installed
- Check `CORS_ORIGINS` in `backend/.env`

### Emotion not detected correctly
- Use more descriptive messages
- Include emotion keywords or emojis
- Check backend logs for detection details

See [SETUP_GUIDE.md](SETUP_GUIDE.md) for more troubleshooting tips.

## 🚀 Deployment

### Backend
- Use Gunicorn for production
- Deploy to: Heroku, Railway, Render, AWS, Azure
- Set `FLASK_ENV=production` in environment

### Frontend
- Run `npm run build`
- Deploy to: Vercel, Netlify, GitHub Pages
- Update `VITE_API_URL` to production backend URL

## 🤝 Contributing

Contributions are welcome! Areas for improvement:

- [ ] Add more emotions (love, fear, surprise)
- [ ] Multi-language support
- [ ] Voice input/output
- [ ] User authentication
- [ ] Conversation history storage
- [ ] Advanced ML models (BERT, GPT)
- [ ] Mobile app version

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- TextBlob for NLP capabilities
- shadcn/ui for beautiful components
- Flask for the robust backend framework
- The open-source community

## 📧 Support

For questions or issues:
1. Check the documentation files
2. Run the test scripts
3. Open an issue on GitHub

---

**Made with ❤️ by Niraj**

Enjoy your emotion-aware chatbot! 🎭✨



