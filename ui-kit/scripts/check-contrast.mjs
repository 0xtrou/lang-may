// WCAG 2.x contrast check for every palette: text roles on the surfaces they sit on.
// Fails (exit 1) if any pair is under 4.5:1. Run: pnpm --filter ui-kit contrast
import { readFileSync } from "node:fs";
const { palettes } = JSON.parse(readFileSync(new URL("../src/tokens/tokens.json", import.meta.url)));
const lum = (hex) => {
  const c = [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255).map((x) => (x <= 0.03928 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4));
  return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
};
const ratio = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };
const pairs = [
  ["text", "page"], ["text", "surface"], ["text-muted", "surface"], ["text-muted", "page"], ["text", "surface-sunken"],
  ["primary-text", "primary"], ["secondary-text", "secondary"], ["success-text", "success"], ["reward-text", "reward"],
  ["danger-text", "danger"], ["info-text", "info"], ["accent-text", "accent"], ["danger", "surface"],
  ["text", "tint-success"], ["text", "tint-info"], ["text", "tint-danger"], ["tooltip-text", "tooltip"],
];
let bad = 0;
for (const [name, p] of Object.entries(palettes)) {
  const rows = pairs.map(([fg, bg]) => { const r = ratio(p.colors[fg], p.colors[bg]); if (r < 4.5) bad++; return `${r < 4.5 ? "FAIL" : "ok  "} ${r.toFixed(2).padStart(5)}  ${fg} on ${bg}`; });
  console.log(`\n${name}\n${rows.join("\n")}`);
}
process.exit(bad ? 1 : 0);
