import { Heart, ThumbsUp, Laugh, Sparkles, Star } from "lucide-react";
import { Button } from "@/components/ui/button";

interface FloatingReactionsProps {
  onReactionClick: (emoji: string) => void;
}

export const FloatingReactions = ({ onReactionClick }: FloatingReactionsProps) => {
  const reactions = [
    { icon: Heart, label: "Love", emoji: "❤️" },
    { icon: ThumbsUp, label: "Like", emoji: "👍" },
    { icon: Laugh, label: "Laugh", emoji: "😄" },
    { icon: Sparkles, label: "Sparkle", emoji: "✨" },
    { icon: Star, label: "Star", emoji: "⭐" },
  ];

  return (
    <div className="absolute -top-16 left-0 right-0 flex justify-center gap-2 animate-fade-in">
      {reactions.map(({ icon: Icon, label, emoji }) => (
        <Button
          key={label}
          variant="ghost"
          size="icon"
          onClick={() => onReactionClick(emoji)}
          className="rounded-full backdrop-blur-xl bg-white/5 border border-white/10 hover:bg-white/10 hover:scale-110 transition-all shadow-lg hover:shadow-xl"
          title={`Add ${label} ${emoji}`}
        >
          <Icon className="w-4 h-4" />
        </Button>
      ))}
    </div>
  );
};
