# QA: struct_nhabagian_lv1

**Overall: FAIL** (FAIL > NOT ASSESSED > PASS over gated tests)

GLB: `design/assets/models/forma/struct_nhabagian_lv1_v27.glb` · report: `design/assets/models/forma/review/struct_nhabagian_lv1/r27/report.json` · measurements: `design/assets/models/forma/review/struct_nhabagian_lv1/r27/measurements.json`

| id | verdict | value | expect | deviation / reason | gate |
|---|---|---|---|---|---|
| N01-tri-floor | PASS | 7.374e+05 | [500000, ] |  | yes |
| N02-pivot | PASS | 0 | [-0.01, 0.01] |  | yes |
| N03-front-rows | PASS | 7 | [7, 8] |  | yes |
| N04-tiles-per-row | PASS | 20 | [17, 21] |  | yes |
| N05-floor-columns | PASS | 12 | [11, 13] |  | yes |
| N06-plinth-courses | PASS | 3 | [3, 3] |  | yes |
| N07-steps | PASS | 2 | [2, 2] |  | yes |
| N08-porch-depth | PASS | 1.042 | target 1.08 ± 0.108 | -3.5% | yes |
| N09-columns-at-edge | PASS | 0.0339 | [0.0, 0.05] |  | yes |
| N10-eave-past-columns | PASS | 0.06475 | [0.03, ] |  | yes |
| N11-beam-visible | PASS | 0.08098 | [0.01, ] |  | yes |
| N12-one-beam | PASS | 1 | [1, 1] |  | yes |
| N13-six-corbels | PASS | 6 | [6, 6] |  | yes |
| N14-base-height | PASS | 1.376 | target 1.5 ± 0.3 | -8.2% | yes |
| N15-base-width | PASS | 1.72 | target 1.76 ± 0.352 | -2.3% | yes |
| N16-door-recess | PASS | 0.0485 | [0.02, ] |  | yes |
| N17-gable-ratio | PASS | 0.14 | target 0.149 ± 0.0149 | -6.0% | yes |
| N20-iou | PASS | 0.819 | >= 0.8 |  | yes |
| N21-aspect | PASS | concept 0.542 model 0.620 | ± 10% | +7.8% | yes |
| N22-roof-colour | PASS | concept #C66234 model #D05F33 | dE <= 12, |dL| <= 10 | dE 5.8, dL +1.0, dC +5.1, dh -2 deg (more saturated), R,G,B % [5.1, -2.9, -2.2] | yes |
| N23-plaster-colour | PASS | concept #D79E48 model #D1A44A | dE <= 12, |dL| <= 10 | dE 6.0, dL +1.0, dC -1.1, dh +6 deg (hue toward yellow/green), R,G,B % [-2.8, 4.0, 2.7] | yes |
| N24-floor-colour | PASS | concept #C16C43 model #C3653B | dE <= 12, |dL| <= 10 | dE 5.3, dL -1.3, dC +5.1, dh -1 deg (more saturated), R,G,B % [1.1, -6.3, -12.9] | yes |
| N25-door-colour | PASS | concept #805033 model #6C3925 | dE <= 12, |dL| <= 10 | dE 10.0, dL -8.8, dC +0.0, dh -9 deg (darker, hue toward red/orange), R,G,B % [-15.2, -28.6, -27.3] | yes |
| N30-roof-fine | PASS | concept 4.15 model 3.52 (L std) | ± 25% | -15.3% | yes |
| N31-roof-coarse | FAIL | concept 2.37 model 3.99 (L std) | ± 25% | +68.4% | yes |
| N32-plaster-fine | PASS | concept 1.17 model 1.03 (L std) | ± 25% | -12.2% | yes |
| N33-plaster-coarse | PASS | concept 8.61 model 9.42 (L std) | ± 25% | +9.4% | yes |
| N34-floor-fine | PASS | concept 2.59 model 2.96 (L std) | ± 25% | +14.4% | yes |
| N35-floor-coarse | PASS | concept 5.91 model 5.87 (L std) | ± 25% | -0.8% | yes |
| N36-door-fine | FAIL | concept 3.42 model 4.31 (L std) | ± 25% | +26.0% | yes |
| N37-door-coarse | FAIL | concept 3.96 model 5.59 (L std) | ± 25% | +41.3% | yes |
