#!/usr/bin/env python3
"""« La Disparue » — film interactif narré (film.html)."""
import os, sys, json, tempfile, html

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]

ns = {"__file__": os.path.join(HERE, "popup.py"), "__name__": "popup"}
_argv = sys.argv; sys.argv = ["popup.py", tempfile.mkdtemp()]
exec(open(os.path.join(HERE, "popup.py"), encoding="utf-8").read(), ns)
sys.argv = _argv
SC = {s["id"]: s for s in ns["SCENES"]}
POPCSS = ns["CSS"]

# ------------------------------------------------------------------ script
BEATS = []
_state = {"shot": "black", "cam": [0, 0, 1], "mix": "cover", "ch": 0}

def b(sub="", shot=None, cam=None, **kw):
    if shot is not None:
        _state["shot"] = shot
        if cam is None: cam = [0, 0, 1]
    if cam is not None: _state["cam"] = cam
    if "mix" in kw: _state["mix"] = kw["mix"]
    d = dict(sub=sub, shot=_state["shot"], cam=_state["cam"], mix=_state["mix"], ch=_state["ch"])
    d.update({k: v for k, v in kw.items() if k != "mix"})
    BEATS.append(d)

CHAPS = []
def chapter(n, title, mix):
    _state["ch"] = n; _state["mix"] = mix
    CHAPS.append(dict(n=n, title=title, beat=len(BEATS)))
    b(card=[n, title], shot="black")

S = lambda x: "scene:" + x
V = lambda x: "video:" + x
I = lambda x: "img:" + x

# Ouverture
_state["ch"] = 0
CHAPS.append(dict(n=0, title="Ouverture", beat=0))
b("", S("couverture"), [0, -20, 1.0], title=True, mix="cover", wait=4200, hidefront=True)
b("Joyeuse fête des pères, je t’aime énormément papa.", cam=[0, 60, 1.25], novoice=True, fx="rain", hidefront=True)

chapter(1, "Pluie sur Westale", "rain")
b("La pluie ne lave jamais Westale.", S("westale"), [0, -10, 1.05], fx="rain")
b("Cela faisait trois jours qu’Emma s’était évaporée dans ce brouillard poisseux.", cam=[-40, 20, 1.15], fx="rain")
b("Trois jours que les flics avaient rangé son dossier avec un seul tampon : fugue. Des idiots.", cam=[60, 30, 1.2], fx="rain")
b("Je suis passé devant notre café. Celui des mercredis.", cam=[-115, 95, 1.75], fx="rain")
b("J’ai cru l’apercevoir à sa table habituelle…", cam=[-115, 95, 1.85], fx="rain",
  act=dict(type="wipe", hint="Essuie la vitre embuée", color="rgba(176,190,204,.93)"))
b("Mais il n’y avait que mon reflet blafard dans le verre noir.", cam=[-115, 95, 1.95], fx="rain")
b("Chez elle, au milieu de la table basse, une enveloppe blanche.", V("ch01_enveloppe.mp4"), rate=.55, mix="neon",
  act=dict(type="tap", hint="Ouvre l’enveloppe", at=[50, 62], pct=True))
b("— Souviens-toi.", I("03_souviens_toi_ecriture.svg"), glitch=True, cue="sting")
b("Le froid m’a mordu la nuque. Souviens-toi de quoi ?")

chapter(2, "Les regards et la porte verrouillée", "room")
b("Les regards qui fuient. Les voix qui tremblent dès que je prononce le prénom d’Emma.", S("tableau"), [0, 160, 1.5], fx="dark")
b("Au fond du couloir, une porte que je n’avais pas remarquée. Verrouillée.", cam=[0, 60, 1.25], fx="dark")
b("J’ai retourné chaque tiroir, éventré les coussins, fouillé dans la poussière.", mix="search", fx="dark",
  act=dict(type="tapn", hint="Fouille l’appartement", n=3, msgs=["Rien.", "Toujours rien…", "Le métal glacé d’une clé."]))
b("Quand la serrure a claqué, l’obscurité de la pièce m’a sauté au visage.", I("08_cle_serrure.svg"), cue="clack")
b("Un immense tableau d’enquêteur. Des photos, des dates, des fils tendus comme une toile d’araignée.", S("tableau"), [0, -10, 1.3], mix="board",
  act=dict(type="find", hint="Éclaire le tableau. Trouve le visage que tous les fils désignent.", at=[350, 168]))
b("Tous les fils convergeaient vers un seul visage. Marc Delcourt.", V("ch02_tableau.mp4"), rate=1)
b("Un accident de voiture survenu quinze ans plus tôt. Et dans ma mémoire, un trou noir.", S("tableau"), [0, -25, 1.7])

chapter(3, "Marc Delcourt et la poignée qui tourne", "stair")
b("Delcourt avait été vu sur les lieux de l’accident. Emma l’avait rencontré juste avant de disparaître.", S("palier"), [0, 0, 1.05], glitch=True)
b("C’est à cet instant précis que le silence s’est brisé.", cam=[80, 30, 1.2], mix="tense")
b("Dans le couloir, la poignée de la porte d’entrée tournait lentement.", V("ch03_poignee.mp4"), rate=.5, cue="creak")
b("Quelqu’un était de l’autre côté. Quelqu’un qui retenait son souffle.", S("palier"), [147, 40, 2.0],
  act=dict(type="hold", hint="Maintiens pour ouvrir la porte"))
b("Le palier était vide. Seul un courant d’air glacial remontait de la cage d’escalier.", cam=[0, -30, 1.3], mix="stair", cue="wind")
b("Chez moi, mes tiroirs étaient vidés. Un avertissement muet : arrête de creuser.", cam=[-185, 150, 1.8])

chapter(4, "L’alibi et le grenier", "siren")
b("Quelques semaines plus tard, les sirènes ont enfin hurlé pour Delcourt.", I("09_gyrophares.svg"))
b("Mais Delcourt avait un alibi en béton. Pas de coupable. Pas de sœur. Juste le vide.", mix="silence")
b("Je me suis réfugié chez ma mère. Elle m’a demandé de vider mes cartons dans le grenier.", S("grenier"), [0, -40, 1.05], mix="attic")
b("Des photos délavées. Des vieux jouets aux yeux vitreux.", cam=[-20, 92, 1.5])
b("Sous les poutres poussiéreuses, mes doigts ont effleuré une couverture usée.", cam=[30, 150, 1.9],
  act=dict(type="wipe", hint="Souffle la poussière", color="rgba(96,78,56,.96)"))
b("Le carnet d’Emma.", V("ch04_grenier.mp4"), rate=.5)

chapter(5, "Le carnet", "carnet")
b("Je me suis assis par terre, dans la lumière grise de la lucarne.", S("carnet"), [-60, 0, 1.05])
b("Page après page, un froid mortel s’est répandu dans mes veines.", cam=[0, 60, 1.3],
  act=dict(type="swipe", hint="Glisse pour tourner les pages"))
b("Elle n’enquêtait pas sur un tueur. Elle écrivait sur moi.", cam=[40, 60, 1.4])
b("« Il oublie encore. »", cam=[174, 18, 2.3], glitch=True)
b("« Les médecins disent que c’est normal. »", cam=[174, 72, 2.3])
b("« Un jour, il faudra qu’il accepte la vérité. »", cam=[174, 120, 2.3])
b("Le carnet était vieux. Trop vieux. Pourquoi parlait-elle de moi comme d’un malade ?", cam=[0, 20, 1.1])

chapter(6, "Le cauchemar", "storm")
b("Cette nuit-là, le noir de ma chambre s’est refermé sur moi comme un cercueil.", S("accident"), [0, -60, 1.05], fx="rain")
b("Dans mon sommeil, la pluie est revenue, furieuse, cinglant un pare-brise.", cam=[0, 60, 1.3], fx="rain")
b("Deux phares aveuglants ont déchiré la nuit.", cam=[0, 128, 1.9], fx="rain shake", mix="panic",
  act=dict(type="brake", hint="Freine !", msgs=["Rien ne répond.", "La pédale s’enfonce dans le vide.", "Trop tard."]))
b("Des cris. La tôle qui se plie. Le verre qui explose.", "black", cue="crash", mix="after", fx="flash")
b("Emma n’était pas sur le bord de la route.", S("accident"), [-140, 100, 1.5], fx="red", mix="redm")
b("Elle était sur la banquette arrière, le visage blême dans la lueur rouge des feux stop.", cam=[-150, 110, 1.75], fx="red")
b("C’était impossible. Ce soir-là, nous étions à la maison. Tous les deux.", "black", mix="silence")

chapter(7, "La confrontation", "mother")
b("Je suis descendu affronter ma mère.", S("confrontation"), [0, 0, 1.05])
b("Quand j’ai prononcé le mot accident, elle s’est effondrée en sanglots.", cam=[-170, 0, 1.5])
b("J’ai voulu m’approcher.", cam=[-150, 10, 1.7],
  act=dict(type="hold", hint="Maintiens pour t’approcher d’elle", push=True))
b("Elle m’a repoussé avec une violence désespérée.", cam=[-170, -10, 1.45], fx="shake")
b("— Lucas, c’est la dernière fois que je te raconte cette histoire.", cam=[-170, -10, 1.75])
b("— Je ne veux plus revivre ce jour tous les ans.", I("11_tous_les_ans.svg"), mix="truth")
b("Emma n’avait jamais disparu. Elle était morte dans cet accident de voiture, quinze ans plus tôt.", V("ch07_rapport.mp4"), rate=.6, glitch=True, cue="sting")
b("Chaque année, à l’approche de la date anniversaire, mon cerveau bâtissait une nouvelle enquête. Pour ne pas regarder la mort en face.",
  S("confrontation"), [164, -76, 2.6])

chapter(8, "Le rapport et l’aube", "truth")
b("Il ne restait qu’une question, la plus monstrueuse. Comment était-elle morte ?", S("rapport"), [0, 30, 1.1])
b("Sans un mot, ma mère m’a tendu le rapport original de la police.", cam=[-10, 76, 1.6],
  act=dict(type="tap", hint="Ouvre le rapport", at=[340, 276]))
b("La soirée chez mon meilleur ami. L’alcool. La pluie qui tombait des cordes.", cam=[-10, 76, 2.1], mix="storm", fx="rain")
b("Emma qui me suppliait de rentrer en bus. Moi qui insistais, arrogant, les clés en main.", cam=[-200, 150, 2.0], fx="rain")
b("Le volant glissant sous mes paumes. Une seule seconde d’inattention. Puis le silence.", "black", mix="silence", cue="thump")
b("Pendant quinze ans, mon esprit n’avait pas seulement effacé sa mort.")
b("Il avait effacé le meurtrier.", glitch=True, cue="sting")
b("J’ai passé la nuit entière à relire le dossier, jusqu’à ce que l’aube blafarde filtre à travers les volets.", I("12_aube_volets.svg"), mix="dawn")
b("Le lendemain matin, je suis allé au cimetière. La terre était humide, l’air vif.", S("cimetiere"), [0, -40, 1.05], hidefront=True, fx="fog")
b("Je me suis agenouillé devant la pierre froide gravée au nom d’Emma.", cam=[-10, 70, 1.45], hidefront=True, fx="fog",
  act=dict(type="drag", hint="Pose son carnet contre la pierre", at=[335, 345]))
b("— Je me souviens maintenant.", V("ch08_cimetiere.mp4"), rate=.55, mix="birds")
b("Les arbres ont frémi. Au loin, quelques oiseaux se sont mis à chanter.", I("13_oiseaux_fumee.svg"))
b("Pour la première fois en quinze ans, j’ai cessé de chercher.", wait=5200)

# ------------------------------------------------------------------ plans (DOM)
used = sorted({x["shot"] for x in BEATS if x["shot"] != "black"})
K = {"back": 1, "mid": 1.14, "front": 1.32}

def scene_dom(sid):
    s = SC[sid]; parts = []
    for name, svg, w, h, z, x in s["layers"]:
        if name == "back":
            inner = svg
        else:
            bottom = 4 if name == "mid" else -12
            inner = '<div class="pc" style="width:%dpx;height:%dpx;left:%dpx;bottom:%dpx">%s</div>' % (w, h, 350 + x - w // 2, bottom, svg)
        parts.append('<div class="L %s" data-k="%s">%s</div>' % (name, K[name], inner))
    return "".join(parts)

shots = []
for key in used:
    kind, _, val = key.partition(":")
    if kind == "scene":
        shots.append('<div class="shot sc" data-key="%s">%s<div class="floorfade"></div></div>' % (key, scene_dom(val)))
    elif kind == "video":
        shots.append('<div class="shot vd" data-key="%s"><video muted playsinline loop preload="metadata" src="media/%s"></video></div>' % (key, val))
    else:
        shots.append('<div class="shot im" data-key="%s"><img src="anim/%s" alt=""></div>' % (key, val))

CARNET = SC["cimetiere"]["layers"][2][1]
toc = "".join('<button data-b="%d"><b>%s</b>%s</button>' % (c["beat"], c["n"] or "·", html.escape(c["title"])) for c in CHAPS)

CSS = POPCSS + r"""
/* VOICE: film noir murmuré — IDEA: un court-métrage qu'on joue du bout des doigts
   PICTURE: les décors du livre pop-up filmés en plans larges et travellings
   COLOUR and TYPE: noir pellicule, papier #ece5d6, rouge #c1121f ; Georgia, machine à écrire
   LAYOUT: cadre cinémascope, sous-titres sous l'image, commandes discrètes en bas */
html,body{height:100%;overflow:hidden;background:#000;touch-action:manipulation;user-select:none;-webkit-user-select:none}
#scr{position:fixed;inset:0;background:#000}
#frame{position:absolute;left:0;width:100%;overflow:hidden;background:#000;transition:filter 1.2s}
.shot{position:absolute;inset:0;opacity:0;transition:opacity 1.1s ease;pointer-events:none}
.shot.on{opacity:1}
.sc .L{position:absolute;left:50%;top:50%;width:700px;height:400px;margin:-200px 0 0 -350px;transform-origin:350px 200px;transition:transform 3.6s cubic-bezier(.4,.05,.2,1);will-change:transform}
.sc .L.back svg{display:block;width:700px;height:400px}
.sc .pc{position:absolute}.sc .pc svg{display:block;width:100%;height:100%;filter:drop-shadow(0 10px 10px rgba(0,0,0,.6))}
.sc.hidefront .L.front{opacity:0}.sc .L.front{transition:transform 3.6s cubic-bezier(.4,.05,.2,1),opacity 1.2s}
.floorfade{position:absolute;left:0;right:0;bottom:0;height:18%;background:linear-gradient(transparent,rgba(0,0,0,.55))}
.vd video,.im img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.vd video{filter:contrast(1.08) saturate(.7) brightness(.92)}
.im img{animation:kb 14s ease-out both}.shot:not(.on) img{animation:none}
@keyframes kb{from{transform:scale(1)}to{transform:scale(1.1)}}
.shot.on .strings path,.shot.on .thread{stroke-dashoffset:0}.shot.on .circled{stroke-dashoffset:0}
#frame::after{content:"";position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at 50% 50%,transparent 55%,rgba(0,0,0,.65));animation:flk 5s steps(1) infinite}
@keyframes flk{0%,100%{opacity:1}31%{opacity:.88}33%{opacity:1}74%{opacity:.93}}
/* effets */
.fx{position:absolute;inset:0;pointer-events:none;opacity:0;transition:opacity 1s}
#frame.rain .fx.rn{opacity:1}#frame.fog .fx.fg{opacity:.55}#frame.red .fx.rd{opacity:1}#frame.dark .fx.dk{opacity:1}
.fx.rn .rain{inset:-40px}
.fx.fg .fog{left:-120px;right:-120px}
.fx.rd{background:radial-gradient(ellipse at 30% 75%,rgba(255,20,30,.35),rgba(120,0,6,.55));mix-blend-mode:multiply}
.fx.dk{background:rgba(0,0,0,.55)}
#flash{position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none}
#flash.go{animation:fl 1.6s ease-out}@keyframes fl{0%{opacity:1}12%{opacity:.2}18%{opacity:.9}100%{opacity:0}}
#frame.shake{animation:shk .5s linear infinite}
@keyframes shk{0%,100%{transform:translate(0,0)}20%{transform:translate(-4px,2px)}40%{transform:translate(3px,-3px)}60%{transform:translate(-2px,3px)}80%{transform:translate(4px,1px)}}
#frame.bump{animation:bmp .45s ease-out}@keyframes bmp{0%{transform:none}20%{transform:translate(18px,-4px) scale(1.03)}100%{transform:none}}
/* sous-titres */
#subs{position:absolute;left:0;right:0;padding:0 22px;text-align:center;pointer-events:none}
#subs p{max-width:34em;margin:0 auto;font:italic clamp(18px,2.4vw,24px)/1.45 Georgia,'Times New Roman',serif;color:#f1ebdd;text-shadow:0 2px 10px #000;opacity:0;transform:translateY(6px);transition:opacity .7s,transform .7s;text-wrap:balance}
#subs p.on{opacity:1;transform:none}
#subs p.gl{animation:sgl 2.6s steps(1) 1}
@keyframes sgl{0%{text-shadow:2px 0 #ff1f2e,-2px 0 #4fd2ff;transform:translateX(2px)}8%{text-shadow:-3px 0 #ff1f2e,3px 0 #4fd2ff;transform:translateX(-2px)}16%{text-shadow:0 2px 10px #000;transform:none}40%{text-shadow:2px 0 #ff1f2e,-2px 0 #4fd2ff}44%{text-shadow:0 2px 10px #000}}
.voice{display:flex;gap:3px;justify-content:center;height:14px;margin-top:10px;opacity:0;transition:opacity .4s}
.voice.on{opacity:.7}.voice i{width:3px;background:#c1121f;animation:vb .9s ease-in-out infinite}
.voice i:nth-child(2){animation-delay:-.3s}.voice i:nth-child(3){animation-delay:-.6s}.voice i:nth-child(4){animation-delay:-.15s}
@keyframes vb{0%,100%{height:3px}50%{height:14px}}
/* intertitres */
.over{position:fixed;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;background:#000;opacity:0;pointer-events:none;transition:opacity .9s;padding:24px;z-index:6}
.over.on{opacity:1;pointer-events:auto}
#card .n{font:13px 'Courier New',monospace;letter-spacing:.4em;color:#c1121f;text-transform:uppercase;min-height:1.2em}
#card .t{font:clamp(28px,6vw,52px)/1.1 Georgia,serif;color:#ece5d6;margin-top:14px;min-height:1.1em;max-width:16em;text-wrap:balance}
#card .t::after{content:"▍";color:#c1121f;animation:cur .8s steps(1) infinite}@keyframes cur{50%{opacity:0}}
#title{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;pointer-events:none;opacity:0;transition:opacity 1.6s}
#title.on{opacity:1}
#title h1{margin:0;font:normal clamp(40px,10vw,110px)/1 Georgia,serif;letter-spacing:.14em;color:#0a0b0d;-webkit-text-stroke:1.5px #ece5d6;text-shadow:0 10px 50px #000;text-align:center}
#title h1 span{display:block;width:70%;height:3px;margin:18px auto 0;background:#c1121f;transform-origin:left;animation:thr 2.4s .8s ease-in-out both}
@keyframes thr{from{transform:scaleX(0)}to{transform:scaleX(1)}}
/* interactions */
#act{position:absolute;left:0;width:100%;z-index:4;pointer-events:none}
#act>*{pointer-events:auto}
.hint{position:absolute;top:12px;left:50%;transform:translateX(-50%);background:rgba(8,8,10,.82);border:1px solid #c1121f;color:#f1ebdd;font:15px Georgia,serif;padding:9px 16px;width:max-content;max-width:88%;text-align:center;line-height:1.35;animation:hp 2s ease-in-out infinite;pointer-events:none;z-index:3}
@keyframes hp{0%,100%{box-shadow:0 0 0 0 #c1121f66}50%{box-shadow:0 0 0 6px #c1121f00}}
.skip{position:absolute;right:10px;bottom:10px;z-index:3;background:rgba(0,0,0,.6);border:1px solid #3a3833;color:#b9b2a3;font:13px Georgia,serif;padding:8px 12px;min-height:36px;cursor:pointer}
.wipe{position:absolute;inset:0;touch-action:none;cursor:crosshair;transition:opacity 1.2s}
.hot{position:absolute;width:74px;height:74px;margin:-37px 0 0 -37px;border-radius:50%;border:2px solid #f1ebdd;box-shadow:0 0 22px #c1121f;animation:hot 1.4s ease-in-out infinite;cursor:pointer;background:rgba(193,18,31,.15)}
@keyframes hot{0%,100%{transform:scale(.85);opacity:.6}50%{transform:scale(1.1);opacity:1}}
.tapz{position:absolute;inset:0;cursor:pointer}
.torch{position:absolute;inset:0;touch-action:none;cursor:none;background:radial-gradient(circle 95px at var(--x,50%) var(--y,60%),transparent 0,rgba(0,0,0,.4) 50%,rgba(0,0,0,.96) 100%)}
.torch .hot{opacity:0;transition:opacity .4s}.torch .hot.near{opacity:1}
.holdb{position:absolute;left:50%;bottom:18px;width:96px;height:96px;margin-left:-48px;border-radius:50%;border:1px solid #3a3833;background:rgba(0,0,0,.55);color:#f1ebdd;font:13px Georgia,serif;touch-action:none;cursor:pointer;display:flex;align-items:center;justify-content:center}
.holdb svg{position:absolute;inset:-4px;width:104px;height:104px;transform:rotate(-90deg)}
.holdb circle{fill:none;stroke:#c1121f;stroke-width:4;stroke-dasharray:314;stroke-dashoffset:314}
.swipez{position:absolute;inset:0;touch-action:none;cursor:grab}
.swipez .hand{position:absolute;left:60%;top:55%;width:46px;height:46px;border-radius:50%;border:2px solid #f1ebdd;animation:sw 1.6s ease-in-out infinite}
@keyframes sw{0%{transform:translateX(40px);opacity:0}20%{opacity:1}80%{opacity:1}100%{transform:translateX(-120px);opacity:0}}
.brk{position:absolute;left:50%;bottom:22px;transform:translateX(-50%);background:#c1121f;color:#fff;border:0;font:bold 20px 'Courier New',monospace;letter-spacing:.2em;padding:18px 34px;cursor:pointer;box-shadow:0 0 30px #c1121f99;touch-action:manipulation}
.brk:active{transform:translateX(-50%) scale(.94)}
.msg{position:absolute;left:0;right:0;bottom:22%;text-align:center;font:italic 20px Georgia,serif;color:#fff;text-shadow:0 2px 12px #000;pointer-events:none;opacity:0;transition:opacity .4s}
.msg.on{opacity:1}
.drag{position:absolute;width:120px;height:78px;touch-action:none;cursor:grab;filter:drop-shadow(0 12px 14px #000)}
.drag svg{width:100%;height:100%}
/* commandes */
#ctl{position:fixed;left:0;right:0;bottom:0;display:flex;justify-content:center;gap:8px;padding:10px 10px max(12px,env(safe-area-inset-bottom));z-index:5;background:linear-gradient(transparent,rgba(0,0,0,.85) 40%)}
#ctl button,.gbtn{min-width:44px;height:44px;border:1px solid #2b2a27;background:#0b0c0e;color:#ece5d6;border-radius:22px;font:14px Georgia,serif;padding:0 14px;cursor:pointer}
#ctl button[aria-pressed=false]{color:#6d6a63;text-decoration:line-through}
#ctl button:focus-visible,.gbtn:focus-visible,.skip:focus-visible{outline:2px solid #c1121f;outline-offset:2px}
#bar{position:fixed;top:0;left:0;right:0;height:3px;display:flex;gap:3px;z-index:5;padding:0 3px}
#bar i{flex:1;background:#1d1c1a;position:relative;overflow:hidden}#bar i b{position:absolute;inset:0;background:#c1121f;transform-origin:left;transform:scaleX(0);transition:transform .6s}
#where{position:fixed;top:12px;left:14px;font:11px 'Courier New',monospace;letter-spacing:.25em;color:#6d6a63;text-transform:uppercase;z-index:5}
#gate h1{font:normal clamp(42px,11vw,96px)/1 Georgia,serif;letter-spacing:.12em;margin:0 0 10px;color:#ece5d6}
#gate p{color:#a39d90;font:17px/1.5 Georgia,serif;max-width:28em;margin:6px auto}
#gate .gbtn{height:52px;padding:0 28px;font-size:17px;margin:8px}
#gate .gbtn.main,#end .gbtn.main,#vox .gbtn.main{background:#c1121f;border-color:#c1121f;color:#fff}
#gate small{display:block;color:#6d6a63;margin-top:18px;font:13px Georgia,serif}
#vox{z-index:8;background:rgba(0,0,0,.96);overflow-y:auto;justify-content:flex-start;padding-top:max(40px,8vh)}
#vox h2{font:normal 26px Georgia,serif;color:#ece5d6;margin:0 0 6px}
.vx-tip{color:#8d877b;font:14px/1.5 Georgia,serif;max-width:30em;margin:8px auto}
#voxlist{display:flex;flex-direction:column;gap:6px;width:min(100%,420px);margin:10px 0}
.vx{display:flex;justify-content:space-between;align-items:baseline;gap:10px;background:#0e0f12;border:1px solid #2b2a27;color:#ece5d6;font:16px Georgia,serif;padding:12px 14px;min-height:48px;text-align:left;cursor:pointer}
.vx small{color:#8d877b;font-size:12px;white-space:nowrap}.vx.cur{border-color:#c1121f;box-shadow:0 0 0 1px #c1121f}
.vx-empty{color:#8d877b}
#toc{z-index:8;background:rgba(0,0,0,.95);gap:2px}
#toc button{background:none;border:0;color:#ece5d6;font:clamp(17px,4.4vw,22px) Georgia,serif;padding:10px 14px;min-height:44px;display:flex;gap:14px;align-items:baseline;width:min(100%,460px);text-align:left;cursor:pointer}
#toc button b{font:normal 13px 'Courier New',monospace;color:#c1121f;width:20px}
#toc button.cur,#toc button:hover{background:#15141a}
#end .fin{font:normal clamp(60px,16vw,120px)/1 Georgia,serif;letter-spacing:.24em;color:#fff;margin:0}
#end .ded{color:#2a1d14;background:#e2d8c1;display:inline-block;padding:10px 18px;font-style:italic;transform:rotate(-1.5deg);margin:22px 0}
#end a.gbtn{display:inline-flex;align-items:center;text-decoration:none}
@media (prefers-reduced-motion:reduce){#frame.shake{animation:none}.sc .L{transition-duration:.6s}}
"""

JS = r"""
{
const B=__BEATS__,CH=__CHAPS__;
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const store={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
const frame=$('#frame'),subs=$('#subs'),actL=$('#act');
const st={i:-1,auto:true,sound:true,voice:true,key:null,cam:[0,0,1],act:null,timer:0,started:false,speaking:false};
let FW=0,FH=0,S=1,TOP=0;
/* ---------- mise en page cinémascope ---------- */
function layout(){const w=innerWidth,h=innerHeight;let fh;
  if(w<h){fh=Math.min(h*.52,w*.98);TOP=Math.max(40,(h-fh)/2-h*.12);}else{fh=Math.min(h*.74,w/2.05);TOP=Math.max(30,(h-fh)/2-h*.07);}
  FW=w;FH=fh;frame.style.top=TOP+'px';frame.style.height=fh+'px';actL.style.top=TOP+'px';actL.style.height=fh+'px';
  subs.style.top=(TOP+fh+(w<h?24:16))+'px';S=Math.max(FW/700,FH/400);applyCam(false);}
addEventListener('resize',layout);
/* ---------- caméra ---------- */
function shotEl(k){return document.querySelector('.shot[data-key="'+k+'"]');}
function eff(cam){const port=FW<FH*1.2;const sc=1+(cam[2]-1)*(port?.72:1),z=S*sc;
  const mx=Math.max(0,350-FW/(2*z)),my=Math.max(0,200-FH/(2*z));return [Math.max(-mx,Math.min(mx,cam[0])),Math.max(-my,Math.min(my,cam[1])),sc];}
function camOn(el,cam,anim){if(!el||!el.classList.contains('sc'))return;cam=eff(cam);el.querySelectorAll('.L').forEach(L=>{const k=+L.dataset.k,z=S*(1+(cam[2]-1)*k);
  if(!anim)L.style.transition='none';L.style.transform='scale('+z.toFixed(4)+') translate('+(-cam[0]*k).toFixed(1)+'px,'+(-cam[1]*k).toFixed(1)+'px)';
  if(!anim){L.offsetWidth;L.style.transition='';}});}
function applyCam(anim){camOn(shotEl(st.key),st.cam,anim);}
function w2s(x,y,k){k=k||1;const c=eff(st.cam),z=S*(1+(c[2]-1)*k);return [FW/2+((x-350)-c[0]*k)*z,FH/2+((y-200)-c[1]*k)*z];}
function setShot(key,cam,beat){
  if(key!==st.key){$$('.shot.on').forEach(e=>{e.classList.remove('on');const v=e.querySelector('video');if(v)setTimeout(()=>{if(!e.classList.contains('on'))v.pause()},1200);});
    st.key=key;const el=shotEl(key);
    if(el){if(el.classList.contains('sc')){camOn(el,[cam[0]*.85,cam[1]*.85,Math.max(1,cam[2]*.9)],false);requestAnimationFrame(()=>requestAnimationFrame(()=>camOn(el,cam,true)));}
      const v=el.querySelector('video');if(v){try{v.currentTime=0;}catch(e){}v.playbackRate=beat.rate||1;v.play().catch(()=>{});}
      const im=el.querySelector('img');if(im){im.style.animation='none';im.offsetWidth;im.style.animation='';}
      el.classList.add('on');}
  }else{const el=shotEl(key);if(el)camOn(el,cam,true);}
  st.cam=cam;const el=shotEl(key);if(el&&el.classList.contains('sc'))el.classList.toggle('hidefront',!!beat.hidefront);}
/* ---------- son ---------- */
const AU={C:null};
function audioInit(){if(AU.C)return;try{const C=new (window.AudioContext||window.webkitAudioContext)();AU.C=C;
  const comp=C.createDynamicsCompressor();comp.connect(C.destination);const m=C.createGain();m.gain.value=0;m.connect(comp);AU.m=m;
  const nb=C.createBuffer(1,C.sampleRate*2,C.sampleRate),d=nb.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;AU.nb=nb;
  const noise=()=>{const s=C.createBufferSource();s.buffer=nb;s.loop=true;s.start();return s;};
  const flt=(t,f,q)=>{const b=C.createBiquadFilter();b.type=t;b.frequency.value=f;if(q)b.Q.value=q;return b;};
  const bus=n=>{const g=C.createGain();g.gain.value=0;g.connect(m);AU[n]=g;return g;};
  const osc=(t,f)=>{const o=C.createOscillator();o.type=t;o.frequency.value=f;o.start();return o;};
  {const s=noise(),h=flt('highpass',500),b=flt('bandpass',1500,.35);s.connect(h);h.connect(b);b.connect(bus('rain'));}
  {const s=noise(),l=flt('lowpass',450,7),lf=osc('sine',.12),lg=C.createGain();lg.gain.value=280;lf.connect(lg);lg.connect(l.frequency);s.connect(l);l.connect(bus('wind'));}
  {const l=flt('lowpass',240),lf=osc('sine',.06),lg=C.createGain();lg.gain.value=110;lf.connect(lg);lg.connect(l.frequency);
    [[55,'sawtooth',.3],[55.6,'sawtooth',.3],[82.4,'sine',.5],[41.2,'sine',.6]].forEach(a=>{const o=osc(a[1],a[0]),g=C.createGain();g.gain.value=a[2];o.connect(g);g.connect(l);});l.connect(bus('drone'));}
  {const o=osc('sawtooth',100),b=flt('bandpass',900,1.5),f=C.createGain();f.gain.value=.5;o.connect(b);b.connect(f);f.connect(bus('buzz'));AU.fl=f;}
  {const o=osc('triangle',700),l=flt('lowpass',1800);o.connect(l);l.connect(bus('siren'));AU.so=o;AU.sT=0;AU.sHi=false;}
  {const l=flt('lowpass',900);[220,277.18,329.63,440].forEach(f=>{const o=osc('sine',f),g=C.createGain();g.gain.value=.18;o.connect(g);g.connect(l);});l.connect(bus('pad'));}
  {const o=osc('sine',3150);o.connect(bus('ring'));}
  bus('heart');bus('birds');AU.bpm=70;AU.nb2=C.currentTime;
  setInterval(tick,60);}catch(e){AU.C=null;}}
function env(node,t,a,at,dec){const g=AU.C.createGain();g.gain.setValueAtTime(0.0001,t);g.gain.exponentialRampToValueAtTime(a,t+at);g.gain.exponentialRampToValueAtTime(0.0001,t+at+dec);node.connect(g);return g;}
function thump(t,a,dest,f0){const C=AU.C,o=C.createOscillator();o.type='sine';o.frequency.setValueAtTime(f0||72,t);o.frequency.exponentialRampToValueAtTime(36,t+.2);env(o,t,a,.012,.3).connect(dest||AU.heart);o.start(t);o.stop(t+.4);}
function nburst(t,dur,a,type,f,dest){const C=AU.C,s=C.createBufferSource();s.buffer=AU.nb;const b=C.createBiquadFilter();b.type=type;b.frequency.value=f;s.connect(b);env(b,t,a,.004,dur).connect(dest||AU.m);s.start(t,Math.random());s.stop(t+dur+.05);return b;}
function chirp(t){const C=AU.C;for(let k=0;k<2+Math.random()*3;k++){const o=C.createOscillator(),s=t+k*.14,f=2400+Math.random()*1400;o.frequency.setValueAtTime(f,s);o.frequency.exponentialRampToValueAtTime(f*1.6,s+.05);o.frequency.exponentialRampToValueAtTime(f*1.1,s+.1);env(o,s,.25,.01,.1).connect(AU.birds);o.start(s);o.stop(s+.15);}}
function tick(){const C=AU.C;if(!C)return;const t=C.currentTime;
  if(AU.nb2<t+.15){const n=Math.max(AU.nb2,t+.02);thump(n,1);thump(n+.27,.6);AU.nb2=n+60/AU.bpm;}
  if(Math.random()<.035)chirp(t+.05+Math.random()*.2);
  if(Math.random()<.09)AU.fl.gain.setValueAtTime(Math.random()<.4?.04:.6,t);
  if(t>AU.sT){AU.sHi=!AU.sHi;AU.so.frequency.setTargetAtTime(AU.sHi?960:690,t,.05);AU.sT=t+.55;}}
const MIX=__MIX__;
function mix(name){if(!AU.C)return;const p=MIX[name]||{},t=AU.C.currentTime;['rain','wind','drone','buzz','siren','pad','ring','heart','birds'].forEach(k=>AU[k].gain.setTargetAtTime(p[k]||0,t,.9));AU.bpm=p.bpm||70;}
function master(){if(!AU.C)return;AU.m.gain.setTargetAtTime(st.sound?(st.speaking?.3:.7):0,AU.C.currentTime,st.speaking?.15:.6);}
function cue(c){if(!AU.C||!st.sound)return;const C=AU.C,t=C.currentTime+.02;
  if(c==='crash'){const b=nburst(t,1.8,.7,'lowpass',5000);b.frequency.exponentialRampToValueAtTime(140,t+1.6);thump(t,1,AU.m,60);thump(t+.08,.7,AU.m,48);for(let k=0;k<6;k++)nburst(t+.05+Math.random()*.5,.08,.2,'highpass',4500);}
  else if(c==='clack'){nburst(t,.05,.4,'highpass',1800);nburst(t+.13,.06,.3,'highpass',1300);thump(t+.13,.25,AU.m,120);}
  else if(c==='creak'){const o=C.createOscillator();o.type='sawtooth';o.frequency.setValueAtTime(60,t);for(let k=1;k<14;k++)o.frequency.setValueAtTime(55+Math.random()*45,t+k*.1);const b=C.createBiquadFilter();b.type='bandpass';b.frequency.value=650;b.Q.value=9;o.connect(b);env(b,t,.3,.08,1.4).connect(AU.m);o.start(t);o.stop(t+1.6);}
  else if(c==='sting'){[220,233.1,329.6].forEach(f=>{const o=C.createOscillator();o.type='sawtooth';o.frequency.value=f;const b=C.createBiquadFilter();b.type='lowpass';b.frequency.setValueAtTime(300,t);b.frequency.exponentialRampToValueAtTime(3200,t+.5);o.connect(b);env(b,t,.08,.03,1.6).connect(AU.m);o.start(t);o.stop(t+1.8);});}
  else if(c==='thump'){thump(t,.8,AU.m,55);}
  else if(c==='push'){thump(t,.8,AU.m,80);nburst(t,.18,.25,'lowpass',900);}
  else if(c==='thud'){nburst(t,.12,.3,'lowpass',500);}
  else if(c==='type'){nburst(t,.018,.1,'bandpass',2600);}
  else if(c==='wind'){const b=nburst(t,2.6,.2,'bandpass',300);b.frequency.exponentialRampToValueAtTime(1200,t+2);}}
/* ---------- narration ---------- */
const SY=window.speechSynthesis;let VOICE=null;
function score(v){let x=0;const n=v.name;if(/premium|enhanced|amélior|natural|neural|online|siri/i.test(n))x+=10;if(/google/i.test(n))x+=6;
  if(/fr-FR/i.test(v.lang))x+=2;if(/compact|espeak|eloquence/i.test(n))x-=8;if(/grandpa|grandma|bahh|bells|boing|bubbles|cellos|wobble|jester|organ|superstar|trinoids|whisper|zarvox|albert|bad news|good news|fred|junior|kathy|ralph/i.test(n))x-=30;return x;}
let VOICES=[];
function pickVoice(){if(!SY)return;VOICES=SY.getVoices().filter(v=>/^fr/i.test(v.lang)&&score(v)>-20).sort((a,b)=>score(b)-score(a));
  const saved=store.get('ld-voice');VOICE=VOICES.find(v=>v.name===saved)||VOICES[0]||null;renderVox();}
function renderVox(){const l=$('#voxlist');if(!l)return;l.innerHTML='';
  if(!VOICES.length){l.innerHTML='<p class="vx-empty">Aucune voix française trouvée sur cet appareil.</p>';return;}
  VOICES.slice(0,10).forEach(v=>{const b=document.createElement('button');b.className='vx'+(VOICE===v?' cur':'');
    b.innerHTML='<span></span><small></small>';b.querySelector('span').textContent=v.name.replace(/\s*\(.*?\)\s*/g,' ').trim();b.querySelector('small').textContent=(score(v)>=6?'Qualité supérieure · ':'')+v.lang;
    b.onclick=e=>{e.stopPropagation();VOICE=v;store.set('ld-voice',v.name);st.voice=true;$('#bVoix').setAttribute('aria-pressed',true);renderVox();test();};l.appendChild(b);});}
function test(){if(!SY||!VOICE)return;try{SY.cancel();const u=new SpeechSynthesisUtterance('La pluie ne lave jamais Westale.');u.voice=VOICE;u.lang=VOICE.lang;u.rate=RATE;u.pitch=1;SY.speak(u);}catch(e){}}
const RATE=.96;
if(SY){pickVoice();SY.onvoiceschanged=pickVoice;}
function say(txt,done){const clean=txt.replace(/[«»]/g,'').replace(/^—\s*/,'').trim();
  let fired=false;const fin=()=>{if(fired)return;fired=true;st.speaking=false;master();$('.voice').classList.remove('on');done();};
  if(!clean){setTimeout(fin,300);return;}
  if(st.voice&&SY){try{SY.cancel();const u=new SpeechSynthesisUtterance(clean);u.lang=VOICE?VOICE.lang:'fr-FR';if(VOICE)u.voice=VOICE;u.rate=RATE;u.pitch=1;
      u.onend=fin;u.onerror=fin;st.speaking=true;master();$('.voice').classList.add('on');SY.speak(u);
      st.safety=setTimeout(fin,1800+clean.length*110);return;}catch(e){}}
  setTimeout(fin,1400+clean.length*52);}
function hush(){clearTimeout(st.safety);if(SY)try{SY.cancel()}catch(e){}st.speaking=false;master();$('.voice').classList.remove('on');}
/* ---------- intertitres & sous-titres ---------- */
function esc(s){return s.replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}
function setSub(b){const p=subs.querySelector('p');p.classList.remove('on','gl');
  setTimeout(()=>{p.innerHTML=esc(b.sub||'');p.offsetWidth;if(b.sub)p.classList.add('on');if(b.glitch)p.classList.add('gl');},b.sub?350:0);}
function card(b,go){const c=$('#card'),n=c.querySelector('.n'),t=c.querySelector('.t');n.textContent='Chapitre '+b.card[0];t.textContent='';c.classList.add('on');
  const txt=b.card[1];let k=0;clearInterval(st.typ);setTimeout(()=>{st.typ=setInterval(()=>{k++;t.textContent=txt.slice(0,k);if(txt[k-1]&&txt[k-1]!==' ')cue('type');if(k>=txt.length){clearInterval(st.typ);go();}},70);},500);}
/* ---------- interactions ---------- */
function clearAct(){st.act=null;actL.innerHTML='';frame.classList.remove('shake');}
function actDone(extra){if(!st.act)return;st.act=null;st.lock=Date.now()+1600;
  if(extra==='push'){cue('push');frame.classList.remove('bump');frame.offsetWidth;frame.classList.add('bump');}
  $$('#act .wipe,#act .torch').forEach(e=>e.style.opacity=0);setTimeout(()=>{actL.innerHTML='';next();},extra==='slow'?1400:800);}
function hintEl(h){const d=document.createElement('div');d.className='hint';d.textContent=h;actL.appendChild(d);
  const s=document.createElement('button');s.className='skip';s.textContent='Passer';s.onclick=e=>{e.stopPropagation();actDone();};actL.appendChild(s);}
function startAct(a){st.act=a;actL.innerHTML='';hintEl(a.hint);const pos=a.pct?[a.at[0]/100*FW,a.at[1]/100*FH]:(a.at?w2s(a.at[0],a.at[1]):[FW/2,FH/2]);
  if(a.type==='wipe'){const cv=document.createElement('canvas');cv.className='wipe';cv.width=Math.round(FW/2);cv.height=Math.round(FH/2);actL.prepend(cv);
    const x=cv.getContext('2d');x.fillStyle=a.color;x.fillRect(0,0,cv.width,cv.height);x.globalAlpha=.25;x.fillStyle='#fff';
    for(let k=0;k<160;k++){x.beginPath();x.arc(Math.random()*cv.width,Math.random()*cv.height,Math.random()*3+.5,0,7);x.fill();}
    x.globalAlpha=1;x.globalCompositeOperation='destination-out';let down=false,last=null,chk=0;
    const pt=e=>{const r=cv.getBoundingClientRect();return [(e.clientX-r.left)/r.width*cv.width,(e.clientY-r.top)/r.height*cv.height];};
    const draw=e=>{const p=pt(e);x.lineWidth=34;x.lineCap='round';x.beginPath();x.moveTo(...(last||p));x.lineTo(...p);x.stroke();last=p;
      if(++chk%8===0){const d=x.getImageData(0,0,cv.width,cv.height).data;let c=0,n=0;for(let k=3;k<d.length;k+=64){n++;if(d[k]<40)c++;}if(c/n>.45)actDone();}};
    cv.addEventListener('pointerdown',e=>{down=true;last=null;cv.setPointerCapture(e.pointerId);draw(e);});
    cv.addEventListener('pointermove',e=>{if(down)draw(e);});cv.addEventListener('pointerup',()=>{down=false;last=null;});}
  else if(a.type==='tap'){const h=document.createElement('div');h.className='hot';h.style.left=pos[0]+'px';h.style.top=pos[1]+'px';h.onclick=e=>{e.stopPropagation();cue('thud');actDone();};actL.prepend(h);}
  else if(a.type==='tapn'){const z=document.createElement('div');z.className='tapz';const m=document.createElement('div');m.className='msg';z.appendChild(m);let n=0;
    z.onclick=e=>{e.stopPropagation();if(n>=a.n)return;m.textContent=a.msgs[n];m.classList.add('on');n++;cue('thud');frame.classList.remove('bump');frame.offsetWidth;frame.classList.add('bump');
      if(n>=a.n){cue('clack');setTimeout(()=>actDone('slow'),600);}else setTimeout(()=>m.classList.remove('on'),900);};actL.prepend(z);}
  else if(a.type==='find'){const z=document.createElement('div');z.className='torch';const h=document.createElement('div');h.className='hot';h.style.left=pos[0]+'px';h.style.top=pos[1]+'px';z.appendChild(h);
    const mv=e=>{const r=z.getBoundingClientRect(),px=e.clientX-r.left,py=e.clientY-r.top;z.style.setProperty('--x',px+'px');z.style.setProperty('--y',py+'px');
      const d=Math.hypot(px-pos[0],py-pos[1]);h.classList.toggle('near',d<110);return d;};
    z.addEventListener('pointermove',mv);z.addEventListener('pointerdown',e=>{if(mv(e)<60){cue('sting');actDone();}});actL.prepend(z);}
  else if(a.type==='hold'){const h=document.createElement('button');h.className='holdb';h.innerHTML='<svg viewBox="0 0 104 104"><circle cx="52" cy="52" r="50"/></svg><span>Maintenir</span>';
    const c=h.querySelector('circle');let p=0,on=false,lt=0;const loop=t=>{if(!st.act)return;const dt=lt?(t-lt)/1000:0;lt=t;p=Math.max(0,Math.min(1,p+(on?dt/1.9:-dt/1.2)));
      c.style.strokeDashoffset=314*(1-p);frame.style.filter=on?'brightness('+(1-p*.35)+')':'';if(AU.C&&on)AU.heart.gain.setTargetAtTime(.25+p*.3,AU.C.currentTime,.1);
      if(p>=1){frame.style.filter='';actDone(a.push?'push':'');return;}requestAnimationFrame(loop);};requestAnimationFrame(loop);
    h.addEventListener('pointerdown',e=>{e.stopPropagation();on=true;h.setPointerCapture(e.pointerId);});['pointerup','pointercancel','pointerleave'].forEach(k=>h.addEventListener(k,()=>on=false));
    h.onclick=e=>e.stopPropagation();actL.prepend(h);}
  else if(a.type==='swipe'){const z=document.createElement('div');z.className='swipez';z.innerHTML='<div class="hand"></div>';let sx=null;
    z.addEventListener('pointerdown',e=>{sx=e.clientX;});z.addEventListener('pointerup',e=>{if(sx!==null&&Math.abs(e.clientX-sx)>50){cue('thud');actDone();}sx=null;});z.onclick=e=>e.stopPropagation();actL.prepend(z);}
  else if(a.type==='brake'){frame.classList.add('shake');const bt=document.createElement('button');bt.className='brk';bt.textContent='FREINER';const m=document.createElement('div');m.className='msg';
    let n=0;const end=()=>{clearTimeout(st.bt);if(st.act)actDone();};st.bt=setTimeout(end,7000);
    bt.onclick=e=>{e.stopPropagation();m.textContent=a.msgs[Math.min(n,a.msgs.length-1)];m.classList.add('on');n++;cue('thud');if(n>=a.msgs.length)setTimeout(end,700);};actL.prepend(m);actL.prepend(bt);}
  else if(a.type==='drag'){const g=document.createElement('div');g.className='drag';g.innerHTML=__CARNET__;const h=document.createElement('div');h.className='hot';h.style.left=pos[0]+'px';h.style.top=pos[1]+'px';
    const home=[FW-140,FH-96];g.style.left=home[0]+'px';g.style.top=home[1]+'px';let off=null;
    g.addEventListener('pointerdown',e=>{e.stopPropagation();const r=g.getBoundingClientRect();off=[e.clientX-r.left,e.clientY-r.top];g.setPointerCapture(e.pointerId);});
    g.addEventListener('pointermove',e=>{if(!off)return;const R=actL.getBoundingClientRect();g.style.left=(e.clientX-R.left-off[0])+'px';g.style.top=(e.clientY-R.top-off[1])+'px';});
    g.addEventListener('pointerup',()=>{if(!off)return;off=null;const cx=parseFloat(g.style.left)+60,cy=parseFloat(g.style.top)+39;
      if(Math.hypot(cx-pos[0],cy-pos[1])<85){g.remove();h.remove();const el=shotEl(st.key);if(el)el.classList.remove('hidefront');cue('thud');actDone('slow');}
      else{g.style.transition='left .4s,top .4s';g.style.left=home[0]+'px';g.style.top=home[1]+'px';setTimeout(()=>g.style.transition='',450);}});
    g.onclick=e=>e.stopPropagation();actL.prepend(h);actL.appendChild(g);}}
/* ---------- moteur ---------- */
function fx(b){const f=(b.fx||'').split(' ');['rain','fog','red','dark','shake'].forEach(k=>frame.classList.toggle(k,f.includes(k)));
  if(f.includes('flash')){const e=$('#flash');e.classList.remove('go');e.offsetWidth;e.classList.add('go');}}
function progress(){const b=B[st.i];$$('#bar i b').forEach((e,k)=>{const c=CH[k],nx=CH[k+1]?CH[k+1].beat:B.length;e.style.transform='scaleX('+Math.max(0,Math.min(1,(st.i-c.beat+1)/(nx-c.beat)))+')';});
  $('#where').textContent=b.ch?'Chapitre '+b.ch:'';$$('#toc button').forEach((e,k)=>e.classList.toggle('cur',CH[k].n===b.ch));}
function go(i){clearTimeout(st.timer);hush();clearAct();clearInterval(st.typ);
  if(i<0)i=0;if(i>=B.length){end();return;}
  $('#end').classList.remove('on');const b=B[i];st.i=i;store.set('ld-film',i);progress();
  $('#title').classList.toggle('on',!!b.title);
  setShot(b.shot,b.cam,b);fx(b);mix(b.mix);if(b.cue)cue(b.cue);
  if(b.card){setSub({sub:''});card(b,()=>{st.timer=setTimeout(()=>{if(st.auto)next();},1600);});return;}
  $('#card').classList.remove('on');setSub(b);
  const after=()=>{if(b.act||!st.auto)return;st.timer=setTimeout(next,b.wait?Math.max(400,b.wait-2000):1100);};
  if(b.act)setTimeout(()=>{if(st.i===i)startAct(b.act);},b.act.type==='brake'?300:900);
  if(b.title&&!b.sub){st.timer=setTimeout(()=>{if(st.auto)next();},b.wait||4000);return;}
  setTimeout(()=>{if(st.i!==i)return;if(b.novoice){setTimeout(after,2600);}else say(b.sub,()=>{if(st.i===i)after();});},b.title?0:600);}
function next(){if(st.act)return;go(st.i+1);}
function prev(){go(st.i-1);}
function end(){hush();clearAct();mix('birds');$('#end').classList.add('on');$('#title').classList.remove('on');store.set('ld-film',0);}
/* ---------- gestes ---------- */
let sx=null,sy=null;
$('#scr').addEventListener('pointerdown',e=>{sx=e.clientX;sy=e.clientY;});
$('#scr').addEventListener('pointerup',e=>{if(sx===null||!st.started)return;const dx=e.clientX-sx,dy=e.clientY-sy;sx=null;
  if(e.target.closest('#act>*:not(.hint)'))return;if(st.act||Date.now()<(st.lock||0))return;
  if(Math.abs(dx)>60&&Math.abs(dx)>Math.abs(dy)){dx<0?next():prev();}else if(Math.abs(dx)<12&&Math.abs(dy)<12)next();});
addEventListener('keydown',e=>{if(e.key==='Escape')$('#vox').classList.remove('on');if(!st.started)return;if(e.key==='ArrowRight'||e.key===' '){e.preventDefault();st.act?actDone():next();}
  if(e.key==='ArrowLeft')prev();if(e.key==='Enter'&&st.act)actDone();if(e.key==='Escape')$('#toc').classList.remove('on');});
/* ---------- commandes ---------- */
function tog(id,key){const b=$(id);b.onclick=e=>{e.stopPropagation();st[key]=!st[key];b.setAttribute('aria-pressed',st[key]);
  if(key==='sound'){audioInit();if(AU.C&&AU.C.state==='suspended')AU.C.resume();master();}
  if(key==='voice'&&!st.voice)hush();
  if(key==='auto'&&st.auto&&!st.act&&!st.speaking)next();};}
tog('#bAuto','auto');tog('#bSon','sound');
$('#bVoix').onclick=e=>{e.stopPropagation();pickVoice();$('#vox').classList.add('on');};
$('#voxOff').onclick=e=>{e.stopPropagation();st.voice=!st.voice;$('#bVoix').setAttribute('aria-pressed',st.voice);$('#voxOff').textContent=st.voice?'Couper la voix':'Activer la voix';if(!st.voice)hush();};
$('#voxClose').onclick=e=>{e.stopPropagation();if(SY)SY.cancel();$('#vox').classList.remove('on');};
if(!SY){$('#bVoix').hidden=true;st.voice=false;}
$('#bPrev').onclick=e=>{e.stopPropagation();prev();};
$('#bToc').onclick=e=>{e.stopPropagation();$('#toc').classList.add('on');};
$$('#toc button').forEach(b=>b.onclick=e=>{e.stopPropagation();$('#toc').classList.remove('on');go(+b.dataset.b);});
$('#toc').addEventListener('click',e=>{if(e.target.id==='toc')$('#toc').classList.remove('on');});
$('#replay').onclick=()=>go(0);
$('#card').addEventListener('click',()=>{if(st.started){clearInterval(st.typ);next();}});
/* ---------- démarrage ---------- */
function start(sound,from){st.started=true;st.sound=sound;$('#bSon').setAttribute('aria-pressed',sound);
  if(sound){audioInit();if(AU.C&&AU.C.state==='suspended')AU.C.resume();}
  if(SY&&st.voice&&sound){try{const u=new SpeechSynthesisUtterance(' ');u.volume=0;SY.speak(u);}catch(e){}}else if(!sound){st.voice=false;$('#bVoix').setAttribute('aria-pressed',false);}
  master();$('#gate').classList.remove('on');setTimeout(()=>go(from||0),400);}
$('#gGo').onclick=()=>start(true,0);$('#gMute').onclick=()=>start(false,0);
const saved=+store.get('ld-film')||0;if(saved>2){const r=$('#gRes');r.hidden=false;r.onclick=()=>start(true,saved);}
window.LDfilm={go:i=>go(i),get i(){return st.i}};
layout();
}
"""

MIX = {
    "cover": dict(rain=.06, drone=.1), "rain": dict(rain=.12, drone=.08), "neon": dict(rain=.04, drone=.1, buzz=.04),
    "room": dict(drone=.14, rain=.02), "search": dict(drone=.12, heart=.14, bpm=62), "board": dict(drone=.14, heart=.18, bpm=66),
    "stair": dict(drone=.16, wind=.1, heart=.22, bpm=84), "tense": dict(drone=.18, heart=.32, bpm=112, wind=.05),
    "siren": dict(siren=.025, rain=.07, drone=.08), "silence": dict(drone=.05), "attic": dict(wind=.05, drone=.11),
    "carnet": dict(rain=.03, drone=.13, heart=.14, bpm=60), "storm": dict(rain=.2, drone=.12, heart=.22, bpm=96),
    "panic": dict(rain=.28, drone=.18, heart=.45, bpm=138), "after": dict(ring=.012, drone=.07), "redm": dict(drone=.14, heart=.2, bpm=70, rain=.07),
    "mother": dict(drone=.12, heart=.15, bpm=72), "truth": dict(drone=.18, heart=.24, bpm=80), "dawn": dict(wind=.05, pad=.04, drone=.04),
    "birds": dict(wind=.03, pad=.07, birds=.25),
}

js = JS.replace("__BEATS__", json.dumps(BEATS, ensure_ascii=False)).replace("__CHAPS__", json.dumps(CHAPS, ensure_ascii=False)) \
       .replace("__MIX__", json.dumps(MIX)).replace("__CARNET__", json.dumps(CARNET))

page = """<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>La Disparue — le film</title><style>%s</style></head><body>
<div id="scr">
<div id="frame">%s
<div class="fx rn"><div class="rain"></div><div class="rain r2"></div></div>
<div class="fx fg"><div class="fog f1"></div><div class="fog f2"></div></div>
<div class="fx rd"></div><div class="fx dk"></div><div id="flash"></div>
<div id="title"><h1>LA DISPARUE<span></span></h1></div>
</div>
<div id="act"></div>
<div id="subs"><p></p><div class="voice"><i></i><i></i><i></i><i></i></div></div>
</div>
<div id="bar">%s</div><div id="where"></div>
<nav id="ctl"><button id="bPrev" aria-label="Plan précédent">‹</button><button id="bAuto" aria-pressed="true">Auto</button><button id="bVoix" aria-pressed="true">Voix</button><button id="bSon" aria-pressed="true">Son</button><button id="bToc" aria-label="Chapitres">☰</button></nav>
<div class="over" id="card"><div class="n"></div><div class="t"></div></div>
<div class="over" id="toc">%s</div>
<div class="over" id="vox"><h2>Voix du narrateur</h2><p class="vx-tip">Touche une voix pour l’écouter. Les voix marquées « qualité supérieure » sont les plus naturelles.</p>
<div id="voxlist"></div>
<p class="vx-tip">Pour une voix plus humaine, télécharge une voix française « Améliorée » ou « Premium » : sur iPhone dans Réglages › Accessibilité › Contenu énoncé › Voix › Français, puis recharge cette page.</p>
<div><button class="gbtn" id="voxOff">Couper la voix</button><button class="gbtn main" id="voxClose">Continuer</button></div></div>
<div class="over" id="end"><p class="fin">FIN</p><div class="ded">Joyeuse fête des pères, je t’aime énormément papa.</div>
<div><button class="gbtn main" id="replay">Revoir le film</button><a class="gbtn" href="index.html#chapitre-1">Lire le texte intégral</a></div></div>
<div class="over on" id="gate"><h1>LA DISPARUE</h1><p>Un film noir interactif, raconté à voix haute.</p><p>Laisse-toi guider. Touche l’écran pour avancer, et agis quand l’histoire te le demande.</p>
<div style="margin-top:22px"><button class="gbtn main" id="gGo">▶ Lancer le film</button><button class="gbtn" id="gRes" hidden>Reprendre</button><button class="gbtn" id="gMute">Sans le son</button></div>
<small>Mets un casque · environ 8 minutes</small></div>
<script>%s</script></body></html>""" % (CSS, "".join(shots), "".join("<i><b></b></i>" for _ in CHAPS), toc, js)

open(os.path.join(OUT, "film.html"), "w", encoding="utf-8").write(page)
print("ok", len(BEATS), "plans,", len(used), "décors")
