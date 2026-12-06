import { InfoGlyph, RainGlyph, RiceGlyph } from "@/components/ui/glyphs";

// The same lm-toast skin, rendered in place (handy for screenshots and empty states).
export default function ToastStatic() {
  return (
    <div className="grid w-full max-w-sm gap-4">
      <div className="lm-toast lm-toast--success w-full">
        <span className="lm-toast__icon"><RiceGlyph style={{ color: "var(--lm-success)" }} /></span>
        <div className="grid"><span className="lm-toast__title">Rice harvested</span><span className="lm-toast__description">+120 coins, +8 XP</span></div>
      </div>
      <div className="lm-toast lm-toast--warning w-full">
        <span className="lm-toast__icon"><RainGlyph style={{ color: "var(--lm-info)" }} /></span>
        <div className="grid"><span className="lm-toast__title">Rain is coming</span><span className="lm-toast__description">Bring the drying rice in.</span></div>
      </div>
      <div className="lm-toast w-full">
        <span className="lm-toast__icon"><InfoGlyph style={{ color: "var(--lm-outline)" }} /></span>
        <div className="grid"><span className="lm-toast__title">A neighbour dropped by</span><span className="lm-toast__description">They left a basket of sweet potatoes.</span></div>
      </div>
    </div>
  );
}
