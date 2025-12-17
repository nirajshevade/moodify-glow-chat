import { type Message } from "./ChatInterface";
import { type Emotion } from "@/utils/emotionDetector";

interface EmotionTimelineProps {
  messages: Message[];
}

export const EmotionTimeline = ({ messages }: EmotionTimelineProps) => {
  const getEmotionColor = (emotion: Emotion) => {
    const colors = {
      happy: "bg-yellow-400",
      sad: "bg-blue-400",
      angry: "bg-red-500",
      neutral: "bg-gray-400",
      excited: "bg-purple-400",
    };
    return colors[emotion];
  };

  const emotionData = messages
    .filter((m) => m.emotion)
    .slice(-10)
    .map((m) => ({
      emotion: m.emotion!,
      time: m.timestamp,
    }));

  return (
    <div className="h-full rounded-3xl backdrop-blur-xl bg-white/5 border border-white/10 p-6 shadow-[0_8px_32px_rgba(0,0,0,0.3)] flex flex-col">
      <h3 className="text-sm font-medium text-muted-foreground mb-4">Emotion Timeline</h3>

      <div className="flex-1 overflow-y-auto space-y-3 pr-2">
        {emotionData.map((data, index) => (
          <div key={index} className="flex items-center gap-3 animate-fade-in">
            <div
              className={`w-3 h-3 rounded-full ${getEmotionColor(data.emotion)} shadow-lg animate-pulse-glow flex-shrink-0`}
            />
            <div className="flex-1 min-w-0">
              <p className="text-sm font-medium text-foreground capitalize">{data.emotion}</p>
              <p className="text-xs text-muted-foreground">
                {data.time.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })}
              </p>
            </div>
          </div>
        ))}

        {emotionData.length === 0 && (
          <p className="text-sm text-center text-muted-foreground py-4">
            Start chatting to see your emotion timeline
          </p>
        )}
      </div>
    </div>
  );
};
