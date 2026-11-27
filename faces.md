# Synthetic-face detection

First author · ICMSS 2026 · Accepted for oral presentation

Does showing a detector stronger corruptions earlier in training improve robustness? We held expected corruption exposure constant across two training policies and evaluated InceptionResNetV2 over three seeds. External tests paired 2,500 real FFHQ faces with 2,500 generated faces per source from StyleGAN2, StyleGAN3-T and Stable Diffusion v1.5.

Uniform augmentation achieved higher mean ROC-AUC in eight of nine corrupted source–condition combinations. Post-hoc macro ROC-AUC was 0.6791 for uniform augmentation and 0.6406 for the strong-to-light schedule. Detection on diffusion-generated faces remained near chance.

[External results](external_auc.csv) · [Seed-level results](seeds.csv). Run `python replay.py` from the repository root to recompute the comparison using the Python standard library.
