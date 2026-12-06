import cozyCss from "../../../public/r/cozy.css?raw";
import { CodeBlock } from "../site/CodeBlock";
import { registryBase } from "../site/registry-url";
import { REGISTRY_NAMESPACE } from "../content";

export function Installation() {
  const base = registryBase();
  return (
    <article>
      <h1 className="doc-h1">Installation</h1>
      <p className="doc-lead">Works in any React project set up for shadcn/ui with Tailwind CSS v4 (Vite, Next.js, Remix…).</p>

      <h2 className="doc-h2">1. Set up shadcn/ui</h2>
      <p className="doc-p">Skip this if your project already has a <code className="doc-inline">components.json</code>.</p>
      <CodeBlock code="npx shadcn@latest init" />

      <h2 className="doc-h2">2. Add the registry</h2>
      <p className="doc-p">Tell the shadcn CLI where the cozy components live, in <code className="doc-inline">components.json</code>:</p>
      <CodeBlock title="components.json" code={`{\n  "registries": {\n    "${REGISTRY_NAMESPACE}": "${base}/{name}.json"\n  }\n}`} />

      <h2 className="doc-h2">3. Add the theme and the font</h2>
      <CodeBlock code={`npx shadcn@latest add ${REGISTRY_NAMESPACE}/cozy-theme\nnpm install @fontsource/be-vietnam-pro`} />
      <p className="doc-p mt-4">Then import both in your global stylesheet, after the shadcn variables, so the cozy palette wins:</p>
      <CodeBlock title="app/globals.css" code={`@import "tailwindcss";\n/* …shadcn variables… */\n@import "@fontsource/be-vietnam-pro/400.css";\n@import "@fontsource/be-vietnam-pro/100.css";\n@import "./styles/cozy.css";\n\nbody {\n  background: var(--lm-page);\n  color: var(--lm-text);\n  font-family: var(--lm-font-family);\n}`} />

      <h2 className="doc-h2">4. Add components</h2>
      <CodeBlock code={`npx shadcn@latest add ${REGISTRY_NAMESPACE}/button ${REGISTRY_NAMESPACE}/card ${REGISTRY_NAMESPACE}/switch`} />
      <p className="doc-p mt-4">Each component page also has a <strong className="font-normal">Manual</strong> tab with the source to copy.</p>

      <h2 className="doc-h2">Manual install</h2>
      <p className="doc-p">
        No CLI needed: copy <code className="doc-inline">cozy.css</code> below into your project, import it as in step 3,
        then copy component files from their pages. Components need <code className="doc-inline">radix-ui</code>,{" "}
        <code className="doc-inline">class-variance-authority</code>, <code className="doc-inline">clsx</code> and{" "}
        <code className="doc-inline">tailwind-merge</code> (plus <code className="doc-inline">sonner</code> for toasts).
      </p>
      <details>
        <summary className="cursor-pointer py-2">Show cozy.css ({Math.round(cozyCss.length / 1024)} KB)</summary>
        <CodeBlock title="styles/cozy.css" code={cozyCss} maxHeight={480} />
      </details>
      <p className="doc-note mt-6">
        The commands use the address of the site you are reading. If this copy of the docs is private, the CLI can’t
        reach it; use the manual route.
      </p>
    </article>
  );
}
