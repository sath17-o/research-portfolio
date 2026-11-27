# BROBAR-I · Sparse-view head and hair geometry

Ongoing research in 3D vision

Can a change in 3D head or hair shape stay hidden in all four camera views? The study tested eight deformations across two hairstyles using orthographic projections. In Phase 38, none of the 32 candidate–view pairs met the coverage criterion. The test therefore stopped before rendering or collision analysis.

A follow-up local-depth test in Phase 39 evaluated the same eight candidates. None of the 32 view checks passed. Whether any candidate deformation is undetectable from all four views remains unresolved.

[Phase 38 per-view measurements](visibility.csv)

A later experiment traced 10,180 rays through two fixed configurations across four views. Every sampled ray hit its first surface at the same recorded depth in both configurations. On 2,273 rays, unchanged hair occluded a target that the head alone would have left exposed. The measurement applies to the sampled rays. Continuous visibility and optical equivalence remain open.
