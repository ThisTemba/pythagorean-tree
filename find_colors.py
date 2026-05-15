import cv2
import numpy as np

img = cv2.imread("pythagorean-tree.jpg")
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
pixels = img_rgb.reshape(-1, 3)

# Drop near-black background and the small white status-bar text
brightness = pixels.sum(axis=1)
mask = (brightness > 60) & (brightness < 700)
fg = pixels[mask].astype(np.float32)
print(f"Foreground pixels: {len(fg)}")

# K-means clustering for k = 10..30, pick where adding clusters stops helping much
criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 1.0)

for k in [10, 15, 20, 25, 30]:
    compactness, labels, centers = cv2.kmeans(
        fg, k, None, criteria, 5, cv2.KMEANS_PP_CENTERS
    )
    print(f"k={k:2d}  compactness={compactness/1e6:.1f}M  avg dist={np.sqrt(compactness/len(fg)):.1f}")

# Settle on k=20 as a balanced palette
k = 20
compactness, labels, centers = cv2.kmeans(
    fg, k, None, criteria, 10, cv2.KMEANS_PP_CENTERS
)
centers = centers.astype(int)
counts = np.bincount(labels.flatten(), minlength=k)

# Sort by hue, then by value (brightness) within same hue
centers_bgr = centers[:, [2, 1, 0]].astype(np.uint8).reshape(-1, 1, 3)
hsv = cv2.cvtColor(centers_bgr, cv2.COLOR_BGR2HSV).reshape(-1, 3)
order = np.lexsort((hsv[:, 2], hsv[:, 0]))

print(f"\n=== Palette (k={k}), sorted by hue then brightness ===")
print(f"{'#':<3} {'RGB':<18} {'Hex':<10} {'H':>4} {'S':>4} {'V':>4} {'%':>6}")
for i, idx in enumerate(order, 1):
    r, g, b = centers[idx]
    h, s, v = hsv[idx]
    pct = 100 * counts[idx] / len(fg)
    print(f"{i:<3} ({r:3d},{g:3d},{b:3d})    #{r:02x}{g:02x}{b:02x}    {h:>4} {s:>4} {v:>4}  {pct:>5.2f}%")

# Save palette visualization
swatch_h, swatch_w = 80, 160
palette_img = np.zeros((swatch_h, swatch_w * k, 3), dtype=np.uint8)
for i, idx in enumerate(order):
    r, g, b = centers[idx]
    palette_img[:, i * swatch_w:(i + 1) * swatch_w] = [b, g, r]
cv2.imwrite("palette.png", palette_img)
print("\nSaved palette.png")
