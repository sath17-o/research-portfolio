# Poultry classification from infrared spectra

Independent machine learning consultancy · College of Veterinary and Animal Sciences, Mannuthy

Can a classifier trained on historical ATR-FTIR spectra distinguish cold-slaughtered (CS) samples from Non-CS samples in a later acquisition? The audit covered 7,422 scans. The November acquisition exposed a failure in V9 and subsequently became part of V10 development.

| November acquisition | V9 correct | V10 correct |
| --- | ---: | ---: |
| Cold-slaughtered | 50 / 50 | 50 / 50 |
| Scientifically slaughtered | 0 / 40 | 40 / 40 |

V9 assigned every scan to CS. V10 used a three-class ridge model with muscle-specific spectral features. Its 90 correct predictions replay specimens used during development and final fitting. A fresh acquisition is needed to measure prospective performance.

In pooled five-fold internal evaluation, V10 achieved 91.99% accuracy, 90.86% CS sensitivity and 92.60% specificity. Performance varied across historical sources. Five classifiers were compared across 30 source pairs. For the three-class ridge reference, median balanced accuracy was 0.6818 and the worst pair reached 0.5891. Each historical source contained a single class, which limits how clearly this comparison can separate source effects from class differences.

[Evaluation repository](https://github.com/sath17-o/poultry-ftir-evaluation) · [Source-pair comparison](source_stress_test.csv)
