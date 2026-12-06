# Interactive model viewer (artifact)

`index.html` is the source of the claude.ai artifact "Làng Mây model viewer" (owner-only until shared).
- Tabs: nhà ba gian lv1, Sửu (NPC), Sửu in front of the house at true scale (`#nha`, `#suu`, `#san`).
- Views: game 45°/30°, eye level, front, top; review light or evening; auto-rotate, flat lens (ortho), wireframe.
- Models are artifact assets (`/_blob/<id>`), made with `tripo-asset-pipeline/scripts/web_preview.py` from each `graded.glb`:
  nhà 4,997,972 → 378,529 triangles (11.7 MB), Sửu 4,855,574 → 332,181 (10.1 MB), base colour JPEG 2048.
- Preview only: not the runtime mesh (ADR-0003), not reviewed. To add a model: build its preview, `upload_asset` it,
  add an entry to `MODELS` with the new `/_blob/` url, republish.
