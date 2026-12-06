import { useState } from "react";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Progress } from "@/components/ui/progress";
import { cn } from "@/lib/utils";
import scene from "@/assets/scene_base.webp";
import coin from "@/assets/icon_tien.png";
import grain from "@/assets/icon_exp.png";
import fields from "@/assets/icon_nhom_ruong.png";
import trees from "@/assets/icon_nhom_caycoi.png";
import tools from "@/assets/icon_nhom_maymoc.png";

const perks = [
  { icon: fields, title: "Wider paddy", text: "Rice plots yield 20% more grain." },
  { icon: trees, title: "Shady grove", text: "Banana trees grow 15% faster." },
  { icon: tools, title: "Oiled thresher", text: "Threshing takes half the time." },
];

/** A game HUD over a village scene: resource chips, a floating harvest
 *  button and a "pick one of three" level-up sheet. */
export default function VillageHud() {
  const [coins, setCoins] = useState(1250);
  const [xp, setXp] = useState(72);
  const [ready, setReady] = useState(true);
  const [picked, setPicked] = useState<string | null>(null);
  const [showPick, setShowPick] = useState(true);

  return (
    <div className="@container w-full">
    <div className="relative aspect-[3/4] w-full overflow-hidden rounded-[var(--lm-radius-lg)] border-3 border-outline @md:aspect-[4/3] @3xl:aspect-[16/10]">
      <img src={scene} alt="A cozy 3D village yard with a tiled house, bamboo and a rice field" className="absolute inset-0 h-full w-full object-cover" />

      {/* resource chips: thin HUD frame */}
      <div className="absolute left-3 top-3 flex flex-wrap gap-2">
        <div className="lm-badge lm-badge--outline gap-2 px-3 py-1 text-base" style={{ boxShadow: "0 3px 0 var(--lm-outline)" }}>
          <img src={coin} alt="" className="!h-6 !w-auto" />
          <span className="tabular-nums">{coins.toLocaleString("en")}</span>
          <span className="sr-only">coins</span>
        </div>
        <div className="lm-badge lm-badge--outline gap-2 px-3 py-1" style={{ boxShadow: "0 3px 0 var(--lm-outline)" }}>
          <img src={grain} alt="" className="!h-6 !w-auto" />
          <Badge variant="secondary" className="!shadow-none">Lv 7</Badge>
          <Progress value={xp} size="sm" className="w-20 sm:w-28" aria-label="Experience" />
        </div>
      </div>

      {/* floating harvest button above the house */}
      {ready && (
        <div className={cn("lm-motion-float absolute left-[42%] top-[22%]", showPick && "hidden @md:block")}>
          <Button
            variant="reward"
            className="lm-motion-pop rounded-full"
            onClick={() => { setReady(false); setCoins((c) => c + 120); setXp((v) => Math.min(100, v + 8)); setTimeout(() => setReady(true), 2600); }}
          >
            <img src={grain} alt="" className="!h-5 !w-auto" /> Harvest
          </Button>
        </div>
      )}
      {!ready && <span className="lm-motion-pop absolute left-[40%] top-[20%] rounded-full bg-surface px-3 py-1 text-sm" style={{ boxShadow: "0 3px 0 var(--lm-outline)" }}>+120 coins · +8 XP</span>}

      {/* level-up: pick one of three tear-off calendar sheets */}
      {showPick ? (
        <div className="absolute inset-x-0 bottom-0 grid gap-3 p-3 pt-10" style={{ background: "linear-gradient(transparent, var(--lm-overlay) 40%)" }}>
          <p className="m-0 text-center text-lg text-[var(--lm-text-inverse)] [text-shadow:0_2px_0_rgb(0_0_0/0.4)]">Level 8! Pick one</p>
          <div className="mx-auto grid w-full max-w-2xl grid-cols-3 gap-2 sm:gap-4">
            {perks.map((p, i) => (
              <button
                key={p.title}
                type="button"
                onClick={() => setPicked(p.title)}
                className={cn("lm-card lm-card--interactive lm-motion-bounce-in min-w-0 gap-1 overflow-hidden p-0 text-left", picked === p.title && "outline-3 outline-offset-2 outline-[var(--lm-reward)]")}
                style={{ animationDelay: `${i * 90}ms`, font: "inherit" }}
              >
                <span className="relative block h-5 border-b-3 border-outline sm:h-7" style={{ background: "var(--lm-primary)" }}>
                  <span className="absolute left-1/2 top-1/2 size-2.5 -translate-x-1/2 -translate-y-1/2 rounded-full border-2 border-outline bg-page" />
                </span>
                <span className="grid justify-items-center gap-1 px-2 pb-3 pt-1 sm:px-3">
                  <img src={p.icon} alt="" className="h-10 w-auto sm:h-16" />
                  <span className="text-center text-sm leading-tight sm:text-base">{p.title}</span>
                  <span className="hidden text-center text-xs text-text-muted sm:block">{p.text}</span>
                </span>
              </button>
            ))}
          </div>
          <div className="flex justify-center">
            <Button size="sm" variant="success" disabled={!picked} onClick={() => setShowPick(false)}>
              {picked ? `Take “${picked}”` : "Choose a card"}
            </Button>
          </div>
        </div>
      ) : (
        <div className="absolute bottom-3 right-3">
          <Button size="sm" variant="secondary" onClick={() => { setPicked(null); setShowPick(true); }}>Show level-up again</Button>
        </div>
      )}
    </div>
    </div>
  );
}
