"""Web images for the pre-master's project pages (posters, maps, figures, card thumbnails).

    1. Export the posters/map (PowerPoint, Windows) into projects/_src/ (git-ignored):
       powershell -File tools/export_slide.ps1 -File "projects/QM Poster.pptx" -Slide 1 -Out projects/_src/uhi-poster -NoPdf
       powershell -File tools/export_slide.ps1 -File projects/kiefer_background_projects_presentation.pptx -Slide 7 `
           -Out projects/_src/squirrel-poster -NoPdf -Hide "Google Shape;187;p31,Google Shape;188;p31"   # photo isn't mine
    2. python tools/project_images.py              (or: ... project_images.py schematics  for the client-work thumbnails only)

Figures are pulled straight out of the background deck by slide + shape id (python-pptx).
Every output is re-encoded, so no metadata is carried over. Card thumbnails: 1200x750 (16:10).
Client-work thumbnails contain nothing from the client studies: the wetland card uses screenshots from the
owner's own (non-work) Earth Engine tool, the stream card a public-domain USGS figure, the parcel card a
public county parcel viewer. The noise-drawn schematics below are kept as fallbacks.
"""
import io
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageOps
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / "projects"
SRC = P / "_src"
DECK = P / "kiefer_background_projects_presentation.pptx"
THUMB = (1200, 750)


def deck_image(slide, shape_id):
    def walk(shapes):
        for sh in shapes:
            if sh.shape_type == MSO_SHAPE_TYPE.GROUP:
                yield from walk(sh.shapes)
            else:
                yield sh
    for sh in walk(DECK_PRS.slides[slide - 1].shapes):
        if sh.shape_id == shape_id:
            return Image.open(io.BytesIO(sh.image.blob)).convert("RGB")
    raise KeyError(f"slide {slide} shape {shape_id}")


def save(im, path, width=None, q=84):
    im = im.convert("RGB")
    if width and im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix == ".png":
        im.save(path, optimize=True)
    else:
        im.save(path, quality=q, optimize=True, progressive=True)
    print(f"{path.relative_to(ROOT)}  {im.size[0]}x{im.size[1]}  {path.stat().st_size // 1024} KB")


def thumb(im, box, path):
    """box = (left, top, right) as fractions; height follows from the 16:10 ratio."""
    l, t, r = box
    w = (r - l) * im.width
    h = w * THUMB[1] / THUMB[0]
    top = t * im.height
    crop = im.crop((round(l * im.width), round(top), round(r * im.width), round(top + h)))
    save(crop.resize(THUMB, Image.LANCZOS), path)


def fit(im, box, path, bg=(255, 255, 255)):
    """Crop box = (left, top, right, bottom) fractions and center it on a 16:10 card with margins."""
    l, t, r, b = box
    crop = im.crop((round(l * im.width), round(t * im.height), round(r * im.width), round(b * im.height)))
    crop.thumbnail((THUMB[0] - 120, THUMB[1] - 80), Image.LANCZOS)
    card = Image.new("RGB", THUMB, bg)
    card.paste(crop, ((THUMB[0] - crop.width) // 2, (THUMB[1] - crop.height) // 2))
    save(card, path)


def trim(im, pad=24):
    """Crop white margins."""
    a = np.asarray(im.convert("L"))
    ys, xs = np.where(a < 245)
    return im.crop((max(xs.min() - pad, 0), max(ys.min() - pad, 0),
                    min(xs.max() + pad, im.width), min(ys.max() + pad, im.height)))


# ---------- ERG schematic: predictor layers -> model -> probability surface (synthetic) ----------
def noise(n, seed, scale):
    rng = np.random.default_rng(seed)
    out = np.zeros((n, n))
    for octave in range(5):
        k = scale * 2 ** octave
        g = rng.random((k + 1, k + 1))
        out += np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((n, n), Image.BICUBIC), float) / 255 / 2 ** octave
    out -= out.min()
    return out / out.max()


def ramp(v, stops):
    stops = np.asarray(stops, float)
    x = v * (len(stops) - 1)
    i = np.clip(x.astype(int), 0, len(stops) - 2)
    f = (x - i)[..., None]
    return (stops[i] * (1 - f) + stops[i + 1] * f).astype(np.uint8)


def warp(layer, quad, canvas):
    """Paste a square layer onto canvas as the parallelogram quad = [tl, tr, br, bl]."""
    lw, lh = layer.size
    (x0, y0), (x1, y1), _, (x3, y3) = quad
    # affine: canvas (X, Y) -> layer (u, v)
    A = np.array([[(x1 - x0) / lw, (x3 - x0) / lh], [(y1 - y0) / lw, (y3 - y0) / lh]])
    Ai = np.linalg.inv(A)
    coeffs = (Ai[0, 0], Ai[0, 1], -(Ai[0, 0] * x0 + Ai[0, 1] * y0),
              Ai[1, 0], Ai[1, 1], -(Ai[1, 0] * x0 + Ai[1, 1] * y0))
    w = layer.transform(canvas.size, Image.AFFINE, coeffs, resample=Image.BICUBIC)
    mask = Image.new("L", layer.size, 255).transform(canvas.size, Image.AFFINE, coeffs, resample=Image.BICUBIC)
    canvas.paste(w, (0, 0), mask)
    ImageDraw.Draw(canvas).polygon([tuple(p) for p in quad], outline=(255, 255, 255))


def erg_schematic(path):
    W, H = 2400, 1500  # drawn at 2x, then downsized
    bg = (243, 246, 236)
    im = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(im)
    n = 512
    terrain = noise(n, 3, 3)
    layers = [
        ramp(terrain, [(30, 40, 34), (120, 128, 112), (236, 238, 226)]),              # elevation
        ramp(noise(n, 5, 6), [(244, 240, 222), (90, 140, 170), (20, 60, 110)]),      # wetness
        ramp(noise(n, 8, 4), [(196, 170, 120), (160, 190, 100), (40, 100, 50)]),     # vegetation
        ramp(np.clip(terrain * 0.6 + noise(n, 11, 2) * 0.4, 0, 1),
             [(240, 236, 214), (130, 170, 200), (50, 80, 150)]),                       # rainfall
    ]
    def shadow(quad):
        d.polygon([(x + 14, y + 18) for x, y in quad], fill=(222, 228, 212))

    # stacked parallelograms on the left
    w, dx, dy, gap = 600, 280, 230, 175
    x0, y0 = 190, 750 - (3 * gap + dy) // 2
    for k, arr in enumerate(layers):
        y = y0 + k * gap
        quad = [(x0 + dx, y), (x0 + dx + w, y), (x0 + w, y + dy), (x0, y + dy)]
        shadow(quad)
        warp(Image.fromarray(arr), quad, im)
    # arrow
    ax, ay = 1170, 750
    d.line([(ax, ay), (ax + 170, ay)], fill=(23, 48, 31), width=10)
    d.polygon([(ax + 215, ay), (ax + 165, ay - 36), (ax + 165, ay + 36)], fill=(23, 48, 31))
    # probability surface on the right (green ramp from the hero), stepped like classes
    prob = np.clip(1 - terrain * 1.15 + noise(n, 21, 8) * 0.35 - 0.1, 0, 1)
    steps = np.round(prob * 6) / 6
    surf = ramp(steps, [(236, 240, 226), (169, 208, 99), (79, 107, 46), (23, 48, 31)])
    w1, dx1, dy1 = 620, 290, 250
    x1, y1 = 1460, 750 - dy1 // 2
    quad = [(x1 + dx1, y1), (x1 + dx1 + w1, y1), (x1 + w1, y1 + dy1), (x1, y1 + dy1)]
    shadow(quad)
    warp(Image.fromarray(surf), quad, im)
    im = im.resize(THUMB, Image.LANCZOS)
    save(im, path)


def erg_layers_figure(path, folder=P / "erg-wetland-probability"):
    """Card image: four input rasters stacked -> arrow -> wetland probability, from the owner's own GEE screenshots
    (a personal tool, not the client study). All five share almost the same extent; a common central crop is used,
    which also drops the base-map strip and the Google label at the edges."""
    names = ["wetland_google_alpha_earth_layer.png", "cosine_similiarity_to_wetland_centroid.png",
             "twi_wetland.png", "HAND_wetland.png"]
    ref = (2559, 1045)
    def load(f):
        im = Image.open(folder / f).convert("RGB").resize(ref, Image.LANCZOS)
        return im.crop((560, 25, 1960, 1025)).resize((700, 500), Image.LANCZOS)   # 1400 x 1000 central window
    W, H = 2400, 1500
    bg = (243, 246, 236)
    im = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(im)
    def shadow(quad):
        d.polygon([(x + 14, y + 18) for x, y in quad], fill=(222, 228, 212))
    w, dx, dy, gap = 640, 280, 240, 180
    x0, y0 = 150, 750 - (3 * gap + dy) // 2
    for k, f in enumerate(names):
        y = y0 + k * gap
        quad = [(x0 + dx, y), (x0 + dx + w, y), (x0 + w, y + dy), (x0, y + dy)]
        shadow(quad)
        warp(load(f), quad, im)
    ax, ay = 1170, 750
    d.line([(ax, ay), (ax + 170, ay)], fill=(23, 48, 31), width=10)
    d.polygon([(ax + 215, ay), (ax + 165, ay - 36), (ax + 165, ay + 36)], fill=(23, 48, 31))
    w1, dx1, dy1 = 660, 300, 260
    x1, y1 = 1330, 750 - dy1 // 2
    quad = [(x1 + dx1, y1), (x1 + dx1 + w1, y1), (x1 + w1, y1 + dy1), (x1, y1 + dy1)]
    shadow(quad)
    warp(load("wetland_probability_output.png"), quad, im)
    save(im.resize(THUMB, Image.LANCZOS), path)


# ---------- Stream-network schematic: random river tree split into colored units (synthetic) ----------
def stream_schematic(path, seed=3):
    rng = np.random.default_rng(seed)
    W, H = 2400, 1500
    im = Image.new("RGB", (W, H), (243, 246, 236))
    d = ImageDraw.Draw(im)
    units = [(23, 48, 31), (79, 107, 46), (46, 94, 85), (110, 150, 70), (36, 78, 92), (150, 180, 110)]
    segs, splits = [], []

    def grow(x, y, ang, length, order, depth):
        # one reach = a wiggly polyline; the reach between two confluences is one "unit"
        pts = [(x, y)]
        n = 6
        for i in range(n):
            ang += rng.normal(0, 0.07)
            x += np.cos(ang) * length / n
            y += np.sin(ang) * length / n
            pts.append((x, y))
        segs.append((pts, order))
        if depth < 5 and order > 1:
            splits.append((x, y))
            spread = rng.uniform(0.5, 0.8)
            grow(x, y, ang - spread, length * rng.uniform(0.68, 0.85), order - rng.integers(0, 2), depth + 1)
            grow(x, y, ang + spread, length * rng.uniform(0.68, 0.85), order - 1, depth + 1)

    grow(W * 0.5, H * 1.02, -np.pi / 2, 470, 5, 0)
    for k, (pts, order) in enumerate(segs):
        d.line(pts, fill=units[k % len(units)], width=int(6 + order * 4), joint="curve")
    for x, y in splits:            # split points between units
        r = 15
        d.ellipse((x - r, y - r, x + r, y + r), fill=(212, 154, 58), outline=(243, 246, 236), width=5)
    save(im.resize(THUMB, Image.LANCZOS), path)


# ---------- Parcel schematic: random "parcels" colored by land-use class, a few flagged (synthetic) ----------
def parcel_schematic(path, seed=11):
    rng = np.random.default_rng(seed)
    W, H, s = 1200, 750, 4                       # labels computed on a coarse grid, then scaled up
    w, h = W // s, H // s
    seeds = rng.random((260, 2)) * (w, h)
    seeds[:, 0] = seeds[:, 0] * 1.0
    yy, xx = np.mgrid[0:h, 0:w]
    # stretched distance gives elongated, lot-like cells
    dist = ((xx[..., None] - seeds[:, 0]) * 1.0) ** 2 + ((yy[..., None] - seeds[:, 1]) * 1.6) ** 2
    lab = dist.argmin(-1)
    classes = np.array([(236, 240, 226), (169, 208, 99), (79, 107, 46), (212, 154, 58), (46, 94, 85), (200, 205, 192)])
    pcls = rng.choice(len(classes), size=len(seeds), p=[0.3, 0.22, 0.14, 0.1, 0.1, 0.14])
    rgb = classes[pcls[lab]].astype(np.uint8)
    edge = np.zeros((h, w), bool)
    edge[:, 1:] |= lab[:, 1:] != lab[:, :-1]
    edge[1:, :] |= lab[1:, :] != lab[:-1, :]
    big = Image.fromarray(rgb).resize((W, H), Image.NEAREST)
    lines = Image.fromarray((edge * 255).astype(np.uint8)).resize((W, H), Image.NEAREST)
    big.paste((255, 255, 255), (0, 0), lines)
    # a road right-of-way strip across the map
    d = ImageDraw.Draw(big)
    d.line([(0, H * 0.62), (W * 0.45, H * 0.55), (W, H * 0.7)], fill=(150, 150, 140), width=16)
    # flag a few parcels for review (outlined in dark red)
    for i in rng.choice(len(seeds), 7, replace=False):
        ys, xs = np.where(lab == i)
        if len(xs):
            d.rectangle((xs.min() * s, ys.min() * s, (xs.max() + 1) * s, (ys.max() + 1) * s),
                        outline=(150, 40, 30), width=5)
    save(big, path)


if __name__ == "__main__":
    import sys
    # Client-work card images (see the module note): nothing from the projects.
    # The stream and parcel cards are now public images copied in by hand; their noise schematics are not rerun.
    erg_layers_figure(P / "erg-wetland-probability" / "thumbnail.jpg")

    # Tongass vegetation map (USFS field work). Originals in projects/_src/tongass/ (git-ignored):
    # own field photos (re-encoded here, which drops EXIF/GPS) and screenshots of the public USFS map + legends.
    tongass, tsrc = P / "tongass-vegetation-map", SRC / "tongass"
    photo = lambda f: ImageOps.exif_transpose(Image.open(tsrc / f)).convert("RGB")
    mtn = photo("wetland_forest_mountain_AK_field.JPG")
    save(mtn.crop((0, round(mtn.height * 0.10), mtn.width, round(mtn.height * 0.10 + mtn.width * 10 / 16))),
         tongass / "photo-wetland-forest.jpg", width=1600)   # 16:10, keeps the peaks and the pond
    save(photo("old_growth_forest_alaska.JPG"), tongass / "photo-old-growth.jpg", width=1200)
    save(photo("wetland_AK_field.JPG"), tongass / "photo-open-wetland.jpg", width=1600)
    thumb(mtn, (0.0, 0.14, 1.0), tongass / "thumbnail.jpg")

    def with_legend(map_file, legend_file, corner, out):
        m = Image.open(tsrc / map_file).convert("RGB")
        lg = Image.open(tsrc / legend_file).convert("RGBA")
        bg = Image.new("RGB", lg.size, (255, 255, 255))
        bg.paste(lg, (0, 0), lg)
        bg = trim(bg, pad=12)
        box = Image.new("RGB", (bg.width + 2, bg.height + 2), (180, 186, 172))
        box.paste(bg, (1, 1))
        x = m.width - box.width - 16 if corner[0] == "r" else 16
        y = 16 if corner[1] == "t" else m.height - box.height - 16
        m.paste(box, (x, y))
        save(m, tongass / out, width=1400)

    with_legend("biomass_peterburg_and_surrounding_areas.png", "biomass_legend.png", "rt", "map-biomass.jpg")
    with_legend("veg_change_pct_peterburg_and_surrounding.png", "veg_change_pct_legend.png", "rb", "map-change.jpg")

    if "schematics" in sys.argv[1:]:
        sys.exit()

    DECK_PRS = Presentation(DECK)

    # Flying squirrel habitat suitability (Advanced GIS, UVA)
    sq = P / "flying-squirrel-habitat"
    poster = Image.open(SRC / "squirrel-poster.png")
    save(poster, sq / "poster.jpg", width=3200, q=82)
    fig3 = deck_image(7, 168)                       # weighted suitability, three states + inset
    save(fig3, sq / "fig-suitability.jpg", width=1800)
    save(deck_image(7, 169), sq / "fig-protected.jpg", width=1400)
    save(deck_image(7, 181), sq / "fig-iucn.png", width=1000)
    # Poster Fig. 2: gray = elevation, blue = forest type (0-5), green = canopy cover, purple = canopy height
    for sid, name in [(163, "dem"), (166, "forest-type"), (165, "canopy-cover"), (164, "canopy-height")]:
        save(deck_image(7, sid), sq / f"fig-input-{name}.jpg", width=900)
    save(deck_image(7, 167), sq / "fig-model.png", width=1400)
    thumb(fig3, (0.1028, 0.1852, 0.4694), sq / "thumbnail.jpg")   # inside the enlarged inset, below its legend

    # Arctic urban heat (UVA undergraduate research)
    uhi = P / "arctic-urban-heat"
    save(Image.open(SRC / "uhi-poster.png"), uhi / "poster.jpg", width=3200, q=84)
    # The old Landsat LST map (deck slide 4, shape 123) is left out: its values were wrong. The corrected one
    # (20 July 2023; street map on top, LST below) is the owner's export, kept in projects/_src/.
    lst = Image.open(SRC / "LST_correct_07_20_2023_landsat_comparison.png").convert("RGB")
    save(lst, uhi / "fig-lst.png")
    save(deck_image(4, 121), uhi / "fig-pca.png", width=1100)
    save(deck_image(4, 122), uhi / "fig-windrose.png", width=1100)
    save(deck_image(4, 120), uhi / "fig-ground-temps.png", width=1400)
    thumb(lst, (130 / 787, 337 / 720, 738 / 787), uhi / "thumbnail.jpg")  # LST panel, legend cropped out
