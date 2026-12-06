import { example } from "../content";
import { Preview } from "../site/Preview";
import { Button } from "@/components/ui/button";
import { Switch } from "@/components/ui/switch";
import { Progress } from "@/components/ui/progress";
import { Badge } from "@/components/ui/badge";
import { Card, CardDescription, CardTitle } from "@/components/ui/card";

export function Introduction() {
  const hud = example("block-village-hud");
  return (
    <article>
      <h1 className="doc-h1">Cozy 3D components for shadcn/ui</h1>
      <p className="doc-lead">
        Chunky, toy-like blocks with a plastic face, a solid wall and a soft shadow. They squash when pressed, bounce
        into place and come in five palettes. Twenty-nine components, from buttons to a full data table, built on Radix and Tailwind and copied into your project the shadcn way.
      </p>
      <div className="doc-hero"><Preview ex={hud} stageClassName="doc-stage--flush" /></div>

      <h2 className="doc-h2">What you get</h2>
      <div className="doc-features">
        <Card>
          <CardTitle>Blocks you can press</CardTitle>
          <CardDescription>Every control has depth. Hover lifts it, pressing sinks it into its wall with a little squash.</CardDescription>
          <div className="flex gap-3"><Button size="sm">Press me</Button><Button size="sm" variant="secondary">Me too</Button></div>
        </Card>
        <Card>
          <CardTitle>Five palettes</CardTitle>
          <CardDescription>Village, Meadow, Lotus, River and Lantern (dark). Switch with one attribute, even per section. All pass WCAG AA.</CardDescription>
          <div className="flex flex-wrap gap-2">
            {["village", "meadow", "lotus", "river", "lantern"].map((p) => (
              <span key={p} data-palette={p} className="lm-badge lm-badge--primary">{p}</span>
            ))}
          </div>
        </Card>
        <Card>
          <CardTitle>Motion with manners</CardTitle>
          <CardDescription>Springy 140–360 ms motion on every interaction, and none at all under reduced motion.</CardDescription>
          <div className="flex items-center gap-3"><Switch defaultChecked aria-label="Demo switch" /><Badge bounce>+8 XP</Badge></div>
        </Card>
        <Card>
          <CardTitle>Vietnamese-ready type</CardTitle>
          <CardDescription>Be Vietnam Pro with roomy line height for stacked marks: Ổ rơm, cối xay, giếng khơi.</CardDescription>
          <Progress value={72} tone="success" aria-label="Demo progress" />
        </Card>
      </div>

      <h2 className="doc-h2">How it is built</h2>
      <ul>
        <li><strong className="font-normal">Tokens</strong> in one JSON file become CSS variables: base sizes, depth, motion, and colour roles per palette.</li>
        <li><strong className="font-normal">Skins</strong> are plain classes (<code className="doc-inline">lm-button</code>, <code className="doc-inline">lm-card</code>) in one stylesheet, <code className="doc-inline">cozy.css</code>. Tailwind is optional.</li>
        <li><strong className="font-normal">Components</strong> are shadcn/ui components with the same API, pointed at those classes.</li>
        <li>The class names map one-to-one to <a href="#unity">Unity UI Toolkit (USS)</a>, for games that share the look.</li>
      </ul>
      <p className="doc-note mt-6">
        Made for Làng Mây, a cozy village game set in 1990s northern Vietnam. The scene and hand-drawn icons in the
        examples are the game’s own art and are not part of the installable kit.
      </p>
    </article>
  );
}
