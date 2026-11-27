# CS/Non-CS classification from infrared spectra

Independent machine learning consultancy · College of Veterinary and Animal Sciences, Mannuthy

A Python workflow and Windows application classified poultry samples from ATR-FTIR spectra. The audit covered 7,422 scans. On a November acquisition spanning 15 nominal biological groups, model V9 assigned all 90 scans to the cold-slaughtered class. This classified all 50 cold-slaughtered scans correctly and missed all 40 scientifically slaughtered scans.

A retrospective comparison evaluated five classifiers across 30 historical source pairs. The three-class ridge reference achieved a median balanced accuracy of 0.6818 and a worst-pair value of 0.5891. Each historical source contained a single class, limiting conclusions about generalization to a new acquisition.

[Source-pair comparison](source_stress_test.csv)
