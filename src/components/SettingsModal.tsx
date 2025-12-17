import { Dialog, DialogContent, DialogHeader, DialogTitle } from "@/components/ui/dialog";
import { Switch } from "@/components/ui/switch";
import { Label } from "@/components/ui/label";
import { Separator } from "@/components/ui/separator";
import { Volume2, Moon, Palette, BarChart3 } from "lucide-react";
import { useState, useEffect } from "react";

interface SettingsModalProps {
  open: boolean;
  onOpenChange: (open: boolean) => void;
  settings: AppSettings;
  onSettingsChange: (settings: AppSettings) => void;
}

export interface AppSettings {
  soundEnabled: boolean;
  empatheticResponses: boolean;
  animatedReactions: boolean;
  trackAnalytics: boolean;
}

export const SettingsModal = ({ open, onOpenChange, settings, onSettingsChange }: SettingsModalProps) => {
  const [localSettings, setLocalSettings] = useState(settings);

  // Sync local settings with props when modal opens
  useEffect(() => {
    setLocalSettings(settings);
  }, [open, settings]);

  const handleSettingChange = (key: keyof AppSettings, value: boolean) => {
    const newSettings = { ...localSettings, [key]: value };
    setLocalSettings(newSettings);
    onSettingsChange(newSettings);

    // Save to localStorage
    localStorage.setItem('moodify-settings', JSON.stringify(newSettings));

    // Play sound feedback if sound is enabled
    if (key === 'soundEnabled' && value) {
      playSound('toggle');
    } else if (localSettings.soundEnabled && key !== 'soundEnabled') {
      playSound('toggle');
    }
  };

  const playSound = (type: 'toggle' | 'mood') => {
    if (!localSettings.soundEnabled && type !== 'toggle') return;
    
    // Create audio context for sound effects
    const audioContext = new (window.AudioContext || (window as any).webkitAudioContext)();
    const oscillator = audioContext.createOscillator();
    const gainNode = audioContext.createGain();

    oscillator.connect(gainNode);
    gainNode.connect(audioContext.destination);

    if (type === 'toggle') {
      oscillator.frequency.value = 800;
      gainNode.gain.setValueAtTime(0.1, audioContext.currentTime);
      gainNode.gain.exponentialRampToValueAtTime(0.01, audioContext.currentTime + 0.1);
      oscillator.start(audioContext.currentTime);
      oscillator.stop(audioContext.currentTime + 0.1);
    }
  };

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent className="backdrop-blur-xl bg-background/80 border-white/10 shadow-[0_8px_32px_rgba(0,0,0,0.3)]">
        <DialogHeader>
          <DialogTitle className="text-2xl font-bold">Settings</DialogTitle>
        </DialogHeader>

        <div className="space-y-6">
          {/* Sound Settings */}
          <div className="space-y-4">
            <div className="flex items-center gap-2">
              <Volume2 className="w-5 h-5 text-primary" />
              <h3 className="font-semibold">Sound</h3>
            </div>
            <div className="flex items-center justify-between">
              <Label htmlFor="sound" className="text-sm">
                Enable mood sound cues
              </Label>
              <Switch 
                id="sound" 
                checked={localSettings.soundEnabled}
                onCheckedChange={(checked) => handleSettingChange('soundEnabled', checked)}
              />
            </div>
          </div>

          <Separator className="bg-white/10" />

          {/* Theme Settings */}
          <div className="space-y-4">
            <div className="flex items-center gap-2">
              <Moon className="w-5 h-5 text-primary" />
              <h3 className="font-semibold">Appearance</h3>
            </div>
            <div className="flex items-center justify-between">
              <Label htmlFor="dark-mode" className="text-sm">
                Dark mode (always on)
              </Label>
              <Switch id="dark-mode" checked disabled />
            </div>
          </div>

          <Separator className="bg-white/10" />

          {/* Personality Settings */}
          <div className="space-y-4">
            <div className="flex items-center gap-2">
              <Palette className="w-5 h-5 text-primary" />
              <h3 className="font-semibold">Personality</h3>
            </div>
            <div className="flex items-center justify-between">
              <Label htmlFor="empathetic" className="text-sm">
                Empathetic responses
              </Label>
              <Switch 
                id="empathetic" 
                checked={localSettings.empatheticResponses}
                onCheckedChange={(checked) => handleSettingChange('empatheticResponses', checked)}
              />
            </div>
            <div className="flex items-center justify-between">
              <Label htmlFor="animated" className="text-sm">
                Animated reactions
              </Label>
              <Switch 
                id="animated" 
                checked={localSettings.animatedReactions}
                onCheckedChange={(checked) => handleSettingChange('animatedReactions', checked)}
              />
            </div>
          </div>

          <Separator className="bg-white/10" />

          {/* Analytics Settings */}
          <div className="space-y-4">
            <div className="flex items-center gap-2">
              <BarChart3 className="w-5 h-5 text-primary" />
              <h3 className="font-semibold">Analytics</h3>
            </div>
            <div className="flex items-center justify-between">
              <Label htmlFor="analytics" className="text-sm">
                Track mood analytics
              </Label>
              <Switch 
                id="analytics" 
                checked={localSettings.trackAnalytics}
                onCheckedChange={(checked) => handleSettingChange('trackAnalytics', checked)}
              />
            </div>
          </div>
        </div>
      </DialogContent>
    </Dialog>
  );
};
