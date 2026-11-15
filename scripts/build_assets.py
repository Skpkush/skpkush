#!/usr/bin/env python3
"""Build every SVG used by README.md, in a light and a dark variant.

    python scripts/build_assets.py

Standard library only. Edit the numbers in PROJECTS (or the colours in THEMES)
and run it again: all files in assets/ are rewritten. README.md picks the right
variant per viewer with <picture> and prefers-color-scheme.
"""
from __future__ import annotations

import math
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
W = 800  # every full-width graphic shares this viewBox width

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

# One accent, used only for the mark that carries the finding. Everything else is neutral.
THEMES = {
    "light": dict(ink="#1F2328", muted="#59636E", faint="#D1D9E0", base="#C3CCD6",
                  accent="#C2500A", on_accent="#FFFFFF", page="#FFFFFF", soft="#F6F8FA",
                  ok="#1A7F37"),
    "dark": dict(ink="#F0F6FC", muted="#9198A1", faint="#3D444D", base="#48505A",
                 accent="#F2A83B", on_accent="#0D1117", page="#0D1117", soft="#151B23",
                 ok="#3FB950"),
}


def mono_w(text: str, size: float, spacing: float = 0.0) -> float:
    """Width of monospace text. 0.62em is safe for SF Mono, Menlo, Consolas and Liberation Mono."""
    return len(text) * (size * 0.62 + spacing)


def svg(w: float, h: float, label: str, c: dict, body: str, extra_css: str = "") -> str:
    css = (
        f"text{{font-family:{SANS};fill:{c['ink']}}}"
        f".m{{font-family:{MONO}}}"
        f".mu{{fill:{c['muted']}}}.ac{{fill:{c['accent']}}}"
        f"{extra_css}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}" height="{h:g}" '
        f'viewBox="0 0 {w:g} {h:g}" role="img" aria-label="{escape(label, quote=True)}">\n'
        f"<title>{escape(label)}</title>\n<style>{css}</style>\n{body}\n</svg>\n"
    )


def write(name: str, make) -> None:
    """make(c) -> svg string. Writes name-light.svg and name-dark.svg."""
    for theme, c in THEMES.items():
        (OUT / f"{name}-{theme}.svg").write_text(make(c), encoding="utf-8", newline="\n")


# --------------------------------------------------------------------------- hero

def hero(c: dict) -> str:
    h = 318
    base_y = 316
    n, pitch, bw = 50, 16, 10
    star = 37  # the one bar that matters
    bars = []
    for i in range(n):
        x = i * pitch + 3
        if i == star:
            bh, cls = 80, "b hb"
        else:
            wave = math.sin(i * 1.7) * 0.55 + math.sin(i * 0.61 + 1.3) * 0.45
            bh, cls = round(30 + 20 * wave), "b"
        bars.append(
            f'<rect class="{cls}" x="{x}" y="{base_y - bh}" width="{bw}" height="{bh}" rx="2" '
            f'style="animation-delay:{i * 16}ms"/>'
        )
    pill = "OPEN TO DATA ANALYST & BI ROLES"
    pill_x = W - mono_w(pill, 12, 1)
    css = (
        f".b{{fill:{c['base']};transform-box:fill-box;transform-origin:50% 100%;"
        "animation:grow .7s cubic-bezier(.2,.8,.2,1) both}"
        f".hb{{fill:{c['accent']};animation:grow .7s cubic-bezier(.2,.8,.2,1) both,"
        "lit .5s 1.5s backwards}"
        "@keyframes grow{from{transform:scaleY(0)}}"
        f"@keyframes lit{{from{{fill:{c['base']}}}}}"
        ".dot{animation:pulse 2.2s ease-in-out infinite}"
        "@keyframes pulse{50%{opacity:.25}}"
    )
    body = f"""
<text class="m" x="0" y="22" font-size="13" font-weight="700" letter-spacing="1.5">SUMIT KUMAR PRAJAPAT</text>
<circle class="dot" cx="{pill_x - 14:.1f}" cy="17.5" r="4.5" fill="{c['ok']}"/>
<text class="m mu" x="{pill_x:.1f}" y="22" font-size="12" letter-spacing="1">{escape(pill)}</text>
<text x="0" y="104" font-size="58" font-weight="800" letter-spacing="-1.6">One headline number,</text>
<text x="0" y="168" font-size="58" font-weight="800" letter-spacing="-1.6" fill="{c['muted']}">not a wall of charts.</text>
<text class="mu" x="1" y="208" font-size="18">Data Analyst and BI Developer. SQL, Power BI, Python and Azure, end to end.</text>
{''.join(bars)}
<rect x="0" y="{base_y}" width="{W}" height="1.5" fill="{c['faint']}"/>"""
    return svg(W, h, "Sumit Kumar Prajapat, Data Analyst and BI Developer: one headline number, "
                     "not a wall of charts. Open to Data Analyst and BI roles.", c, body, css)


# --------------------------------------------------------------------------- finding cards

CX, CW = 452, 348  # chart area: x origin and width
CARD_H = 204


def caption(c: dict, text: str, y: float = 62) -> str:
    return (f'<text class="m mu" x="{CX}" y="{y}" font-size="12" letter-spacing="1">'
            f"{escape(text)}</text>")


def chart_split(c: dict) -> str:
    """One bar split in two, with the 95% confidence interval drawn on the boundary."""
    share, lo, hi = 0.506, 0.485, 0.528
    y, bh = 96, 34
    aw = CW * share
    xl, xh = CX + CW * lo, CX + CW * hi
    return f"""{caption(c, "2,046 SCORED COUPON REDEMPTIONS")}
<rect x="{CX}" y="{y}" width="{aw - 1:.1f}" height="{bh}" rx="2" fill="{c['accent']}"/>
<rect x="{CX + aw + 1:.1f}" y="{y}" width="{CW - aw - 1:.1f}" height="{bh}" rx="2" fill="{c['base']}"/>
<path d="M{xl:.1f} {y - 16}v8M{xh:.1f} {y - 16}v8M{xl:.1f} {y - 12}H{xh:.1f}" stroke="{c['ink']}" stroke-width="1.5" fill="none"/>
<text class="m mu" x="{xh + 8:.1f}" y="{y - 8}" font-size="11.5">95% CI 48.5 to 52.8%</text>
<text x="{CX}" y="{y + bh + 22}" font-size="14" font-weight="600">Already buying it</text>
<text class="mu" x="{CX + CW}" y="{y + bh + 22}" font-size="14" text-anchor="end">Not a recent buyer</text>
<text class="mu" x="{CX}" y="{y + bh + 42}" font-size="13">50.6%</text>
<text class="mu" x="{CX + CW}" y="{y + bh + 42}" font-size="13" text-anchor="end">49.4%</text>"""


def chart_quartiles(c: dict) -> str:
    """Two bars on one scale. The second is a sliver on purpose: that is the finding."""
    top, bottom = 34.02, 0.15
    full = 284
    small = max(full * bottom / top, 3)
    return f"""{caption(c, "PROVIDERS FLAGGED FOR FRAUD")}
<text x="{CX}" y="88" font-size="14" font-weight="600">Top billing quartile</text>
<rect class="gx" x="{CX}" y="96" width="{full}" height="22" rx="2" fill="{c['accent']}"/>
<text x="{CX + full + 8}" y="112" font-size="14" font-weight="700">34.02%</text>
<text class="mu" x="{CX}" y="148" font-size="14">Bottom billing quartile</text>
<rect x="{CX}" y="156" width="{small:.1f}" height="22" rx="1" fill="{c['muted']}"/>
<text class="mu" x="{CX + small + 8:.1f}" y="172" font-size="14" font-weight="700">0.15%</text>"""


def chart_drawdown(c: dict) -> str:
    """Hanging bars: how far each basket fell on average. Shorter is better."""
    ours, peers, scale = 3.62, 4.83, 18
    y0 = 100
    h1, h2 = ours * scale, peers * scale
    x1, x2, bw = CX + 40, CX + 208, 100
    return f"""{caption(c, "AVERAGE WORST FALL, 11 TEST WINDOWS")}
<text x="{x1 + bw / 2}" y="{y0 - 10}" font-size="14" font-weight="600" text-anchor="middle">5-fund shortlist</text>
<text class="mu" x="{x2 + bw / 2}" y="{y0 - 10}" font-size="14" text-anchor="middle">Category peers</text>
<rect x="{CX}" y="{y0 - 1}" width="{CW}" height="1.5" fill="{c['muted']}"/>
<rect class="gy" x="{x1}" y="{y0}" width="{bw}" height="{h1:.1f}" rx="2" fill="{c['accent']}"/>
<rect class="gy" x="{x2}" y="{y0}" width="{bw}" height="{h2:.1f}" rx="2" fill="{c['base']}"/>
<text x="{x1 + bw / 2}" y="{y0 + h1 - 11:.1f}" font-size="15" font-weight="700" text-anchor="middle" style="fill:{c['on_accent']}">−3.62%</text>
<text x="{x2 + bw / 2}" y="{y0 + h2 - 11:.1f}" font-size="15" font-weight="700" text-anchor="middle">−4.83%</text>"""


def chart_waffle(c: dict) -> str:
    """100 dots, 3 of them lit: the customers who ordered again."""
    cols, rows, pitch, r = 20, 5, 17.6, 5.4
    x0, y0 = CX + r, 84
    dots = []
    for i in range(cols * rows):
        col, row = i % cols, i // cols
        fill = c["accent"] if i < 3 else c["base"]
        dots.append(f'<circle cx="{x0 + col * pitch:.1f}" cy="{y0 + row * pitch:.1f}" r="{r}" fill="{fill}"/>')
    ly = 184
    return f"""{caption(c, "EACH DOT IS 1 IN 100 CUSTOMERS")}
{''.join(dots)}
<circle cx="{x0}" cy="{ly - 5}" r="{r}" fill="{c['accent']}"/>
<text x="{x0 + 13}" y="{ly}" font-size="14" font-weight="600">Ordered again, ~3%</text>
<circle cx="{CX + 186}" cy="{ly - 5}" r="{r}" fill="{c['base']}"/>
<text class="mu" x="{CX + 199}" y="{ly}" font-size="14">Ordered once, ~97%</text>"""


def chart_share(c: dict) -> str:
    """Same segment measured twice: its share of customers, then its share of revenue."""
    cust, rev = 0.15, 0.40
    y1, y2, bh = 94, 142, 20
    w1, w2 = CW * cust, CW * rev

    def bar(y: float, w: float) -> str:
        return (f'<rect x="{CX}" y="{y}" width="{w - 1:.1f}" height="{bh}" rx="2" fill="{c["accent"]}"/>'
                f'<rect x="{CX + w + 1:.1f}" y="{y}" width="{CW - w - 1:.1f}" height="{bh}" rx="2" fill="{c["base"]}"/>')

    return f"""{caption(c, "THE CHAMPIONS SEGMENT")}
<text x="{CX}" y="{y1 - 9}" font-size="14" font-weight="600">15% of customers</text>
{bar(y1, w1)}
<path d="M{CX} {y1 + bh}H{CX + w1 - 1:.1f}L{CX + w2 - 1:.1f} {y2}H{CX}Z" fill="{c['accent']}" opacity=".16"/>
{bar(y2, w2)}
<text x="{CX}" y="{y2 + bh + 21}" font-size="14" font-weight="600">~40% of revenue</text>"""


def chart_editor(c: dict) -> str:
    """A query and its instant check, the whole product in four lines."""
    x, y, h = CX, 50, 150
    tx = x + 20
    kw = f'fill="{c["accent"]}" font-weight="700"'
    rows = [("SELECT", " track, COUNT(*) AS n"), ("FROM", " challenges"), ("GROUP BY", " track;")]
    code = "".join(
        f'<text class="m" x="{tx}" y="{y + 32 + i * 23}" font-size="13.5">'
        f"<tspan {kw}>{k}</tspan>{escape(rest)}</text>"
        for i, (k, rest) in enumerate(rows)
    )
    return f"""<rect x="{x + .5}" y="{y + .5}" width="{CW - 1}" height="{h}" rx="8" fill="{c['soft']}" stroke="{c['faint']}"/>
{code}
<rect x="{x + 1}" y="{y + 104}" width="{CW - 2}" height="1" fill="{c['faint']}"/>
<path d="M{tx} {y + 127}l4.5 4.5 8.5-9.5" stroke="{c['ok']}" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<text class="m mu" x="{tx + 22}" y="{y + 132}" font-size="12.5">output matches, ran in your browser</text>"""


PROJECTS = [
    dict(slug="grocery", question="DOES PROMO SPEND CHANGE BEHAVIOUR?", dataset="1.46M TRANSACTIONS",
         number="50.6%",
         lines=["of coupon redemptions went to households", "that were already buying the product."],
         chart=chart_split),
    dict(slug="fraud", question="WHERE DOES THE FRAUD CONCENTRATE?", dataset="558,211 CLAIMS",
         number="226×",
         lines=["the fraud rate of the top billing quartile,", "compared with the bottom quartile."],
         chart=chart_quartiles),
    dict(slug="funds", question="WHICH 5 FUNDS SUIT A MODERATE-RISK CLIENT?", dataset="9.7M DAILY NAVS",
         number="179 → 5",
         lines=["funds, screened to a shortlist that fell less", "than its peers in 11 of 11 test windows."],
         chart=chart_drawdown),
    dict(slug="olist", question="WHY DON'T BUYERS COME BACK?", dataset="96,096 CUSTOMERS",
         number="~97%",
         lines=["of real customers bought once", "and never ordered again."],
         chart=chart_waffle),
    dict(slug="segments", question="WHO IS WORTH KEEPING?", dataset="541K TRANSACTIONS",
         number="~40%",
         lines=["of revenue comes from Champions,", "the top 15% of customers."],
         chart=chart_share),
    dict(slug="queryscratch", question="CAN YOU LEARN SQL WITH NOTHING INSTALLED?", dataset="FREE FOR STUDENTS",
         number="500",
         lines=["SQL challenges that run in the browser,", "from a first SELECT to recursive CTEs."],
         chart=chart_editor),
]


def card(c: dict, idx: int, p: dict) -> str:
    lines = "".join(
        f'<text x="1" y="{150 + i * 24}" font-size="17">{escape(line)}</text>'
        for i, line in enumerate(p["lines"])
    )
    css = (
        ".gx,.gy{transform-box:fill-box;animation:gx .9s cubic-bezier(.2,.8,.2,1) both}"
        ".gx{transform-origin:0 50%}.gy{transform-origin:50% 0;animation-name:gy}"
        "@keyframes gx{from{transform:scaleX(0)}}@keyframes gy{from{transform:scaleY(0)}}"
    )
    body = f"""
<rect x="0" y="0" width="{W}" height="1" fill="{c['faint']}"/>
<rect x="0" y="0" width="44" height="3" fill="{c['accent']}"/>
<text class="m" x="0" y="32" font-size="12.5" letter-spacing="1"><tspan class="ac" font-weight="700">{idx:02d}</tspan><tspan class="mu" dx="10">{escape(p['question'])}</tspan></text>
<text class="m mu" x="{W}" y="32" font-size="12.5" letter-spacing="1" text-anchor="end">{escape(p['dataset'])}</text>
<text x="-2" y="118" font-size="80" font-weight="800" letter-spacing="-2.5">{escape(p['number'])}</text>
{lines}
{p['chart'](c)}"""
    label = f"{p['question'].capitalize()} {p['number']} {' '.join(p['lines'])}"
    return svg(W, CARD_H, label, c, body, css)


# --------------------------------------------------------------------------- pipeline

STATIONS = [
    ("Source", ["CSV, APIs,", "market feeds"]),
    ("Land", ["Azure Blob,", "kept immutable"]),
    ("Transform", ["Data Factory,", "dbt"]),
    ("Model", ["Star schema in", "Postgres, DuckDB"]),
    ("Analyse", ["Power BI, DAX,", "Python, ML"]),
    ("Decide", ["One headline", "number"]),
]
CHECKS = ["grain checks", "null audits", "dedup", "reconcile to source", "artifact-vs-signal test"]


def pipeline(c: dict) -> str:
    h = 204
    slot = W / len(STATIONS)
    ly = 62
    xs = [slot * (i + 0.5) for i in range(len(STATIONS))]
    parts = [
        f'<path d="M{xs[0]:.1f} {ly}H{xs[-1]:.1f}" stroke="{c["faint"]}" stroke-width="2"/>',
        f'<path class="flow" d="M{xs[0]:.1f} {ly}H{xs[-1]:.1f}" stroke="{c["accent"]}" stroke-width="2" '
        f'stroke-dasharray="3 21" stroke-linecap="round"/>',
    ]
    for i, (x, (verb, subs)) in enumerate(zip(xs, STATIONS)):
        last = i == len(STATIONS) - 1
        fill = c["accent"] if last else c["ink"]
        parts.append(f'<circle cx="{x:.1f}" cy="{ly}" r="{9 if last else 7}" fill="{c["page"]}"/>')
        parts.append(f'<circle cx="{x:.1f}" cy="{ly}" r="{6.5 if last else 4.5}" fill="{fill}"/>')
        parts.append(f'<text x="{x:.1f}" y="{ly - 24}" font-size="16" font-weight="700" text-anchor="middle"'
                     f'{" class=" + chr(34) + "ac" + chr(34) if last else ""}>{verb}</text>')
        for j, sub in enumerate(subs):
            parts.append(f'<text class="mu" x="{x:.1f}" y="{ly + 30 + j * 17}" font-size="12.5" '
                         f'text-anchor="middle">{escape(sub)}</text>')
    y = 142
    parts.append(f'<rect x="0" y="{y - 16}" width="{W}" height="1" fill="{c["faint"]}"/>')
    parts.append(f'<text class="m mu" x="0" y="{y + 14}" font-size="12" letter-spacing="1">CHECKED AT EVERY HOP</text>')
    x = 0.5
    for label in CHECKS:
        pw = mono_w(label, 12.5) + 26
        parts.append(f'<rect x="{x:.1f}" y="{y + 28.5}" width="{pw:.1f}" height="29" rx="14.5" fill="none" stroke="{c["muted"]}"/>')
        parts.append(f'<text class="m" x="{x + pw / 2:.1f}" y="{y + 47.5}" font-size="12.5" text-anchor="middle">{escape(label)}</text>')
        x += pw + 10
    css = ".flow{animation:flow 1.6s linear infinite}@keyframes flow{to{stroke-dashoffset:-24}}"
    label = ("How I work: source, land in Azure Blob, transform with Data Factory or dbt, model as a star schema, "
             "analyse in Power BI and Python, decide on one headline number. Checked at every hop: "
             + ", ".join(CHECKS) + ".")
    return svg(W, h, label, c, "\n".join(parts), css)


# --------------------------------------------------------------------------- buttons

def button(text: str, primary: bool):
    def make(c: dict) -> str:
        size, h = 13, 38
        arrow = 0 if primary else 15
        w = round(mono_w(text, size, 0.4) + 36 + arrow)
        if primary:
            box = f'<rect width="{w}" height="{h}" rx="{h / 2}" fill="{c["ink"]}"/>'
            fill = c["page"]
        else:
            box = (f'<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="{h / 2 - .75}" '
                   f'fill="none" stroke="{c["muted"]}" stroke-width="1.5"/>')
            fill = c["ink"]
        ax = w - 18 - 9
        tip = "" if primary else (
            f'<path d="M{ax} {h / 2 + 4}l8-8m-6.5 0h6.5v6.5" stroke="{c["accent"]}" stroke-width="1.8" '
            'fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        body = (f'{box}<text class="m" x="18" y="{h / 2 + 4.5}" font-size="{size}" font-weight="700" '
                f'letter-spacing=".4" style="fill:{fill}">{escape(text)}</text>{tip}')
        return svg(w, h, text, c, body)
    return make


# --------------------------------------------------------------------------- main

def main() -> None:
    OUT.mkdir(exist_ok=True)
    write("hero", hero)
    write("pipeline", pipeline)
    for i, p in enumerate(PROJECTS, start=1):
        write(f"finding-{i:02d}-{p['slug']}", lambda c, i=i, p=p: card(c, i, p))
    write("btn-email", button("Email me", primary=True))
    write("btn-linkedin", button("LinkedIn", primary=False))
    write("btn-portfolio", button("Portfolio", primary=False))
    print(f"wrote {len(list(OUT.glob('*-light.svg'))) * 2} SVGs to {OUT}")


if __name__ == "__main__":
    main()
