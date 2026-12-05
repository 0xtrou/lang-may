---
name: lang-may-scene-video
description: Generate cozy stylized-3D diorama scenes of a 1990s Vietnamese village for «Làng Mây» (Solo Engineer image API), then render a 10-second idle-farm animatic (walk, harvest taps with coins, choose-one-card upgrade, farm grows, sunset relight). Use for new scene art, variants or demo videos.
---

# Làng Mây scene + demo pipeline

Run from a scene folder such as `design/concept/scenes/`. Needs `SOLO_ENGINEER_API_URL` and `SOLO_ENGINEER_API_KEY`.

## 0. Rules
- Era and setting: `design/material/material-bible.md` (Vietnam 199x village). Run CH-ERA-ACCURACY on new prompts and images.
- Style prompt: `design/concept/scenes/style.txt` (diorama camera, tilt-shift, toy-like shapes, dense grass, real-time sun shadows, AO, pastel palette, plush animal residents).
- Approve one base image before generating variants.

## 1. Generate
```
python3 .claude/skills/lang-may-scene-video/scripts/gen.py gen  --style style.txt --prompt-file base.txt --out base.png --size 1536x1024
python3 .claude/skills/lang-may-scene-video/scripts/gen.py edit --style style.txt --image base.png --prompt-file withchar.txt --out withchar.png --size 1536x1024
```
Variants start with "SAME FRAME, SAME CAMERA, SAME LIGHT… ONLY CHANGE: …". Make `base` (no characters on the path), `withchar` (one character to cut as a sprite), `upgraded`, `sunset` (from `upgraded`), and `icons` (3x1 card art). Run edits in parallel, each chain in its own `( … ) > log 2>&1 &`.

## 2. Coordinates and render
`python3 .claude/skills/lang-may-scene-video/scripts/grid.py withchar.png grid.jpg --step 100`
`python3 .claude/skills/lang-may-scene-video/scripts/render.py storyboard.json --sheet contact.jpg` (`--frame 6.0` for one still).
Storyboard keys: `images`, `crop_center_y`, `focus`, `sprite{box,threshold,walk{t0,t1,from}}`, `icons`, `coins`, `tap_value`, `taps[{t,at,label}]`, `producers[{at}]`, `hud`, `cards{title,pick,items[{name,lines}]}`, `toast`, `end`.

## 3. Compress
`ffmpeg -i raw.mp4 -c:v libx264 -crf 24 -preset slow -pix_fmt yuv420p -movflags +faststart out.mp4` (about 3 MB).

The demo is an animatic from AI images, not real 3D gameplay: say so wherever it is shown.
