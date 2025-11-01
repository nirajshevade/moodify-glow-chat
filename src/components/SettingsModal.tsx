import { Dialog, DialogContent, DialogHeader, DialogTitle } from "@/components/ui/dialog";
import { Switch } from "@/components/ui/switch";
import { Label } from "@/components/ui/label";
import { Separator } from "@/components/ui/separator";
import { Volume2, Moon, Palette, BarChart3 } from "lucide-react";

interface SettingsModalProps {
  open: boolean;
  onOpenChange: (open: boolean) => void;
}

export const SettingsModal = ({ open, onOpenChange }: SettingsModalProps) => {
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
              <Switch id="sound" />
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
              <Switch id="empathetic" defaultChecked />
            </div>
            <div className="flex items-center justify-between">
              <Label htmlFor="animated" className="text-sm">
                Animated reactions
              </Label>
              <Switch id="animated" defaultChecked />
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
              <Switch id="analytics" defaultChecked />
            </div>
          </div>
        </div>
      </DialogContent>
    </Dialog>
  );
};
