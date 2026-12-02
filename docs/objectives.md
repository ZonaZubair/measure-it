# Objectives

## Calibration result
25 of 29 checkerboard photos used (4 had no corners found). Reprojection error 5.31 px on 3456 x 3456 images, which is about 0.15% of the image width. Only k1 is fitted (-0.103), because fitting all coefficients gave unrealistic values. The error is high because my printed board has uneven squares.

## MO-1: measurement accuracy
- What is measured: mean absolute error of width and height, in mm
- How: a script compares the system's output with my ruler measurements for each instance
- Target: 1.5 mm or less over 10 instances
- Conditions: phone camera, light surface, shot from straight above at 30 to 40 cm, card in the same plane
- Not included: the diary (it is thick), photos with the card partly hidden

## MO-2: mask quality
- What is measured: mask IoU on the test split
- How: evaluation script on the 10% test images
- Target: 0.85 or more
- Conditions: test split fixed before training
- Not included: images used for training or validation