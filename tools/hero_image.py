"""Hero background crops from the Southeast Alaska aerial photo (own photo, USFS 2023).

    python tools/hero_image.py images/plane_view_alaska_usfs.JPG assets/img

Writes hero-wide.jpg (desktop) and hero-tall.jpg (phones): cropped to exclude the wing,
strut, and window frame, graded toward the site's greens, re-encoded without EXIF/GPS.
"""
import sys
from PIL import Image, ImageEnhance, ImageOps

src, out = sys.argv[1], sys.argv[2]
im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
W, H = im.size

def grade(img):
    img = ImageEnhance.Color(img).enhance(0.82)
    img = ImageEnhance.Contrast(img).enhance(1.06)
    r, g, b = img.split()
    r = r.point(lambda v: v * 0.9)
    g = g.point(lambda v: min(255, v * 1.0))
    b = b.point(lambda v: v * 0.93)
    img = Image.merge("RGB", (r, g, b))
    return ImageEnhance.Brightness(img).enhance(0.9)

crops = {
    "hero-wide.jpg": ((0.13, 0.585, 0.84, 0.845), 2000),   # ~2:1, river bend on the right
    "hero-tall.jpg": ((0.40, 0.50, 0.86, 0.86), 1000),     # ~1:1, river centered
}
for name, ((x0, y0, x1, y1), width) in crops.items():
    c = im.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))
    c = grade(c)
    c = c.resize((width, round(c.height * width / c.width)), Image.LANCZOS)
    c.save(f"{out}/{name}", "JPEG", quality=80, optimize=True, progressive=True)  # no exif= → metadata dropped
    print(name, c.size)
