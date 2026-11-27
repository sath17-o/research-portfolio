# GraphMS-Net · MRI lesion segmentation

Faculty-guided research · Segmentation evaluation

**Contribution.** Sath Sree Hari K added precision and lesion-level F1 calculations to the cohort evaluation notebook and contributed multi-case visualizations of segmentation and boundary errors. [Metric implementation](https://github.com/sath17-o/GraphMS-Net/commit/d8b1aaf76b756f92bd21da23ba18b885e7a1d884) · [Visualization changes](https://github.com/sath17-o/GraphMS-Net/commit/2a44d3add19ed596f96ebd967680a8ceba35a694)

GraphMS-Net segments multiple sclerosis lesions from multimodal MRI. The repository includes the patient-level inference entry point, a worked example, and frozen development evaluation records.

Five-fold development cross-validation on 93 scans from 53 patients yielded a mean fold Dice score of 0.748. A separate single-case replay reproduced the stored mask exactly. Independent external validation remains pending.

[Repository](https://github.com/sath17-o/GraphMS-Net) · [Evaluator walkthrough](https://github.com/sath17-o/GraphMS-Net/blob/main/docs/EVALUATOR_RUN.md) · [Verification records](https://github.com/sath17-o/GraphMS-Net/tree/main/evidence/acceptance)
