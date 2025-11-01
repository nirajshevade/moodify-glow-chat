export type Emotion = "happy" | "sad" | "angry" | "neutral" | "excited";

const emotionKeywords = {
  happy: [
    "happy",
    "joy",
    "glad",
    "pleased",
    "delighted",
    "wonderful",
    "great",
    "awesome",
    "amazing",
    "love",
    "excellent",
    "fantastic",
    "😊",
    "😄",
    "😃",
    "🎉",
    "❤️",
  ],
  sad: [
    "sad",
    "unhappy",
    "depressed",
    "down",
    "upset",
    "miserable",
    "disappointed",
    "lonely",
    "hurt",
    "cry",
    "tears",
    "😢",
    "😭",
    "💔",
  ],
  angry: [
    "angry",
    "mad",
    "furious",
    "annoyed",
    "irritated",
    "frustrated",
    "hate",
    "rage",
    "pissed",
    "upset",
    "😠",
    "😡",
    "💢",
  ],
  excited: [
    "excited",
    "thrilled",
    "pumped",
    "energetic",
    "hyped",
    "wow",
    "omg",
    "can't wait",
    "amazing",
    "incredible",
    "🎉",
    "🚀",
    "⚡",
    "✨",
  ],
  neutral: [],
};

export const detectEmotion = (text: string): Emotion => {
  const lowerText = text.toLowerCase();

  // Count matches for each emotion
  const scores: Record<Emotion, number> = {
    happy: 0,
    sad: 0,
    angry: 0,
    excited: 0,
    neutral: 0,
  };

  for (const [emotion, keywords] of Object.entries(emotionKeywords)) {
    if (emotion === "neutral") continue;

    for (const keyword of keywords) {
      if (lowerText.includes(keyword.toLowerCase())) {
        scores[emotion as Emotion]++;
      }
    }
  }

  // Find emotion with highest score
  const maxScore = Math.max(...Object.values(scores));

  if (maxScore === 0) return "neutral";

  const detectedEmotion = Object.entries(scores).find(
    ([_, score]) => score === maxScore
  )?.[0] as Emotion;

  return detectedEmotion || "neutral";
};
