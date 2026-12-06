# Làng Mây UI

Cozy 3D components for [shadcn/ui](https://ui.shadcn.com): chunky toy-like blocks with a plastic face, a solid wall
and a soft contact shadow. They lift on hover, squash and sink when pressed, bounce into place, and come in five
palettes. React + Radix + Tailwind CSS v4, distributed as a shadcn registry so people copy the code into their own
project.

Made for *Làng Mây*, a cozy village game set in 1990s northern Vietnam. The scene and hand-drawn icons used in the
docs examples are the game's art and are **not** part of the installable kit.

## What's here

| Path | What |
|---|---|
| `src/tokens/tokens.json` | Source of truth: base tokens (radius, border, depth, shadow, space, size, font, motion) and five palettes of colour roles. |
| `src/styles/components.css` | Component skins and motion as plain classes (`lm-button`, `lm-card`, …). Works without Tailwind. |
| `src/styles/tokens.css`, `public/r/cozy.css` | Generated. `cozy.css` = tokens + skins in one file, the thing users install. |
| `src/components/ui/` | shadcn/ui components (same APIs) pointed at the skins. Basics: Button, Input, Textarea, Label, Checkbox, Switch, Slider, Card, Tabs, Badge, Progress, Avatar, Tooltip, Dialog, Toast (sonner). Complex: Table, Data Table (TanStack Table v8: frozen columns, sticky header, sort, faceted filters, selection, paging, column choice, URL state, loading/empty/error), Sheet, Select, Dropdown Menu, Popover, Accordion, Radio Group, Toggle Group, Alert, Skeleton, Pagination, Breadcrumb, Separator. Plus `glyphs.tsx`. |
| `src/docs/` | The documentation site (shadcn-style: preview / code, install, usage, examples, API). |
| `registry.json` → `public/r/*.json` | shadcn registry, built by `shadcn build`. |
| `scripts/` | token build, WCAG contrast check, single-file build, screenshots, asset prep. |

## Develop

```bash
pnpm install                     # from the repo root (ui-kit is a pnpm workspace package)
pnpm --filter ui-kit dev         # docs site with hot reload
pnpm --filter ui-kit build       # tokens + registry + type check + static site in ui-kit/dist
pnpm --filter ui-kit build:single  # one self-contained HTML page: dist-single/lang-may-ui.html
pnpm --filter ui-kit contrast    # every palette's text pairs against WCAG AA (4.5:1)
pnpm --filter ui-kit shots [dir] # full-page screenshots at 390 and 1280 px (uses the installed Playwright)
```

## Using it in another project

Host `dist/` anywhere static (it contains the registry under `/r`). Then, in a shadcn/ui + Tailwind v4 project:

```jsonc
// components.json
{ "registries": { "@langmay": "https://<docs-host>/r/{name}.json" } }
```

```bash
npx shadcn@latest add @langmay/cozy-theme @langmay/button @langmay/card
npm install @fontsource/be-vietnam-pro
```

```css
/* globals.css, after the shadcn variables */
@import "@fontsource/be-vietnam-pro/400.css";
@import "@fontsource/be-vietnam-pro/100.css";
@import "./styles/cozy.css";
body { background: var(--lm-page); color: var(--lm-text); font-family: var(--lm-font-family); }
```

Palettes: `<html data-palette="village|meadow|lotus|river|lantern">`, or on any element to theme a section. With no
attribute the page follows the system: Village in light mode, Lantern in dark mode (also `data-theme="dark"`).

## Adding a component

1. `pnpm dlx shadcn@latest add <name>` inside `ui-kit/`, or write it by hand on Radix (`radix-ui`).
2. Swap lucide icons for `glyphs.tsx`.
3. Replace decorative Tailwind classes with an `lm-<name>` block in `components.css`, using only `--lm-*` variables.
   Raised block recipe: background `var(--lm-shadow-plastic), <face>`; box-shadow
   `rim, bevel, 0 lift 0 <wall>, 0 lift 0 border <outline>, contact`. Sunken wells use `--lm-shadow-well`.
   Animate `translate` / `scale` / `rotate`, not `transform`.
4. Add it to `registry.json` and to `src/docs/content.ts` with examples in `src/docs/examples/`.
5. `pnpm --filter ui-kit build && pnpm --filter ui-kit contrast`, then check 390 px.

## Porting to Unity UI Toolkit (USS)

No Unity code here yet. The plan the structure is built for:

- **Tokens** → generate `tokens.uss` from `tokens.json` (`:root { --lm-primary: #B04A2C; … }`). USS supports `var()`.
- **Classes** → keep the names (`.lm-button`, `.lm-button--primary`). `:hover :active :focus :disabled` exist in USS;
  `:checked` for Toggle; Radix `data-state` becomes a class set from C#.
- **Not in USS:** `box-shadow` and gradients (use 9-slice sprites captured from this site, or Painter2D), `::before`
  (child element), `color-mix()` and `filter` (pre-computed tokens), `@keyframes` (C# tweens). `transition` works;
  use `ease-out-back` for `--lm-motion-ease-bounce`. Fonts: Font Asset from the same TTFs.

## Credits

Be Vietnam Pro by the Be Vietnam Pro Project Authors, SIL Open Font License 1.1 (`src/fonts/OFL.txt`).
Built on shadcn/ui, Radix UI, Tailwind CSS and sonner (all MIT).
