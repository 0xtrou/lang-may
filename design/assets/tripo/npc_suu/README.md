# npc_suu (ASSET-033) via Tripo (D-031)

- Tripo task `01a24920-c03c-7734-b44c-4f3bd2564feb`, HD v3.5, geometry detailed, 4K PBR, 4,855,574 triangles. Input: `design/concept/m1a/npc_suu.png` only.
- Time: submitted 02:13:32, Tripo done 02:18:17 (4 min 45 s); pipeline 64 s, re-run with framing 56 s; total about 12 min including fixing the character framing once.
- Command (current): `tripo_pipeline.py npc_suu_tripo_meshopt.glb --concept design/concept/m1a/npc_suu.png --spec review_spec.json --height 0.40 --out <dir>`. Everything else is auto: yaw −40, el 10, hw 0.30, cy 0.20. Pipeline 56 s.
- Height 0.40 model units (about 1.6 m on the house scale) is an assumption; ASSET-033 gives none. Approved by the owner with D-033.
- Review at el 10 (D-033: characters are drawn as eye-level sheets). `cmp.png`, `silhouette.png`, `report.md` are the el 10 review; `game_view_el30.png` is the game camera, for looking only.
  - IoU 0.803 PASS, aspect −7.3% PASS, size PASS, colours PASS (skin_grey is colour-only, `geometry: false`).
  - Remaining FAIL: shirt_brown proportion, centre x 0.52 vs concept 0.60. The model stands more frontal than the concept's 3/4 pose. Left as an honest FAIL; not a pipeline bug.
- Earlier runs (el 30: IoU 0.63; el 10 without the mask: 0.745) were low because the cream hat is almost the background colour, so the colour threshold dropped the hat. Since the viewer renders a flat silhouette mask beside each review shot (`*.mask.png`), the model foreground no longer depends on colour, and IoU rose to 0.803.
- Visual checklist: two crescent horns, nón lá with chin string, brown áo cánh with 4 buttons and side slits, dark rolled trousers, hooves, sickle in the right hand — all present. Skin reads slightly pink-lilac vs the concept's grey under the viewer light. Era OK.
