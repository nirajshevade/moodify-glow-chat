import { type Emotion } from "@/utils/emotionDetector";
import { Smile, Frown, AlertCircle, Meh, Zap } from "lucide-react";

interface MoodMeterProps {
  emotion: Emotion;
  intensity: number;
}

export const MoodMeter = ({ emotion, intensity }: MoodMeterProps) => {
  const getEmotionIcon = () => {
    const icons = {
      happy: <Smile className="w-6 h-6 text-yellow-400" />,
      sad: <Frown className="w-6 h-6 text-blue-400" />,
      angry: <AlertCircle className="w-6 h-6 text-red-500" />,
      neutral: <Meh className="w-6 h-6 text-gray-400" />,
      excited: <Zap className="w-6 h-6 text-purple-400" />,
    };
    return icons[emotion];
  };

  const getEmotionColor = () => {
    const colors = {
      happy: "from-yellow-400 to-pink-400",
      sad: "from-blue-400 to-indigo-400",
      angry: "from-red-500 to-orange-500",
      neutral: "from-gray-400 to-gray-500",
      excited: "from-cyan-400 to-purple-400",
    };
    return colors[emotion];
  };

  const getEmotionLabel = () => {
    return emotion.charAt(0).toUpperCase() + emotion.slice(1);
  };

  return (
    <div className="rounded-3xl backdrop-blur-xl bg-white/5 border border-white/10 p-6 shadow-[0_8px_32px_rgba(0,0,0,0.3)]">
      <div className="flex items-center gap-3 mb-4">
        <div className="p-2 rounded-xl bg-white/10">{getEmotionIcon()}</div>
        <div>
          <h3 className="text-sm font-medium text-muted-foreground">Current Mood</h3>
          <p className="text-lg font-semibold text-foreground">{getEmotionLabel()}</p>
        </div>
      </div>

      {/* Intensity Bar */}
      <div className="space-y-2">
        <div className="flex items-center justify-between text-xs text-muted-foreground">
          <span>Intensity</span>
          <span>{Math.round(intensity * 100)}%</span>
        </div>
        <div className="h-3 rounded-full bg-white/10 overflow-hidden">
          <div
            className={`h-full bg-gradient-to-r ${getEmotionColor()} transition-all duration-500 animate-pulse-glow`}
            style={{ width: `${intensity * 100}%` }}
          />
        </div>
      </div>

      {/* Emotion Badge */}
      <div className="mt-4 p-3 rounded-xl bg-white/5 border border-white/10">
        <p className="text-xs text-center text-muted-foreground">
          Your emotional state is being tracked in real-time
        </p>
      </div>
    </div>
  );
};
