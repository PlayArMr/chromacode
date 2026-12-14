import cv2
import numpy as np

text = input("Enter the filename to be decoded(<filename>.png). Ensure in same directory, or give absolute path:\n")

img = cv2.imread(text)  # BGR due to opencv quirks, convert to RGB
if img is None:
    raise SystemExit(f"Could not load image: {text}")
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

mask = img.max(axis=2) > 100

rows = np.where(mask.any(axis=1))[0]
cols = np.where(mask.any(axis=0))[0]
y0, y1 = rows[0], rows[-1]
x0, x1 = cols[0], cols[-1]

print(x0, y0, x1, y1)
dbg = img.copy()
cv2.rectangle(dbg, (x0, y0), (x1, y1), (255, 255, 255), 1)
cv2.imwrite("debug.png", cv2.cvtColor(dbg, cv2.COLOR_RGB2BGR))

# --- block geometry ---
sub = mask[y0:y1+1, x0:x1+1]
has_code = sub.any(axis=0).astype(int)
edges = np.diff(np.concatenate(([0], has_code, [0])))
starts = np.where(edges == 1)[0]
ends = np.where(edges == -1)[0]
print("starts:", starts)
print("ends:", ends)


# --- cell grid ---
CELL = 32
names = {
    (0, 0, 0): ".", (1, 1, 1): "W",
    (1, 0, 0): "R", (0, 1, 0): "G", (0, 0, 1): "B",
    (0, 1, 1): "C", (1, 0, 1): "M", (1, 1, 0): "Y",
}

width = x1 - x0 + 1
height = y1 - y0 + 1

ncols = width // CELL
nrows = height // CELL

print(f"Detected area: {width}x{height}")
print(f"Grid: {nrows}x{ncols}")

for r in range(nrows):
    line = ""
    for c in range(ncols):
        cy = y0 + CELL * r + CELL // 2
        cx = x0 + CELL * c + CELL // 2

        rgb = tuple(int(v > 128) for v in img[cy, cx])
        line += names[rgb] + " "

    print(line)
