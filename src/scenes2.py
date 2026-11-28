# Scènes supplémentaires — exécuté dans le contexte de popup.py
import random as _r

# ------------------------------------------------------------ couverture
S0_MID = """<svg viewBox="0 0 260 300"><g class="ghost" stroke="#cfd6de" stroke-opacity=".45" stroke-width="1.5">
<path fill="#0a0c0f" d="M40 70q90-62 180 0z"/><path d="M130 10v8" stroke="#0a0c0f" stroke-width="3"/>
<path d="M130 70v120" stroke="#0a0c0f" stroke-width="3"/>
<circle cx="122" cy="98" r="13" fill="#0a0c0f"/>
<path fill="#0a0c0f" d="M104 116q18-8 36 0l10 70 14 100H82l10-100z"/>
<path d="M98 286h10v14H98zM128 286h10v14h-10z" fill="#0a0c0f"/>
<path d="M150 186l14 100" stroke="#c1121f" stroke-width="2" opacity=".6"/></g></svg>"""

S0_FRONT = """<svg viewBox="0 0 600 130">
<text x="300" y="92" text-anchor="middle" font-family="Georgia,'Times New Roman',serif" font-size="82" letter-spacing="10" fill="#0a0b0d" stroke="#e7dfcf" stroke-width="2.5" paint-order="stroke">LA DISPARUE</text>
<path class="thread" pathLength="1" d="M40 112q130 18 260 2t260 6" fill="none" stroke="#c1121f" stroke-width="3" stroke-linecap="round"/>
</svg>"""

# ------------------------------------------------------------ ch.3 palier
def _stairs():
    pts = []; x, y = 700, 400
    while x > 230:
        pts += ["%d,%d" % (x, y), "%d,%d" % (x, y - 26)]
        x -= 38; y -= 26
    pts += ["%d,%d" % (x, y), "%d,%d" % (x, 400)]
    rail = []; x, y = 690, 330
    while x > 260:
        rail.append('<line x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x, y, x, y + 62)); x -= 24; y -= 16.4
    return '<polygon fill="#161b21" points="%s"/><path d="M700 324L250 30" stroke="#232a33" stroke-width="5"/><g stroke="#1d232b" stroke-width="3">%s</g>' % (" ".join(pts), "".join(rail))

S5_BACK = """<svg viewBox="0 0 700 400" preserveAspectRatio="none"><defs>
<linearGradient id="s5w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fb0c2" stop-opacity=".55"/><stop offset="1" stop-color="#9fb0c2" stop-opacity="0"/></linearGradient></defs>
<rect width="700" height="400" fill="#0a0c0f"/>
<rect x="90" y="40" width="70" height="110" fill="#3a4654"/><path d="M125 40v110M90 95h70" stroke="#0a0c0f" stroke-width="4"/>
<path d="M90 150h70l60 250H30z" fill="url(#s5w)" opacity=".35"/>
%s
<g class="draft" fill="#c9d6e3">%s</g>
</svg>""" % (_stairs(), "".join('<circle cx="%d" cy="%d" r="1.3" style="animation-delay:-%.1fs"/>' % (_r.Random(i).randint(60, 640), _r.Random(i * 5).randint(60, 380), _r.Random(i * 9).uniform(0, 6)) for i in range(30)))

S5_MID = """<svg viewBox="0 0 640 340"><defs>
<linearGradient id="s5l" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#e9b863" stop-opacity=".35"/><stop offset="1" stop-color="#e9b863" stop-opacity="0"/></linearGradient></defs>
<path fill="#1a1410" d="M150 0h340v340h-36V40H186v300h-36z"/>
<path fill="#0c0907" d="M150 0h340v10H150z"/>
<path fill="#2b211a" d="M454 40l92-26v326l-92-12z"/>
<path fill="none" stroke="#17110c" stroke-width="3" d="M468 70l64-16v110l-64 10zM468 196l64-8v120l-64-6z"/>
<rect x="462" y="176" width="10" height="24" rx="3" fill="#b99a5c"/>
<g class="handle"><circle cx="467" cy="184" r="5" fill="#d9b874"/><path d="M467 180h34q5 0 5 4t-5 4h-34z" fill="#d9b874"/></g>
<path d="M186 340l40-80h188l40 80z" fill="url(#s5l)"/>
</svg>"""

S5_FRONT = """<svg viewBox="0 0 300 120">
<g transform="rotate(-8 80 80)"><path d="M20 60h120v50H20z" fill="#3a2b1f"/><path d="M20 60h120v8H20z" fill="#4d3a2a"/><rect x="70" y="80" width="20" height="5" rx="2" fill="#b99a5c"/></g>
<g fill="#d8cfbc"><rect x="150" y="70" width="60" height="42" transform="rotate(14 180 90)"/><rect x="200" y="60" width="54" height="40" transform="rotate(-20 227 80)" fill="#cfc5b0"/><rect x="120" y="90" width="50" height="30" transform="rotate(30 145 105)" fill="#e0d7c4"/></g>
<g stroke="#8d846f" stroke-width="1"><path d="M160 84h34M162 92h28M210 72h30M212 80h24"/></g>
<rect x="236" y="96" width="44" height="30" fill="#2b2622" transform="rotate(8 258 111)"/>
</svg>"""

# ------------------------------------------------------------ ch.4 grenier
S6_BACK = """<svg viewBox="0 0 700 400" preserveAspectRatio="none"><defs>
<linearGradient id="s6cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfd3d6" stop-opacity=".45"/><stop offset="1" stop-color="#cfd3d6" stop-opacity="0"/></linearGradient></defs>
<rect width="700" height="400" fill="#1c1712"/>
<path fill="#0d0a08" d="M0 0h700v40L350 0 0 40z"/>
<g fill="#0f0b08"><path d="M0 40L350 0l-6 0L0 30zM700 40L350 0l6 0 344 30z"/><rect x="0" y="120" width="700" height="14"/><rect x="110" y="0" width="16" height="400"/><rect x="574" y="0" width="16" height="400"/></g>
<path d="M300 60h100l-14 50h-72z" fill="#8d959c"/><path d="M350 60v50M307 85h86" stroke="#1c1712" stroke-width="4"/>
<path class="cone" d="M314 110h72l120 290H194z" fill="url(#s6cone)"/>
<g class="dustp" fill="#f0e4c6">%s</g>
</svg>""" % "".join('<circle cx="%d" cy="%d" r="%.1f" style="animation-delay:-%.1fs;animation-duration:%.1fs"/>' % (_r.Random(i).randint(240, 460), _r.Random(i * 3).randint(130, 390), _r.Random(i * 4).uniform(.8, 2), _r.Random(i * 6).uniform(0, 10), _r.Random(i * 8).uniform(8, 14)) for i in range(34))

S6_MID = """<svg viewBox="0 0 640 300">
<g fill="#4a3826" stroke="#2a1f14" stroke-width="2"><rect x="30" y="170" width="150" height="130"/><rect x="50" y="90" width="120" height="80"/><rect x="460" y="150" width="160" height="150"/></g>
<g fill="#b8a27c"><rect x="96" y="170" width="18" height="130"/><rect x="101" y="90" width="18" height="80"/><rect x="530" y="150" width="20" height="150"/></g>
<text x="110" y="250" text-anchor="middle" font-family="'Courier New',monospace" font-size="13" fill="#1c140c" transform="rotate(-2 110 250)">LUCAS</text>
<g fill="#110d0a"><circle cx="300" cy="196" r="26"/><circle cx="280" cy="172" r="10"/><circle cx="320" cy="172" r="10"/><ellipse cx="300" cy="256" rx="38" ry="44"/><ellipse cx="262" cy="292" rx="16" ry="10"/><ellipse cx="338" cy="292" rx="16" ry="10"/></g>
<circle cx="291" cy="192" r="3.5" fill="#cfd3d6" class="eye"/><circle cx="309" cy="192" r="3.5" fill="#cfd3d6" class="eye"/>
<g transform="rotate(8 410 200)"><rect x="372" y="150" width="76" height="96" fill="#2a2119"/><rect x="380" y="158" width="60" height="80" fill="#6d6458"/><circle cx="398" cy="186" r="9" fill="#3d3730"/><circle cx="422" cy="190" r="8" fill="#3d3730"/><path d="M384 238q14-30 28 0zM410 238q12-26 26 0z" fill="#3d3730"/></g>
<g fill="#cfc4ac"><rect x="200" y="270" width="80" height="10"/><rect x="196" y="280" width="86" height="10" fill="#b9ae96"/><rect x="204" y="290" width="78" height="10"/></g>
</svg>"""

S6_FRONT = """<svg viewBox="0 0 200 130"><defs><radialGradient id="s6g"><stop offset="0" stop-color="#ffe2a0" stop-opacity=".55"/><stop offset="1" stop-color="#ffe2a0" stop-opacity="0"/></radialGradient></defs>
<ellipse cx="100" cy="78" rx="100" ry="56" fill="url(#s6g)" class="halo"/>
<g transform="rotate(-6 100 74)"><rect x="36" y="34" width="128" height="84" rx="6" fill="#5a3a22"/><rect x="42" y="40" width="116" height="72" rx="4" fill="none" stroke="#8a6440" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="36" y="34" width="14" height="84" rx="4" fill="#40291a"/>
<text x="104" y="84" text-anchor="middle" font-family="Georgia,serif" font-size="15" fill="#b99a5c" letter-spacing="2">E.M.</text></g></svg>"""

# ------------------------------------------------------------ ch.5 carnet
S7_BACK = """<svg viewBox="0 0 700 400" preserveAspectRatio="none"><defs>
<linearGradient id="s7b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3f45"/><stop offset="1" stop-color="#1b1e22"/></linearGradient></defs>
<rect width="700" height="400" fill="url(#s7b)"/>
<g stroke="#16191c" stroke-width="2">%s</g>
<path d="M470 30h150v110H470z" fill="#a9b2ba" opacity=".7"/><path d="M545 30v110M470 85h150" stroke="#1b1e22" stroke-width="5"/>
<g class="rainw" stroke="#e8eef3" stroke-width="1" opacity=".5"><path d="M490 40v20M520 70v16M560 44v22M600 90v18M585 50v14"/></g>
<path d="M470 140h150l70 260H360z" fill="#c9d1d8" opacity=".08"/>
</svg>""" % "".join('<line x1="%d" y1="0" x2="%d" y2="400"/>' % (x, x) for x in range(0, 700, 46))

S7_MID = """<svg viewBox="0 0 560 300"><g transform="rotate(-2 280 160)">
<path d="M20 40q130-20 260 10 130-30 260-10v240q-130-20-260 10-130-30-260-10z" fill="#4a2f1c"/>
<path d="M34 50q120-16 244 10v226q-124-26-244-10z" fill="#e2d8c1"/>
<path d="M282 60q124-26 244-10v226q-120-16-244 10z" fill="#ddd2b9"/>
<path d="M280 54v232" stroke="#9a8d72" stroke-width="2"/>
<g stroke="#a49880" stroke-width=".8" opacity=".35" fill="none">%s</g>
<g font-family="'Brush Script MT','Segoe Script','Lucida Handwriting',cursive" font-style="italic" fill="#1d1612">
<text x="404" y="122" text-anchor="middle" font-size="26" class="cut">Il oublie encore.</text>
<text x="404" y="170" text-anchor="middle" font-size="17">Les médecins disent</text>
<text x="404" y="192" text-anchor="middle" font-size="17">que c’est normal.</text>
<text x="404" y="232" text-anchor="middle" font-size="16">Un jour, il faudra qu’il</text>
<text x="404" y="254" text-anchor="middle" font-size="16">accepte la vérité.</text></g>
<path d="M330 130q74 6 150-2" stroke="#1d1612" stroke-width="2.4" fill="none"/>
</g></svg>""" % "".join('<path d="M60 %d q100 -8 200 4"/>' % y for y in range(90, 280, 22))

S7_FRONT = """<svg viewBox="0 0 160 170"><g fill="#08090b">
<circle cx="70" cy="30" r="16"/>
<path d="M50 50q20-8 40 0l12 60-8 40H44l-10-40z"/>
<path d="M90 70l40 30 6 50h-14l-6-38-34-18zM44 150h96v14H40z"/>
<path d="M96 112l34 6-4 12-36-8z"/></g></svg>"""

# ------------------------------------------------------------ ch.7 confrontation
S8_BACK = """<svg viewBox="0 0 700 400" preserveAspectRatio="none"><defs>
<pattern id="s8wp" width="40" height="40" patternUnits="userSpaceOnUse"><rect width="40" height="40" fill="#3d3127"/><path d="M20 6q8 8 0 16-8-8 0-16zM0 26q8 8 0 16M40 26q-8 8 0 16" fill="#46392d"/></pattern>
<radialGradient id="s8lamp" cx=".82" cy=".45" r=".6"><stop offset="0" stop-color="#f3c676" stop-opacity=".45"/><stop offset="1" stop-color="#f3c676" stop-opacity="0"/></radialGradient></defs>
<rect width="700" height="400" fill="url(#s8wp)"/><rect width="700" height="400" fill="url(#s8lamp)"/>
<rect y="330" width="700" height="70" fill="#241b14"/><rect y="326" width="700" height="6" fill="#1a130e"/>
<g transform="translate(200 70)"><rect width="120" height="90" fill="#1c150f"/><rect x="8" y="8" width="104" height="74" fill="#6d6458"/><circle cx="44" cy="40" r="10" fill="#3d3730"/><circle cx="76" cy="44" r="8" fill="#3d3730"/><path d="M28 82q16-30 32 0zM62 82q14-26 28 0z" fill="#3d3730"/></g>
<g transform="translate(460 60)"><rect width="84" height="100" fill="#d8cfbc"/><rect width="84" height="20" fill="#8e1018"/>
<text x="42" y="15" text-anchor="middle" font-family="'Courier New',monospace" font-size="10" fill="#f0e6d2">ANNIVERSAIRE</text>
<g fill="#9a907c">%s</g><circle cx="54" cy="64" r="9" fill="none" stroke="#c1121f" stroke-width="2.5" class="circled"/></g>
</svg>""" % "".join('<rect x="%d" y="%d" width="7" height="6"/>' % (8 + (i % 7) * 10.5, 28 + (i // 7) * 13) for i in range(35))

S8_MID = """<svg viewBox="0 0 600 300"><defs><radialGradient id="s8g"><stop offset="0" stop-color="#ffe2a0" stop-opacity=".8"/><stop offset="1" stop-color="#ffe2a0" stop-opacity="0"/></radialGradient></defs>
<g fill="#120e0b">
<path d="M60 300V170q0-30 30-30h120q30 0 30 30v130h-24v-60H84v60z"/>
<circle cx="150" cy="96" r="20"/><circle cx="160" cy="74" r="10"/>
<path d="M126 120q24-10 48 0l14 90H112z"/>
<path d="M170 128l90 -16 2 10-88 22z"/>
<path d="M118 206h76l-4 54h-68z"/></g>
<path d="M260 108l14-4M262 116l14 2" stroke="#120e0b" stroke-width="5" stroke-linecap="round"/>
<circle cx="500" cy="110" r="90" fill="url(#s8g)" class="lampglow"/>
<path d="M470 90h60l12 40h-84z" fill="#e7c98a"/><path d="M498 130h4v150h-4zM470 280h60v12h-60z" fill="#120e0b"/>
</svg>"""

S8_FRONT = """<svg viewBox="0 0 280 90"><path d="M8 14l264-6-4 74-258 6z" fill="#d8cfbc"/>
<text x="140" y="60" text-anchor="middle" font-family="'Courier New',monospace" font-weight="bold" font-size="25" letter-spacing="1" fill="#a3121c">Tous les ans.</text></svg>"""

# ------------------------------------------------------------ ch.8 rapport
S9_BACK = """<svg viewBox="0 0 700 400" preserveAspectRatio="none"><defs>
<linearGradient id="s9d" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e8c79a"/><stop offset="1" stop-color="#b7a2a0"/></linearGradient>
<linearGradient id="s9beam" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f0d4a8" stop-opacity=".35"/><stop offset="1" stop-color="#f0d4a8" stop-opacity="0"/></linearGradient></defs>
<rect width="700" height="400" fill="#141619"/>
<rect x="220" y="40" width="260" height="230" fill="#0c0d0f"/>
<g class="slats">%s</g>
<g opacity=".9">%s</g>
</svg>""" % (
    "".join('<rect x="230" y="%d" width="240" height="7" fill="url(#s9d)"/>' % y for y in range(52, 262, 16)),
    "".join('<path d="M230 %d h240 l200 %d h-240z" fill="url(#s9beam)" class="beam"/>' % (y, 120) for y in range(52, 262, 32)))

S9_MID = """<svg viewBox="0 0 560 220">
<path d="M0 220V120h560v100z" fill="#1d1712"/><path d="M0 120h560v8H0z" fill="#2c231b"/>
<g transform="rotate(-3 260 80)">
<path d="M120 20h150l10 10h150v140H120z" fill="#c9a86a"/>
<rect x="140" y="34" width="130" height="150" fill="#e6dcc6"/><rect x="290" y="34" width="130" height="150" fill="#ece3cf"/>
<text x="205" y="58" text-anchor="middle" font-family="'Courier New',monospace" font-weight="bold" font-size="10" fill="#1c1712">RAPPORT DE POLICE</text>
<g stroke="#7c7362" stroke-width="2">%s</g>
<rect x="306" y="48" width="98" height="70" fill="#2b2622"/><path d="M316 104l26-22 16 12 20-18 18 28z" fill="#4a423b"/>
<rect x="348" y="40" width="14" height="16" fill="#9a9a9a"/>
<text x="355" y="150" text-anchor="middle" font-family="'Courier New',monospace" font-size="16" fill="#a3121c" transform="rotate(-8 355 150)" opacity=".85">CLASSÉ</text>
</g>
<g transform="translate(470 70)"><path d="M0 10h44v40q0 14-22 14T0 50z" fill="#e2d8c1"/><path d="M44 20q16 0 16 14t-16 12" fill="none" stroke="#e2d8c1" stroke-width="5"/><ellipse cx="22" cy="10" rx="22" ry="5" fill="#2a1a10"/>
<path class="steam" d="M14 0q-6-12 2-22t0-22M30 -2q-6-12 2-22" fill="none" stroke="#f0e4d0" stroke-width="2" opacity=".35"/></g>
</svg>""" % "".join('<path d="M152 %d h%d"/>' % (y, 106 - (y * 7) % 40) for y in range(74, 178, 10))

S9_FRONT = """<svg viewBox="0 0 150 100"><g fill="none" stroke="#b9a27a" stroke-width="5"><circle cx="40" cy="40" r="20"/></g>
<g fill="#cdb98f"><path d="M56 52l60 30-4 8-14-6-4 8-8-4 4-8-40-20z"/></g>
<path d="M26 58l-6 30h22l-4-28z" fill="#1a1a1c"/><circle cx="31" cy="76" r="3" fill="#c1121f"/></svg>"""

SCENES += [
    dict(id="couverture", file="popup_00_couverture.html", ch="Film noir & épouvante", title="La Disparue",
         quote="Joyeuse fête des pères, je t’aime énormément papa.", noquotes=True,
         paper="#202833", floor="#14181d", accent="#c1121f", fx="rain", clip="bande_annonce.mp4", cliplabel="Bande-annonce",
         layers=[("back", S1_BACK, 700, 400, 0, 0), ("mid", S0_MID, 220, 254, 110, 210), ("front", S0_FRONT, 560, 121, 230, 0)]),
    dict(id="palier", file="popup_05_palier.html", ch="Chapitre 3", title="La poignée qui tourne",
         quote="Dans le couloir, la poignée de la porte d’entrée tournait lentement.",
         paper="#0a0c0f", floor="#15120f", accent="#d9b874", fx="", clip="ch03_poignee.mp4",
         layers=[("back", S5_BACK, 700, 400, 0, 0), ("mid", S5_MID, 640, 340, 120, 0), ("front", S5_FRONT, 300, 120, 250, -200)]),
    dict(id="grenier", file="popup_06_grenier.html", ch="Chapitre 4", title="L’alibi et le grenier",
         quote="Sous les poutres poussiéreuses, mes doigts ont effleuré une couverture usée. Le carnet d’Emma.",
         paper="#1c1712", floor="#231c15", accent="#e9b863", fx="", clip="ch04_grenier.mp4",
         layers=[("back", S6_BACK, 700, 400, 0, 0), ("mid", S6_MID, 640, 300, 130, 0), ("front", S6_FRONT, 170, 110, 250, 30)]),
    dict(id="carnet", file="popup_07_carnet.html", ch="Chapitre 5", title="Le carnet",
         quote="Elle n’enquêtait pas sur un tueur. Elle écrivait sur moi.",
         paper="#2a2e33", floor="#1d2024", accent="#cfd3d6", fx="",
         layers=[("back", S7_BACK, 700, 400, 0, 0), ("mid", S7_MID, 540, 290, 120, 40), ("front", S7_FRONT, 140, 149, 230, -270)]),
    dict(id="confrontation", file="popup_08_confrontation.html", ch="Chapitre 7", title="La confrontation",
         quote="— Lucas, c’est la dernière fois que je te raconte cette histoire. Je ne veux plus revivre ce jour tous les ans.",
         paper="#3d3127", floor="#241b14", accent="#c1121f", fx="", clip="ch07_rapport.mp4",
         layers=[("back", S8_BACK, 700, 400, 0, 0), ("mid", S8_MID, 600, 300, 130, -20), ("front", S8_FRONT, 240, 77, 250, 150)]),
    dict(id="rapport", file="popup_09_rapport.html", ch="Chapitre 8", title="Le rapport",
         quote="Pendant quinze ans, mon esprit n’avait pas seulement effacé sa mort. Il avait effacé le meurtrier.",
         paper="#141619", floor="#1d1712", accent="#e8c79a", fx="",
         layers=[("back", S9_BACK, 700, 400, 0, 0), ("mid", S9_MID, 560, 220, 130, 0), ("front", S9_FRONT, 120, 80, 250, -220)]),
]

_by = {s["id"]: s for s in SCENES}
_by["westale"]["clip"] = "ch01_enveloppe.mp4"
_by["tableau"]["clip"] = "ch02_tableau.mp4"
_by["tableau"]["poster"] = "affiche.jpg"
_by["cimetiere"]["clip"] = "ch08_cimetiere.mp4"
READER = [_by[k] for k in ["couverture", "westale", "tableau", "palier", "grenier", "carnet", "accident", "confrontation", "rapport", "cimetiere"]]

CSS += r"""
.ghost{animation:ghost 7s ease-in-out infinite}@keyframes ghost{0%,100%{opacity:.85}50%{opacity:.3}}
.thread{stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 1.6s 1s ease-in-out}.book:not(.closed) .thread{stroke-dashoffset:0}
.handle{transform-box:view-box;transform-origin:467px 184px;animation:handle 5s cubic-bezier(.5,0,.3,1) infinite}
@keyframes handle{0%,20%{transform:none}50%,65%{transform:rotate(38deg)}85%,100%{transform:none}}
.draft circle{animation:draft 6s linear infinite}@keyframes draft{0%{transform:translate(0,0);opacity:0}20%{opacity:.6}100%{transform:translate(-60px,-20px);opacity:0}}
.dustp circle{opacity:.5;animation:dust 10s linear infinite}@keyframes dust{0%{transform:translate(0,0);opacity:0}20%{opacity:.7}100%{transform:translate(30px,-90px);opacity:0}}
.cone{animation:ray 6s ease-in-out infinite}.halo{animation:stop 3s ease-in-out infinite}
.eye{animation:eye 5s steps(1) infinite}@keyframes eye{0%,100%{opacity:1}48%{opacity:.2}50%{opacity:1}}
.circled{stroke-dasharray:60;stroke-dashoffset:60;transition:stroke-dashoffset 1s 1.4s}.book:not(.closed) .circled{stroke-dashoffset:0}
.beam{animation:ray 7s ease-in-out infinite}.steam{animation:steam 3s ease-in-out infinite}@keyframes steam{0%,100%{opacity:.1;transform:translateY(4px)}50%{opacity:.45;transform:none}}
.rainw path{animation:rw 1.2s linear infinite}@keyframes rw{to{transform:translateY(30px);opacity:0}}
/* séquences vidéo */
.clipbtn{pointer-events:auto;margin-top:12px;background:none;border:1px solid var(--accent);color:var(--ink);font-family:'Courier New',monospace;font-size:12px;letter-spacing:.2em;text-transform:uppercase;padding:9px 16px;cursor:pointer}
.clipbtn:hover{background:var(--accent);color:#07080a}
.cine{position:fixed;inset:0;z-index:20;background:rgba(3,3,4,.94);display:flex;align-items:center;justify-content:center;opacity:0;pointer-events:none;transition:opacity .5s}
.cine.on{opacity:1;pointer-events:auto}
.cine video{max-height:88vh;max-width:92vw;aspect-ratio:9/16;background:#000;box-shadow:0 0 0 1px #222,0 30px 90px #000;filter:contrast(1.05) saturate(.75)}
.cine .x{position:absolute;top:14px;right:16px;background:none;border:1px solid #3a3833;color:#e7dfcf;width:40px;height:40px;border-radius:50%;font-size:18px;cursor:pointer}
.cine .lbl{position:absolute;bottom:14px;left:0;right:0;text-align:center;font-family:'Courier New',monospace;font-size:11px;letter-spacing:.3em;color:#8a857b;text-transform:uppercase}
"""

JS += r"""
(function(){
  const c=document.createElement('div');c.className='cine';
  c.innerHTML='<video playsinline controls preload="none"></video><button class="x" aria-label="Fermer">✕</button><div class="lbl"></div>';
  document.body.appendChild(c);const v=c.querySelector('video');
  function close(){v.pause();c.classList.remove('on');}
  c.querySelector('.x').onclick=close;c.addEventListener('click',e=>{if(e.target===c)close();});
  v.addEventListener('ended',close);addEventListener('keydown',e=>{if(e.key==='Escape')close();});
  document.querySelectorAll('.clipbtn').forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();
    v.src='media/'+b.dataset.clip;v.poster=b.dataset.poster?'media/'+b.dataset.poster:'';
    c.querySelector('.lbl').textContent=b.dataset.label;c.classList.add('on');v.currentTime=0;v.play().catch(()=>{});}));
  ['touchstart','touchend'].forEach(t=>c.addEventListener(t,e=>e.stopPropagation(),{passive:true}));
})();
"""
