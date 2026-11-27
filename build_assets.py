"""Generate the profile README's SVG assets (header + project cards), dark and light.

Run: python build_assets.py  -> writes assets/*.svg
SVGs are self-contained: no web fonts, no scripts, no external requests (GitHub
serves README images through its camo proxy and strips scripts anyway).
"""

from __future__ import annotations

import math
import random
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).parent / "assets"

THEMES = {
    "dark": {
        "canvas": "#0b0d10",
        "surface": "#111419",
        "ink": "#f2f4f7",
        "muted": "#aeb8c6",
        "subtle": "#7e8897",
        "accent": "#4c83d8",
        "line": "rgba(174,184,198,0.14)",
        "line_strong": "rgba(174,184,198,0.30)",
        "built": "#6fbf97",
        "exp": "#d9a55b",
    },
    "light": {
        "canvas": "#f6f7f9",
        "surface": "#ffffff",
        "ink": "#0b0d10",
        "muted": "#3d4653",
        "subtle": "#5a6472",
        "accent": "#2f62b8",
        "line": "rgba(11,13,16,0.10)",
        "line_strong": "rgba(11,13,16,0.24)",
        "built": "#2e8a5e",
        "exp": "#a86d1c",
    },
}

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, 'SFMono-Regular', 'Cascadia Code', Consolas, 'Liberation Mono', monospace"


def lattice(seed: int, w: int, h: int, x0: int, n: int) -> tuple[list[tuple[float, float]], list[tuple[int, int]]]:
    """Deterministic node cloud on the right side + nearest-neighbour edges."""
    rnd = random.Random(seed)
    pts = [(x0 + rnd.random() * (w - x0 - 30), 24 + rnd.random() * (h - 48)) for _ in range(n)]
    edges: set[tuple[int, int]] = set()
    for i, (x, y) in enumerate(pts):
        near = sorted(range(n), key=lambda j: (pts[j][0] - x) ** 2 + (pts[j][1] - y) ** 2)[1:3]
        for j in near:
            edges.add((min(i, j), max(i, j)))
    return pts, sorted(edges)


def header(theme: str) -> str:
    t = THEMES[theme]
    w, h = 1200, 320
    pts, edges = lattice(346, w, h, 720, 26)

    struts = "".join(
        f'<line x1="{pts[a][0]:.1f}" y1="{pts[a][1]:.1f}" x2="{pts[b][0]:.1f}" y2="{pts[b][1]:.1f}"/>'
        for a, b in edges
    )
    # A few edges carry a travelling "signal" pulse.
    signal_edges = edges[::4]
    signals = ""
    for k, (a, b) in enumerate(signal_edges):
        (x1, y1), (x2, y2) = pts[a], pts[b]
        length = math.hypot(x2 - x1, y2 - y1)
        signals += (
            f'<line class="sig" style="animation-delay:{k * 0.45:.2f}s;stroke-dasharray:14 {length:.0f};'
            f'stroke-dashoffset:{length + 14:.0f};--len:{length + 14:.0f}" '
            f'x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>'
        )
    nodes = "".join(
        f'<circle class="node" style="animation-delay:{(i % 7) * 0.6:.1f}s" cx="{x:.1f}" cy="{y:.1f}" r="{2.2 if i % 5 else 3.4}"/>'
        for i, (x, y) in enumerate(pts)
    )

    lines = [
        "Safety enforced by the database and by tests, not by the prompt.",
        "Every number in a README comes from a stored, re-runnable run.",
        "Exited founder: MediScan+'s verification engine was sold.",
    ]
    cycle = 3 * len(lines)
    rot = "".join(
        f'<text class="rot" style="animation-delay:{i * 3}s" x="64" y="236">{escape(s)}</text>'
        for i, s in enumerate(lines)
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="title desc">
<title id="title">Muhammad Haris Hassan — AI engineer</title>
<desc id="desc">RAG, agents and MCP security where safety is enforced by the database and tests. Karachi, Pakistan, remote.</desc>
<defs>
  <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">
    <path d="M24 0H0V24" fill="none" stroke="{t['line']}" stroke-width="1"/>
  </pattern>
  <linearGradient id="fade" x1="0" x2="1">
    <stop offset="0" stop-color="{t['canvas']}" stop-opacity="1"/>
    <stop offset="0.55" stop-color="{t['canvas']}" stop-opacity="0.85"/>
    <stop offset="1" stop-color="{t['canvas']}" stop-opacity="0"/>
  </linearGradient>
</defs>
<style>
  .k {{ font: 600 12px {MONO}; letter-spacing: 2.4px; fill: {t['subtle']}; }}
  .name {{ font: 700 54px {SANS}; fill: {t['ink']}; letter-spacing: -1.2px; }}
  .dot {{ fill: {t['accent']}; }}
  .role {{ font: 500 21px {SANS}; fill: {t['muted']}; }}
  .rot {{ font: 500 15px {MONO}; fill: {t['accent']}; opacity: 0; animation: rot {cycle}s infinite; }}
  .meta {{ font: 500 12px {MONO}; fill: {t['subtle']}; letter-spacing: 1.2px; }}
  .struts line {{ stroke: {t['line_strong']}; stroke-width: 1; }}
  .node {{ fill: {t['ink']}; animation: pulse 4.2s ease-in-out infinite; }}
  .sig {{ stroke: {t['accent']}; stroke-width: 2.2; stroke-linecap: round; animation: travel 3.6s linear infinite; }}
  .caret {{ fill: {t['accent']}; animation: blink 1.1s steps(1) infinite; }}
  @keyframes rot {{ 0% {{ opacity: 0; transform: translateY(6px); }} 4% {{ opacity: 1; transform: none; }}
                    30% {{ opacity: 1; }} 33.3% {{ opacity: 0; }} 100% {{ opacity: 0; }} }}
  @keyframes pulse {{ 0%,100% {{ opacity: .55; }} 50% {{ opacity: 1; }} }}
  @keyframes travel {{ to {{ stroke-dashoffset: 0; }} }}
  @keyframes blink {{ 50% {{ opacity: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{
    .rot, .node, .sig, .caret {{ animation: none; }}
    .rot {{ opacity: 0; }} .rot:first-of-type {{ opacity: 1; }}
    .sig {{ display: none; }}
  }}
</style>
<rect width="{w}" height="{h}" rx="14" fill="{t['canvas']}"/>
<rect width="{w}" height="{h}" rx="14" fill="url(#grid)"/>
<g class="struts">{struts}</g>
<g>{signals}</g>
<g>{nodes}</g>
<rect width="760" height="{h}" fill="url(#fade)"/>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="none" stroke="{t['line_strong']}"/>
<text class="k" x="64" y="62">FIG. 01 — M-HARIS346 · KARACHI, PK · UTC+05:00 · REMOTE</text>
<text class="name" x="64" y="132">Muhammad Haris Hassan<tspan class="dot">.</tspan></text>
<text class="role" x="64" y="176">AI engineer · RAG · agents · MCP security</text>
<rect class="caret" x="56" y="222" width="3" height="18"/>
{rot}
<text class="meta" x="64" y="282">PROOF OVER CLAIMS — LIMITATIONS IN EVERY README</text>
</svg>
"""


CARDS = [
    {
        "slug": "proveflow",
        "fig": "01",
        "status": ("PRE-RELEASE v0.1.0a1", "exp"),
        "title": "proveflow",
        "lines": [
            "Maps the tool flows in an MCP setup and measures",
            "whether a prompt injection can carry data out,",
            "inside a sandboxed schema twin.",
        ],
        "tags": ["MCP", "prompt injection", "CLI", "Python"],
    },
    {
        "slug": "pg-mcp-guard",
        "fig": "02",
        "status": ("BUILT · CI", "built"),
        "title": "pg-mcp-guard",
        "lines": [
            "Read-only Postgres MCP server. The database",
            "enforces safety first: forced RLS, column grants,",
            "least privilege. Tested with the validator off.",
        ],
        "tags": ["MCP", "PostgreSQL", "RLS", "pglast"],
    },
    {
        "slug": "zero-trust-rag",
        "fig": "03",
        "status": ("BUILT · TESTED", "built"),
        "title": "zero-trust-rag",
        "lines": [
            "Multi-tenant RAG where access control lives in",
            "PostgreSQL Row-Level Security, not in app filters",
            "and not in the prompt.",
        ],
        "tags": ["RAG", "pgvector", "FastAPI", "LangGraph"],
    },
    {
        "slug": "aerosense-aqi",
        "fig": "04",
        "status": ("TEAM LEAD · COURSEWORK", "exp"),
        "title": "aerosense-aqi",
        "lines": [
            "Our first 99.5% accuracy was target leakage.",
            "Rebuilt as a next-day forecast with baselines.",
            "Synthetic data, stated up front.",
        ],
        "tags": ["ML", "leakage audit", "scikit-learn", "Streamlit"],
    },
]


def card(c: dict, theme: str) -> str:
    t = THEMES[theme]
    w, h = 600, 220
    status, tone = c["status"]
    sw = 18 + len(status) * 7.4
    body = "".join(
        f'<text class="b" x="28" y="{104 + i * 22}">{escape(line)}</text>' for i, line in enumerate(c["lines"])
    )
    x = 28
    tags = ""
    for tag in c["tags"]:
        tw = 16 + len(tag) * 7.2
        tags += (
            f'<rect x="{x}" y="174" width="{tw:.0f}" height="24" rx="12" fill="none" stroke="{t["line_strong"]}"/>'
            f'<text class="tg" x="{x + tw / 2:.1f}" y="190" text-anchor="middle">{escape(tag)}</text>'
        )
        x += tw + 8
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(c['title'])}: {escape(' '.join(c['lines']))}">
<style>
  .k {{ font: 600 11px {MONO}; letter-spacing: 2px; fill: {t['subtle']}; }}
  .t {{ font: 700 26px {SANS}; fill: {t['ink']}; letter-spacing: -0.4px; }}
  .b {{ font: 400 15px {SANS}; fill: {t['muted']}; }}
  .tg {{ font: 500 12px {MONO}; fill: {t['muted']}; }}
  .st {{ font: 600 11px {MONO}; letter-spacing: 1px; fill: {t[tone]}; }}
  .arrow {{ fill: none; stroke: {t['accent']}; stroke-width: 2; animation: nudge 2.4s ease-in-out infinite; }}
  @keyframes nudge {{ 0%,100% {{ transform: translateX(0); }} 50% {{ transform: translateX(4px); }} }}
  @media (prefers-reduced-motion: reduce) {{ .arrow {{ animation: none; }} }}
</style>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="{t['surface']}" stroke="{t['line_strong']}"/>
<rect x="0" y="0" width="4" height="{h}" rx="2" fill="{t['accent']}"/>
<text class="k" x="28" y="36">FIG. {c['fig']}</text>
<rect x="{w - 28 - sw:.0f}" y="21" width="{sw:.0f}" height="22" rx="11" fill="none" stroke="{t[tone]}"/>
<text class="st" x="{w - 28 - sw / 2:.1f}" y="36" text-anchor="middle">{escape(status)}</text>
<text class="t" x="28" y="74">{escape(c['title'])}</text>
<path class="arrow" d="M{w - 52} 66 l10 0 m-5 -5 l5 5 l-5 5"/>
{body}
{tags}
</svg>
"""


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for theme in THEMES:
        (OUT / f"header-{theme}.svg").write_text(header(theme), encoding="utf-8")
        for c in CARDS:
            (OUT / f"card-{c['slug']}-{theme}.svg").write_text(card(c, theme), encoding="utf-8")


if __name__ == "__main__":
    main()
