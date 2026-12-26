"""Génère app-icon.png (1024x1024) : bobine de film orange, simple et lisible."""
from PIL import Image, ImageDraw
import math

S = 1024
ORANGE = (255, 112, 67, 255)
CREAM = (255, 248, 231, 255)
DARK = (43, 43, 43, 255)

img = Image.new("RGBA", (S, S), CREAM)
d = ImageDraw.Draw(img)

# Fond arrondi orange
d.rounded_rectangle([32, 32, S - 32, S - 32], radius=180, fill=ORANGE)

# Gros cercle clair (bobine de film)
cx, cy, r = S // 2, S // 2, 300
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=CREAM)

# Trous de la bobine
hole_r = 52
orbit = 185
for i in range(6):
    a = math.pi * 2 * i / 6
    hx, hy = cx + orbit * math.cos(a), cy + orbit * math.sin(a)
    d.ellipse([hx - hole_r, hy - hole_r, hx + hole_r, hy + hole_r], fill=ORANGE)

# Trou central
d.ellipse([cx - 40, cy - 40, cx + 40, cy + 40], fill=DARK)

img.save("app-icon.png")
print("app-icon.png généré")
