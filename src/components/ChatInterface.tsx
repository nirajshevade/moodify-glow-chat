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
import { SettingsModal } from "./SettingsModal";
import { detectEmotion, type Emotion } from "@/utils/emotionDetector";

export type Message = {
  id: string;
  text: string;
  isUser: boolean;
  emotion?: Emotion;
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
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const inputRef = useRef<HTMLTextAreaElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSend = () => {
    if (!input.trim()) return;

    const emotion = detectEmotion(input);
    const intensity = Math.random() * 0.5 + 0.5; // Random intensity between 0.5 and 1

    const userMessage: Message = {
      id: Date.now().toString(),
      text: input,
      isUser: true,
      emotion,
      timestamp: new Date(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setCurrentEmotion(emotion);
    setEmotionIntensity(intensity);
    setInput("");

    // Simulate bot response
    setTimeout(() => {
      const botResponses = {
        happy: "That's wonderful! 😊 Your positive energy is contagious! Keep spreading those good vibes!",
        sad: "I'm here for you. 💙 Remember, it's okay to feel this way. Things will get better.",
        angry: "I understand you're frustrated. 💢 Take a deep breath. Let's work through this together.",
        excited: "Wow, that's amazing! 🎉 Your excitement is electrifying! Tell me more!",
        neutral: "I hear you. Let me know if there's anything specific you'd like to talk about.",
      };

      const botMessage: Message = {
        id: (Date.now() + 1).toString(),
        text: botResponses[emotion],
        isUser: false,
        emotion,
        timestamp: new Date(),
      };

      setMessages((prev) => [...prev, botMessage]);
    }, 1000);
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
        <div className="flex-1 flex gap-6 p-6 overflow-hidden">
          {/* Sidebar */}
          <aside className="w-80 flex flex-col gap-4">
            <MoodMeter emotion={currentEmotion} intensity={emotionIntensity} />
            <EmotionTimeline messages={messages} />
          </aside>

          {/* Chat Area */}
          <main className="flex-1 flex flex-col gap-4">
            {/* Messages */}
            <div className="flex-1 overflow-y-auto space-y-4 p-6 rounded-3xl backdrop-blur-xl bg-white/5 border border-white/10 shadow-[0_8px_32px_rgba(0,0,0,0.3)]">
              {messages.map((message) => (
                <MessageBubble key={message.id} message={message} />
              ))}
              <div ref={messagesEndRef} />
            </div>

            {/* Input Area */}
            <div className="relative">
              <FloatingReactions />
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
                  <Button
                    variant="ghost"
                    size="icon"
                    className="rounded-full hover:bg-white/10"
                  >
                    <Smile className="w-5 h-5" />
                  </Button>
                  <Button
                    onClick={handleSend}
                    disabled={!input.trim()}
                    className="rounded-full bg-gradient-to-r from-primary to-accent hover:opacity-90 transition-all hover:scale-105 disabled:opacity-50"
                  >
                    <Send className="w-5 h-5 mr-2" />
                    Send
                  </Button>
                </div>
              </div>
            </div>
          </main>
        </div>
      </div>

      <SettingsModal open={showSettings} onOpenChange={setShowSettings} />
    </div>
  );
};
