// Chunky hand-drawn-feel glyphs (thick round strokes). Not emoji, not an icon font (art bible §3, §7).
import type { SVGProps } from "react";

type P = SVGProps<SVGSVGElement>;
const base = {
  viewBox: "0 0 24 24",
  fill: "none",
  stroke: "currentColor",
  strokeWidth: 3.2,
  strokeLinecap: "round" as const,
  strokeLinejoin: "round" as const,
  "aria-hidden": true,
};

export const CloseGlyph = (p: P) => (
  <svg {...base} {...p}><path d="M6.5 6.8 17.3 17.4M17.4 6.6 6.6 17.2" /></svg>
);
export const CheckGlyph = (p: P) => (
  <svg {...base} {...p}><path d="M5 12.6 10 17.2 19.2 7" /></svg>
);
export const PlusGlyph = (p: P) => (
  <svg {...base} {...p}><path d="M12 5.5v13M5.5 12h13" /></svg>
);
export const ChevronGlyph = (p: P) => (
  <svg {...base} {...p}><path d="M9 5.5 15.5 12 9 18.5" /></svg>
);
export const SearchGlyph = (p: P) => (
  <svg {...base} {...p}><circle cx="10.5" cy="10.5" r="5.5" /><path d="m15 15 4.5 4.5" /></svg>
);
/** Cloud with drops: rain warning (art bible §4: warning = mưa, never red). */
export const RainGlyph = (p: P) => (
  <svg {...base} strokeWidth={2.6} {...p}>
    <path d="M7 14.5h9.5a3.5 3.5 0 0 0 .3-7 5 5 0 0 0-9.6 1.2A2.9 2.9 0 0 0 7 14.5Z" />
    <path d="M9 18v1.5M13 18v1.5M17 18v1.5" />
  </svg>
);
/** Ripe rice ear, used for "success / reward" toasts and ranking (no five-pointed stars, AB §4). */
export const RiceGlyph = (p: P) => (
  <svg {...base} strokeWidth={2.4} {...p}>
    <path d="M6 20c3-3 4.5-7 4.5-12" />
    <path d="M10.5 8c1.8-.3 3-1.6 3.2-3.5-1.8.2-3 1.4-3.2 3.5ZM10 11.5c1.9 0 3.4-1 4-2.8-1.9 0-3.4 1-4 2.8ZM9 15c1.9.2 3.5-.6 4.3-2.3-1.9-.2-3.5.6-4.3 2.3Z" />
  </svg>
);
export const InfoGlyph = (p: P) => (
  <svg {...base} {...p}><circle cx="12" cy="12" r="8.5" strokeWidth={2.6} /><path d="M12 11v5.5M12 7.6v.1" /></svg>
);
export const SpinnerGlyph = (p: P) => (
  <svg {...base} {...p} style={{ animation: "spin 0.9s linear infinite", ...(p.style ?? {}) }}>
    <path d="M12 4a8 8 0 1 1-8 8" />
  </svg>
);
