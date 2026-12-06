# T1: Tripo image_to_model (D-030)

- Tripo task `01a2490a-34bb-7a6a-9505-107fe416366e`, HD v3.5-20261108, geometry detailed, texture 4K PBR, 4,997,972 triangles. Input: the concept image only.
- Generation 6 min 14 s. Fix and review about 30 min the first time, including writing the two scripts; later models reuse them.
- Rebuild the reviewed GLB:
  1. `node kit/tripo_unmeshopt.mjs struct_nhabagian_lv1_tripo_t1_meshopt.glb t1.glb`
  2. `python3 scripts/tripo_grade.py tex0.png tex0_graded.jpg` (tex0 = base colour extracted from t1.glb)
  3. `python3 -I scripts/tripo_fix.py t1.glb t1_fix2.glb --yaw -27 --long 2.589 --color tex0_graded.jpg`
- Fixes: vertex normals recomputed (1.17M faces had flipped normals, shown as lavender patches under the hemisphere light); yaw −27° so the locked viewer (az 45) shows the concept angle; uniform scale to the Forma house length 2.589; pivot at the bottom centre.
- Review (render hw 1.75, cy 0.45): IoU 0.876 PASS; aspect +11.2% FAIL (el exception, Forma r27 is +6.6..8.6%); roof, plaster and floor colour PASS; floor texture PASS. Plaster too smooth (fine −53%, coarse −47%), roof fine −31% / coarse +41%. Door rows use the pixel boxes measured on the Forma render, so they do not sit on the Tripo doors: door numbers here are NOT ASSESSED in practice.
- qa_asset node-name tests (N03–N16) cannot run: Tripo gives one mesh with no part names.
