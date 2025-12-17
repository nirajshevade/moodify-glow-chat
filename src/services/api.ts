/**
 * API Service for Moodify-Glow-Chat
 * Handles communication with the Python backend
 */

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000/api';

export interface EmotionResult {
  emotion: string;
  intensity: number;
  sentiment_scores: {
    happy: number;
    sad: number;
    angry: number;
    anxious: number;
    excited: number;
    neutral: number;
  };
}

export interface ChatResponse extends EmotionResult {
  response: string;
  explanation?: string;
  timestamp: string;
}

export interface ConversationMessage {
  text: string;
  emotion?: string;
}

export interface ConversationSummary {
  overall_mood: string;
  dominant_emotions: string[];
  emotion_distribution: Record<string, number>;
  mood_timeline: Array<{
    emotion: string;
    intensity: number;
  }>;
  average_intensity: number;
  total_messages: number;
}

/**
 * Send a chat message and get a response
 */
export async function chatWithBot(
  message: string,
  conversationHistory: ConversationMessage[] = []
): Promise<ChatResponse> {
  try {
    const response = await fetch(`${API_BASE_URL}/chat`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        message,
        conversation_history: conversationHistory,
      }),
    });

    if (!response.ok) {
      throw new Error(`API error: ${response.status}`);
    }

    return await response.json();
  } catch (error) {
    console.error('Error calling chat API:', error);
    throw error;
  }
}

/**
 * Analyze emotion from text
 */
export async function analyzeEmotion(text: string): Promise<EmotionResult> {
  try {
    const response = await fetch(`${API_BASE_URL}/analyze-emotion`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ text }),
    });

    if (!response.ok) {
      throw new Error(`API error: ${response.status}`);
    }

    return await response.json();
  } catch (error) {
    console.error('Error analyzing emotion:', error);
    throw error;
  }
}

/**
 * Get conversation summary
 */
export async function getConversationSummary(
  messages: ConversationMessage[]
): Promise<ConversationSummary> {
  try {
    const response = await fetch(`${API_BASE_URL}/conversation-summary`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ messages }),
    });

    if (!response.ok) {
      throw new Error(`API error: ${response.status}`);
    }

    return await response.json();
  } catch (error) {
    console.error('Error getting conversation summary:', error);
    throw error;
  }
}

/**
 * Check backend health
 */
export async function checkHealth(): Promise<{ status: string; timestamp: string }> {
  try {
    const response = await fetch(`${API_BASE_URL.replace('/api', '')}/health`);

    if (!response.ok) {
      throw new Error(`Health check failed: ${response.status}`);
    }

    return await response.json();
  } catch (error) {
    console.error('Error checking backend health:', error);
    throw error;
  }
}
