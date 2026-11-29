"""Builds the animated SVGs of the Witailer org profile README.

Colours are the Forest Alkemy+ dark preset tokens (forest-ui theme.js):
gray scale, accent red, highlight magenta, chart series magenta / info / violet.
"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)

# --- Forest Alkemy+ (dark) -------------------------------------------------
BG = "#09090b"        # gray 950  bg.primary
CARD = "#18181b"      # gray 900  bg.secondary
LINE = "#27272a"      # gray 800  border.secondary
EDGE = "#3f3f46"      # gray 700  border.primary
TXT = "#faf9f8"       # gray 50   text.primary
TXT2 = "#d8d8dc"      # gray 300  text.secondary
MUTED = "#a0a0a6"     # gray 400
DIM = "#71717a"       # gray 500
RED = "#FF2821"       # red 400   accent
RED_D = "#cc1010"     # red 600
MAG = "#FF78F3"       # magenta 400  highlight / chart 1
BLUE = "#2e90fa"      # info 500     chart 2
VIO = "#9D5FFF"       # violet 400   chart 3
UP = "#47cd89"        # success 400
DOWN = "#f97066"      # error 400

SANS = "'Aeonik','Inter','Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"
MONO = "'Aeonik Mono',ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

BASE_CSS = f"""
.sans{{font-family:{SANS}}}
.mono{{font-family:{MONO}}}
@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}
"""


def svg(name, w, h, title, body, css=""):
    doc = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">\n'
        f"<title>{escape(title)}</title>\n"
        f"<style>{BASE_CSS}{css}</style>\n{body}\n</svg>\n"
    )
    (OUT / name).write_text(doc, encoding="utf-8")


def text_w(s, size, mono=False):
    """Rough advance width, used only to size pills and chips."""
    return len(s) * size * (0.62 if mono else 0.56)


def chip(x, y, label, fg, bg, size=13, mono=True, pad=12, h=28, cls=""):
    w = text_w(label, size, mono) + pad * 2
    fam = "mono" if mono else "sans"
    return (
        f'<g class="{cls}"><rect x="{x}" y="{y}" width="{w:.0f}" height="{h}" rx="{h/2}" '
        f'fill="{bg}" stroke="{fg}" stroke-opacity=".45"/>'
        f'<text x="{x + w/2:.0f}" y="{y + h/2 + size*0.36:.0f}" text-anchor="middle" '
        f'class="{fam}" font-size="{size}" fill="{fg}">{escape(label)}</text></g>'
    ), w


def frame(w, h, r=20):
    return (
        f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{r}" fill="{CARD}" stroke="{LINE}"/>'
    )


# ===========================================================================
# HERO
# ===========================================================================
def hero():
    W, H = 1200, 460
    xs = [700 + i * 39 for i in range(12)]
    ys = [300, 290, 296, 272, 278, 252, 236, 243, 206, 192, 168, 128]
    ys_prev = [312, 306, 310, 298, 300, 290, 284, 288, 270, 268, 258, 246]
    pts = " ".join(f"{x},{y}" for x, y in zip(xs, ys))
    pts_prev = " ".join(f"{x},{y}" for x, y in zip(xs, ys_prev))
    area = f"M{xs[0]},{ys[0]} " + " ".join(f"L{x},{y}" for x, y in zip(xs[1:], ys[1:])) + f" L{xs[-1]},330 L{xs[0]},330 Z"
    ex, ey = xs[-1], ys[-1]
    bars = "".join(
        f'<rect x="{x-9}" y="{330-h}" width="18" height="{h}" rx="3" fill="{VIO}" opacity=".16"/>'
        for x, h in zip(xs, [40, 52, 46, 70, 62, 88, 100, 92, 126, 140, 160, 196])
    )
    ticker = ("SEARCH TRENDS  ◆  SHARE OF SEARCH  ◆  BRAND HEALTH  ◆  RETAIL MEDIA  ◆  "
              "CONTENT COMPLIANCE  ◆  ROOT-CAUSE AI  ◆  DEMAND SIGNALS  ◆  MULTI-MARKETPLACE  ◆  ")
    delta, dw = chip(ex - 222, ey - 16, "▲ +38% vs last year", UP, "#053321", size=13, cls="pop")
    body = f"""
<defs>
  <clipPath id="clip"><rect width="{W}" height="{H}" rx="24"/></clipPath>
  <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
    <path d="M40 0H0V40" fill="none" stroke="{LINE}" stroke-width="1"/>
  </pattern>
  <radialGradient id="glowR" cx="82%" cy="38%" r="48%">
    <stop offset="0" stop-color="{RED}" stop-opacity=".22"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="glowM" cx="10%" cy="100%" r="55%">
    <stop offset="0" stop-color="{MAG}" stop-opacity=".14"/><stop offset="1" stop-color="{MAG}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="word" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="{MUTED}"/>
  </linearGradient>
  <linearGradient id="area" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{MAG}" stop-opacity=".38"/><stop offset="1" stop-color="{MAG}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="stroke" x1="0" x2="1">
    <stop offset="0" stop-color="{VIO}"/><stop offset=".55" stop-color="{MAG}"/><stop offset="1" stop-color="{RED}"/>
  </linearGradient>
  <linearGradient id="scan" x1="0" x2="1">
    <stop offset="0" stop-color="{RED}" stop-opacity="0"/><stop offset=".5" stop-color="{RED}" stop-opacity=".35"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="edgefade" x1="0" x2="1">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".08" stop-color="#fff"/>
    <stop offset=".92" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <mask id="tickmask"><rect y="392" width="{W}" height="68" fill="url(#edgefade)"/></mask>
</defs>
<g clip-path="url(#clip)">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <rect width="{W}" height="{H}" fill="url(#grid)" opacity=".55"/>
  <rect width="{W}" height="{H}" fill="url(#glowR)"/>
  <rect width="{W}" height="{H}" fill="url(#glowM)"/>

  <!-- top rail -->
  <circle cx="86" cy="52" r="5" fill="{RED}" class="blink"/>
  <text x="100" y="57" class="mono" font-size="13" letter-spacing="3" fill="{MUTED}">LIVE · MARKETPLACE INTELLIGENCE</text>
  <text x="1120" y="57" text-anchor="end" class="mono" font-size="13" letter-spacing="3" fill="{MUTED}">MILANO · PART OF ALKEMY+</text>

  <!-- wordmark -->
  <text x="80" y="214" class="sans word" font-size="112" font-weight="800" textLength="548" lengthAdjust="spacingAndGlyphs" fill="url(#word)">WITAILER</text>
  <rect x="640" y="134" width="14" height="80" fill="{RED}" class="cursor"/>
  <text x="82" y="262" class="sans" font-size="26" font-weight="500" fill="{TXT}">The intelligence layer for digital commerce.</text>
  <g class="mono" font-size="17" letter-spacing="1">
    <text x="82" y="306" class="r r1" fill="{RED}">› Strategy · Branding · Performance · Data</text>
    <text x="82" y="306" class="r r2" fill="{MAG}">› Ex-Amazon experts · proprietary AI platforms</text>
    <text x="82" y="306" class="r r3" fill="{BLUE}">› Every decision driven by data, not instinct</text>
  </g>

  <!-- chart -->
  <line x1="690" y1="330" x2="1140" y2="330" stroke="{EDGE}"/>
  {bars}
  <polyline points="{pts_prev}" fill="none" stroke="{MUTED}" stroke-width="2" stroke-dasharray="5 6" opacity=".45"/>
  <path d="{area}" fill="url(#area)" class="area"/>
  <polyline points="{pts}" fill="none" stroke="url(#stroke)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" pathLength="1000" class="draw"/>
  <rect x="680" y="96" width="70" height="236" fill="url(#scan)" class="scan"/>
  <g class="end">
    <circle cx="{ex}" cy="{ey}" r="7" fill="{RED}"/>
    <circle cx="{ex}" cy="{ey}" r="7" fill="none" stroke="{RED}" stroke-width="2" class="ring"/>
  </g>
  {delta}
  <text x="700" y="352" class="mono" font-size="11" letter-spacing="2" fill="{DIM}">SEARCH DEMAND · LAST 12 MONTHS · DASHED = YEAR BEFORE</text>

  <!-- ticker -->
  <line x1="0" y1="392" x2="{W}" y2="392" stroke="{LINE}"/>
  <g mask="url(#tickmask)">
    <g>
      <text x="0" y="432" class="mono" font-size="15" letter-spacing="3" fill="{TXT2}" textLength="1200" lengthAdjust="spacing">{ticker}</text>
      <text x="1200" y="432" class="mono" font-size="15" letter-spacing="3" fill="{TXT2}" textLength="1200" lengthAdjust="spacing">{ticker}</text>
      <animateTransform attributeName="transform" type="translate" from="0 0" to="-1200 0" dur="36s" repeatCount="indefinite"/>
    </g>
  </g>
</g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="24" fill="none" stroke="{LINE}"/>
"""
    css = """
.blink{animation:blink 1.6s ease-in-out infinite}
@keyframes blink{50%{opacity:.15}}
.cursor{animation:cur 1.1s steps(1) infinite}
@keyframes cur{50%{opacity:0}}
.r{opacity:0;animation:rot 12s infinite}
.r1{animation-delay:0s}.r2{animation-delay:4s}.r3{animation-delay:8s}
@keyframes rot{0%{opacity:0}3%{opacity:1}30%{opacity:1}33%{opacity:0}100%{opacity:0}}
.draw{stroke-dasharray:1000;stroke-dashoffset:1000;animation:draw 9s ease-out infinite}
@keyframes draw{0%{stroke-dashoffset:1000;opacity:1}30%{stroke-dashoffset:0}92%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}
.area{opacity:0;animation:area 9s ease-out infinite}
@keyframes area{0%,20%{opacity:0}36%{opacity:1}92%{opacity:1}100%{opacity:0}}
.end,.pop{opacity:0;animation:pop 9s ease-out infinite}
@keyframes pop{0%,30%{opacity:0}35%{opacity:1}92%{opacity:1}100%{opacity:0}}
.ring{transform-box:fill-box;transform-origin:center;animation:ring 1.8s ease-out infinite}
@keyframes ring{0%{transform:scale(1);opacity:.9}100%{transform:scale(3.4);opacity:0}}
.scan{animation:scan 9s linear infinite}
@keyframes scan{0%{transform:translateX(0);opacity:0}5%{opacity:1}30%{transform:translateX(440px);opacity:1}33%{opacity:0}100%{transform:translateX(440px);opacity:0}}
@media (prefers-reduced-motion: reduce){.draw{stroke-dashoffset:0}.area,.end,.pop,.r1{opacity:1}}
"""
    svg("hero.svg", W, H, "Witailer — the intelligence layer for digital commerce", body, css)


# ===========================================================================
# PRODUCT CARDS (560 x 300)
# ===========================================================================
CW, CH = 560, 300


def card(name, fname, title, kicker, kcol, tagline, viz, css):
    tag, _ = chip(CW - 32 - text_w(kicker, 11, True) - 24, 28, kicker, kcol, CARD, size=11, h=24)
    body = f"""
{frame(CW, CH)}
<text x="32" y="64" class="sans" font-size="30" font-weight="800" letter-spacing="1" fill="{TXT}">{escape(title)}</text>
<text x="32" y="92" class="sans" font-size="15" fill="{MUTED}">{escape(tagline)}</text>
{tag}
{viz}
"""
    svg(fname, CW, CH, f"{name} — {tagline}", body, css)


def studio():
    hs = [70, 78, 74, 86, 90, 84, 96, 100, 94, 38, 46, 58, 66, 74]
    bars = ""
    for i, h in enumerate(hs):
        x = 40 + i * 34
        col = RED if i == 9 else EDGE
        bars += f'<rect x="{x}" y="{262-h}" width="22" height="{h}" rx="4" fill="{col}"/>'
    viz = f"""
<line x1="32" y1="262" x2="528" y2="262" stroke="{LINE}"/>
{bars}
<rect x="30" y="140" width="42" height="128" rx="8" fill="none" stroke="{MAG}" stroke-width="2" class="lens"/>
<g class="why">
  <line x1="357" y1="222" x2="357" y2="176" stroke="{MAG}" stroke-dasharray="3 4"/>
  <rect x="246" y="130" width="222" height="46" rx="10" fill="{BG}" stroke="{MAG}" stroke-opacity=".6"/>
  <text x="262" y="150" class="mono" font-size="11" letter-spacing="2" fill="{MAG}">STUDIO AI · WHY</text>
  <text x="262" y="168" class="sans" font-size="14" fill="{TXT}">Buy Box lost on 3 top ASINs</text>
</g>
<text x="32" y="286" class="mono" font-size="11" letter-spacing="2" fill="{DIM}">WEEKLY SALES · ROOT CAUSE FOUND</text>
"""
    css = """
.lens{animation:lens 8s ease-in-out infinite}
@keyframes lens{0%{transform:translateX(0)}35%{transform:translateX(306px)}88%{transform:translateX(306px);opacity:1}96%{opacity:0}100%{transform:translateX(0);opacity:0}}
.why{opacity:0;animation:why 8s ease-out infinite}
@keyframes why{0%,36%{opacity:0;transform:translateY(6px)}42%{opacity:1;transform:translateY(0)}88%{opacity:1}96%{opacity:0}100%{opacity:0}}
@media (prefers-reduced-motion: reduce){.lens{transform:translateX(306px)}.why{opacity:1}}
"""
    card("Studio", "studio.svg", "STUDIO", "AI · DECISIONS", RED,
         "The decision engine for brands on Amazon", viz, css)


def stat():
    rows = [("air fryer", 0.92, "+42%", UP), ("robot vacuum", 0.74, "+27%", UP),
            ("protein powder", 0.58, "−8%", DOWN), ("running shoes", 0.44, "+13%", UP)]
    cols = [MAG, BLUE, VIO, MAG]
    viz = ""
    for i, (kw, v, d, dc) in enumerate(rows):
        y = 128 + i * 36
        wmax = 250
        viz += f'<text x="32" y="{y+16}" class="sans" font-size="14" fill="{TXT2}">{kw}</text>'
        viz += f'<rect x="170" y="{y+4}" width="{wmax}" height="16" rx="8" fill="{LINE}"/>'
        viz += (f'<rect x="170" y="{y+4}" width="{wmax*v:.0f}" height="16" rx="8" fill="{cols[i]}">'
                f'<animate attributeName="width" values="0;{wmax*v:.0f};{wmax*v:.0f};0" keyTimes="0;.3;.9;1" '
                f'dur="8s" begin="{i*0.25}s" repeatCount="indefinite" calcMode="spline" '
                f'keySplines=".2 .8 .2 1;0 0 1 1;.4 0 1 1"/></rect>')
        viz += f'<text x="436" y="{y+16}" class="mono d" font-size="13" fill="{dc}">{d} <tspan fill="{DIM}">vs LY</tspan></text>'
    viz += f'<text x="32" y="286" class="mono" font-size="11" letter-spacing="2" fill="{DIM}">SEARCH VOLUME · 12 MONTHS VS THE 12 BEFORE</text>'
    css = """
.d{opacity:0;animation:d 8s ease-out infinite}
@keyframes d{0%,28%{opacity:0}34%{opacity:1}90%{opacity:1}100%{opacity:0}}
@media (prefers-reduced-motion: reduce){.d{opacity:1}}
"""
    card("STAT", "stat.svg", "STAT", "MARKET · TRENDS", MAG,
         "Market intelligence on Amazon search", viz, css)


def contix():
    rows = ["Title", "Bullet points", "Images", "Description"]
    mkts = ["IT", "DE", "FR", "ES", "UK"]
    viz = "".join(f'<text x="{230 + j*58}" y="124" text-anchor="middle" class="mono" font-size="11" letter-spacing="2" fill="{DIM}">{m}</text>' for j, m in enumerate(mkts))
    for i, r in enumerate(rows):
        y = 146 + i * 30
        viz += f'<text x="32" y="{y+5}" class="sans" font-size="14" fill="{TXT2}">{r}</text>'
        for j in range(len(mkts)):
            cx = 230 + j * 58
            d = (i * len(mkts) + j) * 0.12
            bad = (i, j) in {(0, 1), (1, 3), (2, 0), (3, 2), (1, 4)}
            viz += (f'<circle cx="{cx}" cy="{y}" r="8" fill="{DOWN if bad else EDGE}">'
                    f'<animate attributeName="fill" values="{DOWN if bad else EDGE};{DOWN if bad else EDGE};{UP};{UP};{DOWN if bad else EDGE}" '
                    f'keyTimes="0;{0.05 + d/9:.3f};{0.08 + d/9:.3f};.9;1" dur="9s" repeatCount="indefinite"/></circle>')
    viz += f"""
<g class="mono" font-size="11" letter-spacing="2">
  <text x="32" y="286" fill="{DIM}" class="c1">CHECKING CONTENT VS THE AGREED VERSION…</text>
  <text x="32" y="286" fill="{UP}" class="c2">✓ 20 / 20 ALIGNED</text>
</g>"""
    css = """
.c1{animation:c1 9s infinite}.c2{opacity:0;animation:c2 9s infinite}
@keyframes c1{0%,40%{opacity:1}44%,96%{opacity:0}100%{opacity:1}}
@keyframes c2{0%,42%{opacity:0}46%,90%{opacity:1}96%,100%{opacity:0}}
@media (prefers-reduced-motion: reduce){.c1{opacity:0}.c2{opacity:1}}
"""
    card("Contix", "contix.svg", "CONTIX", "CONTENT · HEALTH", BLUE,
         "Listing content that stays the way you agreed", viz, css)


def multiretail():
    hub = (430, 190)
    ys = [128, 160, 192, 224, 256]
    cols = [MAG, BLUE, VIO, RED, MAG]
    viz = ""
    for i, (y, c) in enumerate(zip(ys, cols)):
        d = f"M74 {y} C 240 {y}, 280 {hub[1]}, {hub[0]-56} {hub[1]}"
        viz += f'<path id="mr{i}" d="{d}" fill="none" stroke="{EDGE}" stroke-width="2"/>'
        viz += f'<rect x="38" y="{y-12}" width="36" height="24" rx="6" fill="{BG}" stroke="{c}" stroke-opacity=".7"/>'
        viz += f'<circle cx="56" cy="{y}" r="4" fill="{c}"/>'
        viz += (f'<circle r="4" fill="{c}"><animateMotion dur="2.6s" begin="-{i*0.45}s" repeatCount="indefinite">'
                f'<mpath href="#mr{i}"/></animateMotion></circle>')
    viz += f"""
<circle cx="{hub[0]}" cy="{hub[1]}" r="56" fill="{BG}" stroke="{RED}" stroke-width="2"/>
<circle cx="{hub[0]}" cy="{hub[1]}" r="56" fill="none" stroke="{RED}" class="pulse"/>
<text x="{hub[0]}" y="{hub[1]-2}" text-anchor="middle" class="sans" font-size="15" font-weight="700" fill="{TXT}">One view</text>
<text x="{hub[0]}" y="{hub[1]+16}" text-anchor="middle" class="mono" font-size="10" letter-spacing="1" fill="{MUTED}">ALL CHANNELS</text>
<text x="32" y="286" class="mono" font-size="11" letter-spacing="2" fill="{DIM}">EVERY RETAIL CHANNEL · ONE REPORTING LAYER</text>
"""
    css = """
.pulse{transform-box:fill-box;transform-origin:center;animation:pl 2.4s ease-out infinite}
@keyframes pl{0%{transform:scale(1);opacity:.8}100%{transform:scale(1.5);opacity:0}}
"""
    card("Multiretail", "multiretail.svg", "MULTIRETAIL", "OMNICHANNEL", VIO,
         "Every retail channel in one view", viz, css)


def datafeed():
    cols = ["ASIN", "KEYWORD", "RANK", "PRICE", "SHARE"]
    xs = [32, 140, 290, 360, 440]
    viz = "".join(f'<text x="{x}" y="124" class="mono" font-size="11" letter-spacing="2" fill="{DIM}">{c}</text>' for x, c in zip(xs, cols))
    widths = [[80, 120, 34, 50, 60], [80, 96, 26, 44, 74], [80, 132, 30, 56, 48],
              [80, 104, 22, 48, 66], [80, 118, 36, 52, 54], [80, 90, 28, 46, 70], [80, 126, 32, 54, 58]]
    rows = ""
    for r, ws in enumerate(widths):
        y = 108 + r * 26
        for x, w, c in zip(xs, ws, [EDGE, EDGE, MAG, BLUE, VIO]):
            rows += f'<rect x="{x}" y="{y}" width="{w}" height="10" rx="5" fill="{c}" opacity="{1 if c == EDGE else .75}"/>'
    viz += f"""
<defs><clipPath id="dfc"><rect x="20" y="136" width="520" height="126"/></clipPath></defs>
<g clip-path="url(#dfc)">
  <g>{rows}
    <animateTransform attributeName="transform" type="translate" values="0 0;0 26" dur="1.1s" repeatCount="indefinite"/>
  </g>
</g>
<rect x="20" y="136" width="520" height="22" fill="{RED}" opacity=".08"/>
<text x="32" y="286" class="mono" font-size="11" letter-spacing="2" fill="{DIM}">CLEAN · STRUCTURED · DECISION-READY</text>
"""
    card("Data Feed", "datafeed.svg", "DATA FEED", "DATA LAYER", MAG,
         "Clean Amazon datasets that power everything", viz, "")


def mcp():
    q = "Why did sales drop in DE last week?"
    viz = f"""
<defs><clipPath id="qc"><rect x="196" y="118" width="0" height="40">
  <animate attributeName="width" values="0;0;332;332;0" keyTimes="0;.04;.28;.92;1" dur="9s" repeatCount="indefinite"/>
</rect></clipPath></defs>
<rect x="196" y="118" width="332" height="40" rx="14" fill="{EDGE}" class="qb"/>
<text x="212" y="143" class="sans" font-size="14" fill="{TXT}" clip-path="url(#qc)">{escape(q)}</text>
<g class="dots">
  <rect x="32" y="172" width="70" height="34" rx="14" fill="{BG}" stroke="{LINE}"/>
  <circle cx="52" cy="189" r="4" fill="{MUTED}" class="t1"/><circle cx="67" cy="189" r="4" fill="{MUTED}" class="t2"/><circle cx="82" cy="189" r="4" fill="{MUTED}" class="t3"/>
</g>
<g class="ans">
  <rect x="32" y="172" width="380" height="80" rx="14" fill="{BG}" stroke="{RED}" stroke-opacity=".5"/>
  <text x="48" y="196" class="mono" font-size="11" letter-spacing="2" fill="{RED}">STUDIO</text>
  <text x="48" y="218" class="sans" font-size="14" fill="{TXT}">Buy Box lost on 3 ASINs since Tuesday;</text>
  <text x="48" y="238" class="sans" font-size="14" fill="{TXT}">ads spend unchanged. <tspan fill="{MAG}">See the 3 ASINs →</tspan></text>
</g>
<text x="32" y="286" class="mono" font-size="11" letter-spacing="2" fill="{DIM}">STUDIO DATA IN YOUR AI ASSISTANT · MCP</text>
"""
    css = """
.qb{opacity:0;animation:qb 9s infinite}
@keyframes qb{0%,2%{opacity:0}4%,92%{opacity:1}100%{opacity:0}}
.dots{opacity:0;animation:dots 9s infinite}
@keyframes dots{0%,30%{opacity:0}32%,46%{opacity:1}48%,100%{opacity:0}}
.t1,.t2,.t3{animation:t .9s infinite}.t2{animation-delay:.15s}.t3{animation-delay:.3s}
@keyframes t{50%{opacity:.2}}
.ans{opacity:0;animation:ans 9s infinite}
@keyframes ans{0%,47%{opacity:0;transform:translateY(6px)}52%{opacity:1;transform:translateY(0)}92%{opacity:1}100%{opacity:0}}
@media (prefers-reduced-motion: reduce){.qb,.ans{opacity:1}.dots{opacity:0}}
"""
    card("Studio MCP", "mcp.svg", "STUDIO MCP", "NEW", RED,
         "Ask Studio from the assistant you already use", viz, css)


# ===========================================================================
# FLOW
# ===========================================================================
def flow():
    W, H = 1200, 250
    stages = [("MARKETPLACES", "Amazon & retail", MUTED), ("DATA FEED", "clean datasets", MAG),
              ("PLATFORMS", "STAT · Studio · Contix", BLUE), ("AI AGENTS", "find the why", VIO),
              ("DECISIONS", "brands act first", RED)]
    bw, gap = 186, 40
    x0 = (W - (bw * 5 + gap * 4)) / 2
    body = f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="20" fill="{BG}" stroke="{LINE}"/>'
    body += f'<text x="{x0}" y="50" class="mono" font-size="12" letter-spacing="3" fill="{DIM}">HOW DATA BECOMES A DECISION</text>'
    for i, (t, s, c) in enumerate(stages):
        x = x0 + i * (bw + gap)
        body += f'<g class="st s{i}"><rect x="{x}" y="88" width="{bw}" height="96" rx="16" fill="{CARD}" stroke="{c}" stroke-opacity=".55"/>'
        body += f'<rect x="{x}" y="88" width="{bw}" height="96" rx="16" fill="{c}" class="gl"/>'
        body += f'<text x="{x+20}" y="118" class="mono" font-size="11" letter-spacing="2" fill="{DIM}">0{i+1}</text>'
        body += f'<text x="{x+20}" y="146" class="sans" font-size="18" font-weight="800" letter-spacing="1" fill="{TXT}">{t}</text>'
        body += f'<text x="{x+20}" y="168" class="sans" font-size="14" fill="{c if c != MUTED else TXT2}">{escape(s)}</text></g>'
        if i < 4:
            ax = x + bw
            body += f'<line x1="{ax+6}" y1="136" x2="{ax+gap-6}" y2="136" stroke="{EDGE}" stroke-width="2"/>'
            body += f'<line x1="{ax+6}" y1="136" x2="{ax+gap-6}" y2="136" stroke="{c if c != MUTED else TXT2}" stroke-width="2" stroke-dasharray="4 8" class="ants"/>'
            body += f'<circle cx="{ax+gap/2}" cy="136" r="4" fill="{RED}" class="pk p{i}"/>'
    body += f'<text x="{x0}" y="222" class="mono" font-size="11" letter-spacing="2" fill="{DIM}">UPDATED EVERY WEEK · ONE SOURCE OF TRUTH FROM SHELF TO BOARDROOM</text>'
    css = """
.gl{opacity:0}
.st .gl{animation:gl 5s infinite}
.s0 .gl{animation-delay:0s}.s1 .gl{animation-delay:1s}.s2 .gl{animation-delay:2s}.s3 .gl{animation-delay:3s}.s4 .gl{animation-delay:4s}
@keyframes gl{0%{opacity:0}8%{opacity:.16}24%{opacity:0}100%{opacity:0}}
.ants{animation:ants .8s linear infinite}
@keyframes ants{to{stroke-dashoffset:-12}}
.pk{opacity:0;animation:pk 5s infinite}
.p0{animation-delay:.6s}.p1{animation-delay:1.6s}.p2{animation-delay:2.6s}.p3{animation-delay:3.6s}
@keyframes pk{0%{opacity:0;transform:translateX(-20px)}10%{opacity:1}20%{opacity:0;transform:translateX(20px)}100%{opacity:0}}
"""
    svg("flow.svg", W, H, "How data becomes a decision: marketplaces, data feed, platforms, AI agents, decisions", body, css)


# ===========================================================================
# STACK
# ===========================================================================
def stack():
    W, H = 1200, 290
    groups = [
        ("PRODUCT", MAG, ["Next.js", "React", "TypeScript", "Forest DS"]),
        ("SERVICES", BLUE, [".NET", "C#", "Python", "FastAPI"]),
        ("DATA", VIO, ["PostgreSQL", "ClickHouse", "Redis", "Celery"]),
        ("PLATFORM", RED, ["Kubernetes", "Azure", "Docker", "Vercel"]),
        ("DELIVERY", MAG, ["GitHub Actions", "release-please", "OpenTelemetry", "Clerk"]),
        ("AI", BLUE, ["LLM agents", "MCP", "Evals", "Root-cause AI"]),
    ]
    body = f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="20" fill="{BG}" stroke="{LINE}"/>'
    body += f'<text x="48" y="50" class="mono" font-size="12" letter-spacing="3" fill="{DIM}">WHAT WE BUILD WITH</text>'
    cw = (W - 96) / 6
    for i, (g, c, items) in enumerate(groups):
        x = 48 + i * cw
        body += f'<rect x="{x}" y="78" width="22" height="3" rx="1.5" fill="{c}"/>'
        body += f'<text x="{x}" y="104" class="mono" font-size="12" letter-spacing="3" fill="{c}">{g}</text>'
        for j, it in enumerate(items):
            y = 122 + j * 38
            pw = min(text_w(it, 14) + 28, cw - 14)
            body += (f'<g><rect x="{x}" y="{y}" width="{pw:.0f}" height="28" rx="14" fill="{CARD}" stroke="{EDGE}"/>'
                     f'<text x="{x+14}" y="{y+19}" class="sans" font-size="14" fill="{TXT}">{escape(it)}</text></g>')
    body += f"""
<defs><linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>
<stop offset=".5" stop-color="#fff" stop-opacity=".07"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<clipPath id="shc"><rect width="{W}" height="{H}" rx="20"/></clipPath></defs>
<g clip-path="url(#shc)"><rect x="-300" y="0" width="300" height="{H}" fill="url(#sh)" class="shine"/></g>
"""
    css = """
.shine{animation:shine 5s ease-in-out infinite}
@keyframes shine{0%{transform:translateX(0)}60%,100%{transform:translateX(1800px)}}
"""
    svg("stack.svg", W, H, "Our stack: Next.js, React, TypeScript, Forest, .NET, Python, PostgreSQL, ClickHouse, Kubernetes, Azure, AI agents and MCP", body, css)


# ===========================================================================
# FOOTER
# ===========================================================================
def footer():
    W, H = 1200, 140
    body = f"""
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="20" fill="{BG}" stroke="{LINE}"/>
<line x1="48" y1="48" x2="1152" y2="48" stroke="{LINE}"/>
<line x1="48" y1="48" x2="1152" y2="48" stroke="{RED}" stroke-width="2" pathLength="100" class="ln"/>
<text x="48" y="98" class="sans" font-size="34" font-weight="800" textLength="186" lengthAdjust="spacingAndGlyphs" fill="{TXT}">WITAILER</text>
<rect x="240" y="72" width="8" height="28" fill="{RED}" class="cur"/>
<text x="1152" y="92" text-anchor="end" class="mono" font-size="13" letter-spacing="3" fill="{MUTED}">MILANO · PART OF ALKEMY+ · WITAILER.COM</text>
"""
    css = """
.ln{stroke-dasharray:100;stroke-dashoffset:100;animation:ln 6s ease-in-out infinite}
@keyframes ln{0%{stroke-dashoffset:100}40%,80%{stroke-dashoffset:0}100%{stroke-dashoffset:-100}}
.cur{animation:c 1.1s steps(1) infinite}@keyframes c{50%{opacity:0}}
"""
    svg("footer.svg", W, H, "Witailer · Milano · part of Alkemy+", body, css)


for f in (hero, studio, stat, contix, multiretail, datafeed, mcp, flow, stack, footer):
    f()
print("ok", sorted(p.name for p in OUT.iterdir()))
