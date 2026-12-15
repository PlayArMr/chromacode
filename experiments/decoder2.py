from pathlib import Path
import cv2
import numpy as np

DEBUG_DIR = Path(__file__).resolve().parents[1] / "output" / "debug"
DEBUG_DIR.mkdir(parents=True, exist_ok=True)

path = input("Image path:\n").strip('"')
bgr = cv2.imread(path)
if bgr is None:
    raise SystemExit(f"Could not load image: {path}")

# OpenCV's HSV conversion is built for BGR input, so no RGB swap needed here
hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
h, s, v = cv2.split(hsv)

# vivid AND reasonably bright: this is what cells look like, UI text doesn't
mask = ((s > 120) & (v > 100)).astype(np.uint8) * 255

# merge neighboring cells into one blob (kernel size is a tuning knob)
kernel = np.ones((9, 9), np.uint8)
blob = cv2.dilate(mask, kernel, iterations=2)

cv2.imwrite(str(DEBUG_DIR / "sat_raw.png"), mask)
cv2.imwrite(str(DEBUG_DIR / "sat_blob.png"), blob)

# bonus: find the biggest blob and report its bounding box
contours, _ = cv2.findContours(blob, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
if not contours:
    raise SystemExit("No colorful regions found. Lower the S/V thresholds.")
biggest = max(contours, key=cv2.contourArea)
x, y, w, hgt = cv2.boundingRect(biggest)
print("biggest blob:", x, y, w, hgt)

dbg = bgr.copy()
cv2.rectangle(dbg, (x, y), (x + w, y + hgt), (255, 255, 255), 1)
cv2.imwrite(str(DEBUG_DIR / "sat_debug.png"), dbg)