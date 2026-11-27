# QML-SleepNet · Minute-level sleep apnea classification

Faculty-guided research · Evaluation software

**Contribution.** Sath Sree Hari K added the final evaluation runner and its tests. The runner aligns physiology and QML predictions by record and minute, combines their logits with fixed weights (25% physiology, 75% QML), and scores the resulting predictions against the official labels.

The study used 35 PhysioNet Apnea-ECG records for development. The official evaluation set comprised 35 records and 17,248 scored minutes.

The classical benchmark achieved AUROC 0.9697 and the final QML-inclusive system achieved 0.9675.

[Model comparison](model_comparison.csv) · [Dataset summary](dataset_summary.csv)
