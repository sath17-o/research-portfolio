# BROBAR-I · Sparse-view head and hair geometry

Can two head and hair configurations agree in frontal views yet differ at the rear? BROBAR-I tests candidate deformations against two constraints: what the cameras can observe and whether the moving strands intersect under the assumed contact model.

## Joint reconstruction prototype

A four-view RGB prototype estimates scalp geometry and hair guides together. A local end-to-end run compared six methods with one seed and four scenes per test split. On the joint holdout, mean hair-guide point error was 0.134 scalp diagonals for the learned transport model and 0.078 for the training-set mean. This small run verifies that training and evaluation execute. The planned multi-seed comparison requires a larger experiment.

## Deformation and contact

In Phase 43, neither of the two tested trajectories changed the recorded frontal depth, first-hit identity or hit status on any of 512 sampled frontal rays. Both changed rear depth. Both also introduced a collision between a previously separated pair of hair segments under the uniform-radius capsule model.

| Measurement | Original trajectory | Corrected trajectory |
| --- | ---: | ---: |
| Scalp displacement, as a percentage of the scalp diagonal | 0.527% | 0.247% |
| Frontal rays with a recorded change | 0 / 512 | 0 / 512 |
| Rear rays with a depth change | 57 / 128 | 50 / 128 |

The corrected trajectory fell below the study’s 0.5% displacement threshold. Contact testing stopped at the first new collision in each trajectory. The counts therefore establish grounds for rejecting both candidates, while leaving the overall collision rate undetermined.

## Viewpoint selection

In a separate experiment with nine procedural hypotheses, the selection rule chose the same rear viewpoint in all 144 trials. A fixed rear view resolved the tested property equally well. This experiment leaves the benefit of adaptive viewpoint selection open.

## Earlier visibility tests

The [Phase 38 measurements](visibility.csv) cover eight deformations across two hairstyles and four orthographic views. None of the 32 candidate–view pairs passed the coverage criterion. A later ray test found 2,273 sampled rays on which unchanged hair hid a target that the head alone would have left exposed.
