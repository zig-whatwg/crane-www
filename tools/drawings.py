"""Draws the site's technical figures and writes them into the pages.

    python3 tools/drawings.py

Each figure is written between <!--<name>:start--> and <!--<name>:end--> markers,
so the pages stay plain HTML with no build step. Projection: 2:1 dimetric, the
same as the mark - a point (u, v, z) lands at x = ox + (u - v), y = oy + (u + v)/2 - z.
"""
import math
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent


def f(n):
    return f"{n:.1f}".rstrip("0").rstrip(".")


def pts(points):
    return " ".join(f"{f(x)} {f(y)}" for x, y in points)


def poly(points, closed=True):
    d = "M" + " L".join(f"{f(x)} {f(y)}" for x, y in points)
    return d + (" Z" if closed else "")


# ---------------------------------------------------------------- Fig. 1

CX, W, H, T, GAP, Y0 = 266, 205, 102, 18, 84, 24
VIEW_W = 830
PARTS = [
    ("Pixels", "layout and paint · not in 0.1", True, "", "pixels"),
    ("CDP and MCP", ":9222 · :9223/mcp", False, "g-proto", "ports"),
    ("Accessibility tree", "ARIA · HTML-AAM · accname", False, "g-run", "a11y"),
    ("Event loop", "tasks · microtasks · timers", False, "g-run", "loop"),
    ("Networking", "Fetch · HTTP/2 · WebSockets", False, "g-net", "net"),
    ("Workers and storage", "service workers · IndexedDB", False, "g-net", "store"),
    ("CSS", "cascade · computed style", False, "g-doc", "css"),
    ("DOM and HTML", "nodes · events · parser", False, "g-doc", "dom"),
    ("V8 15.7", "JavaScript · ICU · Temporal", False, "g-eng", "chip"),
]
N = len(PARTS)
STACK_GAP = T + 3
DETAIL = []


def on_plate(y):
    """Local plate coordinates (u, v in 0..1) to the drawing."""
    return lambda u, v: (CX + W * (u - v), y + H * (u + v))


def ellipse(P, cu, cv, r, start=0.0, end=2 * math.pi, steps=28):
    return [P(cu + r * math.cos(a), cv + r * math.sin(a))
            for a in [start + (end - start) * i / steps for i in range(steps + 1)]]


def glyph(kind, P):
    """Exact line geometry for each part, drawn flat on the visible front of its plate."""
    d = []
    if kind == "pixels":
        for i in range(3):
            for j in range(3):
                u0, v0 = 0.745 + i * 0.078, 0.745 + j * 0.078
                d.append(poly([P(u0, v0), P(u0 + 0.06, v0), P(u0 + 0.06, v0 + 0.06), P(u0, v0 + 0.06)]))
    elif kind == "ports":
        for k in range(4):
            u0 = 0.47 + k * 0.125
            d.append(poly([P(u0, 0.9), P(u0 + 0.085, 0.9), P(u0 + 0.085, 0.975), P(u0, 0.975)]))
            d.append(poly([P(u0 + 0.0425, 0.92), P(u0 + 0.0425, 0.955)], False))
        for k in range(3):
            v0 = 0.52 + k * 0.125
            d.append(poly([P(0.9, v0), P(0.975, v0), P(0.975, v0 + 0.085), P(0.9, v0 + 0.085)]))
    elif kind in ("a11y", "dom"):
        nodes = {"r": (0.765, 0.765), "a": (0.875, 0.79), "b": (0.79, 0.88),
                 "c": (0.955, 0.83), "d": (0.92, 0.93), "e": (0.83, 0.96)}
        edges = [("r", "a"), ("r", "b"), ("a", "c"), ("a", "d"), ("b", "e")]
        if kind == "a11y":
            nodes.pop("d")
            edges = [("r", "a"), ("r", "b"), ("a", "c"), ("b", "e")]
        for a, b in edges:
            d.append(poly([P(*nodes[a]), P(*nodes[b])], False))
        for u, v in nodes.values():
            if kind == "dom":
                s = 0.022
                d.append(poly([P(u - s, v - s), P(u + s, v - s), P(u + s, v + s), P(u - s, v + s)]))
            else:
                d.append(poly(ellipse(P, u, v, 0.02, steps=14)))
    elif kind == "loop":
        d.append(poly(ellipse(P, 0.86, 0.86, 0.095, 0.35, 2 * math.pi - 0.1, 30), False))
        tip = (0.86 + 0.095 * math.cos(0.35), 0.86 + 0.095 * math.sin(0.35))
        d.append(poly([P(tip[0] - 0.035, tip[1] + 0.005), P(*tip), P(tip[0] + 0.004, tip[1] + 0.04)], False))
        for a in (1.6, 2.9, 4.3):
            d.append(poly(ellipse(P, 0.86 + 0.095 * math.cos(a), 0.86 + 0.095 * math.sin(a), 0.014, steps=10)))
    elif kind == "net":
        for v, (a, b) in ((0.915, (0.45, 0.93)), (0.965, (0.93, 0.45))):
            d.append(poly([P(a, v), P(b, v)], False))
            s = 1 if b > a else -1
            d.append(poly([P(b - s * 0.04, v - 0.022), P(b, v), P(b - s * 0.04, v + 0.022)], False))
        for u, (a, b) in ((0.915, (0.45, 0.93)), (0.965, (0.93, 0.45))):
            d.append(poly([P(u, a), P(u, b)], False))
            s = 1 if b > a else -1
            d.append(poly([P(u - 0.022, b - s * 0.04), P(u, b), P(u + 0.022, b - s * 0.04)], False))
    elif kind == "store":
        for k in range(3):
            v0 = 0.75 + k * 0.08
            d.append(poly([P(0.745, v0), P(0.975, v0), P(0.975, v0 + 0.06), P(0.745, v0 + 0.06)]))
            d.append(poly([P(0.82, v0), P(0.82, v0 + 0.06)], False))
    elif kind == "css":
        for k in range(3):
            o = 0.745 + k * 0.05
            d.append(poly([P(o, o), P(o + 0.13, o), P(o + 0.13, o + 0.13), P(o, o + 0.13)]))
    elif kind == "chip":
        for i in range(3):
            for j in range(3):
                u0, v0 = 0.76 + i * 0.07, 0.76 + j * 0.07
                d.append(poly([P(u0, v0), P(u0 + 0.05, v0), P(u0 + 0.05, v0 + 0.05), P(u0, v0 + 0.05)]))
        for k in range(9):
            t = 0.5 + k * 0.055
            d.append(poly([P(t, 0.94), P(t, 0.99)], False))
            d.append(poly([P(0.94, t), P(0.99, t)], False))
    return " ".join(d)


def plate(i, name, sub, absent, group, kind):
    y = Y0 + i * GAP
    P = on_plate(y)
    top = poly([P(0, 0), P(1, 0), P(1, 1), P(0, 1)])
    left = f"M{CX-W} {y+H} L{CX} {y+2*H} L{CX} {y+2*H+T} L{CX-W} {y+H+T} Z"
    right = f"M{CX} {y+2*H} L{CX+W} {y+H} L{CX+W} {y+H+T} L{CX} {y+2*H+T} Z"
    depth = (N - 1 - i) * (GAP - STACK_GAP)
    n = i + 1
    bx, by = CX + W + 46, y + H
    cls = "plate absent" if absent else f"plate {group}"
    extra = ""
    if kind == "dom":
        # Detail A: the detail circle on DOM and HTML, keyed to the section below.
        cx, cy = P(0.86, 0.86)
        tx, ty = 34, y + 2 * H + 40
        extra = (f'  <a class="detail-ref" href="#detail-a" aria-label="Detail A: the DOM Standard\'s pre-insert beside Crane\'s source">'
                 f'<circle class="detail-ring" cx="{f(cx)}" cy="{f(cy)}" r="44"/>'
                 f'<path class="detail-lead" pathLength="1" d="M{f(cx-38)} {f(cy+22)} L{tx+20} {ty-10}"/>'
                 f'<circle class="detail-tag" cx="{tx}" cy="{ty}" r="19"/><text class="detail-letter" x="{tx}" y="{ty+0.5}">A</text></a>')
    DETAIL.append(extra)
    return f'''  <g class="{cls}" data-part="{n}" style="--depth:{depth};--order:{N-1-i}" tabindex="0" role="button" aria-label="Part {n}: {name}, {sub}">
    <path class="left" d="{left}"/><path class="left-h" d="{left}"/><path class="right" d="{right}"/><path class="top" d="{top}"/>
    <path class="glyph" pathLength="1" d="{glyph(kind, P)}"/>
    <g class="callout"><path class="lead" pathLength="1" d="M{CX+W} {y+H} H{bx-19}"/><circle class="dot" cx="{CX+W}" cy="{y+H}" r="2.6"/>
    <circle class="bal" cx="{bx}" cy="{by}" r="18"/><text class="bal-n" x="{bx}" y="{by+0.5}">{n}</text>
    <text class="name" x="{bx+30}" y="{by-3}">{name}</text><text class="sub" x="{bx+30}" y="{by+19}">{sub}</text></g>
  </g>'''


def fig1():
    height = Y0 + (N - 1) * GAP + 2 * H + T + 12
    out = [f'<svg class="exploded" viewBox="0 0 {VIEW_W} {height}" preserveAspectRatio="xMidYMid meet" role="group" aria-labelledby="fig1-title">',
           '  <title id="fig1-title">Crane drawn as an exploded view: nine stacked plates, from V8 at the base up to the CDP and MCP servers, each marked with its own part geometry, with the top plate, Pixels, drawn as an empty dashed outline because layout and paint are not in 0.1. A detail circle on DOM and HTML points to Detail A.</title>',
           '  <defs><pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line class="hatch-line" x1="0" y1="0" x2="0" y2="6"/></pattern></defs>',
           f'  <path class="axis" d="M{CX} 4 V{height-4}"/>']
    DETAIL.clear()
    for i in reversed(range(N)):
        out.append(plate(i, *PARTS[i]))
    out.append("".join(DETAIL))
    out.append('</svg>')
    return "\n".join(out)


# ------------------------------------------------------- isometric blocks

def iso(ox, oy):
    return lambda u, v, z=0: (ox + (u - v), oy + (u + v) / 2 - z)


def block(I, u0, v0, a, b, h, cls="blk", z0=0):
    """A cuboid: u in [u0, u0+a], v in [v0, v0+b], z in [z0, z0+h]; returns its three visible faces."""
    top = poly([I(u0, v0, z0 + h), I(u0 + a, v0, z0 + h), I(u0 + a, v0 + b, z0 + h), I(u0, v0 + b, z0 + h)])
    front_l = poly([I(u0, v0 + b, z0 + h), I(u0 + a, v0 + b, z0 + h), I(u0 + a, v0 + b, z0), I(u0, v0 + b, z0)])
    front_r = poly([I(u0 + a, v0, z0 + h), I(u0 + a, v0 + b, z0 + h), I(u0 + a, v0 + b, z0), I(u0 + a, v0, z0)])
    return (f'<g class="{cls}"><path class="fl" d="{front_l}"/><path class="fl-h" d="{front_l}"/>'
            f'<path class="fr" d="{front_r}"/><path class="tp" d="{top}"/></g>')


def balloon(x, y, n, cls=""):
    return (f'<circle class="bal {cls}" cx="{f(x)}" cy="{f(y)}" r="13"/>'
            f'<text class="bal-n" x="{f(x)}" y="{f(y+0.5)}">{n}</text>')


def leader(x1, y1, x2, y2):
    return (f'<circle class="dot" cx="{f(x1)}" cy="{f(y1)}" r="2.4"/>'
            f'<path class="lead" pathLength="1" d="M{f(x1)} {f(y1)} L{f(x2)} {f(y2)}"/>')


def label(x, y, text, sub=None, anchor="start"):
    s = f'<text class="name" x="{f(x)}" y="{f(y)}" text-anchor="{anchor}">{text}</text>'
    if sub:
        s += f'<text class="sub" x="{f(x)}" y="{f(y+17)}" text-anchor="{anchor}">{sub}</text>'
    return s


HATCH = '<defs><pattern id="hatch-{id}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line class="hatch-line" x1="0" y1="0" x2="0" y2="6"/></pattern></defs>'


def figure(fid, w, h, title, body):
    return (f'<svg class="fig" viewBox="0 0 {w} {h}" role="img" aria-labelledby="{fid}-t" data-draw>'
            f'<title id="{fid}-t">{title}</title>{HATCH.format(id=fid)}<g style="--hatch:url(#hatch-{fid})">{body}</g></svg>')


def caption_under(I, u, v, z, text, sub=None):
    x, y = I(u, v, z)
    return label(x, y + 22, text, sub, "middle")


def fig_download():
    I = iso(170, 300)
    parts = [block(I, 0, 0, 130, 90, 34, "blk")]
    items = ["bin/crane", "whatwg_snapshot.bin", "lib/libcrane.a", "include/crane.h"]
    for k, name in enumerate(items):
        z = 70 + k * 52
        parts.append(block(I, 25, 20, 80, 50, 12, "blk part", z))
    for k, name in enumerate(items):
        z = 70 + k * 52
        x, y = I(105, 45, z + 6)
        parts.append(leader(x, y, 318, y) + balloon(331, y, k + 1) + f'<text class="path" x="350" y="{f(y + 5)}">{name}</text>')
    x, y = I(130, 45, 17)
    parts.append(leader(x, y, 318, y) + f'<text class="path" x="326" y="{f(y + 5)}">crane-&lt;tag&gt;.tar.gz</text>')
    return figure("fig21", 600, 400, "The release archive drawn apart: bin/crane, the V8 snapshot, libcrane.a and crane.h lifted out of the .tar.gz.", "".join(parts))


def fig_run():
    I = iso(150, 110)
    parts = [block(I, 0, 0, 110, 80, 60, "blk")]
    for k, (txt, sub) in enumerate((("CDP", "127.0.0.1:9222"), ("MCP", "127.0.0.1:9223/mcp"))):
        u, v0 = 110, 16 + k * 36
        port = poly([I(u, v0, 40), I(u, v0 + 22, 40), I(u, v0 + 22, 20), I(u, v0, 20)])
        parts.append(f'<path class="port" d="{port}"/>')
        x, y = I(u, v0 + 11, 30)
        ty = 140 + k * 58
        parts.append(leader(x, y, 330, ty) + f'<text class="name" x="338" y="{f(ty + 5)}">{txt}</text><text class="sub" x="338" y="{f(ty + 26)}">{sub}</text>')
    parts.append(caption_under(I, 110, 80, 0, "crane", "one process"))
    return figure("fig22", 560, 300, "The crane daemon as a block with two ports: CDP on 127.0.0.1:9222 and MCP on 127.0.0.1:9223/mcp.", "".join(parts))


def fig_connect():
    parts = []
    rows = [("A", "g-proto", "Playwright", "CDP :9222", False),
            ("B", "g-proto", "an AI agent", "MCP over stdio", False),
            ("C", "g-eng", "your program", "", True)]
    for k, (letter, g, left, via, inside) in enumerate(rows):
        oy = 40 + k * 150
        I = iso(100, oy)
        parts.append(f'<g class="{g}">')
        parts.append(balloon(18, oy + 40, letter, "keyed"))
        if inside:
            parts.append(block(I, 0, 0, 170, 70, 34, "blk"))
            parts.append(block(I, 80, 16, 70, 38, 14, "blk part", 34))
            parts.append(caption_under(I, 170, 70, 0, left))
            x, y = I(150, 35, 41)
            parts.append(leader(x, y, 370, y) + f'<text class="path" x="378" y="{f(y + 5)}">libcrane.a</text>' + f'<text class="sub" x="378" y="{f(y + 24)}">Zig or C ABI</text>')
        else:
            parts.append(block(I, 0, 0, 70, 50, 28, "blk"))
            parts.append(block(I, 190, -40, 70, 50, 28, "blk"))
            a, b = I(70, 25, 14), I(190, -15, 14)
            parts.append(f'<path class="wire" pathLength="1" d="M{f(a[0])} {f(a[1])} L{f(b[0])} {f(b[1])}"/>')
            parts.append(caption_under(I, 70, 50, 0, left))
            parts.append(caption_under(I, 260, 10, 0, "crane"))
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            parts.append(f'<text class="sub via" x="{f(mx)}" y="{f(my-30)}" text-anchor="middle">{via}</text>')
        parts.append('</g>')
    return figure("fig23", 560, 510, "Three ways in: A, Playwright over CDP to crane; B, an AI agent to crane over MCP; C, your program with libcrane linked inside it.", "".join(parts))


def fig_absent():
    I = iso(250, 40)
    top = poly([I(0, 0), I(200, 0), I(200, 200), I(0, 200)])
    side_l = poly([I(0, 200), I(200, 200), I(200, 200, -18), I(0, 200, -18)], False)
    side_r = poly([I(200, 0), I(200, 0, -18), I(200, 200, -18)], False)
    body = [f'<path class="absent" d="{top} {side_l} {side_r}"/>']
    # Dimension lines: the only measurements Crane can give without layout.
    a, b = I(0, 200, -18), I(200, 200, -18)
    o = 26
    body.append(f'<path class="dim" pathLength="1" d="M{f(a[0]-o*0.45)} {f(a[1]+o)} L{f(b[0]-o*0.45)} {f(b[1]+o)}"/>')
    body.append(f'<path class="ext" d="M{f(a[0])} {f(a[1]+6)} l{f(-o*0.5)} {o+8} M{f(b[0])} {f(b[1]+6)} l{f(-o*0.5)} {o+8}"/>')
    mx, my = (a[0] + b[0]) / 2 - o * 0.45, (a[1] + b[1]) / 2 + o
    body.append(f'<text class="dim-t" x="{f(mx-8)}" y="{f(my+24)}" text-anchor="middle">clientX 0</text>')
    c, d = I(200, 200, -18), I(200, 0, -18)
    body.append(f'<path class="dim" pathLength="1" d="M{f(c[0]+o*0.45)} {f(c[1]+o)} L{f(d[0]+o*0.45)} {f(d[1]+o)}"/>')
    body.append(f'<path class="ext" d="M{f(c[0])} {f(c[1]+6)} l{f(o*0.5)} {o+8} M{f(d[0])} {f(d[1]+6)} l{f(o*0.5)} {o+8}"/>')
    mx, my = (c[0] + d[0]) / 2 + o * 0.45, (c[1] + d[1]) / 2 + o
    body.append(f'<text class="dim-t" x="{f(mx+8)}" y="{f(my+24)}" text-anchor="middle">clientY 0</text>')
    return (f'<svg class="fig absent-fig" viewBox="0 0 500 300" role="img" aria-labelledby="fig3-t" data-draw>'
            f'<title id="fig3-t">The Pixels plate drawn dashed and empty, dimensioned clientX 0 and clientY 0.</title>{"".join(body)}</svg>')


FIGURES = {
    "index.html": {"fig1": fig1, "fig3": fig_absent},
    "get-started/index.html": {"fig21": fig_download, "fig22": fig_run, "fig23": fig_connect},
}

if __name__ == "__main__":
    for page, figs in FIGURES.items():
        path = ROOT / page
        html = path.read_text()
        for name, draw in figs.items():
            pattern = re.compile(rf"<!--{name}:start-->.*?<!--{name}:end-->", re.S)
            if not pattern.search(html):
                raise SystemExit(f"{page}: no <!--{name}:start--> marker")
            html = pattern.sub(lambda _m: f"<!--{name}:start-->\n{draw()}\n<!--{name}:end-->", html)
        path.write_text(html)
        print(f"wrote {', '.join(figs)} into {page}")
    # Stamp the stylesheet and script with a content version so browsers never serve a stale copy.
    import hashlib
    version = hashlib.sha1((ROOT / "assets/site.css").read_bytes() + (ROOT / "assets/site.js").read_bytes()).hexdigest()[:8]
    for page in FIGURES:
        path = ROOT / page
        html = re.sub(r"(site\.(?:css|js))\?v=[0-9a-f]+", rf"\1?v={version}", path.read_text())
        path.write_text(html)
    print(f"asset version {version}")
