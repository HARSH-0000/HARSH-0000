"""Build the animated SVGs for the profile README.

    python assets/generate.py

Writes dark and light versions of: hero (a rotating 3D embedding space of my
skills), trace (my path 2023 -> 2027 drawn as a run trace), evals (a leaderboard
of measured results) and the "route a problem" button. Animation is plain CSS
inside each SVG, so GitHub plays it. Deterministic: same output every run.
"""
import math
import os
import random
from html import escape

OUT = os.path.dirname(os.path.abspath(__file__))

THEMES = {
    "dark": dict(bg="#0a0f1e", panel="#111a31", panel2="#18233f", ink="#e9edf7", ink2="#b7c0d8", muted="#7d88a8",
                 grid="rgba(125,136,168,.16)", c=["#b8f35a", "#5ee0ff", "#ff7ab6", "#ffc857"]),
    "light": dict(bg="#f5f4ee", panel="#ffffff", panel2="#ecebe3", ink="#11162a", ink2="#3a4158", muted="#646d86",
                  grid="rgba(17,22,42,.12)", c=["#4f8a00", "#0284a8", "#c2185b", "#b26b00"]),
}
CLUSTERS = ["AGENTS", "GROUNDED RAG", "VISION & 3D", "DATA & ML"]
SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
REDUCED = "@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }"
SINE = "cubic-bezier(.37,0,.63,1)"  # ease-in-out-sine: alternating it traces a cosine


def write(name, svg):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)


# ------------------------------------------------------------------ hero
def hero(theme):
    """A point cloud spinning around a vertical axis.

    A point at angle a and distance d from the axis has screen x = d*sin(wt + a)
    and depth z = d*cos(wt + a). Alternating an ease-in-out-sine tween between
    -d and +d traces exactly that cosine, so each point gets one x tween and one
    depth tween (scale, opacity, a little vertical tilt) a quarter turn apart.
    """
    t = THEMES[theme]
    W, H = 1200, 500
    cx, cy = 850, 262
    half = 9.0  # seconds for half a turn
    rnd = random.Random(2027)
    pts, css = [], []
    skills = [
        ["LangGraph", "MCP", "tool calls", "routers", "Groq"],
        ["Pinecone", "reranking", "citations", "guardrails", "ChromaDB"],
        ["ViT + LoRA", "VGG16", "ResNet-50", "Open3D", "OBB"],
        ["RapidFuzz", "ARIMA", "TF-IDF", "LSTM", "pandas"],
    ]
    k = 0
    for ci in range(4):
        base_a = ci * math.pi / 2 + 0.4
        base_y = [-70, 40, -20, 80][ci]
        for j in range(17):
            a = base_a + rnd.gauss(0, 0.28)
            d = 150 + rnd.gauss(0, 34)
            y = base_y + rnd.gauss(0, 42)
            r = rnd.uniform(3, 6.5)
            label = skills[ci][j] if j < len(skills[ci]) else None
            pts.append((k, ci, a, d, y, r, label))
            k += 1
    w = math.pi / half
    body = []
    for k, ci, a, d, y, r, label in pts:
        dx = -((a + math.pi / 2) % (2 * math.pi)) / w   # x = d sin(wt + a)
        dz = -((a + math.pi) % (2 * math.pi)) / w       # z = d cos(wt + a)
        col = t["c"][ci]
        css.append(f"@keyframes x{k}{{from{{transform:translateX({-d:.1f}px)}}to{{transform:translateX({d:.1f}px)}}}}"
                   f".x{k}{{animation:x{k} {half}s {SINE} {dx:.2f}s infinite alternate}}"
                   f".z{k}{{animation:z {half}s {SINE} {dz:.2f}s infinite alternate}}")
        dot = f'<circle r="{r:.1f}" fill="{col}"/>'
        if label:
            dot += (f'<text x="{r + 6:.1f}" y="4" font-family="{MONO}" font-size="12" fill="{t["ink2"]}">{escape(label)}</text>')
        body.append(f'<g transform="translate({cx},{cy + y:.1f})"><g class="x{k}"><g class="z z{k}">{dot}</g></g></g>')
    # cluster names ride on the cluster centres
    for ci in range(4):
        a = ci * math.pi / 2 + 0.4
        d, y = 175, [-70, 40, -20, 80][ci] - 62
        dx = -((a + math.pi / 2) % (2 * math.pi)) / w
        dz = -((a + math.pi) % (2 * math.pi)) / w
        kk = f"c{ci}"
        css.append(f"@keyframes x{kk}{{from{{transform:translateX({-d}px)}}to{{transform:translateX({d}px)}}}}"
                   f".x{kk}{{animation:x{kk} {half}s {SINE} {dx:.2f}s infinite alternate}}"
                   f".z{kk}{{animation:z {half}s {SINE} {dz:.2f}s infinite alternate}}")
        body.append(f'<g transform="translate({cx},{cy + y})"><g class="x{kk}"><g class="z z{kk}">'
                    f'<text text-anchor="middle" font-family="{MONO}" font-weight="700" font-size="13" letter-spacing="2" fill="{t["c"][ci]}">{escape(CLUSTERS[ci])}</text></g></g></g>')
    queries = [
        ("answer HR questions from 8 policy PDFs", 1, "GROUNDED RAG", "0.94", "HR Policy CRAG"),
        ("route FinTech research across 8 agents", 0, "AGENTS", "0.91", "IRIUM"),
        ("one ViT, many domains, tiny adapters", 2, "VISION & 3D", "0.89", "Vision Router"),
        ("match 50k x 50k company records", 3, "DATA & ML", "0.93", "Solvendo"),
    ]
    qsvg = []
    for i, (q, ci, path, conf, proj) in enumerate(queries):
        qsvg.append(f'<g class="q q{i}">'
                    f'<text x="64" y="356" font-family="{MONO}" font-size="15" fill="{t["ink"]}">&gt; {escape(q)}</text>'
                    f'<text x="64" y="386" font-family="{MONO}" font-size="15" fill="{t["muted"]}">  route → '
                    f'<tspan fill="{t["c"][ci]}" font-weight="700">{escape(path)}</tspan> {conf} → {escape(proj)}</text></g>')
        css.append(f".q{i}{{animation-delay:{i * 3}s}}")
    styles = f"""
.z{{transform-box:fill-box;transform-origin:center}}
@keyframes z{{from{{transform:translateY(10px) scale(.55);opacity:.28}}to{{transform:translateY(-10px) scale(1.2);opacity:1}}}}
.q{{opacity:0;animation:q 12s steps(1) infinite}}
@keyframes q{{0%{{opacity:1}}25%,100%{{opacity:0}}}}
.cur{{animation:blink 1s steps(1) infinite}}@keyframes blink{{50%{{opacity:0}}}}
{''.join(css)}
{REDUCED}
"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Harsh Sharma, AI/ML engineer. A rotating 3D embedding space of skills in four clusters: Agents, Grounded RAG, Vision and 3D, Data and ML.">
<style>{styles}</style>
<rect width="{W}" height="{H}" rx="24" fill="{t['bg']}"/>
<ellipse cx="{cx}" cy="{cy + 150}" rx="250" ry="40" fill="none" stroke="{t['grid']}" stroke-width="1.5"/>
<ellipse cx="{cx}" cy="{cy + 150}" rx="160" ry="25" fill="none" stroke="{t['grid']}"/>
<line x1="{cx}" y1="40" x2="{cx}" y2="{cy + 150}" stroke="{t['grid']}" stroke-dasharray="4 6"/>
{''.join(body)}
<text x="64" y="86" font-family="{MONO}" font-size="14" letter-spacing="1.5" fill="{t['muted']}">MODEL CARD · v2027 · PUNE, IN</text>
<text x="60" y="160" font-family="{SANS}" font-weight="800" font-size="66" letter-spacing="-2" fill="{t['ink']}">harsh-sharma</text>
<text x="64" y="204" font-family="{SANS}" font-size="22" fill="{t['ink2']}">AI/ML Engineer · Data Scientist · Forward Deployed</text>
<text x="64" y="246" font-family="{SANS}" font-size="17" fill="{t['muted']}">Trained on 4 years of B.Tech AI &amp; ML, 17 shipped projects,</text>
<text x="64" y="270" font-family="{SANS}" font-size="17" fill="{t['muted']}">200+ LeetCode problems and one Springer paper.</text>
<rect x="48" y="318" width="510" height="94" rx="14" fill="{t['panel']}"/>
<text x="64" y="340" font-family="{MONO}" font-size="11" letter-spacing="1.5" fill="{t['muted']}">LIVE ROUTER · try it below</text>
{''.join(qsvg)}
<rect class="cur" x="548" y="344" width="2" height="16" fill="{t['ink']}" opacity=".7"/>
<text x="64" y="460" font-family="{MONO}" font-size="12" fill="{t['muted']}">each dot is a skill, placed by the projects that used it · rotating</text>
</svg>"""


# ------------------------------------------------------------------ trace
SPANS = [  # name, kind, start year, end year, label
    ("b.tech.ai_ml", 0, 2023.55, 2027.45, "2023 → 2027 · CGPA 8.6"),
    ("leetcode.practice", 3, 2024.0, 2026.98, "200+ problems"),
    ("zidio.data_scientist_intern", 1, 2025.58, 2025.83, "Aug–Oct 2025 · −40% train time"),
    ("hackathon.sih_2025", 2, 2025.65, 2025.95, "MCA21 comment sentiment"),
    ("exam.gate", 3, 2026.0, 2026.12, "qualified in 3rd year"),
    ("build.irium", 2, 2026.0, 2026.92, "8 agents · <10 s"),
    ("paper.springer", 3, 2026.3, 2026.75, "IRIUM · 2026 conference"),
    ("build.rag_vision_data", 2, 2026.15, 2026.95, "CRAG 90% · Router ~230× · Solvendo 87.88%"),
    ("mercor.llm_evaluator", 1, 2026.83, 2027.2, "Nov 2026 → now"),
    ("hackathon.aws_winterhack", 2, 2026.9, 2026.99, "Clear Air Window"),
    ("internship.search", 0, 2027.0, 2027.45, "6 months · AI/ML or DS"),
]
KINDS = ["education", "work", "build", "milestone"]


def trace(theme):
    t = THEMES[theme]
    W = 1200
    x0, x1, y0, row = 330, 1150, 92, 34
    H = y0 + row * len(SPANS) + 40
    def X(year):
        return x0 + (year - 2023.0) / (2027.5 - 2023.0) * (x1 - x0)
    parts, css = [], []
    for yr in range(2023, 2028):
        parts.append(f'<line x1="{X(yr):.1f}" y1="{y0 - 18}" x2="{X(yr):.1f}" y2="{H - 30}" stroke="{t["grid"]}"/>'
                     f'<text x="{X(yr) + 6:.1f}" y="{y0 - 24}" font-family="{MONO}" font-size="12" fill="{t["muted"]}">{yr}</text>')
    for i, (name, kind, a, b, label) in enumerate(SPANS):
        y = y0 + i * row
        col = t["c"][kind]
        xa, xb = X(a), X(b)
        dash = ' stroke-dasharray="5 4" fill-opacity=".15"' if name == "internship.search" else ""
        parts.append(f'<text x="40" y="{y + 16}" font-family="{MONO}" font-size="13" fill="{t["ink2"]}">{escape(name)}</text>')
        parts.append(f'<g class="s s{i}"><rect x="{xa:.1f}" y="{y + 3}" width="{max(xb - xa, 8):.1f}" height="18" rx="5" fill="{col}" stroke="{col}"{dash}/></g>')
        tx = xb + 10 if xb < x1 - 250 else xa - 10
        anchor = "start" if xb < x1 - 250 else "end"
        parts.append(f'<text class="l l{i}" x="{tx:.1f}" y="{y + 16}" text-anchor="{anchor}" font-family="{MONO}" font-size="12" fill="{t["muted"]}">{escape(label)}</text>')
        css.append(f".s{i},.l{i}{{animation-delay:{i * 0.45:.2f}s}}")
    legend = "".join(f'<circle cx="{40 + i * 150}" cy="{H - 14}" r="5" fill="{t["c"][i]}"/>'
                     f'<text x="{52 + i * 150}" y="{H - 10}" font-family="{MONO}" font-size="12" fill="{t["muted"]}">{KINDS[i]}</text>' for i in range(4))
    styles = f"""
.s{{transform-box:fill-box;transform-origin:0 50%;animation:grow 14s cubic-bezier(.22,1,.36,1) infinite both}}
@keyframes grow{{0%{{transform:scaleX(0);opacity:1}}6%,92%{{transform:scaleX(1);opacity:1}}100%{{transform:scaleX(1);opacity:0}}}}
.l{{animation:lab 14s ease infinite both}}
@keyframes lab{{0%,4%{{opacity:0}}8%,92%{{opacity:1}}100%{{opacity:0}}}}
{''.join(css)}
{REDUCED}
"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Run trace of Harsh's path from 2023 to 2027: B.Tech, LeetCode, Zidio internship, Smart India Hackathon 2025, GATE, IRIUM, Springer paper, more builds, Mercor, AWS WinterHack, internship search.">
<style>{styles}</style>
<rect width="{W}" height="{H}" rx="22" fill="{t['bg']}"/>
<text x="40" y="44" font-family="{MONO}" font-size="13" fill="{t['muted']}">trace_id: harsh-sharma · run: 2023 → 2027 · status: <tspan fill="{t['c'][0]}">running</tspan></text>
{''.join(parts)}
{legend}
</svg>"""


# ------------------------------------------------------------------ evals
EVALS = [  # metric, project, bar fraction, shown value, cluster colour
    ("grounded accuracy · 40-question eval", "HR Policy CRAG", .90, "90%", 1),
    ("accuracy kept across domains", "Vision Router", .90, "90%+", 2),
    ("F1 · 1,580 labelled pairs", "Solvendo", .8788, "87.88%", 3),
    ("test accuracy · 1,600 MRI scans", "Brain Tumour MRI", .86, "86%", 2),
    ("test accuracy · movie reviews", "Sentiment LSTM", .8565, "85.65%", 3),
    ("complex-query latency", "IRIUM", .35, "<10 s", 0),
    ("adapter size vs full model", "Vision Router", .02, "~230× smaller", 2),
    ("training time saved", "Zidio internship", .40, "−40%", 3),
]


def evals(theme):
    t = THEMES[theme]
    W, x0, bw, row, y0 = 1200, 470, 480, 44, 70
    H = y0 + row * len(EVALS) + 20
    parts, css = [], []
    for i, (metric, proj, frac, val, ci) in enumerate(EVALS):
        y = y0 + i * row
        col = t["c"][ci]
        parts.append(f'<text x="40" y="{y + 15}" font-family="{SANS}" font-weight="700" font-size="16" fill="{t["ink"]}">{escape(proj)}</text>'
                     f'<text x="40" y="{y + 33}" font-family="{MONO}" font-size="12" fill="{t["muted"]}">{escape(metric)}</text>'
                     f'<rect x="{x0}" y="{y + 8}" width="{bw}" height="16" rx="8" fill="{t["panel2"]}"/>'
                     f'<g class="b b{i}"><rect x="{x0}" y="{y + 8}" width="{max(bw * frac, 16):.1f}" height="16" rx="8" fill="{col}"/></g>'
                     f'<text x="{x0 + bw + 22}" y="{y + 22}" font-family="{SANS}" font-weight="800" font-size="22" fill="{t["ink"]}">{escape(val)}</text>')
        css.append(f".b{i}{{animation-delay:{i * .25:.2f}s}}")
    styles = f"""
.b{{transform-box:fill-box;transform-origin:0 50%;animation:fill 10s cubic-bezier(.22,1,.36,1) infinite both}}
@keyframes fill{{0%{{transform:scaleX(0)}}12%,94%{{transform:scaleX(1)}}100%{{transform:scaleX(0)}}}}
{''.join(css)}
{REDUCED}
"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Eval leaderboard: {escape('; '.join(f'{p} {m} {v}' for m, p, _, v, _ in EVALS))}">
<style>{styles}</style>
<rect width="{W}" height="{H}" rx="22" fill="{t['bg']}"/>
<text x="40" y="40" font-family="{MONO}" font-size="13" fill="{t['muted']}">evals/ · measured on held-out data, not vibes</text>
{''.join(parts)}
</svg>"""


# ------------------------------------------------------------------ button
def button(theme):
    t = THEMES[theme]
    W, H = 520, 96
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Route your problem: open an issue and get a reply">
<style>
.pulse{{transform-box:fill-box;transform-origin:center;animation:p 2.4s ease-in-out infinite}}
@keyframes p{{0%,100%{{transform:scale(1);opacity:1}}50%{{transform:scale(1.6);opacity:.35}}}}
.arrow{{animation:a 1.2s ease-in-out infinite alternate}}@keyframes a{{to{{transform:translateX(6px)}}}}
{REDUCED}
</style>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="20" fill="{t['panel']}" stroke="{t['c'][1]}" stroke-width="2"/>
<circle class="pulse" cx="44" cy="48" r="9" fill="{t['c'][0]}"/>
<text x="72" y="44" font-family="{SANS}" font-weight="800" font-size="24" fill="{t['ink']}">Route your problem</text>
<text x="72" y="68" font-family="{MONO}" font-size="13" fill="{t['muted']}">open an issue · get a routed plan back</text>
<text class="arrow" x="470" y="58" font-family="{SANS}" font-weight="800" font-size="30" fill="{t['c'][1]}">→</text>
</svg>"""


if __name__ == "__main__":
    for th in THEMES:
        write(f"hero-{th}.svg", hero(th))
        write(f"trace-{th}.svg", trace(th))
        write(f"evals-{th}.svg", evals(th))
        write(f"route-button-{th}.svg", button(th))
    print("wrote SVGs to", OUT)
