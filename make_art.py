"""Draws the profile's pictures (dark and light). Run: python make_art.py"""
import math
SERIF = "Georgia,'Times New Roman',serif"
MONO = "ui-monospace,SFMono-Regular,Consolas,Menlo,monospace"
SANS = "-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
THEMES = {
    "dark": dict(a="#07131f", b="#0b2233", ink="#eef6fa", soft="#93aebd", line="#1d3d50", main="#5fd0e0", warm="#ffb454", card="#0b1c29"),
    "light": dict(a="#f7fafb", b="#e3eef2", ink="#0c2230", soft="#4a6474", line="#bfd3dc", main="#0f7f93", warm="#b8600b", card="#ffffff"),
}
def path(pts): return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)

def knot(cx, cy):
    """A tangle that comes undone into a straight line."""
    pts = []
    for k in range(900):  # the tangle
        u = k / 899 * 2 * math.pi
        r = 78 + 42 * math.sin(5 * u + .6) + 22 * math.sin(11 * u)
        pts.append((cx + r * 1.15 * math.cos(3 * u + .4 * math.sin(4 * u)), cy + r * math.sin(4 * u + .5)))
    x0, y0 = pts[-1]
    for k in range(1, 61):  # loosening: smaller and smaller waves
        v = k / 60; e = v * v * (3 - 2 * v)
        pts.append((x0 + (cx + 235 - x0) * v, y0 + (cy - y0) * e + 46 * math.sin(v * 11) * (1 - v) ** 1.3 * min(1, v * 6)))
    return pts + [(cx + 345, cy)]

def hero(t):
    p = path(knot(800, 200))
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 400" role="img" aria-label="Ratul Tarafder. I build things.">',
         f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["a"]}"/><stop offset="1" stop-color="{t["b"]}"/></linearGradient>'
         f'<linearGradient id="l" gradientUnits="userSpaceOnUse" x1="660" y1="0" x2="1060" y2="0"><stop offset=".45" stop-color="{t["soft"]}"/><stop offset="1" stop-color="{t["warm"]}"/></linearGradient></defs>',
         '<style>.d{stroke-dasharray:1;stroke-dashoffset:1;animation:d 5s cubic-bezier(.4,0,.2,1) forwards}.e{opacity:0;animation:e .4s 4.7s forwards}@keyframes d{to{stroke-dashoffset:0}}@keyframes e{to{opacity:1}}'
         '@media(prefers-reduced-motion:reduce){.d{animation:none;stroke-dashoffset:0}.e{animation:none;opacity:1}}</style>',
         '<rect width="1200" height="400" rx="18" fill="url(#g)"/>',
         f'<path class="d" pathLength="1" d="{p}" fill="none" stroke="url(#l)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>',
         f'<circle class="e" cx="1145" cy="200" r="9" fill="{t["warm"]}"/>',
         f'<text x="60" y="112" font-family="{SANS}" font-size="24" fill="{t["soft"]}">Ratul Tarafder</text>',
         f'<text x="56" y="206" font-family="{SERIF}" font-size="82" fill="{t["ink"]}">I build things.</text>',
         f'<text x="60" y="262" font-family="{SANS}" font-size="25" fill="{t["ink"]}">Give me a messy problem.</text>',
         f'<text x="60" y="296" font-family="{SANS}" font-size="25" fill="{t["ink"]}">I will hand you something that works.</text></svg>']
    return "\n".join(o)

STOPS = [("JAN 2025", "Chroma.Calo", ["Particle detector,", "simulated in Geant4"]),
         ("NOV 2025", "NomadiCircle", ["Travel site for places", "off the tourist map"]),
         ("2026", "Thesis, IISER Pune", ["Put four AI weather", "models to the test"]),
         ("DEC 2026", "Lara 0.1.0", ["Video editor with an AI", "that edits the timeline"])]
def log(t):
    pos = [(140, 205), (430, 150), (735, 178), (1035, 96)]
    f = lambda x: 150 + 45 * math.sin(x / 150) - (x - 600) * .06
    pos = [(x, f(x)) for x, _ in pos]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 330" role="img" aria-label="Project track, 2025 to 2026"><rect x=".5" y=".5" width="1199" height="329" rx="18" fill="{t["card"]}" stroke="{t["line"]}"/>']
    for k in range(1, 12): o.append(f'<path d="M{k*100},1V329" stroke="{t["line"]}" opacity=".45"/>')
    for k in range(1, 4): o.append(f'<path d="M1,{k*82}H1199" stroke="{t["line"]}" opacity=".45"/>')
    o.append(f'<path d="{path([(x, f(x)) for x in range(40, 1165, 8)])}" fill="none" stroke="{t["main"]}" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/>')
    for i, ((x, y), (d, n, about)) in enumerate(zip(pos, STOPS)):
        last = i == len(STOPS) - 1; c = t["warm"] if last else t["main"]
        if last: o.append(f'<circle cx="{x}" cy="{y:.0f}" r="10" fill="none" stroke="{c}"><animate attributeName="r" values="10;26" dur="2.6s" repeatCount="indefinite"/><animate attributeName="opacity" values=".9;0" dur="2.6s" repeatCount="indefinite"/></circle>')
        o.append(f'<circle cx="{x}" cy="{y:.0f}" r="9" fill="{t["card"]}" stroke="{c}" stroke-width="4"/>'
                 f'<text x="{x}" y="{y-26:.0f}" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{c}">{d}</text>'
                 f'<text x="{x}" y="{y+46:.0f}" text-anchor="middle" font-family="{SERIF}" font-size="26" fill="{t["ink"]}">{n}</text>')
        for j, l in enumerate(about): o.append(f'<text x="{x}" y="{y+72+j*21:.0f}" text-anchor="middle" font-family="{SANS}" font-size="16" fill="{t["soft"]}">{l}</text>')
    return "\n".join(o + ["</svg>"])

for name, t in THEMES.items():
    open(f"assets/hero-{name}.svg", "w", encoding="utf8", newline="\n").write(hero(t))
    open(f"assets/track-{name}.svg", "w", encoding="utf8", newline="\n").write(log(t))
