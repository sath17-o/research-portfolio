# Poultry infrared spectroscopy

Independent ML consultancy · College of Veterinary and Animal Sciences, Mannuthy

Built a Python classification workflow and Windows application for ATR-FTIR spectra. The audit covered 7,422 scans. On a November acquisition, V9 classified all 50 cold-slaughtered scans correctly and misclassified all 40 scientifically slaughtered scans. These 90 measurements came from 15 nominal biological groups.

Compared five classifiers across 30 historical source pairs. The three-class Ridge reference had median balanced accuracy of 0.6818 and worst-pair balanced accuracy of 0.5891. Historical sources each contained one class, limiting inference about performance on future acquisitions.

[Five-model comparison](source_stress_test.csv). The table summarizes retrospective stress tests. The unit is a source pair.
