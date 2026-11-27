# Synthetic-face detection

*Separating Corruption Exposure from Augmentation Scheduling in Synthetic-Face Detection*  
First author · Accepted for oral presentation at ICMSS 2026

The experiment isolated the effect of augmentation order by matching expected corruption exposure across two training policies. InceptionResNetV2 was trained with three random seeds. Each external test paired 2,500 real FFHQ faces with 2,500 faces from one generator: StyleGAN2, StyleGAN3-T or Stable Diffusion v1.5.

Uniform augmentation yielded higher mean ROC-AUC in eight of nine corrupted source–condition combinations. In a post-hoc comparison, macro ROC-AUC was 0.6791 for uniform augmentation and 0.6406 for the strong-to-light schedule. Detection on Stable Diffusion v1.5 faces remained near chance.

The table reports mean ROC-AUC across Gaussian noise, JPEG compression, and motion blur, averaged over three training seeds.

| Generator | Strong-to-light | Uniform |
| --- | ---: | ---: |
| StyleGAN2 | 0.8426 | 0.8868 |
| StyleGAN3-T | 0.6331 | 0.6416 |
| Stable Diffusion v1.5 | 0.4462 | 0.5088 |

## Reproduce the comparison

[Run the score-level analysis in Colab](https://colab.research.google.com/github/sath17-o/research-portfolio/blob/main/paper/score_replay.ipynb) · [Scoring code](paper/recompute_auc.py) · [External results](external_auc.csv) · [Seed-level results](seeds.csv)

From the repository root, run `python paper/recompute_auc.py` to recompute ROC-AUC from 180,000 archived fake-class probabilities. Each of six trained models scored 2,500 faces from each of four source banks under three corruptions. The same real-face bank serves all three generator comparisons within each model and corruption. The calculation gives ties half credit and checks its results against the archived condition and seed tables.

Each score column is independently sorted. Row numbers indicate rank within a column and cannot be used to pair images across models. The public analysis runs on these scores. The trained checkpoint is restricted.

## Uncertainty by test condition

![Figure 2. Uniform minus scheduled ROC-AUC for three generators under four conditions. Positive values favor uniform augmentation; horizontal bars show conditional 95% bootstrap intervals.](paper/Figure2_Stable_Diffusion_v1.5.png)

Figure 2 shows the difference in ROC-AUC between uniform and scheduled augmentation for three generators under four conditions each. Horizontal bars show conditional paired-image bootstrap 95% intervals. For StyleGAN2 with motion blur, the difference was +0.0899 (95% interval +0.0830 to +0.0971). For StyleGAN3-T with JPEG compression, it was −0.0066 (−0.0128 to −0.0006). The intervals quantify image-sampling uncertainty conditional on the trained models.

With NumPy and Matplotlib installed, run `python paper/generate_figure2.py` from the repository root to render the archived estimates as PNG and PDF. [Figure data](paper/figure2_data.csv) · [Plotting code](paper/generate_figure2.py)

## Reference checkpoint

The uniform-augmentation model trained with seed 42 uses an InceptionResNetV2 backbone. Its frozen registry specifies direct RGB resizing to 224 × 224 and division by 255. The two output columns are ordered `fake`, `real`. The original validation set yielded a fake-class decision threshold of 0.4759406745 using Youden’s J. ROC-AUC uses the continuous score before thresholding.

| Artifact | Recorded value |
| --- | --- |
| Model identifier | `UA_seed42` |
| Checkpoint format | Keras archive |
| SHA-256 of the archived `model.weights.h5` member | `cc8edfe24513e93690f89d55c8e7dcb58a81a02f20870328ceea5abf216e9563` |
