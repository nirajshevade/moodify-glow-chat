import { Heart, ThumbsUp, Laugh, Sparkles, Star } from "lucide-react";
import { Button } from "@/components/ui/button";

export const FloatingReactions = () => {
  const reactions = [
    { icon: Heart, label: "Love" },
    { icon: ThumbsUp, label: "Like" },
    { icon: Laugh, label: "Laugh" },
    { icon: Sparkles, label: "Sparkle" },
    { icon: Star, label: "Star" },
  ];

  return (
    <div className="absolute -top-16 left-0 right-0 flex justify-center gap-2 animate-fade-in">
      {reactions.map(({ icon: Icon, label }) => (
        <Button
          key={label}
          variant="ghost"
          size="icon"
          className="rounded-full backdrop-blur-xl bg-white/5 border border-white/10 hover:bg-white/10 hover:scale-110 transition-all shadow-lg hover:shadow-xl"
          title={label}
        >
          <Icon className="w-4 h-4" />
        </Button>
      ))}
    </div>
  );
};
