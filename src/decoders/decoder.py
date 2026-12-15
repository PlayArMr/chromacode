from pathlib import Path
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
DEBUG_DIR = ROOT / "output" / "debug"
EXPECTED_PATH = ROOT / "data" / "samples" / "test3_expected.txt"

COLS, ROWS, CELL = 11, 11, 32   # hardcoded for the 3-block code, derive later

NAMES = {
    (0,0,0): ".", (1,1,1): "W",
    (1,0,0): "R", (0,1,0): "G", (0,0,1): "B",
    (0,1,1): "C", (1,0,1): "M", (1,1,0): "Y",
}

def find_quad(bgr):
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    _, s, v = cv2.split(hsv)
    mask = ((s > 120) & (v > 100)).astype(np.uint8) * 255
    # CLOSE fills gaps WITHOUT inflating the outline (dilate did inflate it)
    blob = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
    contours, _ = cv2.findContours(blob, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        raise SystemExit("No colorful region found")
    biggest = max(cv2.contourArea(c) for c in contours)
    keep = [c for c in contours if cv2.contourArea(c) > 0.2 * biggest]
    hull = cv2.convexHull(np.vstack(keep))
    peri = cv2.arcLength(hull, True)
    peri = cv2.arcLength(hull, True)
    for f in (0.02, 0.03, 0.04, 0.05):          # widen until we get 4 corners
        quad = cv2.approxPolyDP(hull, f * peri, True)
        if len(quad) == 4:
            return order_corners(quad.reshape(4, 2).astype(np.float32))
    raise SystemExit(f"Couldn't reduce outline to 4 corners (got {len(quad)})")

def order_corners(p):
    # TL has smallest x+y, BR largest; TR has smallest y-x, BL largest
    s, d = p.sum(axis=1), np.diff(p, axis=1).ravel()
    return np.array([p[s.argmin()], p[d.argmin()], p[s.argmax()], p[d.argmax()]],
                    dtype=np.float32)

def extend_down(quad, frac=0.15):
    print("before extend:\n", quad)
    tl, tr, br, bl = quad                # order_corners gives TL, TR, BR, BL
    bl2 = bl + (bl - tl) * frac          # slide BL further along the left edge
    br2 = br + (br - tr) * frac          # slide BR further along the right edge
    return np.array([tl, tr, br2, bl2], dtype=np.float32)

def warp(rgb, quad):
    W, H = COLS * CELL, ROWS * CELL
    dst = np.array([[0,0],[W-1,0],[W-1,H-1],[0,H-1]], dtype=np.float32)
    M = cv2.getPerspectiveTransform(quad, dst)
    return cv2.warpPerspective(rgb, M, (W, H))

def sample_grid(rgb):
    half = int(CELL * 0.2)
    rows = []
    for r in range(ROWS):
        line = ""
        for c in range(COLS):
            cy, cx = int(CELL * (r + 0.5)), int(CELL * (c + 0.5))
            patch = rgb[cy-half:cy+half+1, cx-half:cx+half+1].reshape(-1, 3)
            med = np.median(patch, axis=0)
            line += NAMES[tuple(int(x > 128) for x in med)] + " "
        rows.append(line)
    return rows

def compare(got, expected):
    total = wrong = 0
    for r, (g, e) in enumerate(zip(got, expected)):
        for c, (gc, ec) in enumerate(zip(g.split(), e.split())):
            if ec == ".":                # gutters are structure, not data
                continue
            total += 1
            if gc != ec:
                wrong += 1
                print(f"row {r} col {c}: got {gc}, expected {ec}")
    print(f"{total - wrong}/{total} cells correct")

path = input("Image path:\n").strip('"')
bgr = cv2.imread(path)
if bgr is None:
    raise SystemExit(f"Could not load image: {path}")

quad = extend_down(find_quad(bgr), frac=0.15)
print("after extend:\n", quad)

rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
flat = warp(rgb, quad)
DEBUG_DIR.mkdir(parents=True, exist_ok=True)
cv2.imwrite(str(DEBUG_DIR / "warped.png"), cv2.cvtColor(flat, cv2.COLOR_RGB2BGR))

got = sample_grid(flat)
for line in got:
    print(line)

with open(EXPECTED_PATH) as f:
    expected = [ln.rstrip("\n") for ln in f if ln.strip()]

compare(got, expected)