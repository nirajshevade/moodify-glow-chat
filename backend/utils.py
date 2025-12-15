"""
Utility functions for Moodify-Glow-Chat Backend
"""

import re
import string
from typing import List, Dict
from datetime import datetime


def clean_text(text: str) -> str:
    """
    Clean and normalize text input
    
    Args:
        text: Input text
    
    Returns:
        Cleaned text
    """
    if not text:
        return ""
    
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    
    # Strip leading/trailing whitespace
    text = text.strip()
    
    return text


def extract_emojis(text: str) -> List[str]:
    """
    Extract emojis from text
    
    Args:
        text: Input text
    
    Returns:
        List of emojis found in text
    """
    # Emoji pattern (simplified)
    emoji_pattern = re.compile(
        "["
        "\U0001F600-\U0001F64F"  # emoticons
        "\U0001F300-\U0001F5FF"  # symbols & pictographs
        "\U0001F680-\U0001F6FF"  # transport & map symbols
        "\U0001F700-\U0001F77F"  # alchemical symbols
        "\U0001F780-\U0001F7FF"  # Geometric Shapes Extended
        "\U0001F800-\U0001F8FF"  # Supplemental Arrows-C
        "\U0001F900-\U0001F9FF"  # Supplemental Symbols and Pictographs
        "\U0001FA00-\U0001FA6F"  # Chess Symbols
        "\U0001FA70-\U0001FAFF"  # Symbols and Pictographs Extended-A
        "\U00002702-\U000027B0"  # Dingbats
        "\U000024C2-\U0001F251"
        "]+", 
        flags=re.UNICODE
    )
    
    return emoji_pattern.findall(text)


def calculate_message_stats(messages: List[Dict]) -> Dict:
    """
    Calculate statistics from message history
    
    Args:
        messages: List of message dictionaries
    
    Returns:
        Dictionary with message statistics
    """
    if not messages:
        return {
            'total_messages': 0,
            'avg_length': 0,
            'total_words': 0
        }
    
    total_messages = len(messages)
    total_length = sum(len(msg.get('text', '')) for msg in messages)
    total_words = sum(len(msg.get('text', '').split()) for msg in messages)
    
    return {
        'total_messages': total_messages,
        'avg_length': total_length / total_messages if total_messages > 0 else 0,
        'total_words': total_words,
        'avg_words_per_message': total_words / total_messages if total_messages > 0 else 0
    }


def format_timestamp(dt: datetime = None) -> str:
    """
    Format datetime to ISO string
    
    Args:
        dt: Datetime object (defaults to now)
    
    Returns:
        ISO formatted timestamp string
    """
    if dt is None:
        dt = datetime.now()
    return dt.isoformat()


def validate_message_length(text: str, max_length: int = 1000) -> bool:
    """
    Validate message length
    
    Args:
        text: Message text
        max_length: Maximum allowed length
    
    Returns:
        True if valid, False otherwise
    """
    return len(text) <= max_length


def sanitize_input(text: str) -> str:
    """
    Sanitize user input to prevent injection attacks
    
    Args:
        text: Input text
    
    Returns:
        Sanitized text
    """
    # Remove potential HTML/script tags
    text = re.sub(r'<[^>]+>', '', text)
    
    # Remove potential SQL injection patterns (basic)
    dangerous_patterns = [
        r'(\bDROP\b|\bDELETE\b|\bINSERT\b|\bUPDATE\b)',
        r'(--|\/\*|\*\/)',
    ]
    
    for pattern in dangerous_patterns:
        text = re.sub(pattern, '', text, flags=re.IGNORECASE)
    
    return text


def get_emotion_color(emotion: str) -> str:
    """
    Get color code for emotion (for UI/logging)
    
    Args:
        emotion: Emotion name
    
    Returns:
        Hex color code
    """
    emotion_colors = {
        'happy': '#FFD700',      # Gold
        'sad': '#4682B4',        # SteelBlue
        'angry': '#DC143C',      # Crimson
        'anxious': '#9370DB',    # MediumPurple
        'excited': '#FF69B4',    # HotPink
        'neutral': '#808080'     # Gray
    }
    
    return emotion_colors.get(emotion, '#808080')


def get_emotion_emoji(emotion: str) -> str:
    """
    Get emoji representation for emotion
    
    Args:
        emotion: Emotion name
    
    Returns:
        Emoji string
    """
    emotion_emojis = {
        'happy': '😊',
        'sad': '😢',
        'angry': '😠',
        'anxious': '😰',
        'excited': '🎉',
        'neutral': '😐'
    }
    
    return emotion_emojis.get(emotion, '💬')
