import { useEffect, useMemo, useState } from "react";
import tokens from "@/tokens/tokens.json";
import { TooltipProvider } from "@/components/ui/tooltip";
import { Toaster } from "@/components/ui/sonner";
import { Button } from "@/components/ui/button";
import { blocks, components, example, pages } from "./content";
import { ComponentPage } from "./pages/ComponentPage";
import { Introduction } from "./pages/Introduction";
import { Installation } from "./pages/Installation";
import { Palettes } from "./pages/Palettes";
import { Motion } from "./pages/Motion";
import { Tokens } from "./pages/Tokens";
import { Unity } from "./pages/Unity";
import { Preview } from "./site/Preview";
import { CloseGlyph } from "@/components/ui/glyphs";

const paletteList = Object.entries(tokens.palettes as Record<string, { label: string; colors: Record<string, string> }>);
const readHash = () => (typeof location !== "undefined" ? location.hash.replace(/^#/, "") : "") || "introduction";

function usePalette() {
  const [palette, setPalette] = useState<string>(() => {
    try { return localStorage.getItem("lm-palette") ?? "auto"; } catch { return "auto"; }
  });
  useEffect(() => {
    const root = document.documentElement;
    if (palette === "auto") root.removeAttribute("data-palette");
    else root.setAttribute("data-palette", palette);
    try { localStorage.setItem("lm-palette", palette); } catch { /* private mode */ }
  }, [palette]);
  return [palette, setPalette] as const;
}

function Logo() {
  return (
    <svg viewBox="0 0 40 40" aria-hidden>
      <path d="M6 30h28v5H6z" fill="var(--lm-surface-wall)" stroke="var(--lm-outline)" strokeWidth="2.5" strokeLinejoin="round" />
      <path d="M9 18h22v13H9z" fill="var(--lm-secondary)" stroke="var(--lm-outline)" strokeWidth="2.5" strokeLinejoin="round" />
      <path d="M3 19 20 6l17 13-2.5 3H5.5z" fill="var(--lm-primary)" stroke="var(--lm-outline)" strokeWidth="2.5" strokeLinejoin="round" />
      <path d="M9 17.5 20 9l11 8.5" fill="none" stroke="rgb(255 255 255 / .45)" strokeWidth="2" strokeLinecap="round" />
      <rect x="17" y="23" width="6" height="8" rx="1.5" fill="var(--lm-outline-soft)" stroke="var(--lm-outline)" strokeWidth="2" />
    </svg>
  );
}

export function App() {
  const [route, setRoute] = useState(readHash);
  const [palette, setPalette] = usePalette();
  const [menu, setMenu] = useState(false);

  useEffect(() => {
    const on = () => { setRoute(readHash()); setMenu(false); window.scrollTo({ top: 0 }); };
    window.addEventListener("hashchange", on);
    return () => window.removeEventListener("hashchange", on);
  }, []);

  const page = pages.find((p) => p.slug === route) ?? pages[0];
  const idx = pages.indexOf(page);
  const prev = pages[idx - 1];
  const next = pages[idx + 1];

  useEffect(() => { document.title = page.slug === "introduction" ? "Làng Mây UI" : `${page.title} · Làng Mây UI`; }, [page]);

  const content = useMemo(() => {
    const comp = components.find((c) => c.slug === page.slug);
    if (comp) return <ComponentPage key={comp.slug} doc={comp} />;
    const block = blocks.find((b) => b.slug === page.slug);
    if (block) {
      return (
        <article>
          <h1 className="doc-h1">{block.title}</h1>
          <p className="doc-lead">A game HUD over a village scene, built only from kit components and Tailwind: resource chips, a floating harvest button and a “pick one of three” level-up sheet. Tap Harvest, then pick a card.</p>
          <Preview ex={example(block.example)} stageClassName="doc-stage--flush" />
        </article>
      );
    }
    switch (page.slug) {
      case "installation": return <Installation />;
      case "palettes": return <Palettes onPick={setPalette} />;
      case "motion": return <Motion />;
      case "tokens": return <Tokens />;
      case "unity": return <Unity />;
      default: return <Introduction />;
    }
  }, [page, setPalette]);

  const groups = ["Getting started", "Components", "Blocks"] as const;

  return (
    <TooltipProvider>
      <Toaster />
      <div className="doc-shell">
        <header className="doc-header">
          <a className="doc-logo" href="#introduction"><Logo /><span>Làng Mây UI</span></a>
          <nav className="doc-header__nav" aria-label="Main">
            <a href="#installation">Docs</a>
            <a href="#button">Components</a>
            <a href="#palettes">Palettes</a>
            <a href="#village-hud">Blocks</a>
          </nav>
          <div className="doc-palette" role="group" aria-label="Palette">
            <button type="button" className="doc-palette__btn doc-palette__auto" aria-pressed={palette === "auto"} onClick={() => setPalette("auto")} title="Follow system light or dark">Auto</button>
            {paletteList.map(([key, p]) => (
              <button
                key={key}
                type="button"
                className="doc-palette__btn"
                aria-pressed={palette === key}
                aria-label={`${p.label} palette`}
                title={p.label}
                onClick={() => setPalette(key)}
                style={{ background: `linear-gradient(135deg, ${p.colors.primary} 0 50%, ${p.colors.page} 50%)` }}
              />
            ))}
          </div>
          <Button size="icon-sm" variant="outline" className="doc-menu !mb-1" aria-label={menu ? "Close menu" : "Open menu"} aria-expanded={menu} onClick={() => setMenu((m) => !m)}>
            {menu ? <CloseGlyph /> : <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round" aria-hidden><path d="M5 7h14M5 12h14M5 17h14" /></svg>}
          </Button>
        </header>

        <div className="doc-body">
          <aside className="doc-side" data-open={menu} aria-label="Documentation">
            {groups.map((g) => (
              <div key={g}>
                <h4>{g}</h4>
                {pages.filter((p) => p.group === g).map((p) => (
                  <a key={p.slug} href={`#${p.slug}`} aria-current={p.slug === page.slug ? "page" : undefined}>{p.title}</a>
                ))}
              </div>
            ))}
          </aside>
          <main className="doc-main">
            {content}
            <nav className="doc-pager" aria-label="Pager">
              {prev ? <Button asChild variant="outline" size="sm"><a href={`#${prev.slug}`}>← {prev.title}</a></Button> : <span />}
              {next ? <Button asChild variant="outline" size="sm"><a href={`#${next.slug}`}>{next.title} →</a></Button> : <span />}
            </nav>
          </main>
        </div>
      </div>
    </TooltipProvider>
  );
}
