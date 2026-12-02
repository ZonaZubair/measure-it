from pathlib import Path
HERE = Path(__file__).parent
import glob
import cv2
import numpy as np

CORNERS_X = 10      # inner corners along the long side (11 squares across)
CORNERS_Y = 7       # inner corners along the short side (8 squares down)
SQUARE_MM = 23.9

pattern = (CORNERS_X, CORNERS_Y)
board = np.zeros((CORNERS_X * CORNERS_Y, 3), np.float32)
board[:, :2] = np.mgrid[0:CORNERS_X, 0:CORNERS_Y].T.reshape(-1, 2) * SQUARE_MM

paths = set()
for ext in ("jpg", "jpeg", "png"):
    paths.update(glob.glob(str(HERE / "images" / f"*.{ext}")))
paths = sorted(paths)

criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)
real_points, pixel_points, used_paths, skipped = [], [], [], []
image_size = None

for path in paths:
    gray = cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2GRAY)
    size = gray.shape[::-1]
    if image_size is None:
        image_size = size
    if size != image_size:
        skipped.append((path, "different resolution"))
        continue
    found, corners = cv2.findChessboardCornersSB(gray, pattern, cv2.CALIB_CB_ACCURACY)
    if not found:
        skipped.append((path, "corners not found"))
        continue
    corners = cv2.cornerSubPix(gray, corners, (11, 11), (-1, -1), criteria)
    real_points.append(board)
    pixel_points.append(corners)
    used_paths.append(path)

print(f"image size: {image_size}")
print(f"used {len(used_paths)} images, skipped {len(skipped)}")
for path, reason in skipped:
    print(f"  skipped {path}: {reason}")

if len(used_paths) < 15:
    raise SystemExit("too few usable images, check the corner counts and photo sizes")

rms, camera_matrix, dist_coeffs, rvecs, tvecs = cv2.calibrateCamera(
    real_points, pixel_points, image_size, None, None,
    flags=cv2.CALIB_FIX_K2 | cv2.CALIB_FIX_K3 | cv2.CALIB_ZERO_TANGENT_DIST,
)

per_image = []
for i, path in enumerate(used_paths):
    projected, _ = cv2.projectPoints(real_points[i], rvecs[i], tvecs[i], camera_matrix, dist_coeffs)
    seen = pixel_points[i].reshape(-1, 2)
    expected = projected.reshape(-1, 2)
    err = np.sqrt(np.mean(np.sum((seen - expected) ** 2, axis=1)))
    per_image.append(err)
    print(f"  {path}: {err:.3f} px")

print(f"reprojection error (rms): {rms:.3f} px")
print(f"mean per-image error: {np.mean(per_image):.3f} px")
print(f"worst image: {used_paths[int(np.argmax(per_image))]} ({max(per_image):.3f} px)")

np.savez(HERE / "camera_params.npz",
         camera_matrix=camera_matrix, dist_coeffs=dist_coeffs, image_size=image_size)

sample = cv2.imread(used_paths[0])
fixed = cv2.undistort(sample, camera_matrix, dist_coeffs)
cv2.imwrite(str(HERE / "undistort_check.jpg"), np.hstack([sample, fixed]))
print("saved calibration/camera_params.npz and calibration/undistort_check.jpg")
print("focal length px:", camera_matrix[0, 0], camera_matrix[1, 1])
print("distortion:", dist_coeffs.ravel())