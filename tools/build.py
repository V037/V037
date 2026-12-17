"""Generates the animated SVG tiles in ../assets used by README.md.

Run:  python tools/build.py
Edit the CONTENT section below to change text, stack or projects.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ICONS = Path(__file__).resolve().parent / "icons"

# ---------------------------------------------------------------- CONTENT
NAME = "Valentino"
HANDLE = "V037"
TAGLINE = "ELECTRONICS · ROBOTICS · PROGRAMMING"

STACK = [  # (icon file, label, note)
    ("rust", "Rust", "main language"),
    ("cplusplus", "C++", "systems"),
    ("c", "C", "low-level"),
    ("dotnet", "C#", ".NET / Unity"),
    ("python", "Python", "bindings & scripts"),
    ("espressif", "ESP32", "embedded"),
    ("unity", "Unity", "game dev"),
    ("tensorflow", "AI / ML", "experiments"),
]

# ---------------------------------------------------------------- STYLE
W = 1340
BG = "#0a0e0d"
PANEL = "#0c1110"
LINE = "#1a2523"
TEAL = "#56F0C1"
TEAL_DIM = "#1f5a49"
TEXT = "#e9f6f2"
MUTED = "#7d8f8a"
SANS = "'Segoe UI', 'Inter', 'Helvetica Neue', Arial, sans-serif"
MONO = "'Cascadia Code', 'Fira Code', Consolas, 'Courier New', monospace"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(w, h, body, style=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>
  .sans {{ font-family: {SANS}; }}
  .mono {{ font-family: {MONO}; }}
  @keyframes blink {{ 0%, 49% {{ opacity: 1 }} 50%, 100% {{ opacity: 0 }} }}
  @keyframes pulse {{ 0%, 100% {{ opacity: .25 }} 50% {{ opacity: 1 }} }}
{style}
</style>
<defs>
  <pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse">
    <circle cx="1" cy="1" r="1" fill="{TEAL}" opacity=".07"/>
  </pattern>
</defs>
<rect width="{w}" height="{h}" fill="{BG}"/>
{body}
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" fill="none" stroke="{LINE}"/>
</svg>
"""


def icon_path(name):
    text = (ICONS / f"{name}.svg").read_text(encoding="utf-8")
    return re.search(r'<path d="([^"]+)"', text).group(1)


def section_label(x, y, label, right=None, w=W):
    out = f'<text x="{x}" y="{y}" class="mono" font-size="17" fill="{MUTED}"><tspan fill="{TEAL}">//</tspan> {esc(label)}</text>'
    if right:
        out += f'<text x="{w - 32}" y="{y}" class="mono" font-size="13" fill="{MUTED}" text-anchor="end" opacity=".7">{esc(right)}</text>'
    return out


# ---------------------------------------------------------------- HEADER
def header():
    h = 400
    # PCB traces: (path, duration)
    traces = [
        ("M0 70 H260 L300 110 H700 L723 133 H916", 5),
        ("M0 340 H200 L225 315 H460 L485 340 H760 L800 300 V273 H916", 6),
        ("M1340 70 H1260 L1230 100 V133 H1184", 4.5),
        ("M1340 189 H1184", 3.5),
        ("M1340 340 H1260 L1230 310 V273 H1184", 5.5),
        ("M1041 0 V96", 3),
        ("M1069 400 V314", 3.2),
    ]
    style = """
  .trace { fill: none; stroke: #1f5a49; stroke-width: 2; }
  .spark { fill: none; stroke: #56F0C1; stroke-width: 3; stroke-linecap: round;
           stroke-dasharray: 26 1400; animation: run linear infinite; filter: drop-shadow(0 0 4px #56F0C1); }
  @keyframes run { from { stroke-dashoffset: 1426 } to { stroke-dashoffset: 0 } }
  .wave { animation: scroll 4s linear infinite; }
  @keyframes scroll { from { transform: translateX(0) } to { transform: translateX(-200px) } }
  .cursor { animation: blink 1s step-end infinite; }
  .led { animation: pulse 1.6s ease-in-out infinite; }
  .led2 { animation: pulse 1.6s ease-in-out .8s infinite; }
  .fade { animation: rise .9s ease-out both; }
  .fade2 { animation: rise .9s ease-out .25s both; }
  .fade3 { animation: rise .9s ease-out .5s both; }
  @keyframes rise { from { opacity: 0; transform: translateY(10px) } to { opacity: 1; transform: none } }
"""
    body = [f'<rect width="{W}" height="{h}" fill="url(#dots)"/>']
    for i, (d, dur) in enumerate(traces):
        body.append(f'<path class="trace" d="{d}"/>')
        body.append(f'<path class="spark" d="{d}" style="animation-duration:{dur}s;animation-delay:-{i * 0.7}s"/>')
    # microcontroller chip on the right
    cx, cy, cw, ch = 930, 110, 240, 190
    pins = []
    for i in range(8):
        px = cx + 22 + i * 28
        pins.append(f'<rect x="{px}" y="{cy - 14}" width="10" height="14" fill="{TEAL_DIM}"/>')
        pins.append(f'<rect x="{px}" y="{cy + ch}" width="10" height="14" fill="{TEAL_DIM}"/>')
    for i in range(6):
        py = cy + 18 + i * 28
        pins.append(f'<rect x="{cx - 14}" y="{py}" width="14" height="10" fill="{TEAL_DIM}"/>')
        pins.append(f'<rect x="{cx + cw}" y="{py}" width="14" height="10" fill="{TEAL_DIM}"/>')
    body += pins
    body.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="10" fill="#0f1716" stroke="{TEAL_DIM}" stroke-width="2"/>')
    body.append(f'<circle cx="{cx + 22}" cy="{cy + 22}" r="6" fill="none" stroke="{TEAL_DIM}" stroke-width="2"/>')
    body.append(f'<text x="{cx + cw / 2}" y="{cy + 108}" class="mono" font-size="46" font-weight="700" fill="{TEAL}" text-anchor="middle" letter-spacing="4">{HANDLE}</text>')
    body.append(f'<text x="{cx + cw / 2}" y="{cy + 140}" class="mono" font-size="13" fill="{MUTED}" text-anchor="middle" letter-spacing="2">MCU · REV 2026</text>')
    body.append(f'<circle class="led" cx="{cx + cw - 24}" cy="{cy + 24}" r="6" fill="{TEAL}" style="filter:drop-shadow(0 0 6px {TEAL})"/>')
    body.append(f'<circle class="led2" cx="{cx + cw - 44}" cy="{cy + 24}" r="6" fill="#ff5f6d" style="filter:drop-shadow(0 0 6px #ff5f6d)"/>')

    # text block
    body.append(f'<g class="fade"><text x="64" y="150" class="mono" font-size="20" fill="{TEAL}">&gt; hello, world<tspan class="cursor">_</tspan></text></g>')
    body.append(f'<g class="fade2"><text x="60" y="232" class="sans" font-size="84" font-weight="700" fill="{TEXT}" letter-spacing="-1">{NAME}</text></g>')
    body.append(f'<g class="fade3"><text x="64" y="276" class="mono" font-size="18" fill="{MUTED}" letter-spacing="3">{esc(TAGLINE)}</text></g>')

    # oscilloscope wave along bottom
    pts = []
    import math
    for x in range(0, W + 220, 4):
        y = 372 + 10 * math.sin(x / 200 * 2 * math.pi) * (0.6 + 0.4 * math.sin(x / 200 * math.pi * 2 * 3))
        pts.append(f"{x},{y:.1f}")
    body.append(f'<line x1="0" y1="372" x2="{W}" y2="372" stroke="{LINE}"/>')
    body.append(f'<g class="wave"><polyline points="{" ".join(pts)}" fill="none" stroke="{TEAL}" stroke-width="2" opacity=".8" style="filter:drop-shadow(0 0 3px {TEAL})"/></g>')
    return svg(W, h, "\n".join(body), style)


# ---------------------------------------------------------------- STACK
def stack():
    head, row, cols = 64, 96, 4
    rows = (len(STACK) + cols - 1) // cols
    h = head + rows * row
    cw = W / cols
    style = "".join(
        f"  .l{i} {{ animation: pulse 2.4s ease-in-out {i * 0.3:.1f}s infinite; }}\n" for i in range(len(STACK))
    )
    body = [section_label(32, 40, "stack", "8 modules loaded")]
    body.append(f'<line x1="0" y1="{head}" x2="{W}" y2="{head}" stroke="{LINE}"/>')
    for r in range(1, rows):
        body.append(f'<line x1="0" y1="{head + r * row}" x2="{W}" y2="{head + r * row}" stroke="{LINE}"/>')
    for c in range(1, cols):
        body.append(f'<line x1="{c * cw}" y1="{head}" x2="{c * cw}" y2="{h}" stroke="{LINE}"/>')
    for i, (ic, label, note) in enumerate(STACK):
        r, c = divmod(i, cols)
        x, y = c * cw, head + r * row
        body.append(f'<g transform="translate({x + 32} {y + 30}) scale(1.5)"><path d="{icon_path(ic)}" fill="{TEXT}"/></g>')
        body.append(f'<text x="{x + 88}" y="{y + 48}" class="sans" font-size="24" font-weight="600" fill="{TEXT}">{esc(label)}</text>')
        body.append(f'<text x="{x + 88}" y="{y + 72}" class="mono" font-size="13" fill="{MUTED}">{esc(note)}</text>')
        body.append(f'<circle class="l{i}" cx="{x + cw - 28}" cy="{y + 28}" r="4" fill="{TEAL}"/>')
    return svg(W, h, "\n".join(body), style)


# ---------------------------------------------------------------- LABEL STRIP
def strip(label, right):
    h = 64
    return svg(W, h, section_label(32, 40, label, right))


# ---------------------------------------------------------------- PROJECT CARDS
def card(title, desc_lines, tags, art, style):
    w, h = W // 2, 320
    body = [f'<rect width="{w}" height="{h}" fill="url(#dots)"/>', art]
    y = 214
    body.append(f'<text x="36" y="{y}" class="sans" font-size="34" font-weight="700" fill="{TEXT}">{esc(title)}</text>')
    for i, line in enumerate(desc_lines):
        body.append(f'<text x="36" y="{y + 34 + i * 26}" class="sans" font-size="19" fill="{MUTED}">{esc(line)}</text>')
    tx = w - 32
    for t in reversed(tags):
        tw = 14 + len(t) * 8.4
        tx -= tw
        body.append(f'<rect x="{tx}" y="28" width="{tw}" height="28" rx="14" fill="none" stroke="{TEAL_DIM}"/>')
        body.append(f'<text x="{tx + tw / 2}" y="47" class="mono" font-size="13" fill="{TEAL}" text-anchor="middle">{esc(t)}</text>')
        tx -= 8
    body.append(f'<text x="36" y="48" class="mono" font-size="13" fill="{MUTED}">↗ open repo</text>')
    return svg(w, h, "\n".join(body), style)


def ferriseye():
    # a "screen" of windows; crosshair scans, then locks on the target
    style = """
  .scan { animation: scan 4s ease-in-out infinite; }
  @keyframes scan {
    0% { transform: translate(60px, 80px) } 30% { transform: translate(300px, 110px) }
    55% { transform: translate(170px, 70px) } 75%, 100% { transform: translate(488px, 114px) } }
  .lock { animation: lock 4s ease-in-out infinite; }
  @keyframes lock { 0%, 74% { opacity: 0 } 78%, 96% { opacity: 1 } 100% { opacity: 0 } }
  .ms { animation: lock 4s ease-in-out infinite; }
"""
    art = []
    blocks = [(60, 84, 120, 60), (196, 84, 90, 26), (196, 118, 90, 26), (302, 84, 140, 60),
              (60, 152, 200, 10), (276, 152, 166, 10), (458, 84, 60, 60)]
    for x, y, bw, bh in blocks:
        art.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="4" fill="#111a18" stroke="{LINE}"/>')
    # target template (the image being searched)
    art.append(f'<rect x="470" y="96" width="36" height="36" rx="4" fill="{TEAL_DIM}"/>')
    art.append(f'<path d="M478 122 l8 -10 l6 6 l6 -8 l6 12 z" fill="{TEAL}"/>')
    art.append(f'<g class="lock"><path d="M462 98 v-10 h10 M504 88 h10 v10 M514 130 v10 h-10 M472 140 h-10 v-10" fill="none" stroke="{TEAL}" stroke-width="3"/></g>')
    art.append(f'<text class="ms mono" x="462" y="182" font-size="14" fill="{TEAL}">match 0.99 · 3ms</text>')
    art.append(
        f'<g class="scan"><circle r="16" fill="none" stroke="{TEAL}" stroke-width="2" opacity=".9"/>'
        f'<path d="M-26 0 h14 M12 0 h14 M0 -26 v14 M0 12 v14" stroke="{TEAL}" stroke-width="2"/></g>'
    )
    return card("FerrisEye", ["Find an image on screen in milliseconds.", "Rust crate, Python extension, C DLL + OCR."],
                ["Rust", "Python", "OCR"], "\n".join(art), style)


def rustyclicker():
    style = """
  .ring { transform-box: fill-box; transform-origin: center; animation: ring 1.2s ease-out infinite; }
  .ring2 { animation-delay: .6s; }
  @keyframes ring { from { transform: scale(.2); opacity: .9 } to { transform: scale(2.4); opacity: 0 } }
  .ptr { transform-box: fill-box; transform-origin: 0 0; animation: press .6s ease-in-out infinite; }
  @keyframes press { 0%, 100% { transform: scale(1) } 50% { transform: scale(.88) } }
"""
    art = [
        f'<circle class="ring" cx="470" cy="120" r="22" fill="none" stroke="{TEAL}" stroke-width="2"/>',
        f'<circle class="ring ring2" cx="470" cy="120" r="22" fill="none" stroke="{TEAL}" stroke-width="2"/>',
        f'<g class="ptr"><path d="M470 120 l0 52 l13 -12 l10 22 l10 -5 l-10 -21 l18 -1 z" fill="{TEXT}" stroke="{BG}" stroke-width="2"/></g>',
        f'<text x="60" y="110" class="mono" font-size="15" fill="{MUTED}">interval <tspan fill="{TEAL}">10ms</tspan></text>',
        f'<text x="60" y="136" class="mono" font-size="15" fill="{MUTED}">mode     <tspan fill="{TEAL}">image-detect</tspan></text>',
        f'<text x="60" y="162" class="mono" font-size="15" fill="{MUTED}">status   <tspan fill="{TEAL}">running<tspan style="animation: blink 1s step-end infinite">█</tspan></tspan></text>',
    ]
    return card("RustyClicker", ["Modern, lightweight auto clicker", "with image detection."],
                ["Rust", "Windows"], "\n".join(art), style)


# ---------------------------------------------------------------- FOOTER
def footer():
    h = 240
    style = """
  .eye { animation: look 5s ease-in-out infinite; }
  @keyframes look { 0%, 40%, 100% { transform: translateX(0) } 50%, 80% { transform: translateX(6px) } }
  .bl { transform-box: fill-box; transform-origin: center; animation: bl 4s infinite; }
  @keyframes bl { 0%, 92%, 100% { transform: scaleY(1) } 95% { transform: scaleY(.1) } }
  .ant { animation: pulse 1s ease-in-out infinite; }
  .bob { animation: bob 3s ease-in-out infinite; }
  @keyframes bob { 0%, 100% { transform: translateY(0) } 50% { transform: translateY(-6px) } }
"""
    # small original robot, drawn in rects
    rx, ry = 1090, 30
    robot = f"""<g transform="translate({rx} {ry})"><g class="bob">
  <line x1="70" y1="10" x2="70" y2="34" stroke="{TEAL_DIM}" stroke-width="4"/>
  <circle class="ant" cx="70" cy="10" r="7" fill="{TEAL}" style="filter:drop-shadow(0 0 6px {TEAL})"/>
  <rect x="20" y="34" width="100" height="80" rx="14" fill="#101917" stroke="{TEAL_DIM}" stroke-width="3"/>
  <rect x="34" y="52" width="72" height="40" rx="8" fill="{BG}"/>
  <g class="bl"><g class="eye"><rect x="46" y="64" width="14" height="16" rx="3" fill="{TEAL}"/><rect x="80" y="64" width="14" height="16" rx="3" fill="{TEAL}"/></g></g>
  <rect x="8" y="62" width="12" height="26" rx="4" fill="{TEAL_DIM}"/>
  <rect x="120" y="62" width="12" height="26" rx="4" fill="{TEAL_DIM}"/>
  <rect x="40" y="120" width="60" height="44" rx="8" fill="#101917" stroke="{TEAL_DIM}" stroke-width="3"/>
  <circle class="ant" cx="58" cy="142" r="4" fill="{TEAL}"/><circle cx="74" cy="142" r="4" fill="{TEAL_DIM}"/><circle cx="90" cy="142" r="4" fill="{TEAL_DIM}"/>
</g></g>"""
    body = [
        f'<rect width="{W}" height="{h}" fill="url(#dots)"/>',
        robot,
        f'<text x="36" y="96" class="sans" font-size="28" font-weight="600" fill="{TEXT}">Thanks for stopping by.</text>',
        f'<text x="36" y="130" class="sans" font-size="18" fill="{MUTED}">Every tile here is a hand-built SVG: no external services, no rate limits.</text>',
        f'<line x1="0" y1="{h - 48}" x2="{W}" y2="{h - 48}" stroke="{LINE}"/>',
        f'<text x="{W / 2}" y="{h - 18}" class="mono" font-size="14" fill="{MUTED}" text-anchor="middle">github.com/{HANDLE}</text>',
    ]
    return svg(W, h, "\n".join(body), style)


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    files = {
        "header.svg": header(),
        "stack.svg": stack(),
        "projects.svg": strip("featured projects", "click a card"),
        "ferriseye.svg": ferriseye(),
        "rustyclicker.svg": rustyclicker(),
        "footer.svg": footer(),
    }
    for name, content in files.items():
        (ASSETS / name).write_text(content, encoding="utf-8")
        print("wrote", name, len(content), "bytes")
