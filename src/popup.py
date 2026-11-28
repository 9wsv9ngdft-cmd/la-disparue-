#!/usr/bin/env python3
"""Génère le livre pop-up 3D de « La Disparue » (4 scènes autonomes + lecteur)."""
import sys, os, random

OUT = sys.argv[1]

# ---------------------------------------------------------------- SVG layers
def trees_far(seed, color, base, hmin, hmax, step, w):
    rnd = random.Random(seed)
    parts = []
    x = -20
    while x < 720:
        h = rnd.randint(hmin, hmax)
        tw = rnd.randint(int(w * .7), w)
        top = base - h
        # sapin en trois étages
        pts = [(x, top)]
        for t in (0.35, 0.65, 1.0):
            y = top + h * t
            ww = tw * (0.45 + 0.55 * t)
            pts.append((x + ww, y))
            if t < 1:
                pts.append((x + ww * 0.45, y))
        pts2 = [(2 * x - px, py) for px, py in reversed(pts[1:])]
        poly = pts + pts2
        parts.append('<polygon points="%s"/>' % " ".join("%.0f,%.0f" % p for p in poly))
        x += step + rnd.randint(-8, 8)
    return '<g fill="%s">%s<rect x="0" y="%d" width="700" height="%d"/></g>' % (color, "".join(parts), base - 2, 402 - base)


def windows(seed, rects, n):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        x0, y0, x1, y1 = rnd.choice(rects)
        x = rnd.randint(x0 + 6, max(x0 + 7, x1 - 14))
        y = rnd.randint(y0 + 8, max(y0 + 9, y1 - 18))
        cls = ' class="flick"' if rnd.random() < .25 else ''
        op = rnd.choice([.35, .5, .75, .9])
        out.append('<rect%s x="%d" y="%d" width="8" height="11" fill="#e9b863" opacity="%.2f"/>' % (cls, x, y, op))
    return "".join(out)


S1_BACK = """<svg viewBox="0 0 700 400" preserveAspectRatio="none"><defs>
<linearGradient id="s1sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#27313d"/><stop offset="1" stop-color="#11161d"/></linearGradient></defs>
<rect width="700" height="400" fill="url(#s1sky)"/>
<path fill="#19212b" d="M0 400V120h40V80h50v60h40V40h60v90h50V70h70v60h40V30h50v110h60V60h70v80h40V90h50v40h80v270z"/>
<path fill="#0c1015" d="M0 400V170h60v-40h50v60h40V90h70v110h30V140h60v70h40V60h20V40h10v20h20v150h50V120h80v80h30V150h70v250z"/>
%s
</svg>""" % windows(11, [(0, 175, 60, 390), (60, 135, 110, 390), (150, 95, 220, 390), (250, 145, 310, 390), (350, 65, 400, 390), (450, 125, 530, 390), (560, 155, 630, 390)], 46)

S1_MID = """<svg viewBox="0 0 600 300"><defs>
<linearGradient id="s1glass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3c676"/><stop offset="1" stop-color="#9b5a26"/></linearGradient>
<radialGradient id="s1glow"><stop offset="0" stop-color="#ffe2a0" stop-opacity=".9"/><stop offset="1" stop-color="#ffe2a0" stop-opacity="0"/></radialGradient></defs>
<path fill="#120f0d" d="M30 300V70h330v230z"/>
<path fill="#1d1712" d="M20 70h350l-14 40H34z"/>
<g fill="#6e1a1a"><path d="M34 110h40l-6 16H40zM114 110h40l-6 16h-28zM194 110h40l-6 16h-28zM274 110h40l-6 16h-28z"/></g>
<text x="195" y="96" text-anchor="middle" font-family="Georgia,serif" font-size="17" letter-spacing="3" fill="#e9b863">CAFÉ DES MERCREDIS</text>
<rect x="58" y="138" width="274" height="140" fill="url(#s1glass)" class="glass"/>
<g fill="#2a170c" opacity=".85"><rect x="88" y="232" width="50" height="6"/><rect x="110" y="238" width="6" height="40"/><rect x="232" y="232" width="50" height="6"/><rect x="254" y="238" width="6" height="40"/>
<circle cx="262" cy="196" r="12"/><path d="M246 232q16-34 32 0z"/></g>
<path d="M58 138h274v140H58z" fill="none" stroke="#0a0806" stroke-width="6"/>
<path d="M195 138v140" stroke="#0a0806" stroke-width="4"/>
<circle cx="490" cy="62" r="70" fill="url(#s1glow)" class="lampglow"/>
<path fill="#0b0b0c" d="M486 300V80h8v220zM470 300h40v-10h-40zM472 62l18-22 18 22-6 16h-24z"/>
<path fill="#ffe2a0" d="M478 64h24l-4 12h-16z" class="lampbulb"/>
</svg>"""

S1_FRONT = """<svg viewBox="0 0 220 280"><defs>
<radialGradient id="s1pud"><stop offset="0" stop-color="#e9b863" stop-opacity=".35"/><stop offset="1" stop-color="#e9b863" stop-opacity="0"/></radialGradient></defs>
<ellipse cx="110" cy="272" rx="90" ry="8" fill="url(#s1pud)"/>
<g fill="#07090b">
<path d="M88 42l4-24q18-8 36 0l4 24z"/><ellipse cx="110" cy="42" rx="36" ry="6"/>
<circle cx="110" cy="58" r="16"/>
<path d="M78 82q32-12 64 0l12 86 6 86H60l6-86z"/>
<path d="M88 254h14v18H88zM118 254h14v18h-14z"/>
<path d="M78 84l-14 70 10 2 12-56zM142 84l14 70-10 2-12-56z"/>
</g>
<path d="M142 82l12 86 6 86" fill="none" stroke="#e9b863" stroke-opacity=".35" stroke-width="2"/>
<path d="M126 44l2 -22" stroke="#e9b863" stroke-opacity=".3" stroke-width="2"/>
</svg>"""

# --------------------------------------------------------------- scène 2
def polaroid(x, y, r, label, inner="#2b2622", w=86, h=100):
    t = '<g transform="translate(%d %d) rotate(%d)"><rect x="%d" y="%d" width="%d" height="%d" fill="#ddd4c1"/><rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (
        x, y, r, -w / 2, -h / 2, w, h, -w / 2 + 7, -h / 2 + 7, w - 14, h - 32, inner)
    if label:
        t += '<text x="0" y="%d" text-anchor="middle" font-family="Courier New,monospace" font-size="9" fill="#2a1d14">%s</text>' % (h / 2 - 9, label)
    return t + '</g>'

S2_PINS = [(150, 110), (560, 105), (140, 290), (565, 285), (350, 320), (255, 80)]
S2_CENTER = (350, 190)
S2_BACK = """<svg viewBox="0 0 700 400" preserveAspectRatio="none"><rect width="700" height="400" fill="#1b1815"/>
<rect x="50" y="34" width="600" height="334" fill="#2a1e14"/><rect x="62" y="46" width="576" height="310" fill="#5b4431"/>
<g opacity=".18" fill="#000">%s</g>
%s
<g transform="translate(350 190) rotate(-2)"><rect x="-58" y="-70" width="116" height="140" fill="#e4dccb"/><rect x="-49" y="-61" width="98" height="96" fill="#1e1a17"/>
<circle cx="0" cy="-22" r="18" fill="#4a423b"/><path d="M-32 35q32-44 64 0z" fill="#4a423b"/>
<text x="0" y="56" text-anchor="middle" font-family="Courier New,monospace" font-weight="bold" font-size="11" fill="#2a1d14">MARC DELCOURT</text></g>
<ellipse cx="350" cy="168" rx="70" ry="84" fill="none" stroke="#c1121f" stroke-width="3" opacity=".85" transform="rotate(-6 350 168)"/>
<g class="strings" stroke="#c1121f" stroke-width="2.2" fill="none">%s</g>
<g fill="#b3121b">%s<circle cx="350" cy="124" r="5"/></g>
<rect x="430" y="300" width="70" height="40" fill="#e8d98a" transform="rotate(4 465 320)"/>
<text x="465" y="324" text-anchor="middle" font-family="Courier New,monospace" font-size="9" fill="#3a2a12" transform="rotate(4 465 320)">mercredi ?</text>
</svg>""" % (
    "".join('<circle cx="%d" cy="%d" r="1.4"/>' % (random.Random(i).randint(62, 638), random.Random(i * 7).randint(46, 356)) for i in range(160)),
    polaroid(150, 130, -6, "WESTALE") + polaroid(560, 125, 5, "LE CAFÉ") + polaroid(140, 300, 4, "15 ANS") + polaroid(565, 300, -4, "") + polaroid(255, 98, 3, "", w=70, h=60),
    "".join('<path pathLength="1" d="M%d %d Q%d %d 350 124"/>' % (px, py, (px + 350) // 2, max(py, 124) + 26) for px, py in S2_PINS),
    "".join('<circle cx="%d" cy="%d" r="5"/>' % p for p in S2_PINS),
)

S2_MID = """<svg viewBox="0 0 600 320"><defs>
<linearGradient id="s2ray" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f1d08a" stop-opacity=".0"/><stop offset=".5" stop-color="#f1d08a" stop-opacity=".22"/><stop offset="1" stop-color="#f1d08a" stop-opacity="0"/></linearGradient></defs>
<path fill="url(#s2ray)" d="M240 40h200v280H200z" class="ray"/>
<path fill="#16110d" d="M150 0h300v320h-34V34H184v286h-34z"/>
<path fill="#0c0907" d="M150 0h300v10H150z"/>
<path fill="#2a2019" d="M184 34l74 22v252l-74 12z"/>
<path fill="none" stroke="#120d0a" stroke-width="3" d="M196 74l50 12v80l-50-10zM196 182l50 8v86l-50 12z"/>
<circle cx="248" cy="186" r="4" fill="#c9a45c"/>
</svg>"""

S2_FRONT = """<svg viewBox="0 0 260 170"><g transform="rotate(-4 130 90)">
<rect x="20" y="30" width="220" height="130" fill="#d9cfbb"/>
<path d="M20 30l110 70 110-70" fill="none" stroke="#a99f8a" stroke-width="2"/>
<path d="M20 160l84-58M240 160l-84-58" stroke="#bdb39e" stroke-width="1.5"/>
<rect x="20" y="30" width="220" height="130" fill="none" stroke="#8d846f" stroke-width="1"/>
<text x="130" y="140" text-anchor="middle" font-family="'Brush Script MT','Segoe Script',cursive" font-style="italic" font-size="28" fill="#a3121c">Souviens-toi.</text>
<circle cx="130" cy="98" r="9" fill="#8e1018"/></g></svg>"""

# --------------------------------------------------------------- scène 3
S3_BACK = """<svg viewBox="0 0 700 400" preserveAspectRatio="none"><defs>
<linearGradient id="s3sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05070a"/><stop offset="1" stop-color="#18202a"/></linearGradient>
<radialGradient id="s3moon"><stop offset="0" stop-color="#cfd6de" stop-opacity=".9"/><stop offset=".2" stop-color="#cfd6de" stop-opacity=".25"/><stop offset="1" stop-color="#cfd6de" stop-opacity="0"/></radialGradient></defs>
<rect width="700" height="400" fill="url(#s3sky)"/>
<circle cx="560" cy="80" r="90" fill="url(#s3moon)"/><circle cx="560" cy="80" r="16" fill="#dfe4ea"/>
%s%s
</svg>""" % (trees_far(3, "#131a22", 300, 120, 200, 46, 30), trees_far(9, "#06080b", 380, 150, 260, 64, 42))

S3_MID = """<svg viewBox="0 0 600 300"><defs>
<radialGradient id="s3hl"><stop offset="0" stop-color="#fffbe8"/><stop offset=".18" stop-color="#fff3c4" stop-opacity=".85"/><stop offset="1" stop-color="#fff3c4" stop-opacity="0"/></radialGradient></defs>
<path fill="#0f1216" d="M150 300l110-110h80l110 110z"/>
<path stroke="#c9c2a8" stroke-width="3" stroke-dasharray="14 14" d="M300 190v110"/>
<g fill="#050608">
<path d="M196 262l18-56q14-40 86-42 72 2 86 42l18 56z"/>
<path d="M232 206l20-30q48-12 96 0l20 30z" fill="#1a2028"/>
<rect x="190" y="252" width="220" height="22" rx="4"/>
<rect x="198" y="272" width="30" height="22"/><rect x="372" y="272" width="30" height="22"/></g>
<circle cx="232" cy="236" r="110" fill="url(#s3hl)" class="hl"/>
<circle cx="368" cy="236" r="110" fill="url(#s3hl)" class="hl"/>
<circle cx="232" cy="236" r="12" fill="#fffef6"/><circle cx="368" cy="236" r="12" fill="#fffef6"/>
</svg>"""

S3_FRONT = """<svg viewBox="0 0 320 140"><defs>
<filter id="s3blur" x="-50%" y="-100%" width="200%" height="300%"><feGaussianBlur stdDeviation="9"/></filter></defs>
<g class="stop" filter="url(#s3blur)" fill="#ff1a24"><ellipse cx="80" cy="40" rx="44" ry="14"/><ellipse cx="240" cy="40" rx="44" ry="14"/></g>
<g fill="#ff4b52"><rect x="52" y="34" width="56" height="12" rx="3"/><rect x="212" y="34" width="56" height="12" rx="3"/></g>
<path fill="#0a0b0d" d="M20 76l10-10h260l10 10-10 56H30z"/>
<text x="160" y="112" text-anchor="middle" font-family="'Courier New',monospace" font-size="20" letter-spacing="2" fill="#e3d6c0">15 ans plus tôt</text>
</svg>"""

# --------------------------------------------------------------- scène 4
def bare_tree(x, base, h, flip=1):
    s = h / 260
    return ('<g transform="translate(%d %d) scale(%.2f %.2f)"><path d="M-8 0q4-90 2-170l-46-60 6-4 44 52q2-40 22-78l7 3q-20 44-18 88l40-40 6 5-46 54q-4 70 4 150z"/>'
            '<path d="M-6 -120l-38-20 3-6 38 18zM6 -150l30-10 2 6-30 12z"/></g>') % (x, base, s * flip, s)

S4_BACK = """<svg viewBox="0 0 700 400" preserveAspectRatio="none"><defs>
<linearGradient id="s4sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a4552"/><stop offset=".65" stop-color="#9aa0a3"/><stop offset="1" stop-color="#d9c2a4"/></linearGradient></defs>
<rect width="700" height="400" fill="url(#s4sky)"/>
<g fill="#6d757d" opacity=".75">%s</g>
<g fill="#2c333a">%s</g>
<rect y="372" width="700" height="28" fill="#2c333a"/>
</svg>""" % (
    bare_tree(120, 390, 170) + bare_tree(300, 390, 140, -1) + bare_tree(470, 390, 180) + bare_tree(640, 390, 150, -1),
    bare_tree(40, 400, 300) + bare_tree(640, 400, 330, -1),
)

S4_MID = """<svg viewBox="0 0 360 300"><defs>
<linearGradient id="s4stone" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8b8f95"/><stop offset="1" stop-color="#4d5157"/></linearGradient></defs>
<path fill="url(#s4stone)" d="M70 290V120Q70 36 180 36t110 84v170z"/>
<path fill="none" stroke="#3b3f44" stroke-width="2" d="M84 286V122q0-72 96-72t96 72v164"/>
<text x="180" y="150" text-anchor="middle" font-family="Georgia,'Times New Roman',serif" font-size="46" letter-spacing="10" fill="#33363b">EMMA</text>
<text x="180" y="150" text-anchor="middle" font-family="Georgia,'Times New Roman',serif" font-size="46" letter-spacing="10" fill="#b5b9be" opacity=".35" transform="translate(1 1.5)">EMMA</text>
<path d="M140 176h80" stroke="#3b3f44" stroke-width="2"/>
<path fill="#1f2a22" d="M40 300l10-18 6 10 8-22 6 18 10-12 4 14 12-20 6 22 10-10 6 14 10-18 6 16 12-14 4 14 10-20 8 20 8-12 6 14 12-22 6 18 10-12 6 12 10-18 6 18 10-14 6 12 10-20 8 22 8-10 6 12h12z"/>
</svg>"""

S4_FRONT = """<svg viewBox="0 0 200 130"><g transform="rotate(-8 100 70)">
<rect x="30" y="30" width="140" height="94" rx="6" fill="#5a3a22"/>
<rect x="36" y="36" width="128" height="82" rx="4" fill="none" stroke="#8a6440" stroke-width="1.5" stroke-dasharray="4 3"/>
<rect x="30" y="30" width="16" height="94" rx="4" fill="#40291a"/>
<rect x="150" y="66" width="28" height="12" rx="3" fill="#3b2617"/><circle cx="170" cy="72" r="3" fill="#b99a5c"/>
<rect x="160" y="118" width="6" height="12" fill="#8e1018"/></g></svg>"""

SCENES = [
    dict(id="westale", file="popup_01_westale.html", ch="Chapitre 1", title="Westale sous la pluie",
         quote="La pluie ne lave jamais Westale. Devant le café des mercredis, seul mon reflet m’attendait.",
         paper="#202833", floor="#1a1f26", accent="#e9b863", fx="rain",
         layers=[("back", S1_BACK, 700, 400, 0, 0), ("mid", S1_MID, 600, 300, 130, -10), ("front", S1_FRONT, 160, 204, 250, 150)]),
    dict(id="tableau", file="popup_02_tableau.html", ch="Chapitre 2", title="La pièce verrouillée",
         quote="Un immense tableau d’enquêteur couvert de photos et de fils rouges menant à Marc Delcourt.",
         paper="#1b1815", floor="#211b16", accent="#c1121f", fx="",
         layers=[("back", S2_BACK, 700, 400, 0, 0), ("mid", S2_MID, 640, 340, 120, 0), ("front", S2_FRONT, 230, 150, 250, -120)]),
    dict(id="accident", file="popup_03_accident.html", ch="Chapitre 6", title="Le cauchemar",
         quote="La pluie, les phares aveuglants, les cris… et Emma sur la banquette arrière.",
         paper="#07090c", floor="#0c0f13", accent="#ff2a33", fx="rain flash",
         layers=[("back", S3_BACK, 700, 400, 0, 0), ("mid", S3_MID, 600, 300, 130, 0), ("front", S3_FRONT, 220, 96, 270, -215)]),
    dict(id="cimetiere", file="popup_04_cimetiere.html", ch="Chapitre 8", title="L’aube au cimetière",
         quote="J’ai posé son carnet contre le marbre, et j’ai murmuré : Je me souviens maintenant.",
         paper="#4b5560", floor="#2e353c", accent="#d9c2a4", fx="fog",
         layers=[("back", S4_BACK, 700, 400, 0, 0), ("mid", S4_MID, 330, 275, 140, -30), ("front", S4_FRONT, 120, 78, 200, 60)]),
]

CSS = r"""
:root{--ink:#e7dfcf}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;background:#07080a;color:var(--ink);font-family:Georgia,'Times New Roman',serif;overflow:hidden;-webkit-tap-highlight-color:transparent}
body::after{content:"";position:fixed;inset:0;pointer-events:none;opacity:.07;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E");animation:grain .5s steps(4) infinite}
@keyframes grain{0%{transform:translate(0,0)}25%{transform:translate(-8px,5px)}50%{transform:translate(6px,-7px)}75%{transform:translate(-4px,-3px)}}
.scene{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;transition:opacity .6s}
.scene[hidden]{display:none}
.vp{width:820px;height:660px;position:relative;flex:none;transform-origin:50% 50%}
.cap{position:absolute;left:0;right:0;text-align:center;pointer-events:none}
.cap.top{top:0}.cap.bot{bottom:0;padding:0 40px}
.ch{font-family:'Courier New',monospace;font-size:13px;letter-spacing:.35em;text-transform:uppercase;color:var(--accent)}
.tt{font-size:30px;margin-top:6px;letter-spacing:.02em}
.q{font-style:italic;font-size:19px;line-height:1.45;color:#cfc6b4;max-width:640px;margin:0 auto;opacity:0;transform:translateY(8px);transition:opacity .9s .9s,transform .9s .9s}
.book:not(.closed)~.cap .q,.scene:not(.closed) .q{opacity:1;transform:none}
.hint{font-family:'Courier New',monospace;font-size:11px;letter-spacing:.2em;color:#6d6a63;margin-top:10px;text-transform:uppercase}
.book{position:absolute;left:0;right:0;top:18px;height:440px;perspective:1600px;perspective-origin:50% 20%;cursor:pointer}
.stage{position:absolute;left:60px;top:20px;width:700px;height:400px;transform-style:preserve-3d;transform:scale(.8) rotateX(calc(-20deg + var(--py,0deg))) rotateY(var(--px,0deg));transition:transform .25s ease-out}
.floor{position:absolute;left:-30px;top:100%;width:760px;height:340px;transform-origin:50% 0;transform:rotateX(90deg);background:linear-gradient(180deg,rgba(0,0,0,.55),rgba(0,0,0,0) 22%),var(--floor);box-shadow:0 0 0 1px rgba(255,255,255,.04),0 40px 80px rgba(0,0,0,.6);border-radius:0 0 6px 6px}
.floor::before{content:"";position:absolute;inset:14px;border:1px solid rgba(255,255,255,.05)}
.layer{position:absolute;bottom:0;left:50%;transform-origin:50% 100%;transform:translateX(calc(-50% + var(--x,0px))) translateZ(var(--z)) rotateX(var(--f,0deg));transition:transform 1.15s cubic-bezier(.25,.85,.3,1.08);transition-delay:var(--d);transform-style:preserve-3d}
.layer svg{display:block;width:100%;height:100%}
.layer.back{box-shadow:0 0 0 1px rgba(255,255,255,.05);background:var(--paper);overflow:hidden}
.layer.mid svg,.layer.front svg{filter:drop-shadow(0 8px 6px rgba(0,0,0,.55))}
.book.closed .layer{--f:-89deg;transition-delay:var(--dc);transition-timing-function:cubic-bezier(.6,0,.4,1);transition-duration:.9s}
/* effets */
.rain{position:absolute;inset:-40px;pointer-events:none;opacity:.35;background:repeating-linear-gradient(105deg,transparent 0 14px,rgba(200,215,230,.5) 14px 15px,transparent 15px 31px);background-size:62px 62px;animation:rain .45s linear infinite}
.rain.r2{opacity:.2;background-size:41px 41px;animation-duration:.3s}
@keyframes rain{to{background-position:-17px 62px}}
.fog{position:absolute;left:-80px;right:-80px;height:120px;pointer-events:none;background:radial-gradient(ellipse at 30% 50%,rgba(225,225,222,.55),transparent 60%),radial-gradient(ellipse at 75% 60%,rgba(225,225,222,.45),transparent 60%);filter:blur(6px);animation:fog 14s ease-in-out infinite alternate}
.fog.f1{bottom:0}.fog.f2{bottom:70px;opacity:.6;animation-duration:19s;animation-direction:alternate-reverse}
@keyframes fog{from{transform:translateX(-50px)}to{transform:translateX(50px)}}
.flash{position:absolute;inset:0;background:#ff1a24;mix-blend-mode:screen;opacity:0;pointer-events:none;animation:flash 6s infinite}
@keyframes flash{0%,82%,100%{opacity:0}84%{opacity:.55}86%{opacity:.08}88%{opacity:.4}92%{opacity:0}}
.flick{animation:flick 3.2s steps(1) infinite}
.flick:nth-child(3n){animation-delay:-1.3s}.flick:nth-child(4n){animation-duration:4.7s}
@keyframes flick{0%,100%{opacity:.8}47%{opacity:.1}52%{opacity:.8}71%{opacity:.25}}
.lampglow{animation:lamp 4s infinite}
@keyframes lamp{0%,100%{opacity:1}60%{opacity:.85}62%{opacity:.4}64%{opacity:.95}}
.strings path{stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 1.4s ease-in-out}
.book:not(.closed) .strings path{stroke-dashoffset:0}
.strings path:nth-child(2){transition-delay:1.3s}.strings path:nth-child(3){transition-delay:1.5s}.strings path:nth-child(4){transition-delay:1.7s}.strings path:nth-child(5){transition-delay:1.9s}.strings path:nth-child(6){transition-delay:2.1s}.strings path:nth-child(1){transition-delay:1.1s}
.hl{animation:hl 6s ease-in infinite;transform-box:fill-box;transform-origin:center}
@keyframes hl{0%{transform:scale(.6);opacity:.6}80%{transform:scale(1.5);opacity:1}84%,100%{transform:scale(.6);opacity:.5}}
.stop{animation:stop 2.4s ease-in-out infinite}
@keyframes stop{0%,100%{opacity:.55}50%{opacity:1}}
.ray{animation:ray 5s ease-in-out infinite}
@keyframes ray{0%,100%{opacity:.7}50%{opacity:1}}
/* navigation du lecteur */
.nav{position:fixed;bottom:14px;left:0;right:0;display:flex;align-items:center;justify-content:center;gap:18px;z-index:5}
.nav button{background:none;border:1px solid #3a3833;color:var(--ink);width:42px;height:42px;border-radius:50%;font-size:18px;cursor:pointer}
.nav button:hover{border-color:#c1121f}
.dots{display:flex;gap:9px}.dots i{width:8px;height:8px;border-radius:50%;background:#3a3833;transition:background .3s}.dots i.on{background:#c1121f}
.credit{position:fixed;top:12px;left:16px;font-family:'Courier New',monospace;font-size:11px;letter-spacing:.3em;color:#5f5b53;text-transform:uppercase;z-index:5}
@media (prefers-reduced-motion:reduce){.rain,.fog,.flash,.flick,.hl,.stop,.lampglow,body::after{animation:none}}
"""

ZS = {"back": 0, "mid": None, "front": None}
DELAY = {"back": (0, .5), "mid": (.3, .25), "front": (.6, 0)}


def scene_html(s, hidden=False, closed=True):
    lay = []
    for name, svg, w, h, z, x in s["layers"]:
        d, dc = DELAY[name]
        extra = ""
        if name == "back":
            if "rain" in s["fx"]:
                extra += '<div class="rain"></div><div class="rain r2"></div>'
            if "flash" in s["fx"]:
                extra += '<div class="flash"></div>'
            if "fog" in s["fx"]:
                extra += '<div class="fog f1"></div><div class="fog f2"></div>'
        lay.append('<div class="layer %s" style="width:%dpx;height:%dpx;--z:%dpx;--x:%dpx;--d:%.2fs;--dc:%.2fs">%s%s</div>' % (name, w, h, z, x, d, dc, svg, extra))
    return """<section class="scene%s" id="sc-%s" style="--paper:%s;--floor:%s;--accent:%s"%s>
<div class="vp">
<div class="cap top"><div class="ch">%s</div><div class="tt">%s</div></div>
<div class="book%s" role="button" tabindex="0" aria-label="Plier ou déplier la scène « %s »">
<div class="stage"><div class="floor"></div>%s</div>
</div>
<div class="cap bot"><p class="q">%s</p><div class="hint">Toucher pour plier · déplier</div>%s</div>
</div></section>""" % (" closed" if closed else "", s["id"], s["paper"], s["floor"], s["accent"], " hidden" if hidden else "",
                       s["ch"], s["title"], " closed" if closed else "", s["title"], "".join(lay), s["quote"] if s.get("noquotes") else "« %s »" % s["quote"],
                       ('<button class="clipbtn" data-clip="%s" data-poster="%s" data-label="%s">▶ %s</button>' % (s["clip"], s.get("poster", ""), s["title"], s.get("cliplabel", "Séquence"))) if s.get("clip") else "")


JS = r"""
(function(){
  const scenes=[...document.querySelectorAll('.scene')];
  function fit(){const s=Math.min(innerWidth/760,innerHeight/(document.querySelector('.nav')?770:710));document.querySelectorAll('.vp').forEach(v=>v.style.transform='scale('+Math.min(s,1.35)+')');}
  addEventListener('resize',fit);fit();
  function setOpen(sc,open){sc.classList.toggle('closed',!open);sc.querySelector('.book').classList.toggle('closed',!open);}
  scenes.forEach(sc=>{const b=sc.querySelector('.book');
    const t=()=>setOpen(sc,sc.classList.contains('closed'));
    b.addEventListener('click',t);b.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();t();}});});
  function par(x,y){document.querySelectorAll('.stage').forEach(st=>{st.style.setProperty('--px',(x*12).toFixed(2)+'deg');st.style.setProperty('--py',(y*-7).toFixed(2)+'deg');});}
  addEventListener('mousemove',e=>par(e.clientX/innerWidth-.5,e.clientY/innerHeight-.5));
  addEventListener('touchmove',e=>{const t=e.touches[0];par(t.clientX/innerWidth-.5,t.clientY/innerHeight-.5);},{passive:true});
  addEventListener('deviceorientation',e=>{if(e.gamma==null)return;par(Math.max(-1,Math.min(1,e.gamma/40))*.5,Math.max(-1,Math.min(1,(e.beta-45)/40))*.5);});
  window.__popup={scenes,setOpen};
  if(!document.querySelector('.nav')){setTimeout(()=>setOpen(scenes[0],true),450);return;}
  let i=0;const dots=document.querySelector('.dots');
  scenes.forEach((_,k)=>{const d=document.createElement('i');dots.appendChild(d);});
  let busy=false;
  function go(n){if(busy)return;n=(n+scenes.length)%scenes.length;if(n===i&&!scenes[i].hidden)return;busy=true;
    const cur=scenes[i];setOpen(cur,false);
    setTimeout(()=>{cur.hidden=true;i=n;const nx=scenes[i];nx.hidden=false;fit();
      [...dots.children].forEach((d,k)=>d.classList.toggle('on',k===i));
      requestAnimationFrame(()=>requestAnimationFrame(()=>{setOpen(nx,true);busy=false;}));
      history.replaceState(null,'','#'+nx.id.slice(3));},950);}
  document.querySelector('.prev').onclick=()=>go(i-1);document.querySelector('.next').onclick=()=>go(i+1);
  addEventListener('keydown',e=>{if(e.key==='ArrowRight')go(i+1);if(e.key==='ArrowLeft')go(i-1);});
  let sx=null;addEventListener('touchstart',e=>{sx=e.touches[0].clientX;},{passive:true});
  addEventListener('touchend',e=>{if(sx==null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>60)go(i+(dx<0?1:-1));sx=null;});
  const start=Math.max(0,scenes.findIndex(s=>s.id==='sc-'+location.hash.slice(1)));
  scenes.forEach((s,k)=>s.hidden=k!==start);i=start;[...dots.children].forEach((d,k)=>d.classList.toggle('on',k===i));
  setTimeout(()=>setOpen(scenes[i],true),450);
})();
"""


def page(title, body):
    return """<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s</title><style>%s</style></head>
<body>%s<script>%s</script></body></html>""" % (title, CSS, body, JS)


exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes2.py'), encoding='utf-8').read())

for s in SCENES:
    with open(os.path.join(OUT, s["file"]), "w", encoding="utf-8") as f:
        f.write(page("La Disparue — Pop-up 3D — " + s["title"], scene_html(s)))

body = '<div class="credit">La Disparue · livre pop-up</div>' + "".join(scene_html(s, hidden=(k > 0)) for k, s in enumerate(READER)) + \
       '<div class="nav"><button class="prev" aria-label="Scène précédente">‹</button><div class="dots"></div><button class="next" aria-label="Scène suivante">›</button></div>'
with open(os.path.join(OUT, "livre_popup_3d.html"), "w", encoding="utf-8") as f:
    f.write(page("La Disparue — Livre pop-up 3D", body))
print("ok")
