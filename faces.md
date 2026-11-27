# Synthetic-face detection

*Separating Corruption Exposure from Augmentation Scheduling in Synthetic-Face Detection*  
First author · Accepted for oral presentation at ICMSS 2026

The experiment isolated the effect of augmentation order by matching expected corruption exposure across two training policies. InceptionResNetV2 was trained with three random seeds. Each external test paired 2,500 real FFHQ faces with 2,500 faces from one generator: StyleGAN2, StyleGAN3-T or Stable Diffusion v1.5.

Uniform augmentation yielded higher mean ROC-AUC in eight of nine corrupted source–condition combinations. In a post-hoc comparison, macro ROC-AUC was 0.6791 for uniform augmentation and 0.6406 for the strong-to-light schedule. Detection on Stable Diffusion v1.5 faces remained near chance.

[External results](external_auc.csv) · [Seed-level results](seeds.csv)

`python replay.py` recomputes the comparison from the committed tables using the Python standard library.
