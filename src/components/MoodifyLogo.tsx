import { type Emotion } from "@/utils/emotionDetector";
import { Brain } from "lucide-react";

interface MoodifyLogoProps {
  emotion: Emotion;
}

export const MoodifyLogo = ({ emotion }: MoodifyLogoProps) => {
  const getGradientColors = () => {
    const gradients = {
      happy: "from-yellow-400 via-pink-400 to-orange-400",
      sad: "from-blue-400 via-indigo-400 to-blue-600",
      angry: "from-red-500 via-orange-500 to-red-700",
      neutral: "from-gray-400 via-gray-500 to-gray-600",
      excited: "from-cyan-400 via-purple-400 to-pink-400",
    };
    return gradients[emotion];
  };

  return (
    <div className="flex items-center gap-3">
      <div
        className={`p-2 rounded-xl bg-gradient-to-br ${getGradientColors()} animate-pulse-glow shadow-lg`}
      >
        <Brain className="w-6 h-6 text-white" />
      </div>
      <div>
        <h1
          className={`text-2xl font-bold bg-gradient-to-r ${getGradientColors()} bg-clip-text text-transparent`}
        >
          MOODIFY
        </h1>
        <p className="text-xs text-muted-foreground">Emotion-Aware AI</p>
      </div>
    </div>
  );
};
