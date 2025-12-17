import { useState, useRef, useEffect } from "react";
import { Send, Settings, Smile } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Textarea } from "@/components/ui/textarea";
import { MoodBackground } from "./MoodBackground";
import { MessageBubble } from "./MessageBubble";
import { MoodMeter } from "./MoodMeter";
import { EmotionTimeline } from "./EmotionTimeline";
import { FloatingReactions } from "./FloatingReactions";
import { MoodifyLogo } from "./MoodifyLogo";
import { SettingsModal, type AppSettings } from "./SettingsModal";
import { chatWithBot, type ConversationMessage } from "@/services/api";
import { type Emotion } from "@/utils/emotionDetector";

export type Message = {
  id: string;
  text: string;
  isUser: boolean;
  emotion?: Emotion;
  intensity?: number;
  explanation?: string;
  sentimentScores?: Record<string, number>;
  timestamp: Date;
};

export const ChatInterface = () => {
  const [messages, setMessages] = useState<Message[]>([
    {
      id: "1",
      text: "Hey there! 👋 I'm Moodify, your emotion-aware companion. I can sense how you're feeling and adapt my responses accordingly. How are you feeling today?",
      isUser: false,
      emotion: "neutral",
      timestamp: new Date(),
    },
  ]);
  const [input, setInput] = useState("");
  const [currentEmotion, setCurrentEmotion] = useState<Emotion>("neutral");
  const [emotionIntensity, setEmotionIntensity] = useState(0.5);
  const [showSettings, setShowSettings] = useState(false);
  const [showEmojiPicker, setShowEmojiPicker] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  
  // Load settings from localStorage
  const [settings, setSettings] = useState<AppSettings>(() => {
    const saved = localStorage.getItem('moodify-settings');
    return saved ? JSON.parse(saved) : {
      soundEnabled: false,
      empatheticResponses: true,
      animatedReactions: true,
      trackAnalytics: true,
    };
  });

  const messagesEndRef = useRef<HTMLDivElement>(null);
  const inputRef = useRef<HTMLTextAreaElement>(null);

  const commonEmojis = [
    "😊", "😄", "😃", "😁", "😅", "😂", "🤣", "😇",
    "🥰", "😍", "🤩", "😘", "😗", "😚", "😙", "🥲",
    "😋", "😛", "😜", "🤪", "😝", "🤗", "🤭", "🫢",
    "🤫", "🤔", "🤐", "🤨", "😐", "😑", "😶", "😏",
    "😒", "🙄", "😬", "😮‍💨", "🤥", "😌", "😔", "😪",
    "🤤", "😴", "😷", "🤒", "🤕", "🤢", "🤮", "🤧",
    "🥵", "🥶", "😶‍🌫️", "😵", "🤯", "🤠", "🥳", "😎",
    "🤓", "🧐", "😕", "😟", "🙁", "☹️", "😮", "😯",
    "😲", "😳", "🥺", "😦", "😧", "😨", "😰", "😥",
    "😢", "😭", "😱", "😖", "😣", "😞", "😓", "😩",
    "😫", "🥱", "😤", "😡", "😠", "🤬", "👍", "👎",
    "👏", "🙌", "👐", "🤝", "🤲", "🙏", "✨", "⭐",
    "💫", "🌟", "✨", "💖", "💕", "💗", "💓", "💞",
    "❤️", "🧡", "💛", "💚", "💙", "💜", "🤎", "🖤",
    "🤍", "💔", "❤️‍🔥", "❤️‍🩹", "💯", "🎉", "🎊", "🎈",
  ];

  const insertEmoji = (emoji: string) => {
    setInput((prev) => prev + emoji);
    setShowEmojiPicker(false);
    inputRef.current?.focus();
  };

  const playMoodSound = (emotion: Emotion) => {
    if (!settings.soundEnabled) return;
    
    const AudioContextClass = window.AudioContext || (window as unknown as { webkitAudioContext: typeof AudioContext }).webkitAudioContext;
    const audioContext = new AudioContextClass();
    const oscillator = audioContext.createOscillator();
    const gainNode = audioContext.createGain();

    oscillator.connect(gainNode);
    gainNode.connect(audioContext.destination);

    // Different sounds for different emotions
    const emotionFrequencies = {
      happy: 523.25, // C5
      excited: 659.25, // E5
      sad: 293.66, // D4
      angry: 220.00, // A3
      anxious: 349.23, // F4
      neutral: 440.00, // A4
    };

    oscillator.frequency.value = emotionFrequencies[emotion];
    gainNode.gain.setValueAtTime(0.2, audioContext.currentTime);
    gainNode.gain.exponentialRampToValueAtTime(0.01, audioContext.currentTime + 0.5);
    
    oscillator.start(audioContext.currentTime);
    oscillator.stop(audioContext.currentTime + 0.5);
  };

  const handleSettingsChange = (newSettings: AppSettings) => {
    setSettings(newSettings);
  };

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  // Map backend emotions to frontend Emotion type
  const mapEmotion = (backendEmotion: string): Emotion => {
    const emotionMap: Record<string, Emotion> = {
      happy: "happy",
      sad: "sad",
      angry: "angry",
      neutral: "neutral",
      excited: "excited",
      anxious: "sad", // Map anxious to sad for UI
      joy: "happy",
      fear: "sad",
    };
    return emotionMap[backendEmotion.toLowerCase()] || "neutral";
  };

  const handleSend = async () => {
    if (!input.trim() || isLoading) return;

    const userMessage: Message = {
      id: Date.now().toString(),
      text: input,
      isUser: true,
      timestamp: new Date(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setInput("");
    setIsLoading(true);

    try {
      // Prepare conversation history for API
      const conversationHistory: ConversationMessage[] = messages.map((msg) => ({
        text: msg.text,
        emotion: msg.emotion,
      }));

      // Call backend API
      const response = await chatWithBot(input, conversationHistory);

      // Map emotion to frontend type
      const emotion = mapEmotion(response.emotion);

      // Update current emotion state
      setCurrentEmotion(emotion);
      setEmotionIntensity(response.intensity);

      // Play mood sound if enabled
      playMoodSound(emotion);

      // Add bot response
      const botMessage: Message = {
        id: (Date.now() + 1).toString(),
        text: response.response,
        isUser: false,
        emotion,
        intensity: response.intensity,
        explanation: response.explanation,
        sentimentScores: response.sentiment_scores,
        timestamp: new Date(),
      };

      setMessages((prev) => [...prev, botMessage]);
      
      // Track analytics if enabled
      if (settings.trackAnalytics) {
        trackMoodAnalytics(emotion, response.intensity);
      }
    } catch (error) {
      console.error("Error sending message:", error);
      
      // Fallback response on error
      const botMessage: Message = {
        id: (Date.now() + 1).toString(),
        text: "I'm having trouble connecting right now. Please check if the backend server is running on port 5000.",
        isUser: false,
        emotion: "neutral",
        timestamp: new Date(),
      };

      setMessages((prev) => [...prev, botMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  const trackMoodAnalytics = (emotion: Emotion, intensity: number) => {
    // Save mood data to localStorage for analytics
    const analyticsData = localStorage.getItem('moodify-analytics');
    const data = analyticsData ? JSON.parse(analyticsData) : { entries: [] };
    
    data.entries.push({
      emotion,
      intensity,
      timestamp: new Date().toISOString(),
    });
    
    // Keep only last 100 entries
    if (data.entries.length > 100) {
      data.entries = data.entries.slice(-100);
    }
    
    localStorage.setItem('moodify-analytics', JSON.stringify(data));
  };

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  return (
    <div className="relative min-h-screen overflow-hidden">
      <MoodBackground emotion={currentEmotion} intensity={emotionIntensity} />

      <div className="relative z-10 flex flex-col h-screen">
        {/* Header */}
        <header className="flex items-center justify-between p-6 backdrop-blur-xl bg-background/30 border-b border-white/10">
          <MoodifyLogo emotion={currentEmotion} />
          <Button
            variant="ghost"
            size="icon"
            onClick={() => setShowSettings(true)}
            className="rounded-full hover:bg-white/10 transition-all hover:scale-110"
          >
            <Settings className="w-5 h-5" />
          </Button>
        </header>

        {/* Main Content */}
        <div className="flex-1 flex gap-6 p-6 overflow-hidden min-h-0">
          {/* Sidebar */}
          <aside className="w-80 flex flex-col gap-4 overflow-hidden">
            <MoodMeter emotion={currentEmotion} intensity={emotionIntensity} />
            <div className="flex-1 overflow-hidden">
              <EmotionTimeline messages={messages} />
            </div>
          </aside>

          {/* Chat Area */}
          <main className="flex-1 flex flex-col gap-4 min-h-0">
            {/* Messages */}
            <div className="flex-1 overflow-y-auto space-y-4 p-6 rounded-3xl backdrop-blur-xl bg-white/5 border border-white/10 shadow-[0_8px_32px_rgba(0,0,0,0.3)] scroll-smooth">
              {messages.map((message) => (
                <MessageBubble key={message.id} message={message} />
              ))}
              <div ref={messagesEndRef} />
            </div>

            {/* Input Area */}
            <div className="relative">
              <FloatingReactions onReactionClick={(emoji) => setInput((prev) => prev + emoji)} />
              <div className="relative rounded-2xl backdrop-blur-xl bg-white/5 border border-white/10 p-4 shadow-[0_8px_32px_rgba(0,0,0,0.3)] transition-all hover:shadow-[0_12px_40px_rgba(0,0,0,0.4)] hover:translate-y-[-2px]">
                <Textarea
                  ref={inputRef}
                  value={input}
                  onChange={(e) => setInput(e.target.value)}
                  onKeyPress={handleKeyPress}
                  placeholder="Share how you're feeling..."
                  className="min-h-[60px] bg-transparent border-none focus-visible:ring-0 resize-none text-foreground placeholder:text-muted-foreground"
                />
                <div className="flex items-center justify-between mt-2">
                  <div className="relative">
                    <Button
                      variant="ghost"
                      size="icon"
                      onClick={() => setShowEmojiPicker(!showEmojiPicker)}
                      className="rounded-full hover:bg-white/10"
                    >
                      <Smile className="w-5 h-5" />
                    </Button>
                    {showEmojiPicker && (
                      <div className="absolute bottom-full left-0 mb-2 p-4 rounded-2xl backdrop-blur-xl bg-background/95 border border-white/10 shadow-2xl w-80 max-h-64 overflow-y-auto">
                        <div className="grid grid-cols-8 gap-2">
                          {commonEmojis.map((emoji, index) => (
                            <button
                              key={index}
                              onClick={() => insertEmoji(emoji)}
                              className="text-2xl hover:bg-white/10 rounded p-1 transition-all hover:scale-125"
                              title={emoji}
                            >
                              {emoji}
                            </button>
                          ))}
                        </div>
                      </div>
                    )}
                  </div>
                  <Button
                    onClick={handleSend}
                    disabled={!input.trim() || isLoading}
                    className="rounded-full bg-gradient-to-r from-primary to-accent hover:opacity-90 transition-all hover:scale-105 disabled:opacity-50"
                  >
                    <Send className="w-5 h-5 mr-2" />
                    {isLoading ? "Sending..." : "Send"}
                  </Button>
                </div>
              </div>
            </div>
          </main>
        </div>
      </div>

      <SettingsModal 
        open={showSettings} 
        onOpenChange={setShowSettings}
        settings={settings}
        onSettingsChange={handleSettingsChange}
      />
    </div>
  );
};
