# ruff: noqa: E501, B905, B007, RUF001, RUF007
"""Run the benchmark and draw the result as benchmarks.svg (needs NumPy)."""

import contextlib
import io
import math
import random
from pathlib import Path

from your_impl_vs_numpy import main

# operation: (label, x position of its bundle at each size)
OPS = {
    "matrix_multiply": ("multiply, dot", (300, 250, 345, 300)),
    "matrix_multiply_columns": ("multiply, columns", (380, 440, 350, 455)),
    "matrix_multiply_rows": ("multiply, rows", (470, 365, 500, 390)),
    "solve": ("solve", (650, 730, 610, 700)),
    "inverse": ("inverse", (730, 640, 760, 590)),
    "determinant": ("det, cofactor", (520, 620, 480, 560)),
    "determinant_elimination": ("det, elimination", (590, 500, 660, 530)),
}
INK, GREY = "#f0f0f0", "#a2a4a8"


def draw(log):
    rng = random.Random(5)
    g = rng.gauss
    data, hilbert = {}, []
    for line in log.splitlines():
        c = [s.strip() for s in line.split("|")[1:-1]]
        if c and c[0] in OPS:
            data.setdefault(c[0], []).append(
                (int(c[1]), float(c[2]), max(float(c[3]), 1e-4))
            )
        elif len(c) == 4 and c[0].isdigit():
            hilbert.append((int(c[0]), float(c[2])))
    logs = [math.log10(v) for rows in data.values() for r in rows for v in r[1:]]
    lo, hi = min(logs), max(logs)

    def y_of(ms):
        return 1100 - (math.log10(ms) - lo) / (hi - lo) * 910

    out = ['<rect width="1080" height="1500" fill="#000"/>']

    def path(d, w=0.45, o=0.2, extra=""):
        out.append(
            f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}" opacity="{o}" {extra}/>'
        )

    def text(x, y, s, size=12, fill=INK, anchor="start", extra=""):
        out.append(
            f'<text x="{x:.0f}" y="{y:.0f}" font-family="Georgia,serif" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}" {extra}>{s}</text>'
        )

    def ring(x, y, r):
        path(
            f"M{x - r:.0f} {y:.0f}a{r} {r} 0 1 0 {2 * r} 0a{r} {r} 0 1 0 {-2 * r} 0",
            0.8,
            0.85,
            'stroke-dasharray="4 4"',
        )

    def coil(x, y):
        """A loose loop of nearly parallel strands, caught on a vine."""
        rx, ry, turn = rng.uniform(18, 62), rng.uniform(10, 34), rng.uniform(-70, 70)
        for _ in range(9):
            path(
                f"M{x:.0f} {y:.0f}a{rx + g(0, 5):.0f} {ry + g(0, 3):.0f} {turn + g(0, 7):.0f} 1 1 {g(0, 14):.0f} {g(0, 14) + 3:.0f}",
                0.35,
                0.24,
            )

    def bundle(p, q, count, spread, sag, hang=0.0, floor=None):
        """Strands that share one curve, pinch near both ends and fray between."""
        (x0, y0), (x1, y1) = p, q
        ax, ay, bx, by = g(0, sag), g(0, sag * 0.6), g(0, sag), g(0, sag * 0.6)
        for i in range(count):
            u, v = g(0, 1), g(0, 1)
            if i % 5 == 0:  # stray hairs
                u, v = u * 3.5, v * 3.5
            c1 = (
                x0 + (x1 - x0) * 0.25 + ax + u * spread,
                y0 + (y1 - y0) * 0.25 + ay + v * spread,
            )
            c2 = (
                x0 + (x1 - x0) * 0.75 + bx + v * spread,
                y0 + (y1 - y0) * 0.75 + by + u * spread,
            )
            a, b = (x0 + g(0, 4), y0 + g(0, 4)), (x1 + g(0, 4), y1 + g(0, 4))
            path(
                f"M{a[0]:.0f} {a[1]:.0f}C{c1[0]:.0f} {c1[1]:.0f} {c2[0]:.0f} {c2[1]:.0f} {b[0]:.0f} {b[1]:.0f}",
                rng.choice((0.3, 0.45, 0.7)),
                0.17,
            )
            if i % 40 == 0:
                coil((c1[0] + c2[0]) / 2, (c1[1] + c2[1]) / 2)
            if (
                floor and rng.random() < hang
            ):  # a thread falls from the vine toward NumPy
                t = rng.random()
                k = [(1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t**3]
                x, y = (
                    sum(w * pt[j] for w, pt in zip(k, (a, c1, c2, b))) for j in (0, 1)
                )
                end = y + max(20, floor - y) * rng.uniform(0.2, 1)
                path(
                    f"M{x:.0f} {y:.0f}C{x + g(0, 5):.0f} {y + 40:.0f} {x + g(0, 9):.0f} {end - 40:.0f} {x + g(0, 12):.0f} {end:.0f}",
                    0.45,
                    0.26,
                    rng.choice(
                        ('stroke-dasharray="1 2"', 'stroke-dasharray="7 2"', "")
                    ),
                )

    nodes = {}
    for name, rows in data.items():
        xs = OPS[name][1]
        nodes[name] = [
            (540 + (xs[k] - 505) * 1.25, y_of(r[1]), r) for k, r in enumerate(rows)
        ]
    for name, pts in nodes.items():
        for (x0, y0, r0), (x1, y1, r1) in zip(pts, pts[1:]):
            for _ in range(3):  # three sub-bundles that split and rejoin
                bundle((x0, y0), (x1, y1), 58, 19, 95, 0.55, y_of(r0[2]))
        for x, y, (n, ours, ref) in pts:  # knots: loops grow with the slowdown
            size = 6 + 9 * math.log10(max(ours / ref, 2))
            for _ in range(int(size * 1.5)):
                a, r = rng.uniform(0, math.tau), size * rng.uniform(0.6, 1.9)
                path(
                    f"M{x:.0f} {y:.0f}C{x + r * math.cos(a):.0f} {y + r * math.sin(a):.0f} "
                    f"{x + r * math.cos(a + 1.9):.0f} {y + r * math.sin(a + 1.9):.0f} {x + g(0, 3):.0f} {y + g(0, 3):.0f}",
                    0.4,
                    0.22,
                )
    for _ in range(7):  # long trunks that wind through many knots
        stops = sorted((rng.choice(p) for p in nodes.values()), key=lambda q: q[1])
        for a, b in zip(stops, stops[1:]):
            bundle(a[:2], b[:2], 16, 7, 40, 0.25, b[1] + 190)
    for k in range(4):  # lateral binding between operations of the same size rank
        level = sorted((p[k] for p in nodes.values()), key=lambda p: p[0])
        for a, b in zip(level, level[1:]):
            bundle(a[:2], b[:2], 26, 9, 55, 0.3, y_of(a[2][2]))

    for t in range(math.ceil(lo * 10), math.floor(hi * 10) + 1):  # ruler
        y = y_of(10 ** (t / 10))
        path(f"M14 {y:.1f}h{18 if t % 10 == 0 else 7}", 0.8, 0.8)
        if t % 10 == 0:
            text(36, y + 4, f"1e{t // 10} ms", 10, GREY)

    # call-outs in the two margins, spaced so they never collide
    tips = sorted(((p[-1][1], p[-1][0], name, p[-1][2]) for name, p in nodes.items()))
    for side, edge, anchor in ((-1, 92, "start"), (1, 1005, "end")):
        last = 150
        for y, x, name, (n, ours, ref) in [
            t for t in tips if (t[1] < 540) == (side < 0)
        ]:
            ty = max(y - 20, last + 62)
            last = ty
            inner = edge + (132 if side < 0 else -132)
            ring(x, y, 24)
            path(f"M{edge} {ty + 6}H{inner}L{x + side * 24:.0f} {y:.0f}", 0.8, 0.8)
            text(
                edge,
                ty,
                f"/{OPS[name][0]}",
                14,
                anchor=anchor,
                extra='font-weight="bold"',
            )
            text(edge, ty + 20, f"n = {n}, {ours:.3g} ms", 11, GREY, anchor)
            text(
                edge, ty + 34, f"{ours / ref:,.0f}× slower than NumPy", 11, GREY, anchor
            )
    for i, (name, pts) in enumerate(
        nodes.items()
    ):  # dimension lines: ours down to NumPy
        x, y, (n, ours, ref) = pts[1]
        low = y_of(ref)
        path(
            f"M{x} {y:.0f}V{low:.0f}M{x - 6} {y:.0f}h12M{x - 6} {low:.0f}h12",
            0.8,
            0.6,
            'stroke-dasharray="6 2 1 2"',
        )
        text(x + 7, low - 4 - (i % 3) * 13, f"{ours / ref:,.0f}×", 10, GREY)
        for j, (px, py, r) in enumerate(pts):
            text(px + 14, py - 14, f"({i * 4 + j + 1:02d})", 9, INK)

    text(40, 62, "05b  logic of scale", 40)
    text(
        40,
        90,
        "Each numbered knot is one measured case. The higher it sits, the longer it took.",
        14,
        GREY,
        extra='font-style="italic"',
    )
    text(
        40,
        110,
        "Threads fall toward NumPy’s time for the same input. " + log.splitlines()[0],
        12,
        GREY,
    )
    text(1062, 430, "benchmarks . system", 22, extra='transform="rotate(90 1062 430)"')

    # lower sheet: notes and small-scale knotting
    path("M40 1150H1040", 1, 0.8)
    cof = {r[0]: r[1] for r in data["determinant"]}
    mul = {r[0]: r[1] for r in data["matrix_multiply"]}
    text(
        40,
        1184,
        "/system evolution, cohesive behaviour",
        17,
        extra='font-weight="bold"',
    )
    for i, s in enumerate(
        (
            f"Cofactor expansion grows {cof[9] / cof[7]:.0f}× from n = 7 to 9.",
            f"Dot-product multiply grows {mul[200] / mul[100]:.1f}× when n doubles.",
            "Hanging threads show the cost of the interpreter.",
            "Fibres below grow longer as the error grows.",
        )
    ):
        text(40, 1214 + i * 21, s, 13, GREY)
    text(40, 1330, "/small-scale knotting", 17, extra='font-weight="bold"')
    text(40, 1352, "solve on Hilbert matrices", 13, GREY)
    for i, (n, err) in enumerate(hilbert):
        cx, cy = 450 + i % 2 * 260 + i // 2 * 130, 1255 + i // 2 * 135
        reach = 14 + (math.log10(max(err, 1e-17)) + 17) * 4.6
        for lobe in range(9):
            a = lobe * math.tau / 9 + g(0, 0.2)
            for _ in range(34):
                r, b = reach * rng.uniform(0.7, 1.15), a + g(0, 0.22)
                path(
                    f"M{cx} {cy}Q{cx + r * 1.2 * math.cos(b + 0.7):.0f} {cy + r * 1.2 * math.sin(b + 0.7):.0f} "
                    f"{cx + r * math.cos(b):.0f} {cy + r * math.sin(b):.0f}",
                    0.4,
                    0.3,
                )
        ring(cx, cy, 72)
        text(cx + 80, cy - 4, f"n = {n}", 14)
        text(cx + 80, cy + 14, f"{err:.1e}", 11, GREY)

    label = "Speed of linalg compared with NumPy, and accuracy on Hilbert matrices"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1500" role="img" '
        f'aria-label="{label}"><title>{label}</title>{"".join(out)}</svg>'
    )


if __name__ == "__main__":
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        main()
    Path(__file__).with_name("benchmarks.svg").write_text(
        draw(buffer.getvalue()), "utf-8"
    )
