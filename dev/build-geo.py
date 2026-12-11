# Menjana lib/geo.js (sempadan negeri Perlis (satu kawasan; Perlis tiada daerah pentadbiran), unjuran SVG) daripada geojson Nominatim.
# Guna: python3 dev/build-geo.py <folder-geojson>   (fail <Nama_Bahagian>.json, polygon_geojson=1)
import json, math, sys, os
SRC = sys.argv[1]
REL = {"Perlis": 4444918}
W = 600
# Kedudukan label dilaraskan untuk Bahagian kecil di barat daya supaya tidak bertindih.
LBL = {}
# Sempadan OSM daerah pantai merangkumi laut wilayah; diklip dengan daratan Natural Earth 1:10m
# (fail land.json dalam folder yang sama, daripada pakej npm world-atlas). Perlu: pip install shapely
from shapely.geometry import shape, mapping
LAND = shape(json.load(open(os.path.join(SRC, "land.json")))).buffer(0)
def polys(name):
    d = json.load(open(os.path.join(SRC, name.replace(" ", "_") + ".json")))
    g = shape(d["features"][0]["geometry"]).buffer(0).intersection(LAND)
    g = mapping(g)
    if g["type"] == "GeometryCollection": g = {"type": "MultiPolygon", "coordinates": [x["coordinates"] for x in g["geometries"] if x["type"] == "Polygon"]}
    return [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
data = {n: polys(n) for n in REL}
pts = [p for ps in data.values() for poly in ps for ring in poly for p in ring]
lon0, lon1 = min(p[0] for p in pts), max(p[0] for p in pts)
lat0, lat1 = min(p[1] for p in pts), max(p[1] for p in pts)
k = math.cos(math.radians((lat0 + lat1) / 2))
pad = 8
sc = (W - 2 * pad) / ((lon1 - lon0) * k)
H = round((lat1 - lat0) * sc + 2 * pad, 1)
prj = lambda p: ((p[0] - lon0) * k * sc + pad, (lat1 - p[1]) * sc + pad)
def dp(pts, eps):
    if len(pts) < 3: return pts
    a, b = pts[0], pts[-1]; dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1e-9
    i, m = 0, -1
    for j in range(1, len(pts) - 1):
        d = abs(dy * (pts[j][0] - a[0]) - dx * (pts[j][1] - a[1])) / L
        if d > m: i, m = j, d
    if m <= eps: return [a, b]
    return dp(pts[:i + 1], eps)[:-1] + dp(pts[i:], eps)
def area(r): return sum(r[i][0] * r[i + 1][1] - r[i + 1][0] * r[i][1] for i in range(len(r) - 1)) / 2
def cent(r):
    A = area(r) or 1e-9; cx = cy = 0
    for i in range(len(r) - 1):
        f = r[i][0] * r[i + 1][1] - r[i + 1][0] * r[i][1]; cx += (r[i][0] + r[i + 1][0]) * f; cy += (r[i][1] + r[i + 1][1]) * f
    return cx / (6 * A), cy / (6 * A)
out = []
for n, ps in data.items():
    path, best = "", None
    for poly in ps:
        ring = [prj(p) for p in poly[0]]
        if abs(area(ring)) < 2: continue
        if best is None or abs(area(ring)) > abs(area(best)): best = ring
        j = max(range(len(ring)), key=lambda i: (ring[i][0] - ring[0][0]) ** 2 + (ring[i][1] - ring[0][1]) ** 2)
        s = dp(ring[:j + 1], 0.5)[:-1] + dp(ring[j:], 0.5)
        r = [(round(x, 1), round(y, 1)) for x, y in s]
        seg = f"M{r[0][0]} {r[0][1]}l" + " ".join(f"{round(r[i][0]-r[i-1][0],1):g} {round(r[i][1]-r[i-1][1],1):g}" for i in range(1, len(r))) + "z"
        path += seg
    cx, cy = LBL.get(n) or cent(best)
    out.append({"name": n, "d": path, "cx": round(cx, 1), "cy": round(cy, 1)})
geo = {"PLS": {"viewBox": f"0 0 {W} {H}", "attribution": "© OpenStreetMap contributors, ODbL (openstreetmap.org/copyright)", "districts": out,
       "source": "OpenStreetMap boundary relations via Nominatim (" + "; ".join(f"{n} r{r}" for n, r in REL.items()) + "), snapshot 2026-12-09"}}
here = os.path.dirname(os.path.abspath(__file__))
open(os.path.join(here, "..", "lib", "geo.js"), "w").write("// Sempadan negeri Perlis (satu kawasan; Perlis tiada daerah pentadbiran) (unjuran SVG). Sumber: OpenStreetMap, (c) penyumbang OpenStreetMap, ODbL.\n// Dijana oleh dev/build-geo.py daripada data Nominatim.\nexport const GEO = " + json.dumps(geo, ensure_ascii=False, separators=(",", ":")) + ";\n")
print("viewBox", geo["PLS"]["viewBox"], "saiz", sum(len(d["d"]) for d in out), [(d["name"], d["cx"], d["cy"]) for d in out])
