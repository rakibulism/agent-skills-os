#!/usr/bin/env python3
"""
Glass-style artwork for rakibulism.space: the generator behind the homepage
section covers (src/components/home/SectionCovers.tsx), in the language of
the project and article icons (public/home/*.svg).

A drawing is a list of layers. Each layer is (kind, points, corner, z):

  kind    dark   a dark shape behind the glass
          ring   a dark shape behind the glass that must NOT blur into it
                 (a frame around a mirror: only its visible band counts)
          seen   a dark shape that exists only behind the glass, so it shows
                 only through it, blurred (a reflection)
          glass  frosted glass, in front of every dark/ring/seen shape
          front  a dark shape in front of the glass
          label  a small glass label sitting on a front shape
  points  polygon corners, or ellipse samples (see ellipse())
  corner  corner size for polygons (soft corners); None for ellipses, which
          are smoothed through their samples instead
  z       depth, only used by the perspective variant (bigger = further)

Usage
  python3 glass.py sheet  OUT.svg     flat and perspective, all covers, on cards
  python3 glass.py svg    NAME OUT.svg   one flat cover as a standalone SVG
  python3 glass.py props  NAME        the TSX props for <GlassCover> (flat)
  python3 glass.py check [TSX]        prints whether SectionCovers.tsx still
                                      matches what this file generates (by
                                      default the copy in the rakibulism.space
                                      repo this skill sits in)

Canvas: viewBox 0 0 48 24. The height (24) is the icons' own grid, so the
icons' numbers apply unchanged: rim 0.75 wide (drawn as a 1.5 stroke clipped
to the inside), blur stdDeviation 2. Keep every shape inside y 1..23 and
roughly x 9..39 so the drawing sits centred with air around it.
"""
import json
import math
import os
import sys

# ---------------------------------------------------------------- geometry


def rpoly(P, r):
    """A closed polygon with soft corners.

    Each corner is cut back by r along both edges (never more than 45% of an
    edge) and replaced by one cubic whose handles reach 72% of the way to the
    sharp corner. 72% (not the circle's 55%) gives the flatter, "continuous"
    corner of the icons' squircles."""
    n = len(P)

    def unit(a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]
        length = math.hypot(dx, dy)
        return (dx / length, dy / length), length

    corners = []
    for i in range(n):
        A, V, B = P[i - 1], P[i], P[(i + 1) % n]
        u1, l1 = unit(V, A)
        u2, l2 = unit(V, B)
        rr = min(r, l1 * 0.45, l2 * 0.45)
        p1 = (V[0] + u1[0] * rr, V[1] + u1[1] * rr)
        p2 = (V[0] + u2[0] * rr, V[1] + u2[1] * rr)
        k = 0.72
        c1 = (p1[0] + (V[0] - p1[0]) * k, p1[1] + (V[1] - p1[1]) * k)
        c2 = (p2[0] + (V[0] - p2[0]) * k, p2[1] + (V[1] - p2[1]) * k)
        corners.append((p1, c1, c2, p2))
    d = f"M{corners[0][3][0]:.3f} {corners[0][3][1]:.3f}"
    for i in range(1, n + 1):
        p1, c1, c2, p2 = corners[i % n]
        d += f" L{p1[0]:.3f} {p1[1]:.3f} C{c1[0]:.3f} {c1[1]:.3f} {c2[0]:.3f} {c2[1]:.3f} {p2[0]:.3f} {p2[1]:.3f}"
    return d + "Z"


def smoothclosed(P):
    """A closed Catmull-Rom curve through the points (for ellipses/heads)."""
    n = len(P)
    d = f"M{P[0][0]:.3f} {P[0][1]:.3f}"
    for i in range(n):
        p0, p1, p2, p3 = P[i - 1], P[i], P[(i + 1) % n], P[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.3f} {c1[1]:.3f} {c2[0]:.3f} {c2[1]:.3f} {p2[0]:.3f} {p2[1]:.3f}"
    return d + "Z"


def ellipse(cx, cy, rx, ry, n=36):
    return [(cx + rx * math.cos(2 * math.pi * k / n), cy + ry * math.sin(2 * math.pi * k / n)) for k in range(n)]


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def rot(P, c, deg):
    a = math.radians(deg)
    ca, sa = math.cos(a), math.sin(a)
    return [(c[0] + (x - c[0]) * ca - (y - c[1]) * sa, c[1] + (x - c[0]) * sa + (y - c[1]) * ca) for x, y in P]


def persp(P, z=0, turn=34, tilt=8, f=60, cx=24, cy=12):
    """The perspective variant (tried, and turned down: see lessons.md).
    Turns the drawing about a vertical axis, tilts it back a little and
    projects it, so layers with different z separate."""
    a, b = math.radians(turn), math.radians(tilt)
    out = []
    for x, y in P:
        X, Y, Z = x - cx, y - cy, z
        X, Z = X * math.cos(a) + Z * math.sin(a), -X * math.sin(a) + Z * math.cos(a)
        Y, Z = Y * math.cos(b) - Z * math.sin(b), Y * math.sin(b) + Z * math.cos(b)
        s = f / (f + Z)
        out.append((cx + X * s, cy + Y * s))
    return out


def build(layers, project=lambda pts, z: pts):
    out = []
    for kind, pts, r, z in layers:
        if not pts:
            continue
        q = project(pts, z)
        out.append((kind, rpoly(q, r) if r is not None else smoothclosed(q)))
    return out


# ---------------------------------------------------------------- the covers
# Worked examples: the four homepage covers exactly as shipped.


def stories():
    """Short stories: a book lying open. Dark cover behind, a shallow V whose
    lowest point is the spine; two glass pages in front with a 1.8 gap at
    the spine where the dark cover shows. Each page rises toward its outer
    edge. The cover shows below the pages, which is where its blur shows
    through the glass."""
    cover = [(9.5, 7.5), (24, 10.2), (38.5, 7.5), (38.5, 19.5), (24, 22.6), (9.5, 19.5)]
    left = [(11.5, 4.2), (23.1, 6.8), (23.1, 20), (11.5, 17.4)]
    right = [(24.9, 6.8), (36.5, 4.2), (36.5, 17.4), (24.9, 20)]
    return [("dark", cover, 2.2, 3), ("glass", left, 2.0, 0), ("glass", right, 2.0, 0)]


def novels():
    """Novels: books on a shelf. A tall dark book; a glass book leaning on it
    (turned -13 degrees about its bottom-right corner, so its top falls over
    the dark book); a shorter dark book in front, with a small glass label on
    its spine, like the label on the box icon. All three share the shelf
    line y = 21.5."""
    a = rect(12, 2.5, 21, 21.5)
    b = rot(rect(19.5, 5, 28, 21.5), (28, 21.5), -13)
    c = rect(26.2, 8, 35.5, 21.5)
    return [
        ("dark", a, 2.4, 3),
        ("glass", b, 2.2, 0),
        ("front", c, 2.4, -2),
        ("label", rect(28.4, 10.6, 33.3, 14.2), 1.2, -3),
    ]


def series():
    """Series: one chapter after another. Three equal pages (11 x 15) stepped
    +6 right and +3 down: dark, glass, dark in front. The same move as the
    agent-skills and xsplit icons, in page proportions."""
    return [
        ("dark", rect(12.5, 1.5, 23.5, 16.5), 2.6, 4),
        ("glass", rect(18.5, 4.5, 29.5, 19.5), 2.6, 0),
        ("front", rect(24.5, 7.5, 35.5, 22.5), 2.6, -3),
    ]


def person(cx, s=1.0):
    """Head (circle r 3.3) and shoulders (a soft hill 13.2 wide), centred on
    cx, standing on y = 12 + 9.5 s."""
    head = ellipse(cx, 12 - 6.2 * s, 3.3 * s, 3.3 * s)
    body = [
        (cx - 6.6 * s, 12 + 9.5 * s), (cx - 6.2 * s, 12 + 5 * s), (cx - 3.6 * s, 12 + 1.6 * s),
        (cx, 12 + 0.9 * s), (cx + 3.6 * s, 12 + 1.6 * s), (cx + 6.2 * s, 12 + 5 * s),
        (cx + 6.6 * s, 12 + 9.5 * s),
    ]
    return head, body


def rakibulism():
    """Rakibulism, being yourself: a person, and an oval mirror beside them.
    The mirror is a dark ring (7.6 x 10.6) around glass (6.3 x 9.3); behind
    the glass sits the person again at 78%, as a 'seen' layer, so it shows
    only through the glass, blurred: the reflection. The ring is a 'ring'
    layer so it does not blur into the glass and grey it out."""
    head, body = person(16.5)
    rhead, rbody = person(31.5, 0.78)
    frame = ellipse(31.5, 12, 7.6, 10.6)
    glass = ellipse(31.5, 12, 6.3, 9.3)
    return [
        ("dark", head, None, 0), ("dark", body, 2.2, 0),
        ("ring", frame, None, 2), ("seen", rhead, None, 3), ("seen", rbody, 1.8, 3),
        ("glass", glass, None, 0),
    ]


COVERS = {"stories": stories, "novels": novels, "series": series, "rakibulism": rakibulism}

# ---------------------------------------------------------------- rendering
# The same layer order as <GlassCover> in SectionCovers.tsx and as the icons:
#   1. dark + ring shapes, with the glass cut out of them (mask)
#   2. inside the glass (clip): dark + seen shapes blurred (stdDeviation 2),
#      then the glass fill, then the rim (white -> transparent by 58%)
#   3. front shapes
#   4. labels: a #3a3a3a base under a glass fill


def svg_cover(layers, uid, x=0, y=0, w=480, h=240):
    by = {}
    for kind, d in layers:
        by.setdefault(kind, []).append(d)
    g = lambda k: by.get(k, [])
    p = lambda d, fill: f'<path d="{d}" fill="{fill}"/>'
    dark = f"url(#{uid}d)"
    defs = (
        f'<linearGradient id="{uid}d" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#575757"/><stop offset="1" stop-color="#151515"/></linearGradient>'
        f'<linearGradient id="{uid}g" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#E3E3E5" stop-opacity=".6"/><stop offset="1" stop-color="#BBBBC0" stop-opacity=".6"/></linearGradient>'
        f'<linearGradient id="{uid}r" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff"/><stop offset=".58" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        f'<filter id="{uid}b" filterUnits="userSpaceOnUse" x="-10" y="-10" width="70" height="45"><feGaussianBlur stdDeviation="2"/></filter>'
        f'<mask id="{uid}m" maskUnits="userSpaceOnUse" x="-10" y="-10" width="70" height="45"><rect x="-10" y="-10" width="70" height="45" fill="#fff"/>'
        + "".join(p(d, "#000") for d in g("glass"))
        + f'</mask><clipPath id="{uid}c">'
        + "".join(f'<path d="{d}"/>' for d in g("glass"))
        + "</clipPath>"
    )
    body = f'<g mask="url(#{uid}m)">' + "".join(p(d, dark) for d in g("dark") + g("ring")) + "</g>"
    body += f'<g clip-path="url(#{uid}c)"><g filter="url(#{uid}b)">' + "".join(p(d, dark) for d in g("dark") + g("seen")) + "</g>"
    body += "".join(p(d, f"url(#{uid}g)") + f'<path d="{d}" fill="none" stroke="url(#{uid}r)" stroke-width="1.5"/>' for d in g("glass"))
    body += "</g>" + "".join(p(d, dark) for d in g("front"))
    body += "".join(p(d, "#3a3a3a") + p(d, f"url(#{uid}g)") for d in g("label"))
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 48 24"><defs>{defs}</defs>{body}</svg>'


def all_covers():
    flat = {k: build(f()) for k, f in COVERS.items()}
    per = {k: build(f(), persp) for k, f in COVERS.items()}
    return flat, per


def sheet(out):
    flat, per = all_covers()
    cells = []
    for r, style in enumerate((flat, per)):
        for c, k in enumerate(COVERS):
            x, y = c * 200 + 8, r * 110 + 8
            cells.append(f'<rect x="{x}" y="{y}" width="184" height="96" rx="8" fill="#f2f2f2"/>')
            cells.append(svg_cover(style[k], f"s{r}{k}", x + 12, y + 8, 160, 80))
    open(out, "w").write(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" width="1600" height="1600">'
        '<rect width="800" height="800" fill="#fff"/>' + "".join(cells) + "</svg>"
    )


def props(name):
    flat, _ = all_covers()
    by = {}
    for kind, d in flat[name]:
        by.setdefault(kind, []).append(d)
    return json.dumps(by, indent=2)


def check(tsx=None):
    if tsx is None:
        here = os.path.dirname(os.path.abspath(__file__))
        tsx = os.path.join(here, "..", "..", "..", "..", "src", "components", "home", "SectionCovers.tsx")
    if not os.path.exists(tsx):
        print("No SectionCovers.tsx at %s; pass its path: glass.py check PATH" % os.path.normpath(tsx))
        return False
    src = open(tsx).read()
    flat, _ = all_covers()
    ok = all(d in src for layers in flat.values() for _, d in layers)
    print("SectionCovers.tsx matches glass.py" if ok else "SectionCovers.tsx differs from glass.py")
    return ok


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    if cmd == "sheet":
        sheet(sys.argv[2])
    elif cmd == "svg":
        flat, _ = all_covers()
        open(sys.argv[3], "w").write(svg_cover(flat[sys.argv[2]], "c").replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1))
    elif cmd == "props":
        print(props(sys.argv[2]))
    else:
        sys.exit(0 if check(sys.argv[2] if len(sys.argv) > 2 else None) else 1)
