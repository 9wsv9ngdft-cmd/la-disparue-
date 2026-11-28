# Animations supplémentaires — exécuté dans le contexte de anims.py
import random as _r
D = GRAIN + VIGNETTE

# 07 — néon qui grésille sur l'enveloppe (ch.1)
files["07_neon_enveloppe.svg"] = HEAD % "Enveloppe sous un néon qui grésille" + '''<defs>%s
<radialGradient id="nz" cx=".5" cy=".1" r=".9"><stop offset="0" stop-color="#bfe3ff" stop-opacity=".5"/><stop offset="1" stop-color="#bfe3ff" stop-opacity="0"/></radialGradient></defs>
<style>.n{animation:n 4s steps(1) infinite}@keyframes n{0%%,100%%{opacity:1}8%%{opacity:.2}9%%{opacity:1}10%%{opacity:.1}12%%{opacity:1}55%%{opacity:.9}56%%{opacity:.15}58%%{opacity:1}}
.env{animation:e 6s ease-in-out infinite;transform-origin:240px 230px}@keyframes e{0%%,100%%{transform:translateY(0)}50%%{transform:translateY(-2px)}}%s</style>
<rect width="480" height="320" fill="#090b0e"/>
<rect class="n" width="480" height="320" fill="url(#nz)"/>
<rect class="n" x="150" y="18" width="180" height="8" rx="4" fill="#e8f6ff"/>
<path d="M30 320l60-110h300l60 110z" fill="#1a1512"/><path d="M90 210h300" stroke="#2c231c" stroke-width="3"/>
<g class="env"><g transform="rotate(-6 240 245)"><rect x="170" y="210" width="140" height="80" fill="#e5ddca"/><path d="M170 210l70 44 70-44" fill="none" stroke="#a99f8a" stroke-width="2"/>
<rect class="n" x="170" y="210" width="140" height="80" fill="#bfe3ff" fill-opacity=".14"/></g></g>
<g fill="#100c09" opacity=".9"><path d="M60 230h50l-6 20H66z"/><rect x="80" y="250" width="6" height="40"/></g>
%s%s</svg>''' % (D, REDUCE, VIG_RECT, GRAIN_RECT)

# 08 — la clé tourne dans la serrure (ch.2)
files["08_cle_serrure.svg"] = HEAD % "Clé qui tourne dans la serrure" + '''<defs>%s
<linearGradient id="br" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e4c27a"/><stop offset="1" stop-color="#7d5a22"/></linearGradient>
<radialGradient id="dk"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient></defs>
<style>.k{transform-origin:240px 160px;animation:k 6s cubic-bezier(.6,0,.3,1) infinite}
@keyframes k{0%%{transform:translateX(120px);opacity:0}12%%{opacity:1}30%%,38%%{transform:translateX(0) rotate(0)}55%%,85%%{transform:rotate(90deg)}100%%{transform:rotate(90deg);opacity:0}}
.clk{animation:c 6s infinite;opacity:0}@keyframes c{0%%,54%%{opacity:0}56%%{opacity:1}64%%,100%%{opacity:0}}
.dark{animation:d 6s ease-in infinite}@keyframes d{0%%,62%%{opacity:0}90%%{opacity:.9}100%%{opacity:0}}%s</style>
<rect width="480" height="320" fill="#1a140f"/>
<g fill="none" stroke="#120d09" stroke-width="3"><rect x="40" y="20" width="400" height="280"/></g>
<rect x="210" y="90" width="60" height="140" rx="10" fill="url(#br)"/>
<path d="M240 130a12 12 0 0 1 6 22l4 30h-20l4-30a12 12 0 0 1 6-22z" fill="#0a0705"/>
<g class="k"><rect x="236" y="156" width="150" height="8" rx="3" fill="url(#br)"/><circle cx="400" cy="160" r="24" fill="none" stroke="url(#br)" stroke-width="9"/>
<path d="M250 164v10h8v-6h8v8h8v-12" fill="url(#br)"/></g>
<text class="clk" x="300" y="100" font-family="'Courier New',monospace" font-size="20" fill="#e7dfcf" letter-spacing="3">clac</text>
<rect class="dark" width="480" height="320" fill="url(#dk)" transform="translate(-240 -160) scale(2)"/>
%s%s</svg>''' % (D, REDUCE, VIG_RECT, GRAIN_RECT)

# 09 — gyrophares sur la façade mouillée (ch.4)
_rain = "".join('<line x1="%d" y1="%d" x2="%d" y2="%d" style="animation-delay:-%.2fs"/>' % (x, y, x - 6, y + 18, _r.Random(x + y).uniform(0, .5)) for x, y in [(_r.Random(i).randint(0, 520), _r.Random(i * 7).randint(-320, 0)) for i in range(60)])
files["09_gyrophares.svg"] = HEAD % "Gyrophares sur une façade sous la pluie" + '''<defs>%s
<radialGradient id="bl" cx=".3" cy=".75"><stop offset="0" stop-color="#2c6bff" stop-opacity=".7"/><stop offset="1" stop-color="#2c6bff" stop-opacity="0"/></radialGradient>
<radialGradient id="rd" cx=".7" cy=".75"><stop offset="0" stop-color="#ff2433" stop-opacity=".7"/><stop offset="1" stop-color="#ff2433" stop-opacity="0"/></radialGradient></defs>
<style>.b{animation:b 1.2s steps(1) infinite}.r{animation:b 1.2s steps(1) infinite;animation-delay:-.6s}
@keyframes b{0%%{opacity:1}25%%{opacity:.2}35%%{opacity:1}50%%,100%%{opacity:0}}
.rain line{stroke:#9fb0c0;stroke-width:1;opacity:.35;animation:f .5s linear infinite}@keyframes f{to{transform:translate(-40px,320px)}}%s</style>
<rect width="480" height="320" fill="#0b0d11"/>
<path fill="#151a21" d="M40 320V40h400v280z"/>
<g fill="#0b0d11">%s</g>
<rect class="b" width="480" height="320" fill="url(#bl)"/><rect class="r" width="480" height="320" fill="url(#rd)"/>
<rect y="280" width="480" height="40" fill="#08090c"/>
<g class="rain">%s</g>
%s%s</svg>''' % (D, REDUCE, "".join('<rect x="%d" y="%d" width="40" height="54"/>' % (80 + c * 90, 70 + r * 80) for c in range(4) for r in range(3)), _rain, VIG_RECT, GRAIN_RECT)

# 10 — page du carnet (ch.5)
files["10_carnet_page.svg"] = HEAD % "Le carnet s'ouvre : Il oublie encore." + '''<defs>%s</defs>
<style>.pg{transform-origin:240px 160px;animation:pg 8s ease-in-out infinite}
@keyframes pg{0%%,10%%{transform:scaleX(1)}30%%,100%%{transform:scaleX(-1)}}
.t{opacity:0;animation:t 8s ease-in-out infinite}.t2{animation-delay:.6s}.t3{animation-delay:1.2s}
@keyframes t{0%%,35%%{opacity:0}48%%,88%%{opacity:1}96%%,100%%{opacity:0}}%s</style>
<rect width="480" height="320" fill="#141618"/>
<path d="M40 70q100-14 200 8 100-22 200-8v190q-100-14-200 8-100-22-200-8z" fill="#4a2f1c"/>
<path d="M52 78q92-12 186 8v178q-94-20-186-8z" fill="#ddd2b9"/>
<path d="M242 86q94-20 186-8v178q-92-12-186 8z" fill="#e2d8c1"/>
<g font-family="'Brush Script MT','Segoe Script',cursive" font-style="italic" fill="#1d1612" text-anchor="middle">
<text class="t" x="335" y="140" font-size="24">Il oublie encore.</text>
<text class="t t2" x="335" y="182" font-size="15">Les médecins disent que c’est normal.</text>
<text class="t t3" x="335" y="216" font-size="14">Un jour, il faudra qu’il accepte la vérité.</text></g>
<path class="pg" d="M242 86q94-20 186-8v178q-92-12-186 8z" fill="#d4c8ad" stroke="#a99d84"/>
%s%s</svg>''' % (D, REDUCE, VIG_RECT, GRAIN_RECT)

# 11 — tous les ans (ch.7)
_pages = "".join('<g class="p" style="animation-delay:%.1fs"><rect x="170" y="80" width="140" height="160" fill="#e2d8c1"/><rect x="170" y="80" width="140" height="34" fill="#8e1018"/><text x="240" y="196" text-anchor="middle" font-family="Georgia,serif" font-size="64" fill="#1d1612">%d</text></g>' % ((14 - k) * .5, 15 - k) for k in range(15))
files["11_tous_les_ans.svg"] = HEAD % "Tous les ans : les pages du calendrier s'envolent" + '''<defs>%s</defs>
<style>.p{transform-origin:240px 80px;animation:p 9s ease-in infinite backwards;opacity:0}
@keyframes p{0%%{opacity:1;transform:none}6%%{opacity:0;transform:translate(60px,-60px) rotate(30deg)}100%%{opacity:0}}
.last{animation:l 9s infinite}@keyframes l{0%%,82%%{opacity:0}86%%,98%%{opacity:1}100%%{opacity:0}}%s</style>
<rect width="480" height="320" fill="#120e0b"/>
<rect x="170" y="80" width="140" height="160" fill="#e2d8c1"/><rect x="170" y="80" width="140" height="34" fill="#8e1018"/>
<circle cx="240" cy="176" r="40" fill="none" stroke="#c1121f" stroke-width="4"/>
%s
<text class="last" x="240" y="286" text-anchor="middle" font-family="'Courier New',monospace" font-weight="bold" font-size="24" letter-spacing="3" fill="#c1121f">Tous les ans.</text>
%s%s</svg>''' % (D, REDUCE, _pages, VIG_RECT, GRAIN_RECT)

# 12 — l'aube à travers les volets (ch.8)
files["12_aube_volets.svg"] = HEAD % "L'aube filtre à travers les volets" + '''<defs>%s
<linearGradient id="sl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f0d4a8"/><stop offset="1" stop-color="#b7a2a0"/></linearGradient>
<linearGradient id="bm" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f0d4a8" stop-opacity=".4"/><stop offset="1" stop-color="#f0d4a8" stop-opacity="0"/></linearGradient></defs>
<style>.dawn{animation:dw 10s ease-in-out infinite}@keyframes dw{0%%{opacity:0}50%%,85%%{opacity:1}100%%{opacity:0}}%s</style>
<rect width="480" height="320" fill="#0f1114"/>
<rect x="60" y="30" width="150" height="190" fill="#08090b"/>
<g class="dawn">%s%s</g>
<path d="M0 320V250h480v70z" fill="#1d1712"/>
<g transform="rotate(-4 330 270)"><rect x="250" y="236" width="150" height="54" fill="#c9a86a"/><rect x="262" y="244" width="126" height="40" fill="#e6dcc6"/>
<text x="325" y="268" text-anchor="middle" font-family="'Courier New',monospace" font-size="9" font-weight="bold" fill="#1c1712">RAPPORT DE POLICE</text></g>
%s%s</svg>''' % (D, REDUCE,
                 "".join('<rect x="66" y="%d" width="138" height="6" fill="url(#sl)"/>' % y for y in range(40, 216, 14)),
                 "".join('<path d="M204 %d l276 %d v12 l-276 -%d z" fill="url(#bm)"/>' % (y, 110, 104) for y in range(40, 216, 28)),
                 VIG_RECT, GRAIN_RECT)

# 13 — oiseaux et fumée de cheminée (ch.8, fin)
_birds = "".join('<path class="bd" style="animation-delay:-%.1fs;animation-duration:%.1fs" d="M0 0q6-6 12 0q6-6 12 0" transform="translate(%d %d)"/>' % (k * 2.3, 14 + k % 3 * 3, -30 - k * 18, 60 + (k * 37) % 80) for k in range(6))
files["13_oiseaux_fumee.svg"] = HEAD % "Aube au cimetière : oiseaux et fumée de cheminée" + '''<defs>%s
<linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a4552"/><stop offset=".7" stop-color="#9aa0a3"/><stop offset="1" stop-color="#d9c2a4"/></linearGradient>
<filter id="sm"><feGaussianBlur stdDeviation="4"/></filter></defs>
<style>.bd{fill:none;stroke:#1d2228;stroke-width:2;animation:bd linear infinite}@keyframes bd{to{transform:translate(560px,-40px)}}
.s{animation:s 7s linear infinite;opacity:0}.s2{animation-delay:-2.3s}.s3{animation-delay:-4.6s}
@keyframes s{0%%{transform:translate(0,0) scale(.5);opacity:0}20%%{opacity:.6}100%%{transform:translate(50px,-150px) scale(2.2);opacity:0}}%s</style>
<rect width="480" height="320" fill="url(#sk)"/>
<path fill="#4b535b" d="M330 250v-70l40-30 40 30v70z"/><rect x="390" y="140" width="12" height="30" fill="#4b535b"/>
<g filter="url(#sm)" fill="#e8e6e2"><circle class="s" cx="396" cy="134" r="10"/><circle class="s s2" cx="396" cy="134" r="10"/><circle class="s s3" cx="396" cy="134" r="10"/></g>
<path fill="#2c333a" d="M0 320V262h480v58z"/>
<path fill="#6d7076" d="M110 268v-60q0-30 40-30t40 30v60z"/>
<text x="150" y="232" text-anchor="middle" font-family="Georgia,serif" font-size="16" letter-spacing="4" fill="#33363b">EMMA</text>
<g transform="translate(80 268)"><path d="M0 0q4-90 2-150l-40-50 6-4 36 44q4-36 20-66l7 3q-18 40-16 78l34-34 6 5-40 46q-4 70 4 128z" fill="#2c333a" transform="scale(.7 .7)"/></g>
%s
%s%s</svg>''' % (D, REDUCE, _birds, VIG_RECT, GRAIN_RECT)

LABELS.update({
    "07_neon_enveloppe.svg": "L’enveloppe sous le néon",
    "08_cle_serrure.svg": "La clé tourne dans la serrure",
    "09_gyrophares.svg": "Gyrophares sous la pluie",
    "10_carnet_page.svg": "« Il oublie encore. »",
    "11_tous_les_ans.svg": "Tous les ans",
    "12_aube_volets.svg": "L’aube à travers les volets",
    "13_oiseaux_fumee.svg": "Oiseaux et fumée de cheminée",
})
