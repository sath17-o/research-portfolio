# BROBAR-I · Sparse-view head and hair geometry

Ongoing research in 3D vision

Eight candidate deformations across two hairstyles were tested for geometric changes hidden from four orthographic views. In Phase 38, none of the 32 candidate–view pairs met the coverage criterion. The test therefore stopped before rendering or collision analysis.

A follow-up local-depth test in Phase 39 evaluated the same eight candidates. None of the 32 view checks passed. Whether any candidate deformation is undetectable from all four views remains unresolved.

[Phase 38 per-view measurements](visibility.csv)

A subsequent diagnostic tested one frozen pair with 10,180 targeted rays over four views. The two configurations had identical recorded first-hit depth on every sampled ray. On 2,273 rays, unchanged hair occluded a target that the head alone would have left exposed. The measurement applies to the sampled rays. Continuous visibility and optical equivalence remain open.
