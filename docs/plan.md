# Plan

Object: square and shaped sticky notes (plus a diary for a few photos), about 76 mm for the square ones.
Reference object: black rectangular card, measured with my own ruler.
Why: flat, sharp edges, easy to measure by hand, and I already have them.

## Order and rough time
1. Calibration: done before this plan was committed. 25 of 29 photos used, error 5.3 px (see Objectives).
2. Measure 10+ numbered items by hand and take 70 photos from above: 1 h
3. Undistort the photos with my saved calibration: 15 min
4. Label masks in CVAT with the SAM tool, then commit the 70/20/10 split before training: 1.5 h
5. Fine-tune Mask R-CNN (torchvision) on Colab. Training runs while I write the inference script: 1 h
6. One command, image to millimetres, with "object not found" and "card not found" handled: 1 h
7. Accuracy table against the ruler, plus raw vs undistorted comparison: 1 h
8. README, Definition of Done, Loom: 1 h

## Skipping
Items 7 to 10 of the task (speed target, breaking condition, refusal threshold, decision record) unless time is left. I will list what I did not reach at the end.

## Note
I started calibration before writing this plan, so the calibration commit comes after it. The calibration error is high because my printed board has uneven squares, and I decided to move on instead of reprinting.