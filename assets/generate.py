"""Generate the animated SVGs for the HARSH-0000 GitHub profile README.

Each image comes in a dark and a light variant (served with <picture> and
prefers-color-scheme). Animation is pure CSS inside the SVG, so it runs on GitHub.
"""
import os
import sys
from html import escape

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

DOORS = [  # colour, short label, title, project count
    ("#3d6bff", "AGENTS", "Agents", "3 projects"),
    ("#7fb88f", "GROUNDED RAG", "Grounded RAG", "5 projects"),
    ("#f0ad38", "VISION & 3D", "Vision & 3D", "4 projects"),
    ("#e2603f", "DATA & ML", "Data & ML", "5 projects"),
]
THEMES = {
    "dark": dict(bg="#121418", surface="#1e222a", ink="#efece6", ink2="#c3c1bb", muted="#8b909a",
                 floor="#0c0e12", frame="#2a2f3a", glow="#fff1cc", line="rgba(239,236,230,.12)",
                 keytop="#2a2f3a", keyside="#14171c", panel="rgba(0,0,0,.18)"),
    "light": dict(bg="#eeebe4", surface="#f8f6f1", ink="#16171a", ink2="#3d3f44", muted="#6c6d70",
                  floor="#e2ddd2", frame="#cfc8ba", glow="#fffaf0", line="rgba(22,23,26,.12)",
                  keytop="#fbfaf7", keyside="#cfcabe", panel="rgba(0,0,0,.12)"),
}
SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
REDUCED = "@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }"


def arch(x, base, w, h):
    r = w / 2
    return f"M{x},{base} V{base - h + r} A{r},{r} 0 0 1 {x + w},{base - h + r} V{base} Z"


def door(i, x, base, w, h, t, color, cls, number=True, label=None):
    """A 3D-looking arched door: frame, lit doorway, swinging leaf, light spill on the floor."""
    gid = f"g{cls}{i}"
    leaf_dark = f"{color}"
    parts = [
        f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{t["glow"]}"/><stop offset="1" stop-color="{color}" stop-opacity=".55"/></linearGradient>'
        f'<linearGradient id="{gid}s" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{color}" stop-opacity=".55"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></linearGradient></defs>',
        # light spill on the floor, in perspective
        f'<polygon class="spill {cls}{i}" points="{x},{base} {x + w},{base} {x + w + w * .55},{base + h * .5} {x - w * .55},{base + h * .5}" fill="url(#{gid}s)"/>',
        # frame and lit doorway
        f'<path d="{arch(x - 7, base, w + 14, h + 7)}" fill="{t["frame"]}"/>',
        f'<path d="{arch(x, base, w, h)}" fill="url(#{gid})"/>',
        # the leaf swings on its left hinge
        f'<g class="leaf {cls}{i}">',
        f'<path d="{arch(x, base, w, h)}" fill="{leaf_dark}"/>',
        f'<rect x="{x + w * .16}" y="{base - h + w * .62}" width="{w * .68}" height="{h * .34}" rx="{w * .1}" fill="{t["panel"]}"/>',
        f'<rect x="{x + w * .16}" y="{base - h * .44}" width="{w * .68}" height="{h * .34}" rx="{w * .06}" fill="{t["panel"]}"/>',
        f'<circle cx="{x + w * .82}" cy="{base - h * .47}" r="{max(2.5, w * .045)}" fill="#f0ad38"/>',
    ]
    if number:
        parts.append(f'<text x="{x + w / 2}" y="{base - h + w * .62 + h * .25}" text-anchor="middle" font-family="{SANS}" '
                     f'font-weight="800" font-size="{w * .34}" fill="{t["panel"]}">{label or f"0{i + 1}"}</text>')
    parts.append('</g>')
    return "\n".join(parts)


def door_css(cls, n, period, slot_open, slot_hold, slot_close, delays):
    """Each door opens in its own time slot: swing open, hold, swing shut."""
    rules = [
        f".leaf.{cls}0, .leaf.{cls}1, .leaf.{cls}2, .leaf.{cls}3 {{ transform-box: fill-box; transform-origin: 0% 50%; }}",
        f"@keyframes {cls}open {{ 0%, {slot_open[0]}% {{ transform: none; }} {slot_open[1]}%, {slot_hold}% {{ transform: scaleX(.2) skewY(-9deg); }} {slot_close}%, 100% {{ transform: none; }} }}",
        f"@keyframes {cls}spill {{ 0%, {slot_open[0]}% {{ opacity: 0; }} {slot_open[1]}%, {slot_hold}% {{ opacity: 1; }} {slot_close}%, 100% {{ opacity: 0; }} }}",
        f".spill {{ opacity: 0; }}",
    ]
    for i in range(n):
        d = delays[i]
        rules.append(f".leaf.{cls}{i} {{ animation: {cls}open {period}s cubic-bezier(.65,0,.35,1) {d}s infinite; }}")
        rules.append(f".spill.{cls}{i} {{ animation: {cls}spill {period}s cubic-bezier(.65,0,.35,1) {d}s infinite; }}")
    return "\n".join(rules)


def write(name, svg):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)


# ---------------------------------------------------------------- hero
def hero(theme):
    t = THEMES[theme]
    W, H = 1200, 440
    roles = ["Data Scientist", "AI/ML Engineer", "Forward Deployed Engineer"]
    base, dw, dh, gap, x0 = 340, 84, 182, 32, 676
    doors_svg = []
    labels = []
    for i, (c, lab, _, _) in enumerate(DOORS):
        x = x0 + i * (dw + gap)
        doors_svg.append(door(i, x, base, dw, dh, t, c, "h"))
        labels.append(f'<text x="{x + dw / 2}" y="{base - dh - 22}" text-anchor="middle" font-family="{MONO}" font-size="11" '
                      f'letter-spacing="1.5" fill="{t["muted"]}">0{i + 1} · {["AGENTS", "RAG", "VISION", "DATA"][i]}</text>')
    role_txt = "\n".join(
        f'<text class="role r{i}" x="96" y="319" font-family="{SANS}" font-weight="800" font-size="31" fill="{t["ink"]}">{escape(r)}</text>'
        for i, r in enumerate(roles))
    css = f"""
{door_css('h', 4, 12, (2, 7), 19, 25, [0, 3, 6, 9])}
.role {{ transform-box: fill-box; transform-origin: 50% 50%; opacity: 0; animation: flip 9s cubic-bezier(.65,0,.35,1) infinite; }}
.r1 {{ animation-delay: 3s; }} .r2 {{ animation-delay: 6s; }}
@keyframes flip {{ 0% {{ opacity: 0; transform: scaleY(0); }} 4%, 30% {{ opacity: 1; transform: scaleY(1); }} 34%, 100% {{ opacity: 0; transform: scaleY(0); }} }}
.cord {{ transform-box: view-box; transform-origin: 1156px 0px; animation: swing 3.2s ease-in-out infinite alternate; }}
@keyframes swing {{ from {{ transform: rotate(-5deg); }} to {{ transform: rotate(5deg); }} }}
.caret {{ animation: blink 1s steps(1) infinite; }}
@keyframes blink {{ 50% {{ opacity: 0; }} }}
{REDUCED}
"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Harsh Sharma: AI/ML engineer. Four doors open one after another: Agents, Grounded RAG, Vision and 3D, Data and ML.">
<style>{css}</style>
<rect width="{W}" height="{H}" rx="26" fill="{t['bg']}"/>
<rect x="640" y="{base}" width="{W - 640 - 26}" height="{H - base - 26}" fill="{t['floor']}"/>
<line x1="640" y1="{base}" x2="{W - 26}" y2="{base}" stroke="{t['line']}"/>
<defs><clipPath id="floorclip"><rect x="640" y="{base}" width="{W - 640 - 26}" height="{H - base - 26}"/></clipPath></defs>
<g clip-path="url(#floorclip)">{''.join(f'<line x1="{x0 - 20 + k * 58}" y1="{base}" x2="{x0 - 200 + k * 100}" y2="{H - 26}" stroke="{t["line"]}"/>' for k in range(9))}</g>
<text x="64" y="104" font-family="{MONO}" font-size="14" letter-spacing="1.6" fill="{t['muted']}">B.TECH AI &amp; ML '27 · PUNE · GATE QUALIFIED</text>
<text x="62" y="186" font-family="{SANS}" font-weight="800" font-size="76" letter-spacing="-2.5" fill="{t['ink']}">Hi, I'm Harsh.</text>
<text x="64" y="244" font-family="{SANS}" font-size="22" fill="{t['muted']}">I ship measured AI systems, as a</text>
<rect x="64" y="266" width="500" height="76" rx="14" fill="{t['surface']}"/>
<line x1="64" y1="304" x2="564" y2="304" stroke="{t['line']}"/>
<rect x="78" y="292" width="4" height="24" rx="2" fill="#3d6bff" class="caret"/>
{role_txt}
<text x="64" y="388" font-family="{SANS}" font-size="17" fill="{t['ink2']}">Routes before it reasons. Grounds before it answers.</text>
<text x="64" y="412" font-family="{SANS}" font-size="17" fill="{t['ink2']}">Gets measured before it gets a bullet point.</text>
{''.join(labels)}
{''.join(doors_svg)}
<g class="cord">
<line x1="1156" y1="0" x2="1156" y2="92" stroke="{t['muted']}" stroke-width="2"/>
<rect x="1147" y="92" width="18" height="30" rx="9" fill="#f0ad38"/>
<rect x="1147" y="108" width="18" height="14" rx="7" fill="#b77410" opacity=".5"/>
</g>
</svg>"""


# ------------------------------------------------------- clickable doors
def door_card(theme, i):
    t = THEMES[theme]
    c, lab, title, count = DOORS[i]
    W, H = 260, 330
    x, base, w, h = 80, 250, 100, 200
    css = f"""
{door_css('c', 1, 8, (8, 20), 52, 66, [0])}
.hint {{ animation: hint 8s ease-in-out infinite; }}
@keyframes hint {{ 0%, 8%, 66%, 100% {{ opacity: .55; }} 20%, 52% {{ opacity: 1; }} }}
{REDUCED}
"""
    # stagger the four cards so they never open together
    css = css.replace("0s infinite", f"{-i * 2}s infinite").replace("8s ease-in-out infinite", f"8s ease-in-out {-i * 2}s infinite")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Door 0{i + 1}: {escape(title)}, {count}. Click to open.">
<style>{css}</style>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="22" fill="{t['bg']}" stroke="{t['line']}"/>
<rect x="14" y="{base}" width="{W - 28}" height="18" rx="4" fill="{t['floor']}"/>
<text x="{W / 2}" y="34" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="1.6" fill="{t['muted']}">DOOR 0{i + 1}</text>
{door(0, x, base, w, h, t, c, 'c', label=f'0{i + 1}')}
<text x="{W / 2}" y="296" text-anchor="middle" font-family="{SANS}" font-weight="800" font-size="22" fill="{t['ink']}">{escape(title)}</text>
<text class="hint" x="{W / 2}" y="318" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{c}">{count} · click to walk in →</text>
</svg>"""


# ---------------------------------------------------------- receipts strip
RECEIPTS = [
    ("#3d6bff", "<10 s", "complex-query latency · IRIUM"),
    ("#7fb88f", "90%", "on a 40-question eval · HR Policy CRAG"),
    ("#f0ad38", "~230×", "smaller per domain · Vision Router"),
    ("#e2603f", "87.88%", "F1 on 1,580 pairs · Solvendo"),
    ("#f0ad38", "40%", "less training time · Zidio internship"),
    ("#f0ad38", "86%", "test accuracy · Brain Tumour MRI"),
    ("#3d6bff", "200+", "LeetCode problems solved"),
    ("#7fb88f", "Springer", "IRIUM paper · 2026 conference"),
]


def receipts(theme):
    t = THEMES[theme]
    W, H = 1200, 96
    items, x = [], 0
    for c, big, small in RECEIPTS:
        bw = len(big) * 21 + 22
        sw = len(small) * 7.4 + 64
        items.append(f'<circle cx="{x + 8}" cy="44" r="6" fill="{c}"/>'
                     f'<text x="{x + 24}" y="56" font-family="{SANS}" font-weight="800" font-size="32" letter-spacing="-1" fill="{t["ink"]}">{escape(big)}</text>'
                     f'<text x="{x + 24 + bw}" y="52" font-family="{MONO}" font-size="13" fill="{t["muted"]}">{escape(small)}</text>')
        x += 24 + bw + sw
    loop = x
    strip = "".join(items)
    css = f"""
.track {{ animation: slide {loop / 45:.1f}s linear infinite; }}
@keyframes slide {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-{loop}px); }} }}
{REDUCED}
"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Results: {escape('; '.join(b + ' ' + s for _, b, s in RECEIPTS))}">
<style>{css}</style>
<defs><clipPath id="clip"><rect x="0" y="0" width="{W}" height="{H}" rx="18"/></clipPath>
<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{t['bg']}"/><stop offset=".06" stop-color="{t['bg']}" stop-opacity="0"/><stop offset=".94" stop-color="{t['bg']}" stop-opacity="0"/><stop offset="1" stop-color="{t['bg']}"/></linearGradient></defs>
<g clip-path="url(#clip)">
<rect width="{W}" height="{H}" fill="{t['bg']}"/>
<g class="track"><g transform="translate(40,0)">{strip}</g><g transform="translate({40 + loop},0)">{strip}</g></g>
<rect width="{W}" height="{H}" fill="url(#fade)"/>
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="{t['line']}"/>
</svg>"""


# ---------------------------------------------------------- keyboard
KEYS = [
    ("AGENTS", "#3d6bff", [("LangGraph", "IRIUM (8-agent graph) · HR Policy CRAG · Medical Chatbot"),
                           ("MCP", "MCP servers over stdio + Streamable HTTP"),
                           ("Groq", "IRIUM · HR Policy CRAG · MCP agent · Medical Chatbot"),
                           ("Gemini", "Satvik Textile · SHL Recommender · Greedy Adventures"),
                           ("NeMo Guardrails", "Satvik Textile: attacks blocked before the model is called")]),
    ("RETRIEVAL", "#7fb88f", [("RAG", "HR Policy CRAG · Satvik Textile · Medical Chatbot · SHL"),
                              ("Pinecone", "HR Policy CRAG · Medical Chatbot"),
                              ("ChromaDB", "SHL Recommender · Kubernetes Troubleshooter"),
                              ("Redis", "IRIUM semantic cache"),
                              ("BM25", "Satvik Textile: hand-written BM25 + TF-IDF retriever")]),
    ("ML", "#f0ad38", [("PyTorch", "Vision Router · Image Captioning"),
                       ("PEFT / LoRA", "Vision Router: ~1.5 MB adapters"),
                       ("TensorFlow", "Brain Tumour MRI (86%) · Movie review sentiment (85.65%)"),
                       ("scikit-learn", "Movie Recommender · SIH comment sentiment"),
                       ("RapidFuzz", "Solvendo: 87.88% F1")]),
    ("SHIP", "#e2603f", [("FastAPI", "IRIUM · HR CRAG · Satvik · Vision Router · SHL"),
                         ("Docker", "IRIUM · HR CRAG · Vision Router · MCP · Medical Chatbot"),
                         ("AWS", "IRIUM on EC2 · Clear Air Window on Amplify + Lambda"),
                         ("React", "HR CRAG · Satvik Textile · Clear Air Window"),
                         ("PostgreSQL", "IRIUM")]),
]


def keyboard(theme):
    t = THEMES[theme]
    W = 1200
    allkeys = [(row, c, k, use) for row, c, ks in KEYS for k, use in ks]
    n, step = len(allkeys), 1.6
    period = n * step
    keys_svg, read_svg, css = [], [], []
    y = 112
    idx = 0
    for row, c, ks in KEYS:
        keys_svg.append(f'<text x="40" y="{y + 30}" font-family="{MONO}" font-size="12" letter-spacing="1.4" fill="{t["muted"]}">{row}</text>')
        x = 150
        for k, use in ks:
            kw = len(k) * 10 + 46
            keys_svg.append(
                f'<rect x="{x}" y="{y + 6}" width="{kw}" height="42" rx="10" fill="{t["keyside"]}"/>'
                f'<g class="key k{idx}"><rect x="{x}" y="{y}" width="{kw}" height="42" rx="10" fill="{t["keytop"]}" stroke="{t["line"]}"/>'
                f'<circle cx="{x + 15}" cy="{y + 12}" r="3.5" fill="{c}"/>'
                f'<text x="{x + kw / 2 + 4}" y="{y + 27}" text-anchor="middle" font-family="{SANS}" font-weight="600" font-size="15" fill="{t["ink"]}">{escape(k)}</text>'
                f'<rect class="lit" x="{x}" y="{y}" width="{kw}" height="42" rx="10" fill="{c}" opacity="0"/></g>')
            read_svg.append(
                f'<text class="read k{idx}" x="70" y="57" font-family="{MONO}" font-size="16" fill="#c9f2d2">'
                f'<tspan fill="#ffffff" font-weight="700">{escape(k)}</tspan><tspan dx="14">{escape(use)}</tspan></text>')
            d = idx * step - period
            css.append(f".key.k{idx}, .key.k{idx} .lit, .read.k{idx} {{ animation-delay: {d:.1f}s; }}")
            x += kw + 14
            idx += 1
        y += 62
    H = y + 26
    slot = 100 / n
    styles = f"""
.key {{ animation: press {period:.1f}s ease-in-out infinite; }}
.key .lit {{ animation: lit {period:.1f}s ease-in-out infinite; }}
.read {{ opacity: 0; animation: read {period:.1f}s steps(1) infinite; }}
@keyframes press {{ 0% {{ transform: translateY(0); }} {slot * .15:.2f}%, {slot * .8:.2f}% {{ transform: translateY(6px); }} {slot:.2f}%, 100% {{ transform: translateY(0); }} }}
@keyframes lit {{ 0% {{ opacity: 0; }} {slot * .15:.2f}%, {slot * .8:.2f}% {{ opacity: .22; }} {slot:.2f}%, 100% {{ opacity: 0; }} }}
@keyframes read {{ 0% {{ opacity: 1; }} {slot:.2f}%, 100% {{ opacity: 0; }} }}
{chr(10).join(css)}
{REDUCED}
"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Toolbox keyboard: each key presses in turn and shows the projects that used it.">
<style>{styles}</style>
<rect width="{W}" height="{H}" rx="24" fill="{t['surface']}"/>
<rect x="28" y="22" width="{W - 56}" height="58" rx="12" fill="#0c0e12"/>
<text x="46" y="57" font-family="{MONO}" font-size="17" fill="#f0ad38">›</text>
{''.join(read_svg)}
{''.join(keys_svg)}
</svg>"""


# ---------------------------------------------------------- pull cord footer
def cord(theme):
    t = THEMES[theme]
    W, H = 520, 210
    css = f"""
.cord {{ transform-box: view-box; transform-origin: 70px 0px; animation: swing 2.6s ease-in-out infinite alternate; }}
@keyframes swing {{ from {{ transform: rotate(-7deg); }} to {{ transform: rotate(7deg); }} }}
.tug {{ animation: tug 5.2s ease-in-out infinite; }}
@keyframes tug {{ 0%, 70%, 100% {{ transform: translateY(0); }} 78% {{ transform: translateY(16px); }} 86% {{ transform: translateY(0); }} }}
{REDUCED}
"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Pull the cord: open the full 3D portfolio.">
<style>{css}</style>
<rect width="{W}" height="{H}" rx="22" fill="{t['bg']}"/>
<g class="cord"><g class="tug">
<line x1="70" y1="0" x2="70" y2="112" stroke="{t['muted']}" stroke-width="3"/>
<rect x="56" y="112" width="28" height="46" rx="14" fill="#f0ad38"/>
<rect x="56" y="136" width="28" height="22" rx="11" fill="#b77410" opacity=".5"/>
</g></g>
<text x="130" y="86" font-family="{SANS}" font-weight="800" font-size="34" letter-spacing="-1" fill="{t['ink']}">Pull the cord.</text>
<text x="130" y="120" font-family="{SANS}" font-size="17" fill="{t['muted']}">Walk through the 3D portfolio: the real</text>
<text x="130" y="143" font-family="{SANS}" font-size="17" fill="{t['muted']}">doors, rooms and results.</text>
<text x="130" y="178" font-family="{MONO}" font-size="13" fill="#3d6bff">harsh-sharma-portfolio-rho.vercel.app →</text>
</svg>"""


for th in THEMES:
    write(f"hero-{th}.svg", hero(th))
    write(f"receipts-{th}.svg", receipts(th))
    write(f"toolbox-{th}.svg", keyboard(th))
    write(f"cord-{th}.svg", cord(th))
    for i in range(4):
        write(f"door-0{i + 1}-{th}.svg", door_card(th, i))
print("wrote", len(os.listdir(OUT)), "files to", OUT)
