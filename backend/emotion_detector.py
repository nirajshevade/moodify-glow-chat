"""
Emotion Detection Module
Uses NLP and sentiment analysis to detect emotions from text
"""

import re
from typing import Dict, List, Tuple
from collections import Counter
from textblob import TextBlob


class EmotionDetector:
    """Advanced emotion detector using keyword matching and sentiment analysis"""
    
    def __init__(self):
        """Initialize emotion detector with keyword dictionaries"""
        self.emotion_keywords = {
            'happy': {
                'keywords': [
                    'happy', 'joy', 'joyful', 'glad', 'pleased', 'delighted', 
                    'wonderful', 'great', 'awesome', 'amazing', 'love', 'loving',
                    'excellent', 'fantastic', 'perfect', 'beautiful', 'blessed',
                    'cheerful', 'excited', 'thrilled', 'smile', 'smiling', 'laugh',
                    'laughing', 'fun', 'yay', 'hooray', 'celebrate', 'grateful',
                    'thankful', 'appreciate'
                ],
                'emojis': ['😊', '😄', '😃', '🙂', '😀', '🎉', '❤️', '💖', '✨', '🌟'],
                'weight': 1.0
            },
            'sad': {
                'keywords': [
                    'sad', 'unhappy', 'depressed', 'down', 'upset', 'miserable',
                    'disappointed', 'lonely', 'hurt', 'cry', 'crying', 'tears',
                    'pain', 'suffer', 'grief', 'sorrow', 'despair', 'hopeless',
                    'broken', 'heartbroken', 'empty', 'lost', 'alone', 'blue',
                    'gloomy', 'melancholy', 'unfortunate'
                ],
                'emojis': ['😢', '😭', '😞', '☹️', '💔', '😔'],
                'weight': 1.0
            },
            'angry': {
                'keywords': [
                    'angry', 'mad', 'furious', 'annoyed', 'irritated', 'frustrated',
                    'hate', 'rage', 'pissed', 'upset', 'annoying', 'anger',
                    'hostile', 'aggressive', 'bitter', 'resentful', 'outraged',
                    'infuriated', 'cross', 'livid', 'irate', 'wrathful'
                ],
                'emojis': ['😠', '😡', '🤬', '💢', '😤'],
                'weight': 1.0
            },
            'anxious': {
                'keywords': [
                    'anxious', 'worried', 'nervous', 'stress', 'stressed',
                    'anxiety', 'fear', 'scared', 'afraid', 'panic', 'tension',
                    'tense', 'uneasy', 'concerned', 'troubled', 'overwhelmed',
                    'restless', 'jittery', 'apprehensive'
                ],
                'emojis': ['😰', '😨', '😟', '😧', '💭'],
                'weight': 1.0
            },
            'excited': {
                'keywords': [
                    'excited', 'thrilled', 'pumped', 'energetic', 'hyped',
                    'enthusiastic', 'eager', 'wow', 'omg', "can't wait",
                    'amazing', 'incredible', 'awesome', 'fantastic', 'stoked',
                    'fired up', 'psyched', 'elated'
                ],
                'emojis': ['🎉', '🚀', '⚡', '✨', '🤩', '😍', '🔥'],
                'weight': 1.0
            },
            'neutral': {
                'keywords': ['okay', 'ok', 'fine', 'alright', 'sure', 'yes', 'no'],
                'emojis': ['😐', '😶'],
                'weight': 0.5
            }
        }
        
        # Negation words that can flip sentiment
        self.negations = ['not', 'no', 'never', 'neither', "don't", "doesn't", "didn't", 
                         "won't", "wouldn't", "can't", "cannot", "couldn't"]
    
    def preprocess_text(self, text: str) -> str:
        """Clean and preprocess text"""
        # Convert to lowercase
        text = text.lower()
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        return text
    
    def check_negation(self, text: str, keyword_position: int) -> bool:
        """Check if a keyword is negated"""
        words = text.split()
        # Check 3 words before the keyword
        start = max(0, keyword_position - 3)
        preceding_words = words[start:keyword_position]
        return any(neg in preceding_words for neg in self.negations)
    
    def calculate_keyword_scores(self, text: str) -> Dict[str, float]:
        """Calculate emotion scores based on keyword matching"""
        text = self.preprocess_text(text)
        words = text.split()
        scores = {emotion: 0.0 for emotion in self.emotion_keywords.keys()}
        
        for emotion, data in self.emotion_keywords.items():
            # Check keywords
            for keyword in data['keywords']:
                if keyword in text:
                    # Find position for negation check
                    pattern = r'\b' + re.escape(keyword) + r'\b'
                    matches = list(re.finditer(pattern, text))
                    for match in matches:
                        keyword_pos = len(text[:match.start()].split())
                        # If negated, reduce score or flip to opposite emotion
                        if self.check_negation(text, keyword_pos):
                            scores[emotion] -= 0.3 * data['weight']
                        else:
                            scores[emotion] += 1.0 * data['weight']
            
            # Check emojis
            for emoji in data['emojis']:
                if emoji in text:
                    scores[emotion] += 0.8 * data['weight']
        
        # Normalize scores to be non-negative
        scores = {k: max(0, v) for k, v in scores.items()}
        
        return scores
    
    def analyze_sentiment(self, text: str) -> Dict[str, float]:
        """Use TextBlob for sentiment analysis"""
        try:
            blob = TextBlob(text)
            sentiment = blob.sentiment
            
            # Map polarity and subjectivity to emotion scores
            polarity = sentiment.polarity  # -1 to 1
            subjectivity = sentiment.subjectivity  # 0 to 1
            
            sentiment_scores = {
                'happy': max(0, polarity) if polarity > 0.3 else 0,
                'sad': max(0, -polarity) if polarity < -0.3 else 0,
                'angry': max(0, -polarity * subjectivity) if polarity < -0.5 else 0,
                'anxious': max(0, subjectivity - 0.5) if polarity < 0 else 0,
                'excited': max(0, polarity * subjectivity) if polarity > 0.5 else 0,
                'neutral': 1.0 - abs(polarity)
            }
            
            return sentiment_scores
        except:
            # Fallback if TextBlob fails
            return {emotion: 0.0 for emotion in self.emotion_keywords.keys()}
    
    def detect_emotion(self, text: str) -> Dict:
        """
        Main emotion detection method
        Returns: {
            'emotion': 'happy',
            'intensity': 0.85,
            'sentiment_scores': {'happy': 0.85, 'sad': 0.1, ...}
        }
        """
        if not text or not text.strip():
            return {
                'emotion': 'neutral',
                'intensity': 0.5,
                'sentiment_scores': {emotion: 0.0 for emotion in self.emotion_keywords.keys()}
            }
        
        # Get keyword-based scores
        keyword_scores = self.calculate_keyword_scores(text)
        
        # Get sentiment-based scores
        sentiment_scores = self.analyze_sentiment(text)
        
        # Combine scores (70% keywords, 30% sentiment)
        combined_scores = {}
        for emotion in self.emotion_keywords.keys():
            combined_scores[emotion] = (
                0.7 * keyword_scores.get(emotion, 0) + 
                0.3 * sentiment_scores.get(emotion, 0)
            )
        
        # Find dominant emotion
        if max(combined_scores.values()) == 0:
            dominant_emotion = 'neutral'
            intensity = 0.5
        else:
            dominant_emotion = max(combined_scores, key=combined_scores.get)
            # Calculate intensity (normalized between 0.3 and 1.0)
            max_score = max(combined_scores.values())
            intensity = min(1.0, max(0.3, max_score / 3.0))
        
        # Normalize scores for response
        total_score = sum(combined_scores.values())
        if total_score > 0:
            normalized_scores = {k: v/total_score for k, v in combined_scores.items()}
        else:
            normalized_scores = combined_scores
        
        return {
            'emotion': dominant_emotion,
            'intensity': round(intensity, 2),
            'sentiment_scores': {k: round(v, 2) for k, v in normalized_scores.items()}
        }
    
    def analyze_conversation(self, messages: List[Dict]) -> Dict:
        """
        Analyze overall mood from conversation history
        Args:
            messages: List of message dicts with 'text' and optionally 'emotion'
        Returns:
            Dictionary with overall mood analysis
        """
        if not messages:
            return {
                'overall_mood': 'neutral',
                'dominant_emotions': [],
                'mood_timeline': [],
                'average_intensity': 0.5
            }
        
        emotions = []
        intensities = []
        timeline = []
        
        for msg in messages:
            if isinstance(msg, dict):
                text = msg.get('text', '')
                result = self.detect_emotion(text)
                emotions.append(result['emotion'])
                intensities.append(result['intensity'])
                timeline.append({
                    'emotion': result['emotion'],
                    'intensity': result['intensity']
                })
        
        # Count emotion frequencies
        emotion_counts = Counter(emotions)
        dominant_emotions = [e[0] for e in emotion_counts.most_common(3)]
        
        # Determine overall mood
        if not emotions:
            overall_mood = 'neutral'
        else:
            overall_mood = emotion_counts.most_common(1)[0][0]
        
        # Calculate average intensity
        avg_intensity = sum(intensities) / len(intensities) if intensities else 0.5
        
        return {
            'overall_mood': overall_mood,
            'dominant_emotions': dominant_emotions,
            'emotion_distribution': dict(emotion_counts),
            'mood_timeline': timeline,
            'average_intensity': round(avg_intensity, 2),
            'total_messages': len(messages)
        }
