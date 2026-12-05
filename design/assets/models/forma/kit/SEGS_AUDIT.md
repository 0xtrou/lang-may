# segs 3 to 6 audit of kit_lib.py (D-023 resolution check, 2026-12-05)

Rule: cross-sections >= 8 sides, profiles >= 7 points, curves >= 12 segments on repeated small parts. Hits listed by function (line of first hit). "Superseded" = a later definition of the same function overrides it (Python keeps the last), so the hit is dead code.

| Function | Hit | Used now? | Verdict |
|---|---|---|---|
| `leaf_parts` (75) | bezier segs=3 per piece, 12 pieces = 36 along the blade, 6-point V profile | yes (all rice) | OK: 36 length segments; profile 6 points is a flat ribbon on purpose (round sections were rejected) |
| `_straw_strands` (522) | segs=3, 3-point blade section | yes (scarecrow, heap, eaves, skirt, grass) | FAIL for close-ups: 3-point section and 3 segments; raise to 5-point section, 8 segments |
| `kit_bong_lua_chin` (481, old def) | segs=4 | superseded by v2 (spindle grains 9 points x 8 sides, rachis 8 sides x 16 segs) | dead code, delete |
| `kit_leu_ra` (700, 6 hits) | cyl/revolve segs=6 on old versions | superseded by the v5 definition; v5 uses segs=8 posts and 8-sided battens | dead code; v5 posts segs=8 borderline (8 sides OK, no bevel) |
| `kit_bui_co` (450) | sweep segs=4, 3-point section | lv1/lv2 corner tufts (lv3 removed) | FAIL: 3-point section; replace with the `leaf_parts` blade |
| `kit_cay_la_to` (467) | segs=5 | fern/round-leaf plants (lv1, lv2) | FAIL: low; raise to 12 length segments |
| `kit_mat_nuoc` (414) | box bevel segs=3 | water/mud box (lv1, lv2, lv3) | OK (box corners only, hidden under walls) |
| `kit_nen_banh_dat` (405) | segs=4 | not placed in the rice paddies | unchecked, low priority |
| `kit_reu_tham` (437) | segs=3 | standalone moss patch, not placed | unchecked, low priority |
| `kit_bo_dat_thang` (345, 2) | segs=3 | superseded or not placed in the paddies | unchecked |
| `_spray` (209, 216) | segs=4, 5 | fern fans in lv1/lv2 | FAIL: low |
| `kit_dat_bac` (1625) | bevel segs=6 on one rim | lv2 bank | borderline: rim bevel 6 segments OK for r 0.02 |
| `kit_la_muop` (1260), `kit_qua_muop` (1273), `kit_hoa_muop` (1287) | segs=6 in old v1 definitions | superseded by v3 (leaf 48 sides, gourd 64, petals 12) | dead code, delete |

Action list: (1) delete the superseded functions to shrink kit_lib; (2) upgrade `_straw_strands`, `kit_bui_co`, `kit_cay_la_to`, `_spray` to >= 5-point sections and >= 8 segments; (3) re-run lv1/lv2/lv3 close-ups after (2). Not done in this round.
