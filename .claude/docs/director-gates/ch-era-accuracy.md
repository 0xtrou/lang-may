> Gate definition. The spawning skill passes this file's path to the director agent; the AGENT reads it — the parent session should not.

# CH-ERA-ACCURACY — Cultural and Era Accuracy

Agent: `cultural-historian` | Model tier: session (inherit) | Domain: era, region, costume, architecture, objects, customs

**Trigger**:
- After `/material-bible` drafts the bible (self-consistency of the canon)
- After `/story-bible` drafts cases, cast or lore
- Before any paid or batch asset generation: `/asset-spec` prompts, and new scene prompts
  in `lang-may-scene-video` (or any image, 3D or audio prompt that depicts the setting)
- After generated images arrive, before they are used in a demo, artifact or build

**Context to pass**:
- Material bible path (`design/material/material-bible.md`) or, if absent, the setting lock
- The files under review (prompt `.txt`, image `.png`/`.jpg`, story or spec `.md`)
- Reference contact sheets used for generation, if any

**Prompt**:
> "Read the material bible first, then review each file against it. For images, look at
> costume, headwear, footwear, weapons, architecture, roofs, signage and props. For text
> and prompts, check era, place names, titles, customs and that the prompt states the era
> positively with negatives for the anachronism watchlist. List each problem as
> `file — what is wrong — what the era-correct form is — source`. Return APPROVE,
> CONCERNS [fixable problems], NOT ASSESSED [what you could not check and why], or
> REJECT [the setting itself is wrong: wrong era, wrong place or wrong culture]."

**Checklist (for `solo` mode, applied by the calling skill)**:
- [ ] Place and era match the setting lock
- [ ] No costume, weapon or building from another era unless framed as a relic
- [ ] No default to a neighbouring culture's forms
- [ ] Owner-locked rules (`owner` rows) all respected
- [ ] Generation prompts carry positive era terms and watchlist negatives
- [ ] Copyrighted references are used only as internal references

**Verdicts** (worst first): REJECT / CONCERNS / NOT ASSESSED / APPROVE

- **NOT ASSESSED** when any file in scope could not be checked: no material bible and no
  setting lock; an image that could not be opened; a domain (costume, architecture,
  objects) whose material-bible rows are all `[unsourced]`; a file type the agent cannot
  read. Name each file or domain and the reason. It outranks APPROVE (unchecked is not
  correct) and never hides a CONCERNS or REJECT found elsewhere: report the worse verdict
  plus the NOT ASSESSED list.
- An APPROVE must list every file it checked. A file missing from that list is NOT
  ASSESSED, not approved.
- In `solo` mode the calling skill applies the checklist and writes
  `CH-ERA-ACCURACY: self-checked (solo), no agent run` in its output.
