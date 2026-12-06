# QA: struct_nhabagian_lv1

**Overall: FAIL** (FAIL > NOT ASSESSED > PASS over gated tests)

GLB: `design/assets/models/forma/struct_nhabagian_lv1_v28.glb` · report: `design/assets/models/forma/review/struct_nhabagian_lv1/r28/report.json` · measurements: `design/assets/models/forma/review/struct_nhabagian_lv1/r28/measurements.json`

| id | verdict | value | expect | deviation / reason | gate |
|---|---|---|---|---|---|
| N01-tri-floor | PASS | 6.107e+05 | [500000, ] |  | yes |
| N02-pivot | PASS | 0 | [-0.01, 0.01] |  | yes |
| N03-front-rows | PASS | 7 | [7, 8] |  | yes |
| N04-tiles-per-row | PASS | 26 | [23, 28] |  | yes |
| N05-floor-columns | PASS | 12 | [11, 13] |  | yes |
| N06-plinth-courses | PASS | 3 | [3, 3] |  | yes |
| N07-steps | PASS | 2 | [2, 2] |  | yes |
| N08-porch-depth | PASS | 1.042 | target 1.08 ± 0.108 | -3.5% | yes |
| N09-columns-at-edge | PASS | 0.0339 | [0.0, 0.05] |  | yes |
| N10-eave-past-columns | PASS | 0.06456 | [0.03, ] |  | yes |
| N11-beam-visible | PASS | 0.08132 | [0.01, ] |  | yes |
| N12-one-beam | PASS | 1 | [1, 1] |  | yes |
| N13-six-corbels | PASS | 6 | [6, 6] |  | yes |
| N14-base-height | PASS | 1.376 | target 1.5 ± 0.3 | -8.2% | yes |
| N15-base-width | PASS | 1.72 | target 1.76 ± 0.352 | -2.3% | yes |
| N16-door-recess | PASS | 0.0485 | [0.02, ] |  | yes |
| N17-gable-ratio | PASS | 0.144 | target 0.149 ± 0.0149 | -3.4% | yes |
| N20-iou | PASS | 0.825 | >= 0.8 |  | yes |
| N21-aspect | PASS | concept 0.542 model 0.623 | ± 10% | +8.1% | yes |
| N22-roof-colour | PASS | concept #C66234 model #D26033 | dE <= 12, |dL| <= 10 | dE 5.9, dL +1.4, dC +5.3, dh -2 deg (more saturated), R,G,B % [5.7, -1.6, -1.7] | yes |
| N23-plaster-colour | PASS | concept #D79E48 model #D1A44A | dE <= 12, |dL| <= 10 | dE 5.9, dL +1.1, dC -0.9, dh +6 deg (hue toward yellow/green), R,G,B % [-2.5, 4.3, 2.8] | yes |
| N24-floor-colour | PASS | concept #C16C43 model #C3653B | dE <= 12, |dL| <= 10 | dE 5.3, dL -1.3, dC +5.1, dh -1 deg (more saturated), R,G,B % [1.1, -6.3, -12.9] | yes |
| N25-door-colour | PASS | concept #805033 model #6D3A25 | dE <= 12, |dL| <= 10 | dE 9.9, dL -8.6, dC -0.2, dh -9 deg (darker, hue toward red/orange), R,G,B % [-15.1, -28.1, -26.3] | yes |
| N30-roof-fine | PASS | concept 4.15 model 4.04 (L std) | ± 25% | -2.9% | yes |
| N31-roof-coarse | FAIL | concept 2.37 model 3.00 (L std) | ± 25% | +26.6% | yes |
| N32-plaster-fine | PASS | concept 1.17 model 0.96 (L std) | ± 25% | -18.2% | yes |
| N33-plaster-coarse | PASS | concept 8.61 model 9.33 (L std) | ± 25% | +8.4% | yes |
| N34-floor-fine | PASS | concept 2.59 model 3.00 (L std) | ± 25% | +16.0% | yes |
| N35-floor-coarse | PASS | concept 5.91 model 5.97 (L std) | ± 25% | +1.0% | yes |
| N36-door-fine | PASS | concept 3.42 model 4.20 (L std) | ± 25% | +22.6% | yes |
| N37-door-coarse | FAIL | concept 3.96 model 5.56 (L std) | ± 25% | +40.5% | yes |
