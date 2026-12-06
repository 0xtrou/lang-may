# QA: struct_nhabagian_lv1

**Overall: FAIL** (FAIL > NOT ASSESSED > PASS over gated tests)

GLB: `design/assets/models/forma/struct_nhabagian_lv1_v26.glb` · report: `design/assets/models/forma/review/struct_nhabagian_lv1/r26/report.json` · measurements: `design/assets/models/forma/review/struct_nhabagian_lv1/r26/measurements.json`

| id | verdict | value | expect | deviation / reason | gate |
|---|---|---|---|---|---|
| N01-tri-floor | PASS | 6.381e+05 | [500000, ] |  | yes |
| N02-pivot | PASS | 0 | [-0.01, 0.01] |  | yes |
| N03-front-rows | FAIL | 6 | [7, 8] |  | yes |
| N04-tiles-per-row | PASS | 19.5 | [17, 21] |  | yes |
| N05-floor-columns | PASS | 12 | [11, 13] |  | yes |
| N06-plinth-courses | PASS | 3 | [3, 3] |  | yes |
| N07-steps | PASS | 2 | [2, 2] |  | yes |
| N08-porch-depth | PASS | 1.042 | target 1.08 ± 0.108 | -3.5% | yes |
| N09-columns-at-edge | PASS | 0.0339 | [0.0, 0.05] |  | yes |
| N10-eave-past-columns | PASS | 0.0639 | [0.03, ] |  | yes |
| N11-beam-visible | PASS | 0.08289 | [0.01, ] |  | yes |
| N12-one-beam | PASS | 1 | [1, 1] |  | yes |
| N13-six-corbels | PASS | 6 | [6, 6] |  | yes |
| N14-base-height | PASS | 1.376 | target 1.5 ± 0.3 | -8.2% | yes |
| N15-base-width | PASS | 1.72 | target 1.76 ± 0.352 | -2.3% | yes |
| N16-door-recess | PASS | 0.0485 | [0.02, ] |  | yes |
| N17-gable-ratio | PASS | 0.145 | target 0.149 ± 0.0149 | -2.7% | yes |
| N20-iou | PASS | 0.828 | >= 0.8 |  | yes |
| N21-aspect | PASS | concept 0.542 model 0.628 | ± 10% | +8.6% | yes |
| N22-roof-colour | PASS | concept #C66234 model #D56134 | dE <= 12, |dL| <= 10 | dE 6.8, dL +2.2, dC +6.0, dh -2 deg (more saturated), R,G,B % [7.3, -0.2, 0.0] | yes |
| N23-plaster-colour | PASS | concept #D79E48 model #D0A44A | dE <= 12, |dL| <= 10 | dE 6.2, dL +0.8, dC -1.4, dh +7 deg (hue toward yellow/green), R,G,B % [-3.3, 3.8, 2.9] | yes |
| N24-floor-colour | PASS | concept #C16C43 model #C4653A | dE <= 12, |dL| <= 10 | dE 6.1, dL -1.1, dC +5.9, dh -1 deg (more saturated), R,G,B % [1.9, -6.3, -13.6] | yes |
| N25-door-colour | PASS | concept #805033 model #723A24 | dE <= 12, |dL| <= 10 | dE 9.7, dL -7.7, dC +3.0, dh -9 deg (darker, hue toward red/orange), R,G,B % [-10.6, -27.6, -29.2] | yes |
| N30-roof-fine | FAIL | concept 4.15 model 2.58 (L std) | ± 25% | -37.8% | yes |
| N31-roof-coarse | PASS | concept 2.37 model 2.91 (L std) | ± 25% | +22.5% | yes |
| N32-plaster-fine | PASS | concept 1.17 model 1.07 (L std) | ± 25% | -8.4% | yes |
| N33-plaster-coarse | PASS | concept 8.61 model 10.34 (L std) | ± 25% | +20.1% | yes |
| N34-floor-fine | PASS | concept 2.59 model 2.77 (L std) | ± 25% | +7.1% | yes |
| N35-floor-coarse | PASS | concept 5.91 model 5.85 (L std) | ± 25% | -1.1% | yes |
| N36-door-fine | PASS | concept 3.42 model 3.43 (L std) | ± 25% | +0.1% | yes |
| N37-door-coarse | FAIL | concept 3.96 model 6.92 (L std) | ± 25% | +74.7% | yes |
