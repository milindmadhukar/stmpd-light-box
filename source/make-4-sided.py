# usage: uv run --with ezdxf python make-4-sided.py "in.dxf" "out.dxf"
"""Add the missing base slot to the plain edge of every box wall.

Each wall has joints on three edges and one plain edge (the open top). The
plain edge gets the same slot as the opposite edge: 85 mm wide, centred,
5 mm deep (= material thickness). Bases (joints on all four edges) are left
alone.
"""
import sys, math, ezdxf
from ezdxf import bbox

SLOT_HALF, DEPTH, TOL = 42.5, 5.0, 0.05

def dedupe(pts):
    out = []
    for p in pts:
        if not out or math.dist(out[-1], p) > TOL: out.append(p)
    if len(out) > 1 and math.dist(out[0], out[-1]) <= TOL: out.pop()
    return out

def merge_collinear(pts):
    changed = True
    while changed:
        changed = False
        n = len(pts)
        for i in range(n):
            a, b, c = pts[i-1], pts[i], pts[(i+1) % n]
            cross = (b[0]-a[0])*(c[1]-b[1]) - (b[1]-a[1])*(c[0]-b[0])
            if abs(cross) < 0.5:
                pts = pts[:i] + pts[i+1:]; changed = True; break
    return pts

def fix(pts):
    """Return (new_pts, kind). kind is 'wall' if a slot was added, 'base' or 'skip' otherwise."""
    pts = merge_collinear(dedupe(pts))
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    cx, cy = (x0+x1)/2, (y0+y1)/2
    long_edges = []
    for i in range(len(pts)):
        p, q = pts[i], pts[(i+1) % len(pts)]
        on_boundary = (abs(p[0]-q[0]) < TOL and min(abs(p[0]-x0), abs(p[0]-x1)) < TOL) or \
                      (abs(p[1]-q[1]) < TOL and min(abs(p[1]-y0), abs(p[1]-y1)) < TOL)
        if on_boundary and math.dist(p, q) > 200: long_edges.append(i)
    if not long_edges: return pts, 'base'
    if len(long_edges) != 1: return pts, 'skip'
    i = long_edges[0]; p, q = pts[i], pts[(i+1) % len(pts)]
    L = math.dist(p, q); d = ((q[0]-p[0])/L, (q[1]-p[1])/L)
    n = (-d[1], d[0])
    if (cx-p[0])*n[0] + (cy-p[1])*n[1] < 0: n = (-n[0], -n[1])  # point inward
    # centre of the slot = centre of the panel along this edge
    t = ((cx-p[0])*d[0] + (cy-p[1])*d[1])
    a = (p[0]+d[0]*(t-SLOT_HALF), p[1]+d[1]*(t-SLOT_HALF))
    b = (p[0]+d[0]*(t+SLOT_HALF), p[1]+d[1]*(t+SLOT_HALF))
    notch = [a, (a[0]+n[0]*DEPTH, a[1]+n[1]*DEPTH), (b[0]+n[0]*DEPTH, b[1]+n[1]*DEPTH), b]
    return pts[:i+1] + notch + pts[i+1:], 'wall'

def outline_points(e):
    t = e.dxftype()
    if t == 'LWPOLYLINE': return [tuple(p[:2]) for p in e.get_points()]
    if t == 'POLYLINE':   return [(v.dxf.location.x, v.dxf.location.y) for v in e.vertices]
    if t == 'SPLINE':     return [tuple(p[:2]) for p in e.control_points]  # straight-segment bezier
    raise ValueError(t)

src, dst = sys.argv[1], sys.argv[2]
doc = ezdxf.readfile(src); msp = doc.modelspace()
outlines = [e for e in msp if e.dxftype() in ('LWPOLYLINE','POLYLINE','SPLINE')
            and max(bbox.extents([e]).size.x, bbox.extents([e]).size.y) > 200]
# fragments of the shared edge that deepnest split off between two open outlines
open_ol = [e for e in outlines if e.dxftype()=='POLYLINE' and not e.is_closed]
frag_lines = set()
for e in open_ol:
    pts = outline_points(e)
    frag_lines.add(round(pts[0][0],1))  # both open ends sit on the shared x line
stats = {'wall':0, 'base':0, 'skip':0}
for e in outlines:
    new, kind = fix(outline_points(e))
    stats[kind] += 1
    if kind == 'skip': print('SKIPPED', e.dxf.handle); continue
    layer = e.dxf.layer
    if e.dxftype() == 'POLYLINE' and doc.dxfversion == 'AC1009':
        msp.add_polyline2d(new, close=True, dxfattribs={'layer': layer})
    else:
        msp.add_lwpolyline(new, close=True, dxfattribs={'layer': layer})
    msp.delete_entity(e)
removed = 0
if open_ol:
    for e in list(msp.query('POLYLINE')):
        pts = outline_points(e)
        if len(pts)==2 and all(abs(p[0]-x) < 0.2 for p in pts for x in frag_lines) and math.dist(*pts) > 0.5:
            msp.delete_entity(e); removed += 1
doc.saveas(dst)
print(src, '->', dst, stats, 'shared-edge fragments removed:', removed)
