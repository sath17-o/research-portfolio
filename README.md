# Sath Sree Hari K

B.Tech. in Computer Science and Engineering · Vidya Academy of Science and Technology · Expected 2027

## Conference paper

**[Separating Corruption Exposure from Augmentation Scheduling in Synthetic-Face Detection](faces.md)**  
First author · Accepted for oral presentation at ICMSS 2026

Does a face detector benefit from seeing the strongest image distortions early in training? The study compared two schedules with the same expected exposure to distortion. Uniform augmentation gave higher ROC-AUC in eight of nine tests on distorted images. Detection on Stable Diffusion v1.5 faces remained near chance.

| Generator | Strong-to-light ROC-AUC | Uniform ROC-AUC |
| --- | ---: | ---: |
| StyleGAN2 | 0.8426 | 0.8868 |
| StyleGAN3-T | 0.6331 | 0.6416 |
| Stable Diffusion v1.5 | 0.4462 | 0.5088 |

Values are means across three distortion conditions and three training seeds.

[Reproduce the result in Colab](https://colab.research.google.com/github/sath17-o/research-portfolio/blob/main/paper/score_replay.ipynb) · [Figure 2 and source data](faces.md#uncertainty-by-test-condition)

## Research and software

- **[GraphMS-Net](graphms.md)** · Lesion-level evaluation and MRI error maps across 93 scans from 53 patients.
- **[Poultry spectroscopy](https://github.com/sath17-o/poultry-ftir-evaluation)** · A new acquisition exposed a failure in V9. The V10 study tracks how the same specimens entered model development.
- **[CRCSV](https://github.com/sath17-o/CRCSV)** · Fault detection and localization in a 96-sensor electronic nose. Low-severity intermittent dropout was the hardest condition to detect.
- **[BROBAR-I](brobar.md)** · Two head and hair deformations preserved the sampled frontal observations. Both failed the strand-contact test.
- **[IMMUNE](https://github.com/sath17-o/IMMUNE)** · Database recovery after a lost tool response, with a separate executable experiment on recovery under deadlines.
- **[QML-SleepNet](qml.md)** · Evaluation software for a classical ECG model and a quantum-inclusive model across 17,248 scored minutes.
- **[Shravya](shravya.md)** · A teacher reviews Malayalam lesson transcripts before students receive revision materials. Team jaiRAM, INCLUCODE 2026 finalist.
