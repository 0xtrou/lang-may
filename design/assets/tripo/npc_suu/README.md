# npc_suu (ASSET-033) via Tripo (D-031)

- Tripo task `01a24920-c03c-7734-b44c-4f3bd2564feb`, HD v3.5, geometry detailed, 4K PBR, 4,855,574 triangles. Input: `design/concept/m1a/npc_suu.png` only.
- Time: submitted 02:13:32, Tripo done 02:18:17 (4 min 45 s); pipeline 64 s, re-run with framing 56 s; total about 12 min including fixing the character framing once.
- Command: `tripo_pipeline.py npc_suu_tripo_meshopt.glb --concept design/concept/m1a/npc_suu.png --spec review_spec.json --height 0.40 --yaw -40 --hw 0.34 --cy 0.2 --out <dir>` (height 0.40 model units is an orchestrator assumption, about 1.6 m on the house scale; ASSET-033 gives no height).
- Standard view (el 30): colours PASS (shirt dE 6.5, pants 6.3, skin 2.0, hat 7.3). IoU 0.63 FAIL, aspect −12.2% FAIL.
- INFO eye-level render (el 10, not the locked viewer): IoU 0.745, aspect −6.9% PASS. The concept is an eye-level character sheet; the locked el 30 looks down on the head.
- Why IoU is low at both: the cream hat is almost the background colour, so the foreground mask drops most of the hat on the model render (red cone in silhouette.png); horns and sickle line up. Silhouette for this asset is NOT reliable until the mask handles a light hat.
- Visual checklist: two crescent horns, nón lá with chin string, brown áo cánh with 4 buttons and side slits, dark rolled trousers, hooves, sickle in the right hand — all present. Skin reads slightly pink-lilac vs the concept's grey under the viewer light. Era OK.
