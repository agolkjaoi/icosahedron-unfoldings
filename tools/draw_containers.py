"""Regenerate both language versions of the figure using the two checkers.

Both drawings use exactly 100 SVG units per polyhedron edge. Geometry is
checked in the original coordinate systems before rounding for the SVG.
"""

from itertools import product
from math import sqrt
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "checks" / "independent"))
sys.path.insert(0, str(ROOT / "checks" / "supplied"))
import verify_ico_diamond as square
import check_icosa_net as disk


UNIT = 100
SQ3 = sqrt(3)
CY = 356
LEFT, RIGHT = 300, 900
CUT, FOLD, FRAME = "#132f41", "#27736f", "#849ba7"
PAPER, SHADE, TIP = "#bee8dd", "#8cd1c5", "#d3521c"


def point(cx, x, y):
    return f"{cx + UNIT*x:.4f},{CY - UNIT*y:.4f}"


def triangle_grid(cx, u, v):
    # Both checkers use [u,v] = (u/4, v*sqrt(3)/4) for lattice points.
    return point(cx, u/4, v*SQ3/4)


def path(data, color, width, dash=""):
    pattern = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="{data}" fill="none" stroke="{color}" '
            f'stroke-width="{width}"{pattern}/>')


def endpoint(position):
    x, y = position.split(",")
    return (f'<circle cx="{x}" cy="{y}" r="6.5" fill="{TIP}" '
            'stroke="white" stroke-width="2.3"/>')


def draw_disk():
    net = disk.make_net()
    contacts = disk.verify(net)

    def xy(vertex):
        return triangle_grid(LEFT, *vertex[1:])

    yield '<g id="disk">'
    yield (f'<circle cx="{LEFT}" cy="{CY}" r="{UNIT*2.5}" '
           f'fill="white" stroke="{FRAME}" stroke-width="2"/>')
    for face in net:
        # In this placement full and half faces have one horizontal edge.
        # Shade the upward triangles, consistently with the square panel.
        heights = [v[2] for v in face]
        color = SHADE if heights.count(min(heights)) == 2 else PAPER
        points = " ".join(map(xy, face))
        yield f'<polygon points="{points}" fill="{color}" stroke="{color}" stroke-width=".6"/>'
    for shared in (2, 1):
        data = " ".join(f"M{xy(a)} L{xy(b)}" for (a, b), faces in contacts.items()
                        if len(faces) == shared)
        yield path(data, FOLD, 1.65, "6 5") if shared == 2 else path(data, CUT, 3)
    for p in sorted({v for t in net for v in t if v[0] == 12}):
        yield endpoint(xy(p))
    yield "</g>"


def draw_square():
    vertices = square.polygon()
    edges = list(zip(vertices, vertices[1:] + vertices[:1]))
    square.check_polygon(vertices, edges)
    square.check_lattice(vertices, edges)
    square.check_gluing(vertices, edges)
    points = [point(RIGHT, (a+b*SQ3)/64, (c+d*SQ3)/64) for a, b, c, d in vertices]
    outline = "M" + " L".join(points) + " Z"
    h = (5+3*SQ3)/4
    corners = [point(RIGHT, x, y) for x, y in [(0, h), (h, 0), (0, -h), (-h, 0)]]
    assert corners[0] == points[31] and corners[2] == points[10]
    yield '<g id="square">'
    yield (f'<polygon points="{" ".join(corners)}" fill="white" '
           f'stroke="{FRAME}" stroke-width="2"/>')
    yield f'<defs><clipPath id="paper"><path d="{outline}"/></clipPath></defs>'
    yield f'<path d="{outline}" fill="{PAPER}"/>'
    # The lattice is [-5,-3] + Z + Z exp(i*pi/3). Each grid edge
    # bounds exactly one upward triangle, so every fold is drawn once.
    up = []
    for i, j in product(range(-6, 7), repeat=2):
        u, v = -5 + 4*i + 2*j, -3 + 2*j
        if u > 4*h or u+4 < -4*h or v*SQ3 > 4*h or (v+2)*SQ3 < -4*h:
            continue
        tri = [triangle_grid(RIGHT, u+du, v+dv) for du, dv in [(0, 0), (4, 0), (2, 2)]]
        up.append("M" + " L".join(tri) + " Z")
    yield '<g clip-path="url(#paper)">'
    yield (f'<path d="{" ".join(up)}" fill="{SHADE}" stroke="{FOLD}" '
           'stroke-width="1.65" stroke-dasharray="6 5"/>')
    yield "</g>"
    yield path(outline, CUT, 3)
    for tip in corners[::2]:
        yield endpoint(tip)
    yield "</g>"


LABELS = {
    "en": (
        "Two optimal unfoldings of the unit regular icosahedron",
        "Left, the net with 18 whole faces and four half faces touches the optimal "
        "disk in four points. Right, the 42-gon reaches opposite corners of the "
        "optimal square. The two drawings share one scale.",
        "DISK", "SQUARE", "Cut", "Fold", "Diameter endpoints", "1 unit",
    ),
    "ja": (
        "一辺1の正二十面体の二つの最適展開図",
        "左は18面をそのまま残し、2面を二等分した展開図で、円周上の4点に接する。"
        "右は正方形の対角の二隅に届く42角形。二つの図は同じ縮尺で描いている。",
        "円板", "正方形", "切り口", "折り線", "直径の両端", "長さ 1",
    ),
}


def plate(language):
    title, description, circle, box, *legend = LABELS[language]
    yield (f'<svg xmlns="http://www.w3.org/2000/svg" xml:lang="{language}" '
           'viewBox="0 0 1200 698" width="1200" height="698" role="img" aria-labelledby="title desc">')
    yield f'<title id="title">{title}</title>'
    yield f'<desc id="desc">{description}</desc>'
    yield '<rect width="1200" height="698" fill="#f7f9f9"/>'
    yield f'<g fill="{CUT}" font-family="Arial, sans-serif" stroke-linejoin="round" stroke-linecap="round">'
    yield path("M600,36 V610 M45,634 H1155", "#d1dddf", 1.5)
    for x, label, equation in [(LEFT, circle, "R = 5/2"),
                               (RIGHT, box, "S = (5 + 3√3) / (2√2)")]:
        yield (f'<text x="{x}" y="37" font-size="18" font-weight="bold" '
               f'fill="{FOLD}" letter-spacing="3" text-anchor="middle">{label}</text>')
        yield (f'<text x="{x}" y="76" text-anchor="middle" font-family="Georgia, serif" '
               f'font-size="31">{equation}</text>')
    yield from draw_disk()
    yield from draw_square()
    yield path("M105,666 h48", CUT, 3)
    yield path("M320,666 h48", FOLD, 1.65, "6 5")
    yield endpoint("551,666")
    yield path(f"M893,659 v14 M893,666 h{UNIT} M{893+UNIT},659 v14", CUT, 2)
    for x, text in zip((168, 383, 570, 1012), legend, strict=True):
        yield f'<text x="{x}" y="673" font-size="21">{text}</text>'
    yield "</g></svg>"


if __name__ == "__main__":
    for language, name in (("en", "containers.svg"), ("ja", "containers.ja.svg")):
        out = ROOT / "figures" / name
        svg = "\n".join(plate(language)) + "\n"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(svg.encode("utf-8"))
        print("Wrote", out.relative_to(ROOT).as_posix())
