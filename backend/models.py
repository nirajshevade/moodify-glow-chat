"""
Data models for Moodify-Glow-Chat
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional, Dict, Any


@dataclass
class Message:
    """Represents a chat message"""
    id: str
    text: str
    is_user: bool
    emotion: Optional[str] = None
    intensity: Optional[float] = None
    timestamp: datetime = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert message to dictionary"""
        return {
            'id': self.id,
            'text': self.text,
            'is_user': self.is_user,
            'emotion': self.emotion,
            'intensity': self.intensity,
            'timestamp': self.timestamp.isoformat() if self.timestamp else None
        }


@dataclass
class ChatResponse:
    """Represents a chatbot response"""
    response_text: str
    emotion: str
    intensity: float
    sentiment_scores: Dict[str, float]
    timestamp: datetime = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert response to dictionary"""
        return {
            'response': self.response_text,
            'emotion': self.emotion,
            'intensity': self.intensity,
            'sentiment_scores': self.sentiment_scores,
            'timestamp': self.timestamp.isoformat() if self.timestamp else None
        }


@dataclass
class ConversationSession:
    """Represents a conversation session"""
    session_id: str
    messages: list
    start_time: datetime = None
    last_activity: datetime = None
    
    def __post_init__(self):
        if self.start_time is None:
            self.start_time = datetime.now()
        if self.last_activity is None:
            self.last_activity = datetime.now()
    
    def add_message(self, message: Message):
        """Add a message to the conversation"""
        self.messages.append(message)
        self.last_activity = datetime.now()
    
    def get_emotion_timeline(self) -> list:
        """Get timeline of emotions in the conversation"""
        return [
            {
                'emotion': msg.emotion,
                'intensity': msg.intensity,
                'timestamp': msg.timestamp.isoformat()
            }
            for msg in self.messages if msg.emotion
        ]
