import { type Message } from "./ChatInterface";
import { cn } from "@/lib/utils";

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

  return (
    <div
      className={cn(
        "flex animate-pop-in",
        message.isUser ? "justify-end" : "justify-start"
      )}
    >
      <div
        className={cn(
          "max-w-[70%] rounded-2xl p-4 backdrop-blur-xl border transition-all duration-300",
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
        <span className="text-xs text-muted-foreground mt-2 block">
          {message.timestamp.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })}
        </span>
      </div>
    </div>
  );
};
