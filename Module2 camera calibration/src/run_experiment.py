import cv2
import numpy as np
from pixel_to_world import infer_real_width

data = np.load("outputs/intrinsics.npz")
K = data["K"]
focal_px = K[0, 0]

image_path = "data/scene_photos/reference_object.jpg"
image = cv2.imread(image_path)

if image is None:
    raise RuntimeError("Object image not found.")

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
edges = cv2.Canny(gray, 60, 160)

contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
target = max(contours, key=cv2.contourArea)

x, y, w, h = cv2.boundingRect(target)

# Experiment parameters
measured_distance_cm = 260    # > 2 meters
ground_truth_width_cm = 20.5  # measured manually

estimated_width = infer_real_width(
    pixel_width=w,
    focal_px=focal_px,
    depth_cm=measured_distance_cm
)

percent_error = abs(estimated_width - ground_truth_width_cm) / ground_truth_width_cm * 100

with open("outputs/measurement_result.txt", "w") as f:
    f.write(f"Estimated width: {estimated_width:.2f} cm\n")
    f.write(f"Actual width: {ground_truth_width_cm:.2f} cm\n")
    f.write(f"Error: {percent_error:.2f}%\n")

print("Measurement complete.")
print("Estimated width:", estimated_width)
print("Error (%):", percent_error)