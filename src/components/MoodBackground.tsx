import { useEffect, useState } from "react";
import { type Emotion } from "@/utils/emotionDetector";

interface MoodBackgroundProps {
  emotion: Emotion;
  intensity: number;
}

export const MoodBackground = ({ emotion, intensity }: MoodBackgroundProps) => {
  const [particles, setParticles] = useState<Array<{ id: number; x: number; y: number }>>([]);

  useEffect(() => {
    // Generate particles on emotion change
    const newParticles = Array.from({ length: 20 }, (_, i) => ({
      id: Date.now() + i,
      x: Math.random() * 100,
      y: Math.random() * 100,
    }));
    setParticles(newParticles);

    const timer = setTimeout(() => setParticles([]), 3000);
    return () => clearTimeout(timer);
  }, [emotion]);

  const getGradientColors = () => {
    const gradients = {
      happy: "from-yellow-400/20 via-pink-400/20 to-orange-400/20",
      sad: "from-blue-400/20 via-indigo-400/20 to-blue-600/20",
      angry: "from-red-500/20 via-orange-500/20 to-red-700/20",
      neutral: "from-gray-400/10 via-gray-500/10 to-gray-600/10",
      excited: "from-cyan-400/20 via-purple-400/20 to-pink-400/20",
    };
    return gradients[emotion];
  };

  const getGlowColor = () => {
    const glows = {
      happy: "rgba(251, 191, 36, 0.3)",
      sad: "rgba(96, 165, 250, 0.3)",
      angry: "rgba(239, 68, 68, 0.3)",
      neutral: "rgba(156, 163, 175, 0.2)",
      excited: "rgba(168, 85, 247, 0.3)",
    };
    return glows[emotion];
  };

  return (
    <div className="fixed inset-0 overflow-hidden pointer-events-none">
      {/* Animated Gradient Background */}
      <div
        className={`absolute inset-0 bg-gradient-to-br ${getGradientColors()} animate-breathe transition-all duration-1000`}
        style={{ opacity: intensity }}
      />

      {/* Gradient Waves */}
      <div
        className="absolute inset-0 opacity-30"
        style={{
          background: `
            radial-gradient(circle at 20% 50%, ${getGlowColor()} 0%, transparent 50%),
            radial-gradient(circle at 80% 80%, ${getGlowColor()} 0%, transparent 50%),
            radial-gradient(circle at 40% 20%, ${getGlowColor()} 0%, transparent 50%)
          `,
          animation: "breathe 6s ease-in-out infinite",
        }}
      />

      {/* Floating Particles */}
      {particles.map((particle) => (
        <div
          key={particle.id}
          className="absolute w-2 h-2 rounded-full animate-particle-float"
          style={{
            left: `${particle.x}%`,
            top: `${particle.y}%`,
            background: getGlowColor(),
            boxShadow: `0 0 10px ${getGlowColor()}`,
            "--tx": `${(Math.random() - 0.5) * 200}px`,
            "--ty": `${(Math.random() - 0.5) * 200}px`,
          } as React.CSSProperties}
        />
      ))}

      {/* Ambient Light Flares */}
      <div className="absolute inset-0 opacity-20">
        <div
          className={`absolute top-1/4 left-1/4 w-96 h-96 rounded-full blur-3xl animate-pulse-glow`}
          style={{ background: getGlowColor() }}
        />
        <div
          className={`absolute bottom-1/4 right-1/4 w-96 h-96 rounded-full blur-3xl animate-pulse-glow`}
          style={{ background: getGlowColor(), animationDelay: "1s" }}
        />
      </div>
    </div>
  );
};
