// Generates src/tokens/tokens.css (CSS custom properties) from src/tokens/tokens.json.
// The same JSON is what a future USS exporter reads (see README "Map sang Unity USS").
import { readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const dir = join(dirname(fileURLToPath(import.meta.url)), "..", "src", "tokens");
const tokens = JSON.parse(readFileSync(join(dir, "tokens.json"), "utf8"));
const lines = ["/* GENERATED from tokens.json by scripts/build-tokens.mjs. Do not edit. */", ":root {"];
for (const [group, entries] of Object.entries(tokens)) {
  if (group.startsWith("$")) continue;
  for (const [name, { value, note }] of Object.entries(entries)) {
    lines.push(`  --lm-${group}-${name}: ${value};${note ? ` /* ${note} */` : ""}`);
  }
}
lines.push("}", "");
writeFileSync(join(dir, "tokens.css"), lines.join("\n"));
console.log("wrote src/tokens/tokens.css");
