#!/usr/bin/env python3
"""Génère les 6 animations SVG autonomes de « La Disparue » + apercu.html."""
import os, sys, random

OUT = sys.argv[1]
HEAD = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 320" width="480" height="320" role="img">\n<title>%s</title>\n'
GRAIN = '''<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="3"><animate attributeName="seed" values="1;2;3;4;5" dur=".5s" calcMode="discrete" repeatCount="indefinite"/></feTurbulence><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .07 0"/></filter>'''
GRAIN_RECT = '<rect width="480" height="320" filter="url(#grain)" pointer-events="none"/>'
VIGNETTE = '<radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".75"/></radialGradient>'
VIG_RECT = '<rect width="480" height="320" fill="url(#vig)"/>'
REDUCE = '@media (prefers-reduced-motion:reduce){*{animation:none!important}}'
files = {}

# 1 ─ pluie film noir
r = random.Random(1)
drops = []
for i in range(90):
    x = r.randint(-60, 520); y = r.randint(-320, 0); l = r.randint(14, 30)
    d = r.uniform(.45, .8); delay = -r.uniform(0, 1)
    op = r.choice([.25, .35, .5, .65])
    drops.append('<line x1="%d" y1="%d" x2="%d" y2="%d" style="animation-duration:%.2fs;animation-delay:%.2fs" opacity="%.2f"/>' % (x, y, x - l * .3, y + l, d, delay, op))
ripples = []
for i in range(7):
    cx = r.randint(120, 360); cy = r.randint(262, 292); dl = -r.uniform(0, 1.6)
    ripples.append('<ellipse cx="%d" cy="%d" rx="20" ry="4" style="animation-delay:%.2fs"/>' % (cx, cy, dl))
files["01_pluie_noir.svg"] = HEAD % "Pluie film noir" + '''<defs>%s%s
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1e2731"/><stop offset="1" stop-color="#0b0f14"/></linearGradient>
<linearGradient id="pud" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2e3a47"/><stop offset="1" stop-color="#11161c"/></linearGradient></defs>
<style>.rain line{stroke:#c9d6e3;stroke-width:1.2;stroke-linecap:round;animation:fall linear infinite}
@keyframes fall{to{transform:translate(-110px,380px)}}
.rip ellipse{fill:none;stroke:#c9d6e3;stroke-width:1;transform-box:fill-box;transform-origin:center;animation:rip 1.6s ease-out infinite;opacity:0}
@keyframes rip{0%%{transform:scale(.1);opacity:.8}100%%{transform:scale(1.6);opacity:0}}
.win{animation:win 5s steps(1) infinite}@keyframes win{0%%,100%%{opacity:.8}63%%{opacity:.15}66%%{opacity:.8}}%s</style>
<rect width="480" height="320" fill="url(#sky)"/>
<path fill="#151c24" d="M0 250V90h50V60h40v40h40V30h60v90h40V70h70v40h40V20h40v100h50V80h50v170z"/>
<g fill="#e9b863"><rect x="150" y="60" width="7" height="10" opacity=".7"/><rect x="170" y="90" width="7" height="10" opacity=".4" class="win"/><rect x="390" y="50" width="7" height="10" opacity=".6"/><rect x="20" y="120" width="7" height="10" opacity=".5"/><rect x="330" y="140" width="7" height="10" opacity=".7" class="win"/></g>
<rect y="250" width="480" height="70" fill="#0d1116"/>
<ellipse cx="240" cy="278" rx="170" ry="26" fill="url(#pud)"/>
<g class="rip">%s</g>
<g class="rain">%s</g>
%s%s</svg>''' % (GRAIN, VIGNETTE, REDUCE, "".join(ripples), "".join(drops), VIG_RECT, GRAIN_RECT)

# 2 ─ ampoule vacillante
r = random.Random(2)
dust = []
for i in range(26):
    x = r.randint(120, 360); y = r.randint(110, 300); s = r.uniform(.8, 2)
    dust.append('<circle cx="%d" cy="%d" r="%.1f" style="animation-duration:%.1fs;animation-delay:-%.1fs"/>' % (x, y, s, r.uniform(7, 14), r.uniform(0, 10)))
files["02_ampoule_vacillante.svg"] = HEAD % "Ampoule de grenier vacillante" + '''<defs>%s%s
<radialGradient id="glow" cx=".5" cy=".35" r=".6"><stop offset="0" stop-color="#ffd98a" stop-opacity=".55"/><stop offset=".5" stop-color="#c98b3b" stop-opacity=".15"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
<radialGradient id="bulb" cx=".45" cy=".4"><stop offset="0" stop-color="#fffbe6"/><stop offset=".6" stop-color="#ffd27a"/><stop offset="1" stop-color="#c97a24"/></radialGradient></defs>
<style>.lit{animation:fl 3.7s steps(1) infinite}
@keyframes fl{0%%,100%%{opacity:1}12%%{opacity:.35}14%%{opacity:1}43%%{opacity:.85}44%%{opacity:.15}46%%{opacity:.9}47%%{opacity:.2}49%%{opacity:1}78%%{opacity:.6}80%%{opacity:1}}
.sway{transform-origin:240px 0;animation:sw 6s ease-in-out infinite}@keyframes sw{0%%,100%%{transform:rotate(-2.5deg)}50%%{transform:rotate(2.5deg)}}
.dust circle{fill:#f3e2b8;opacity:.55;animation:dr linear infinite}
@keyframes dr{0%%{transform:translate(0,0);opacity:0}20%%{opacity:.6}100%%{transform:translate(24px,-70px);opacity:0}}%s</style>
<rect width="480" height="320" fill="#0c0a08"/>
<path fill="#16110c" d="M0 0h480L320 70H160z"/><path d="M160 70h160M120 88l-120 52M360 88l120 52" stroke="#1f1912" stroke-width="10"/>
<g class="sway">
<rect class="lit" x="0" y="0" width="480" height="320" fill="url(#glow)" transform="translate(-240 -40) scale(2 1.3)"/>
<line x1="240" y1="0" x2="240" y2="92" stroke="#2a241c" stroke-width="2"/>
<rect x="232" y="90" width="16" height="14" fill="#3b342a"/>
<path class="lit" d="M240 104c-14 0-22 10-22 22 0 10 6 15 10 22h24c4-7 10-12 10-22 0-12-8-22-22-22z" fill="url(#bulb)"/>
<path d="M240 104c-14 0-22 10-22 22 0 10 6 15 10 22h24c4-7 10-12 10-22 0-12-8-22-22-22z" fill="none" stroke="#6b5a3e" stroke-width="1"/>
<path d="M234 140l3-14 3 8 3-8 3 14" fill="none" stroke="#7a4a12" stroke-width="1"/>
</g>
<g class="dust">%s</g>
<path fill="#0a0806" d="M0 320V250h70v-24h60v24h40v70zM300 320v-60l40-30h90v90z"/>
%s%s</svg>''' % (GRAIN, VIGNETTE, REDUCE, "".join(dust), VIG_RECT, GRAIN_RECT)

# 3 ─ écriture « Souviens-toi. »
files["03_souviens_toi_ecriture.svg"] = HEAD % "« Souviens-toi. » écrit à la main" + '''<defs>%s
<linearGradient id="pap" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2d8c3"/><stop offset="1" stop-color="#c8bc a2"/></linearGradient></defs>
<style>.ink{fill:transparent;stroke:#1d1814;stroke-width:1.1;stroke-dasharray:900;stroke-dashoffset:900;animation:wr 7s ease-in-out infinite}
@keyframes wr{0%%{stroke-dashoffset:900;fill:transparent}45%%{stroke-dashoffset:0;fill:transparent}55%%{fill:#1d1814}88%%{fill:#1d1814;stroke-dashoffset:0;opacity:1}96%%,100%%{opacity:0;fill:#1d1814;stroke-dashoffset:0}}
.ul{stroke:#a3121c;stroke-width:4;stroke-linecap:round;fill:none;stroke-dasharray:1;stroke-dashoffset:1;animation:ul 7s ease-in-out infinite}
@keyframes ul{0%%,52%%{stroke-dashoffset:1;opacity:1}62%%{stroke-dashoffset:0}88%%{stroke-dashoffset:0;opacity:1}96%%,100%%{opacity:0;stroke-dashoffset:0}}%s</style>
<rect width="480" height="320" fill="#0d0b09"/>
<g transform="rotate(-3 240 160)">
<rect x="50" y="60" width="380" height="200" fill="#ddd2bb"/>
<g stroke="#b9ac90" stroke-width=".8">%s</g>
<line x1="88" y1="60" x2="88" y2="260" stroke="#c98a8a" stroke-width="1"/>
<text class="ink" x="240" y="178" text-anchor="middle" font-family="'Brush Script MT','Segoe Script','Lucida Handwriting',cursive" font-style="italic" font-size="58">Souviens-toi.</text>
<path class="ul" pathLength="1" d="M120 200q60 8 120 2t118 4"/>
</g>
%s%s</svg>''' % (GRAIN, REDUCE, "".join('<line x1="50" y1="%d" x2="430" y2="%d"/>' % (y, y) for y in range(92, 260, 28)), VIG_RECT.replace("url(#vig)", "#000\" opacity=\"0"), GRAIN_RECT)
files["03_souviens_toi_ecriture.svg"] = files["03_souviens_toi_ecriture.svg"].replace('<rect width="480" height="320" fill="#000" opacity="0"/>', '')

# 4 ─ tableau aux fils rouges
pins = [(90, 80), (390, 70), (80, 230), (400, 240), (250, 270)]
center = (240, 120)
def pol(x, y, rot, label=""):
    return ('<g transform="translate(%d %d) rotate(%d)"><rect x="-34" y="-40" width="68" height="80" fill="#ddd4c1"/><rect x="-28" y="-34" width="56" height="54" fill="#2b2622"/>'
            '<text y="33" text-anchor="middle" font-family="Courier New,monospace" font-size="7" fill="#2a1d14">%s</text></g>') % (x, y + 22, rot, label)
strings = "".join('<path pathLength="1" d="M%d %d Q%d %d %d %d" style="animation-delay:%.1fs"/>' % (px, py, (px + center[0]) / 2, max(py, center[1]) + 22, center[0], center[1], k * .5) for k, (px, py) in enumerate(pins))
files["04_tableau_fils_rouges.svg"] = HEAD % "Tableau d'enquête aux fils rouges" + '''<defs>%s%s</defs>
<style>.str path{fill:none;stroke:#c1121f;stroke-width:2;stroke-dasharray:1;stroke-dashoffset:1;animation:st 8s ease-in-out infinite}
@keyframes st{0%%{stroke-dashoffset:1}18%%,80%%{stroke-dashoffset:0}92%%,100%%{stroke-dashoffset:-1}}
.tw{animation:tw 8s ease-in-out infinite;transform-origin:240px 120px}@keyframes tw{0%%,100%%{transform:none}50%%{transform:scale(1.015)}}
.circ{fill:none;stroke:#c1121f;stroke-width:2.5;stroke-dasharray:1;stroke-dashoffset:1;animation:ci 8s ease-in-out infinite}
@keyframes ci{0%%,35%%{stroke-dashoffset:1}50%%,85%%{stroke-dashoffset:0}95%%,100%%{stroke-dashoffset:1}}%s</style>
<rect width="480" height="320" fill="#120f0c"/>
<rect x="20" y="20" width="440" height="280" fill="#2a1e14"/><rect x="30" y="30" width="420" height="260" fill="#5b4431"/>
%s%s%s%s%s
<g class="tw"><rect x="196" y="72" width="88" height="104" fill="#e4dccb"/><rect x="203" y="79" width="74" height="70" fill="#1e1a17"/><circle cx="240" cy="104" r="14" fill="#4a423b"/><path d="M216 149q24-34 48 0z" fill="#4a423b"/>
<text x="240" y="166" text-anchor="middle" font-family="Courier New,monospace" font-weight="bold" font-size="9" fill="#2a1d14">MARC DELCOURT</text></g>
<ellipse class="circ" pathLength="1" cx="240" cy="124" rx="58" ry="66" transform="rotate(-5 240 124)"/>
<g class="str">%s</g>
<g fill="#b3121b">%s<circle cx="240" cy="120" r="4"/></g>
%s%s</svg>''' % (GRAIN, VIGNETTE, REDUCE,
                 pol(90, 60, -6, "WESTALE"), pol(390, 50, 5, "LE CAFÉ"), pol(80, 210, 4, "15 ANS"), pol(400, 220, -4, ""), pol(250, 240, 2, "EMMA ?"),
                 strings, "".join('<circle cx="%d" cy="%d" r="4"/>' % p for p in pins), VIG_RECT, GRAIN_RECT)

# 5 ─ poignée de porte
files["05_poignee_porte.svg"] = HEAD % "Poignée de porte qui s'abaisse" + '''<defs>%s%s
<linearGradient id="beam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffe0a0" stop-opacity=".55"/><stop offset="1" stop-color="#ffe0a0" stop-opacity="0"/></linearGradient>
<linearGradient id="brass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e4c27a"/><stop offset="1" stop-color="#7d5a22"/></linearGradient></defs>
<style>.h{transform-origin:300px 160px;animation:h 6s cubic-bezier(.5,0,.3,1) infinite}
@keyframes h{0%%,15%%{transform:rotate(0)}45%%,70%%{transform:rotate(34deg)}85%%,100%%{transform:rotate(0)}}
.gap{animation:g 6s ease-in-out infinite}@keyframes g{0%%,35%%{opacity:.25}55%%,72%%{opacity:1}90%%,100%%{opacity:.25}}
.ray{transform-origin:110px 160px;animation:rr 6s ease-in-out infinite}@keyframes rr{0%%,35%%{transform:scaleX(.2);opacity:0}58%%,72%%{transform:scaleX(1);opacity:.9}92%%,100%%{transform:scaleX(.2);opacity:0}}%s</style>
<rect width="480" height="320" fill="#0d0b0a"/>
<rect x="110" y="0" width="300" height="320" fill="#241b15"/>
<g fill="none" stroke="#17110d" stroke-width="4"><rect x="140" y="24" width="240" height="120"/><rect x="140" y="176" width="240" height="120"/></g>
<rect class="gap" x="106" y="0" width="5" height="320" fill="#ffe0a0"/>
<path class="ray" d="M106 0L0 0 0 320 106 320z" fill="url(#beam)" transform="scale(-1 1) translate(-212 0)"/>
<rect x="285" y="128" width="30" height="80" rx="6" fill="url(#brass)"/><rect x="295" y="178" width="10" height="16" rx="3" fill="#1a120a"/>
<g class="h"><circle cx="300" cy="160" r="11" fill="url(#brass)"/><path d="M300 152h-86q-8 0-8 8t8 8h86z" fill="url(#brass)"/><path d="M214 152h86" stroke="#f3dca6" stroke-width="1.5" opacity=".7"/></g>
%s%s</svg>''' % (GRAIN, VIGNETTE, REDUCE, VIG_RECT, GRAIN_RECT)

# 6 ─ phares & feux stop
files["06_phares_cauchemar.svg"] = HEAD % "Phares dans la nuit et feux stop" + '''<defs>%s%s
<radialGradient id="hl"><stop offset="0" stop-color="#fffef4"/><stop offset=".15" stop-color="#fff3c4" stop-opacity=".9"/><stop offset="1" stop-color="#fff3c4" stop-opacity="0"/></radialGradient>
<filter id="bl" x="-50%%" y="-200%%" width="200%%" height="500%%"><feGaussianBlur stdDeviation="8"/></filter></defs>
<style>.l{transform-box:fill-box;transform-origin:center;animation:l 5s cubic-bezier(.6,0,1,1) infinite}
@keyframes l{0%%{transform:scale(.08);opacity:.4}78%%{transform:scale(1.9);opacity:1}82%%,100%%{transform:scale(.08);opacity:0}}
.wash{animation:w 5s cubic-bezier(.7,0,1,1) infinite}@keyframes w{0%%,60%%{opacity:0}79%%{opacity:.9}81%%,100%%{opacity:0}}
.red{animation:r 5s infinite}@keyframes r{0%%,80%%{opacity:0}82%%{opacity:.75}86%%{opacity:.15}89%%{opacity:.6}100%%{opacity:0}}
.tail{animation:t 5s infinite}@keyframes t{0%%,80%%{opacity:0}83%%,95%%{opacity:1}100%%{opacity:0}}
.rain line{stroke:#9fb0c0;stroke-width:1;opacity:.35;animation:f .5s linear infinite}@keyframes f{to{transform:translate(-40px,320px)}}%s</style>
<rect width="480" height="320" fill="#04060a"/>
<g fill="#080b10"><path d="M0 240l30-90 20 50 30-110 30 120 25-70 30 100 40-130 30 110 30-60 30 80 40-120 35 110 30-70 30 90 20-50 30 80v90H0z"/></g>
<path fill="#0b0e13" d="M170 320l60-90h20l60 90z"/>
<g class="rain">%s</g>
<circle class="l" cx="214" cy="210" r="60" fill="url(#hl)"/><circle class="l" cx="266" cy="210" r="60" fill="url(#hl)"/>
<rect class="wash" width="480" height="320" fill="#fff8e1"/>
<g class="tail" filter="url(#bl)" fill="#ff1a24"><ellipse cx="170" cy="190" rx="40" ry="12"/><ellipse cx="310" cy="190" rx="40" ry="12"/></g>
<rect class="red" width="480" height="320" fill="#b3121b" style="mix-blend-mode:screen"/>
%s%s</svg>''' % (GRAIN, VIGNETTE, REDUCE,
                 "".join('<line x1="%d" y1="%d" x2="%d" y2="%d" style="animation-delay:-%.2fs"/>' % (x, y, x - 5, y + 18, random.Random(x).uniform(0, .5)) for x, y in [(random.Random(i).randint(0, 520), random.Random(i * 3).randint(-320, 0)) for i in range(50)]),
                 VIG_RECT, GRAIN_RECT)

# fix typo in gradient color
files["03_souviens_toi_ecriture.svg"] = files["03_souviens_toi_ecriture.svg"].replace("#c8bc a2", "#c8bca2")

LABELS = {
    "01_pluie_noir.svg": "Pluie diagonale et ondes sur flaque",
    "02_ampoule_vacillante.svg": "Ampoule de grenier qui grésille",
    "03_souviens_toi_ecriture.svg": "Écriture de « Souviens-toi. »",
    "04_tableau_fils_rouges.svg": "Les fils rouges se tendent",
    "05_poignee_porte.svg": "La poignée s’abaisse",
    "06_phares_cauchemar.svg": "Phares, puis feux stop",
}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'anims2.py'), encoding='utf-8').read())
for name, svg in files.items():
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(svg)

cards = "".join('<figure><img src="%s" alt="%s" loading="lazy"><figcaption><b>%s</b>%s</figcaption></figure>' % (n, LABELS[n], n, LABELS[n]) for n in files)
with open(os.path.join(OUT, "apercu.html"), "w", encoding="utf-8") as f:
    f.write("""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>La Disparue — Aperçu des animations</title><style>
body{margin:0;background:#07080a;color:#e7dfcf;font-family:Georgia,serif;padding:32px 18px}
h1{font-weight:normal;text-align:center;font-size:28px;margin:0 0 6px}p.s{text-align:center;font-family:'Courier New',monospace;font-size:12px;letter-spacing:.25em;color:#c1121f;margin:0 0 28px;text-transform:uppercase}
main{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:22px;max-width:1100px;margin:auto}
figure{margin:0;background:#0e0f12;border:1px solid #1f1e1b}img{display:block;width:100%%;height:auto}
figcaption{padding:10px 14px 14px;font-size:14px;color:#b9b2a3}figcaption b{display:block;font-family:'Courier New',monospace;font-weight:normal;font-size:12px;color:#e9b863;margin-bottom:3px}
</style></head><body><h1>La Disparue</h1><p class="s">Pack d’animations SVG · 13 boucles</p><main>%s</main></body></html>""" % cards)
print("ok")
