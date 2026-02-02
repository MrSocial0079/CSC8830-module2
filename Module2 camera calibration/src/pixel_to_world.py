import cv2
import numpy as np

print("\n=== STEP 2: PIXEL → WORLD MEASUREMENT (MANUAL ROI) ===\n")

# ------------------------------------
# USER INPUTS
# ------------------------------------

IMAGE_PATH = "data/scene_photos/reference_object.jpg"
DISTANCE_CM = 250.0

REAL_WIDTH_CM = 27.7
REAL_HEIGHT_CM = 55.0

# ------------------------------------
# LOAD CAMERA INTRINSICS
# ------------------------------------

data = np.load("outputs/intrinsics.npz")
K = data["K"]
focal_length_px = K[0, 0]

print(f"Using focal length: {focal_length_px:.2f} pixels")

# ------------------------------------
# LOAD IMAGE
# ------------------------------------

image = cv2.imread(IMAGE_PATH)
if image is None:
    raise RuntimeError("Image not found.")

# ------------------------------------
# MANUAL ROI SELECTION
# ------------------------------------

print("\nSelect the calendar by drawing a rectangle.")
print("Press ENTER or SPACE when done, ESC to cancel.\n")

roi = cv2.selectROI("Select Object", image, showCrosshair=True)
cv2.destroyAllWindows()

x, y, w, h = roi

if w == 0 or h == 0:
    raise RuntimeError("ROI selection failed.")

print(f"Selected pixel width : {w} px")
print(f"Selected pixel height: {h} px")

# ------------------------------------
# PIXEL → WORLD CONVERSION
# ------------------------------------

estimated_width_cm = (w * DISTANCE_CM) / focal_length_px
estimated_height_cm = (h * DISTANCE_CM) / focal_length_px

# ------------------------------------
# ERROR CALCULATION
# ------------------------------------

width_error = abs(estimated_width_cm - REAL_WIDTH_CM) / REAL_WIDTH_CM * 100
height_error = abs(estimated_height_cm - REAL_HEIGHT_CM) / REAL_HEIGHT_CM * 100

# ------------------------------------
# RESULTS
# ------------------------------------

print("\n=== RESULTS ===")
print(f"Estimated width : {estimated_width_cm:.2f} cm")
print(f"Estimated height: {estimated_height_cm:.2f} cm")

print("\n=== VALIDATION ===")
print(f"Actual width  : {REAL_WIDTH_CM:.2f} cm")
print(f"Actual height : {REAL_HEIGHT_CM:.2f} cm")

print(f"\nWidth error  : {width_error:.2f} %")
print(f"Height error : {height_error:.2f} %")
