---
name: blender-cli
description: Headless Blender on gumpbox-dev for game assets: merge Tripo rig + retarget clips into one animated GLB, strip meshopt compression, clean or re-export models, and render VFX flipbook textures. Use whenever a GLB/FBX needs reworking or a sprite sheet is needed, without the GUI.
---

# Blender headless (gumpbox-dev)

Installed 2026-11-30: `brew install --cask blender` → Blender **5.2.2 LTS**, notarized, Developer ID "Stichting Blender Foundation (68UA947AUU)". CLI: `/opt/homebrew/bin/blender`.

## Run pattern

```bash
blender -b --factory-startup -noaudio --python <script.py> -- <args...> 2>&1 | grep -E "MERGE|Error|Traceback"
```
- `-b` background, `--factory-startup` ignores user prefs; args after `--` reach the script via `sys.argv`.
- Print your own tagged lines (`MERGE …`) and grep them; Blender's stdout is noisy (token saver).
- Long renders: `run_in_background: true`, never `sleep`.

## Verified facts

- The glTF importer **reads Tripo's `EXT_meshopt_compression` GLBs** (5.2.2).
- Tripo rigged GLBs contain a stray `Icosphere` mesh: delete it.
- Tripo retarget clips are skeleton-only GLBs (armature named `Armature`, 78 nodes, one action named after the preset/prompt) with bone names matching the rig.
- Export with `export_animation_mode="NLA_TRACKS"`: each NLA track becomes a named glTF animation. Set `strip.action_slot = action.slots[0]` (Blender 5 slotted actions).

- **Tripo characters face glTF +X** (check: eye bones sit +X of `Head`; toes point +X). glTFast mirrors X, so in Unity the model faces −X: put it under a root rotated **+90° yaw** so it faces +Z. Check this from bone positions in Blender before trusting any yaw offset (earlier-prototype bug, 2026-11-30: the monk ran sideways).

## Scripts (in `tools/blender/`)

- `tools/blender/merge_anims.py <rigged.glb> <out.glb> Name=clip.glb ...` merges the rig and clips into one GLB with N named animations and no meshopt. Verified: 8 clips → 2.8 MB, 234 channels each.

## VFX

Free pipeline: render sprite sheets (smoke puff, impact flash, qi ring, leaves) with Eevee or Cycles on a transparent film, tile them into a flipbook PNG, and use them in Unity's built-in Particle System (Texture Sheet Animation). No paid assets.

Related: `unity-cli`, `tripo-studio-mcp`, memory `cost-saving-mandate.md`.
