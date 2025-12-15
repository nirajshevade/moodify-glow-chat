# Moodify-Glow-Chat Backend 🎭💬

A Python-based emotion-aware chatbot backend that detects user emotions from chat messages and provides empathetic, context-aware responses.

## Features ✨

- **Advanced Emotion Detection**: Uses NLP and sentiment analysis to detect emotions (happy, sad, angry, anxious, excited, neutral)
- **Intensity Measurement**: Calculates emotion intensity levels (0.0 - 1.0)
- **Context-Aware Responses**: Generates appropriate responses based on detected emotions
- **Conversation Analysis**: Tracks mood changes throughout conversations
- **RESTful API**: Flask-based API for easy frontend integration
- **Real-time Processing**: Fast emotion detection and response generation

## Technology Stack 🛠️

- **Flask**: Web framework for API endpoints
- **TextBlob**: Sentiment analysis and NLP
- **NumPy**: Numerical computations
- **CORS**: Cross-origin resource sharing for frontend integration

## Project Structure 📁

```
backend/
├── app.py                  # Main Flask application
├── emotion_detector.py     # Emotion detection module
├── chatbot.py             # Response generation module
├── models.py              # Data models
├── config.py              # Configuration management
├── utils.py               # Utility functions
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
└── tests/
    └── test_backend.py   # Test suite
```

## Installation 🚀

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup Steps

1. **Navigate to the backend directory**:
   ```powershell
   cd backend
   ```

2. **Create a virtual environment** (recommended):
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate
   ```

3. **Install dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```

4. **Download NLTK data** (required for TextBlob):
   ```powershell
   python -c "import nltk; nltk.download('brown'); nltk.download('punkt')"
   ```

5. **Create environment file**:
   ```powershell
   copy .env.example .env
   ```
   Edit `.env` to configure settings as needed.

## Running the Server 🏃

### Development Mode

```powershell
python app.py
```

The server will start at `http://localhost:5000`

### Production Mode

```powershell
$env:FLASK_ENV="production"
python app.py
```

## API Endpoints 📡

### 1. Health Check
**GET** `/health`

Check if the server is running.

**Response:**
```json
{
  "status": "healthy",
  "service": "Moodify-Glow-Chat Backend",
  "timestamp": "2025-12-15T10:30:00"
}
```

### 2. Chat (Main Endpoint)
**POST** `/api/chat`

Send a message and receive an emotion-aware response.

**Request:**
```json
{
  "message": "I'm feeling really happy today!",
  "conversation_history": []
}
```

**Response:**
```json
{
  "response": "That's wonderful! 😊 Your positive energy is contagious!",
  "emotion": "happy",
  "intensity": 0.85,
  "sentiment_scores": {
    "happy": 0.75,
    "sad": 0.05,
    "angry": 0.02,
    "anxious": 0.03,
    "excited": 0.10,
    "neutral": 0.05
  },
  "timestamp": "2025-12-15T10:30:00"
}
```

### 3. Analyze Emotion
**POST** `/api/analyze-emotion`

Analyze emotion from text without generating a response.

**Request:**
```json
{
  "text": "I'm so frustrated with this situation"
}
```

**Response:**
```json
{
  "emotion": "angry",
  "intensity": 0.72,
  "sentiment_scores": {
    "happy": 0.05,
    "sad": 0.15,
    "angry": 0.60,
    "anxious": 0.10,
    "excited": 0.02,
    "neutral": 0.08
  }
}
```

### 4. Conversation Summary
**POST** `/api/conversation-summary`

Analyze overall mood from conversation history.

**Request:**
```json
{
  "messages": [
    {"text": "I'm happy today"},
    {"text": "This is great"},
    {"text": "I love this"}
  ]
}
```

**Response:**
```json
{
  "overall_mood": "happy",
  "dominant_emotions": ["happy", "excited"],
  "emotion_distribution": {
    "happy": 3
  },
  "mood_timeline": [
    {"emotion": "happy", "intensity": 0.8},
    {"emotion": "happy", "intensity": 0.75},
    {"emotion": "happy", "intensity": 0.82}
  ],
  "average_intensity": 0.79,
  "total_messages": 3
}
```

## Emotion Detection 🎭

The backend detects 6 primary emotions:

| Emotion | Description | Example Keywords |
|---------|-------------|------------------|
| 😊 **Happy** | Positive, joyful feelings | happy, joy, great, love |
| 😢 **Sad** | Negative, sorrowful feelings | sad, depressed, lonely, hurt |
| 😠 **Angry** | Frustration, irritation | angry, mad, frustrated, hate |
| 😰 **Anxious** | Worry, nervousness | anxious, worried, stressed, fear |
| 🎉 **Excited** | High energy, enthusiasm | excited, thrilled, amazing, wow |
| 😐 **Neutral** | Balanced, calm state | okay, fine, alright |

### Detection Features

- **Keyword Matching**: Identifies emotion-specific words and phrases
- **Emoji Recognition**: Detects emotions from emojis
- **Sentiment Analysis**: Uses TextBlob for polarity and subjectivity
- **Negation Handling**: Understands negations (e.g., "not happy")
- **Intensity Calculation**: Measures emotional strength

## Testing 🧪

Run the test suite:

```powershell
# Run basic tests
python backend\tests\test_backend.py

# With pytest (if installed)
pip install pytest
python -m pytest backend\tests\
```

## Integration with Frontend 🔗

### Update Frontend to Use Backend

1. **Install Axios** (or use fetch):
   ```bash
   npm install axios
   ```

2. **Create API Service** (`src/services/api.ts`):
   ```typescript
   import axios from 'axios';

   const API_BASE_URL = 'http://localhost:5000/api';

   export const chatWithBot = async (message: string, history = []) => {
     const response = await axios.post(`${API_BASE_URL}/chat`, {
       message,
       conversation_history: history
     });
     return response.data;
   };

   export const analyzeEmotion = async (text: string) => {
     const response = await axios.post(`${API_BASE_URL}/analyze-emotion`, {
       text
     });
     return response.data;
   };
   ```

3. **Update ChatInterface Component**:
   ```typescript
   import { chatWithBot } from '@/services/api';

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
       // Call backend API
       const response = await chatWithBot(input, messages);
       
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
     }
   };
   ```

## Configuration ⚙️

Edit `.env` file to customize:

```env
# Server
HOST=0.0.0.0
PORT=5000
FLASK_ENV=development

# CORS (add your frontend URL)
CORS_ORIGINS=http://localhost:5173,http://localhost:3000

# Emotion Detection
EMOTION_DETECTION_THRESHOLD=0.3
DEFAULT_INTENSITY=0.5
MAX_MESSAGE_LENGTH=1000
```

## Troubleshooting 🔧

### Common Issues

1. **TextBlob not working**:
   ```powershell
   python -m textblob.download_corpora
   ```

2. **CORS errors**:
   - Update `CORS_ORIGINS` in `.env`
   - Ensure Flask-CORS is installed

3. **Port already in use**:
   - Change `PORT` in `.env`
   - Or kill the process using port 5000

4. **Module not found**:
   ```powershell
   pip install -r requirements.txt --upgrade
   ```

## Performance 📊

- Average response time: < 100ms
- Supports concurrent requests
- Efficient emotion detection algorithm
- Lightweight dependencies

## Future Enhancements 🚀

- [ ] Add transformer-based models (BERT, GPT) for better emotion detection
- [ ] Multi-language support
- [ ] User session management
- [ ] Database integration for conversation history
- [ ] WebSocket support for real-time chat
- [ ] Advanced sentiment analysis with deep learning
- [ ] Emotion intensity visualization
- [ ] Custom emotion training

## Contributing 🤝

Contributions are welcome! Please feel free to submit issues or pull requests.

## License 📄

This project is open source and available under the MIT License.

## Support 💬

If you encounter any issues or have questions, please open an issue on the repository.

---

**Made with ❤️ for Moodify-Glow-Chat**
