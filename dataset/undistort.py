from pathlib import Path
import cv2
import numpy as np

ROOT = Path(__file__).parent.parent
RAW = ROOT / "dataset" / "raw"
OUT = ROOT / "dataset" / "undistorted"
OUT.mkdir(exist_ok=True)

params = np.load(ROOT / "calibration" / "camera_params.npz")
camera_matrix = params["camera_matrix"]
dist_coeffs = params["dist_coeffs"]
expected_size = tuple(int(v) for v in params["image_size"])

done, skipped = 0, []
for path in sorted(RAW.glob("*.jpg")):
    img = cv2.imread(str(path))
    h, w = img.shape[:2]
    if (w, h) != expected_size:
        skipped.append((path.name, (w, h)))
        continue
    fixed = cv2.undistort(img, camera_matrix, dist_coeffs)
    cv2.imwrite(str(OUT / path.name), fixed)
    done += 1

print(f"undistorted {done} images into {OUT}")
for name, size in skipped:
    print(f"  skipped {name}: size {size}, calibration was {expected_size}")