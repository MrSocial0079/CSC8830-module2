import cv2
import os
import time

# Directory to save captured images
save_dir = "data/board_photos"
os.makedirs(save_dir, exist_ok=True)

# Open webcam (0 = default camera)
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    raise RuntimeError("Could not open webcam.")

print("\n=== Checkerboard Capture Mode ===")
print("Instructions:")
print(" - Hold the checkerboard in front of the camera")
print(" - Slowly tilt and rotate it")
print(" - Press 'c' to capture an image")
print(" - Press 'q' to quit\n")

img_count = 0

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame.")
        break

    # Display instructions on screen
    display = frame.copy()
    cv2.putText(
        display,
        "Press 'c' to capture | 'q' to quit",
        (20, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    cv2.imshow("Checkerboard Capture", display)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('c'):
        filename = f"checkerboard_view_{img_count:02d}.jpeg"
        filepath = os.path.join(save_dir, filename)
        cv2.imwrite(filepath, frame)
        img_count += 1
        print(f"[SAVED] {filepath}")
        time.sleep(0.5)  # small delay to avoid duplicates

    elif key == ord('q'):
        print("Exiting capture mode.")
        break

cap.release()
cv2.destroyAllWindows()

print(f"\nTotal images captured: {img_count}")