# Usage: download https://cdn.jsdelivr.net/npm/world-atlas@2/land-50m.json, then
#   python tools/make_map.py land-50m.json assets/img/experience-map.svg
"""TopoJSON (world-atlas land-50m, Natural Earth, public domain) -> clipped SVG land map.

Projection: equirectangular with x scaled by cos(50°). Must match assets/js/site.js:
  x = (lon - LON0) * KX,  y = (LAT_TOP - lat) * KY
"""
import json, math, sys

src, out = sys.argv[1], sys.argv[2]
LON0, LON1, LAT_TOP, LAT_BOT = -168.0, 24.0, 74.0, 17.0
KY = 10.0
KX = KY * math.cos(math.radians(50))
W = (LON1 - LON0) * KX
H = (LAT_TOP - LAT_BOT) * KY

topo = json.load(open(src, encoding='utf-8'))
sx, sy = topo['transform']['scale']; tx, ty = topo['transform']['translate']
arcs = []
for arc in topo['arcs']:
    x = y = 0; pts = []
    for dx, dy in arc:
        x += dx; y += dy
        pts.append((x * sx + tx, y * sy + ty))
    arcs.append(pts)

def arc_pts(i):
    return arcs[i] if i >= 0 else arcs[~i][::-1]

def proj(p):
    lon, lat = p
    return ((lon - LON0) * KX, (LAT_TOP - lat) * KY)

def clip(poly):
    # Sutherland–Hodgman against the viewport rectangle
    def edge(pts, inside, inter):
        res = []
        for i in range(len(pts)):
            cur, prev = pts[i], pts[i - 1]
            if inside(cur):
                if not inside(prev): res.append(inter(prev, cur))
                res.append(cur)
            elif inside(prev):
                res.append(inter(prev, cur))
        return res
    def ix(a, b, xv):
        t = (xv - a[0]) / (b[0] - a[0]); return (xv, a[1] + t * (b[1] - a[1]))
    def iy(a, b, yv):
        t = (yv - a[1]) / (b[1] - a[1]); return (a[0] + t * (b[0] - a[0]), yv)
    pts = poly
    for inside, inter in (
        (lambda p: p[0] >= 0, lambda a, b: ix(a, b, 0)),
        (lambda p: p[0] <= W, lambda a, b: ix(a, b, W)),
        (lambda p: p[1] >= 0, lambda a, b: iy(a, b, 0)),
        (lambda p: p[1] <= H, lambda a, b: iy(a, b, H)),
    ):
        if not pts: break
        pts = edge(pts, inside, inter)
    return pts

def simplify(pts, tol=0.7):
    outp = [pts[0]]
    for p in pts[1:]:
        if math.hypot(p[0] - outp[-1][0], p[1] - outp[-1][1]) >= tol: outp.append(p)
    return outp

paths = []
for g in topo['objects']['land']['geometries']:
    polys = g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]
    for poly in polys:
        for ring in poly:
            pts = []
            for a in ring:
                ap = arc_pts(a)
                pts.extend(ap if not pts else ap[1:])
            # unwrap longitudes so rings crossing the antimeridian don't jump across the map
            un = [pts[0]]
            for lon, lat in pts[1:]:
                while lon - un[-1][0] > 180: lon -= 360
                while lon - un[-1][0] < -180: lon += 360
                un.append((lon, lat))
            # a ring may hit the window at several 360° shifts (e.g. Eurasia: Europe and Chukotka)
            for shift in (-360, 0, 360):
                pp = clip([proj((lon + shift, lat)) for lon, lat in un])
                if len(pp) < 3: continue
                pp = simplify(pp)
                if len(pp) < 3: continue
                xs = [q[0] for q in pp]; ys = [q[1] for q in pp]
                if max(xs) - min(xs) < 1.2 and max(ys) - min(ys) < 1.2: continue
                paths.append('M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in pp) + 'Z')

grat = []
for lon in range(-160, 25, 20):
    x = (lon - LON0) * KX; grat.append(f'M{x:.1f},0V{H:.1f}')
for lat in range(20, 75, 10):
    y = (LAT_TOP - lat) * KY; grat.append(f'M0,{y:.1f}H{W:.1f}')

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.1f} {H:.1f}">'
       f'<path d="{"".join(grat)}" fill="none" stroke="#DCE6E3" stroke-width="0.8"/>'
       f'<path d="{"".join(paths)}" fill="#E4EAD8" stroke="#BCC6B0" stroke-width="0.7" stroke-linejoin="round"/>'
       '</svg>\n')
open(out, 'w', encoding='utf-8').write(svg)
print(f'viewBox 0 0 {W:.1f} {H:.1f}; KX={KX:.4f}; paths={len(paths)}; bytes={len(svg)}')
