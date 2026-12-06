# QA: struct_nhabagian_lv1

**Overall: FAIL** (FAIL > NOT ASSESSED > PASS over gated tests)

GLB: `/tmp/claude-0/s/247567129335/scratchpad/wt/design/assets/models/forma/struct_nhabagian_lv1_v26.glb` · report: `/tmp/claude-0/s/247567129335/scratchpad/wt/design/assets/models/forma/review/struct_nhabagian_lv1/r26/report.json` · measurements: `-`

| id | verdict | value | expect | deviation / reason | gate |
|---|---|---|---|---|---|
| N01-tri-floor | PASS | 5.432e+05 | [500000, ] |  | yes |
| N02-pivot | PASS | 0 | [-0.01, 0.01] |  | yes |
| N03-front-rows | FAIL | 5 | [7, 8] |  | yes |
| N04-tiles-per-row | PASS | 20 | [17, 21] |  | yes |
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
| N15-base-width | FAIL | 1.72 | target 2.2 ± 0.44 | -21.8% | yes |
| N16-door-recess | PASS | 0.0485 | [0.02, ] |  | yes |
| N17-gable-ratio | NOT ASSESSED |  |  | no --measurements file | yes |
| N20-iou | PASS | 0.828 | >= 0.8 |  | yes |
| N21-aspect | PASS | concept 0.542 model 0.628 | ± 10% | +8.6% | yes |
| N22-roof-colour | PASS | concept #C66234 model #D36034 | dE <= 12, |dL| <= 10 | dE 6.5, dL +1.7, dC +5.8, dh -2 deg (more saturated), R,G,B % [6.5, -1.5, -0.9] | yes |
| N23-plaster-colour | PASS | concept #D79E48 model #D0A44A | dE <= 12, |dL| <= 10 | dE 6.2, dL +0.9, dC -1.4, dh +7 deg (hue toward yellow/green), R,G,B % [-3.2, 4.0, 3.0] | yes |
| N24-floor-colour | PASS | concept #C16C43 model #C26339 | dE <= 12, |dL| <= 10 | dE 6.1, dL -1.7, dC +5.7, dh -1 deg (more saturated), R,G,B % [1.0, -7.8, -15.0] | yes |
| N25-door-colour | FAIL | concept #805033 model #763321 | dE <= 12, |dL| <= 10 | dE 14.1, dL -8.8, dC +7.1, dh -15 deg (darker, more saturated, hue toward red/orange), R,G,B % [-8.1, -36.3, -34.5] | yes |
| N30-roof-fine | FAIL | concept 4.15 model 2.66 (L std) | ± 25% | -36.0% | yes |
| N31-roof-coarse | FAIL | concept 2.37 model 3.08 (L std) | ± 25% | +29.6% | yes |
| N32-plaster-fine | PASS | concept 1.17 model 1.07 (L std) | ± 25% | -8.4% | yes |
| N33-plaster-coarse | PASS | concept 8.61 model 10.33 (L std) | ± 25% | +20.1% | yes |
| N34-floor-fine | PASS | concept 2.59 model 2.82 (L std) | ± 25% | +8.9% | yes |
| N35-floor-coarse | PASS | concept 5.91 model 6.47 (L std) | ± 25% | +9.3% | yes |
| N36-door-fine | FAIL | concept 3.42 model 2.16 (L std) | ± 25% | -36.8% | yes |
| N37-door-coarse | PASS | concept 3.96 model 4.67 (L std) | ± 25% | +17.9% | yes |

Not assessed (gated): N17-gable-ratio (no --measurements file)
