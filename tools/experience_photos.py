# Usage: python tools/experience_photos.py images assets/img/exp <contact-sheet.jpg>
# Needs: pip install pillow pillow-heif
"""Convert experience photos to web sizes (EXIF incl. GPS stripped by re-encoding)."""
import sys, os, glob
from PIL import Image, ImageOps, ImageDraw
import pillow_heif
pillow_heif.register_heif_opener()

src_dir, out_dir, sheet_path = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out_dir, exist_ok=True)
files = [f for f in sorted(glob.glob(os.path.join(src_dir, '*')))
         if f.lower().endswith(('.jpg', '.jpeg', '.heic')) and 'headshot' not in f.lower()]
thumbs = []
for f in files:
    slug = os.path.splitext(os.path.basename(f))[0].lower().replace('alalaska', 'alaska')
    im = ImageOps.exif_transpose(Image.open(f)).convert('RGB')
    for suffix, edge, q in (('', 1400, 78), ('-sm', 640, 80)):
        c = im.copy(); c.thumbnail((edge, edge), Image.LANCZOS)
        c.save(os.path.join(out_dir, slug + suffix + '.jpg'), quality=q, optimize=True, progressive=True)
    sm = os.path.join(out_dir, slug + '-sm.jpg')
    w, h = Image.open(sm).size
    print(f"{slug:34s} {w}x{h}  sm {os.path.getsize(sm)//1024} KB  lg {os.path.getsize(os.path.join(out_dir, slug + '.jpg'))//1024} KB")
    if f.lower().endswith('.heic'):
        thumbs.append((slug, im))

W = 300; cols = 3; rows = max(1, (len(thumbs) + cols - 1) // cols)
sheet = Image.new('RGB', (cols * W, rows * (W + 20)), 'white'); d = ImageDraw.Draw(sheet)
for i, (slug, im) in enumerate(thumbs):
    im.thumbnail((W, W)); x = (i % cols) * W; y = (i // cols) * (W + 20)
    sheet.paste(im, (x + (W - im.width) // 2, y + (W - im.height) // 2)); d.text((x + 4, y + W + 4), slug, fill='black')
sheet.save(sheet_path, quality=85)
