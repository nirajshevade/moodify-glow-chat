import { type Message } from "./ChatInterface";
import { cn } from "@/lib/utils";
import { Brain, Activity, Info } from "lucide-react";

interface MessageBubbleProps {
  message: Message;
}

export const MessageBubble = ({ message }: MessageBubbleProps) => {
  const getEmotionStyles = () => {
    if (!message.emotion) return "";

    const styles = {
      happy: "shadow-[0_0_20px_rgba(251,191,36,0.3)] border-yellow-400/30",
      sad: "shadow-[0_0_20px_rgba(96,165,250,0.3)] border-blue-400/30",
      angry: "shadow-[0_0_20px_rgba(239,68,68,0.3)] border-red-500/30",
      neutral: "shadow-[0_0_20px_rgba(156,163,175,0.2)] border-gray-400/20",
      excited: "shadow-[0_0_20px_rgba(168,85,247,0.3)] border-purple-400/30",
    };

    return styles[message.emotion];
  };

  const getEmotionGradient = () => {
    if (!message.emotion) return "";

    const gradients = {
      happy: "from-yellow-400/10 to-pink-400/10",
      sad: "from-blue-400/10 to-indigo-400/10",
      angry: "from-red-500/10 to-orange-500/10",
      neutral: "from-gray-400/5 to-gray-500/5",
      excited: "from-cyan-400/10 to-purple-400/10",
    };

    return gradients[message.emotion];
  };

  const getEmotionColor = () => {
    if (!message.emotion) return "text-gray-400";

    const colors = {
      happy: "text-yellow-400",
      sad: "text-blue-400",
      angry: "text-red-500",
      neutral: "text-gray-400",
      excited: "text-purple-400",
    };

    return colors[message.emotion];
  };

  const getIntensityBar = () => {
    if (!message.intensity) return null;
    const percentage = Math.round(message.intensity * 100);
    
    return (
      <div className="flex items-center gap-2 mt-2">
        <Activity className="w-3 h-3 text-muted-foreground" />
        <div className="flex-1 h-1.5 bg-white/10 rounded-full overflow-hidden">
          <div 
            className={cn("h-full transition-all", 
              message.emotion === "happy" ? "bg-yellow-400" :
              message.emotion === "sad" ? "bg-blue-400" :
              message.emotion === "angry" ? "bg-red-500" :
              message.emotion === "excited" ? "bg-purple-400" :
              "bg-gray-400"
            )}
            style={{ width: `${percentage}%` }}
          />
        </div>
        <span className="text-xs text-muted-foreground">{percentage}%</span>
      </div>
    );
  };

  return (
    <div
      className={cn(
        "flex animate-pop-in",
        message.isUser ? "justify-end" : "justify-start"
      )}
    >
      <div
        className={cn(
          "max-w-[75%] rounded-2xl p-4 backdrop-blur-xl border transition-all duration-300",
          message.isUser
            ? "bg-white/10 border-white/20"
            : `bg-gradient-to-br ${getEmotionGradient()} border ${getEmotionStyles()}`,
          "shadow-[0_8px_32px_rgba(0,0,0,0.3)]"
        )}
        style={{
          animation: message.emotion === "happy" ? "bounce-subtle 0.5s ease-in-out" : undefined,
        }}
      >
        <p className="text-foreground leading-relaxed">{message.text}</p>
        
        {/* Show analysis for bot messages */}
        {!message.isUser && message.emotion && (
          <div className="mt-3 pt-3 border-t border-white/10 space-y-2">
            {/* Emotion & Intensity */}
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <Brain className={cn("w-4 h-4", getEmotionColor())} />
                <span className={cn("text-sm font-medium capitalize", getEmotionColor())}>
                  {message.emotion}
                </span>
              </div>
              <span className="text-xs text-muted-foreground">
                {message.timestamp.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })}
              </span>
            </div>

            {/* Intensity Bar */}
            {getIntensityBar()}

            {/* Explanation */}
            {message.explanation && (
              <div className="flex items-start gap-2 mt-2">
                <Info className="w-3 h-3 text-muted-foreground mt-0.5 flex-shrink-0" />
                <p className="text-xs text-muted-foreground italic leading-relaxed">
                  {message.explanation}
                </p>
              </div>
            )}

            {/* Sentiment Scores (compact) */}
            {message.sentimentScores && (
              <div className="grid grid-cols-3 gap-2 mt-2 text-xs">
                {Object.entries(message.sentimentScores)
                  .filter(([_, score]) => score > 0.3)
                  .slice(0, 3)
                  .map(([emotion, score]) => (
                    <div key={emotion} className="flex items-center gap-1">
                      <div 
                        className="w-2 h-2 rounded-full"
                        style={{
                          backgroundColor: 
                            emotion === "happy" ? "#facc15" :
                            emotion === "sad" ? "#60a5fa" :
                            emotion === "angry" ? "#ef4444" :
                            emotion === "excited" ? "#a855f7" :
                            emotion === "anxious" ? "#f97316" :
                            "#9ca3af"
                        }}
                      />
                      <span className="text-muted-foreground capitalize text-[10px]">
                        {emotion}: {Math.round(score * 100)}%
                      </span>
                    </div>
                  ))}
              </div>
            )}
          </div>
        )}

        {/* Simple timestamp for user messages */}
        {message.isUser && (
          <span className="text-xs text-muted-foreground mt-2 block">
            {message.timestamp.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })}
          </span>
        )}
      </div>
    </div>
  );
};
