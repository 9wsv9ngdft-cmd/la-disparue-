#!/usr/bin/env python3
"""Web app « La Disparue » : histoire + livre pop-up + animations + séquences vidéo."""
import os, re, sys, shutil, tempfile, html

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
POP = sys.argv[2]      # dossier popup (pour media/)
ANIM = sys.argv[3]     # dossier animations

# -- récupère scènes, CSS et rendu depuis le générateur du livre pop-up
ns = {"__file__": os.path.join(HERE, "popup.py"), "__name__": "popup"}
_argv = sys.argv
sys.argv = ["popup.py", tempfile.mkdtemp()]
exec(open(os.path.join(HERE, "popup.py"), encoding="utf-8").read(), ns)
sys.argv = _argv
SC = {s["id"]: dict(s) for s in ns["SCENES"]}
scene_html, POPCSS = ns["scene_html"], ns["CSS"]

# -- texte de l'histoire
raw = open(os.path.join(HERE, "story.md"), encoding="utf-8").read()
chapters = []
for block in raw.split("## ")[1:]:
    head, _, body = block.partition("\n")
    num, _, title = head.partition(" — ")
    paras = [p.strip() for p in body.strip().split("\n\n") if p.strip()]
    chapters.append(dict(n=int(num.split()[-1]), title=title.strip(), paras=paras))

GL = re.compile(r"(disparu\w*|disparaître|Souviens-toi)", re.I)

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)
    return GL.sub(lambda m: '<span class="gl" data-t="%s">%s</span>' % (m.group(1), m.group(1)), t)

def para(p):
    if p.startswith(">"):
        lines = [inline(l.lstrip("> ").strip()) for l in p.split("\n")]
        return '<blockquote class="carnet">%s</blockquote>' % "<br>".join(lines)
    cls = ' class="dlg"' if p.startswith("—") or p.startswith("**—") else ""
    return "<p%s>%s</p>" % (cls, inline(p))

HEADER = {1: "westale", 2: "tableau", 3: "palier", 4: "grenier", 5: "carnet", 6: "accident", 7: "confrontation", 8: "rapport"}
FIGS = {  # chapitre -> {index paragraphe après lequel insérer: [(fichier, légende)]}
    1: {0: [("01_pluie_noir.svg", "La pluie ne lave jamais Westale.")], 2: [("07_neon_enveloppe.svg", "Une enveloppe blanche, sous la lumière crue du néon.")], 3: [("03_souviens_toi_ecriture.svg", "Deux mots, tracés à l’encre noire.")]},
    2: {1: [("08_cle_serrure.svg", "Le métal glacé d’une clé.")], 3: [("04_tableau_fils_rouges.svg", "L’obsession d’Emma.")]},
    3: {2: [("05_poignee_porte.svg", "La poignée tournait lentement.")]},
    4: {0: [("09_gyrophares.svg", "Les sirènes ont enfin hurlé pour Delcourt.")], 1: [("02_ampoule_vacillante.svg", "Sous les poutres poussiéreuses.")]},
    5: {1: [("10_carnet_page.svg", "Une page presque gravée au couteau.")]},
    6: {0: [("06_phares_cauchemar.svg", "Deux phares aveuglants ont déchiré la nuit.")]},
    7: {2: [("11_tous_les_ans.svg", "Tous les ans.")]},
    8: {4: [("12_aube_volets.svg", "L’aube blafarde à travers les volets.")], 7: [("13_oiseaux_fumee.svg", "Au loin, quelques oiseaux se sont mis à chanter.")]},
}
THUMB = {1: "01_pluie_noir.svg", 2: "04_tableau_fils_rouges.svg", 3: "05_poignee_porte.svg", 4: "02_ampoule_vacillante.svg", 5: "10_carnet_page.svg", 6: "06_phares_cauchemar.svg", 7: "11_tous_les_ans.svg", 8: "12_aube_volets.svg"}
INLINE_SCENE = {8: (5, "cimetiere")}  # avant le paragraphe 5 du ch. 8

def pop(sid, title=None, ch=None):
    s = dict(SC[sid])
    if title: s["title"] = title
    if ch is not None: s["ch"] = ch
    return '<div class="pop">%s</div>' % scene_html(s)

def fig(f, cap):
    return '<figure class="anim"><img src="anim/%s" alt="%s" loading="lazy" width="480" height="320"><figcaption>%s</figcaption></figure>' % (f, html.escape(cap), html.escape(cap))

views = []
for c in chapters:
    n = c["n"]; parts = []
    for i, p in enumerate(c["paras"]):
        if n in INLINE_SCENE and INLINE_SCENE[n][0] == i:
            parts.append(pop(INLINE_SCENE[n][1], ch=""))
        parts.append(para(p) if i else para(p).replace("<p>", '<p class="first">', 1))
        for f, cap in FIGS.get(n, {}).get(i, []):
            parts.append(fig(f, cap))
    prev_ = '<a class="pn prev" href="#%s"><small>%s</small><span>%s</span></a>' % (
        ("chapitre-%d" % (n - 1), "Chapitre %d" % (n - 1), chapters[n - 2]["title"]) if n > 1 else ("accueil", "Retour", "La couverture"))
    next_ = '<a class="pn next" href="#%s"><small>%s</small><span>%s</span></a>' % (
        ("chapitre-%d" % (n + 1), "Chapitre %d" % (n + 1), chapters[n]["title"]) if n < len(chapters) else ("fin", "Épilogue", "Fin"))
    views.append('''<section class="view chap" id="v-chapitre-%d" data-n="%d" hidden>
%s
<article class="txt">%s</article>
<nav class="pnav">%s%s</nav></section>''' % (n, n, pop(HEADER[n], title=c["title"], ch="Chapitre %d" % n), "".join(parts), prev_, next_))

cards = "".join('<a class="card" href="#chapitre-%d"><img src="anim/%s" alt="" loading="lazy" width="480" height="320"><small>Chapitre %d</small><span>%s</span></a>' % (
    c["n"], THUMB[c["n"]], c["n"], html.escape(c["title"])) for c in chapters)
toc = "".join('<a href="#chapitre-%d"><b>%d</b>%s</a>' % (c["n"], c["n"], html.escape(c["title"])) for c in chapters)

HOME = '''<section class="view home" id="v-accueil" hidden>
%s
<div class="cta"><a class="btn main" href="film.html">▶ Le film interactif</a><a class="btn" id="start" href="#chapitre-1">Lire le livre</a><a class="btn" id="resume" href="#chapitre-1" hidden>Reprendre</a></div>
<h2 class="sect">Les chapitres</h2>
<div class="cards">%s</div>
<p class="note">Touchez une scène pour la plier ou la déplier. Les boutons « Séquence » ouvrent les extraits filmés.</p>
</section>''' % (pop("couverture"), cards)

FIN = '''<section class="view fin" id="v-fin" hidden>
<div class="finbg"></div>
<div class="fintxt"><p class="fin-k">Fin</p><h2>Pour la première fois en quinze ans, j’ai cessé de chercher.</h2>
<p class="ded">Joyeuse fête des pères, je t’aime énormément papa.</p>
<div class="cta"><a class="btn main" href="#chapitre-1">Relire depuis le début</a><button class="btn clipbtn fb" data-clip="bande_annonce.mp4" data-label="Bande-annonce">▶ Bande-annonce</button></div></div>
</section>'''

APPCSS = r"""
/* VOICE: film noir, chuchoté, tendu — IDEA: un livre pop-up qu'on lit à la lampe torche
   PICTURE: chaque chapitre s'ouvre sur sa double-page en papier découpé
   COLOUR and TYPE: encre #07080a, papier #e7dfcf, fil rouge #c1121f ; Georgia + Courier de machine à écrire
   LAYOUT: une colonne de lecture, scène en tête, illustrations animées dans le fil du texte */
:root{color-scheme:dark;--fs:18px;--red:#c1121f}
[hidden]{display:none!important}
html,body{height:auto;overflow:visible}
body{overflow-x:clip;overflow-y:auto;min-height:100vh}
.bar{position:fixed;top:0;left:0;right:0;z-index:12;display:flex;align-items:center;gap:6px;padding:8px max(12px,env(safe-area-inset-left));background:linear-gradient(#07080af0,#07080ac0 70%,transparent);}
.brand{white-space:nowrap;color:var(--ink);text-decoration:none;font-size:17px;letter-spacing:.06em;margin-right:auto;padding:10px 4px}
.brand b{color:var(--red);font-weight:normal}
.prog{position:fixed;top:0;left:0;height:2px;background:var(--red);z-index:13;width:0;transition:width .15s}
.ib{min-width:44px;height:44px;border:1px solid #2b2a27;background:#0b0c0e;color:var(--ink);border-radius:22px;font:14px Georgia,serif;cursor:pointer;padding:0 12px}
.ib[aria-pressed=true]{border-color:var(--red);color:#fff;box-shadow:0 0 18px #c1121f55}
.ib:focus-visible,.btn:focus-visible,.card:focus-visible,.pn:focus-visible{outline:2px solid var(--red);outline-offset:3px}
.view{padding-top:62px}
.pop{position:relative;width:100%;aspect-ratio:780/740;max-height:86vh;margin:0 auto;max-width:980px}
.pop .scene{position:absolute;inset:0}
.pop .q{display:none}
.pop .cap.bot{bottom:40px}
.txt{max-width:640px;margin:0 auto;padding:8px 22px 20px;font-size:var(--fs);line-height:1.72;color:#ddd5c4}
.txt p{margin:0 0 1.1em;text-wrap:pretty}
.txt p.first::first-letter{float:left;font-size:3.6em;line-height:.86;padding:.06em .1em 0 0;color:var(--red)}
.txt p.dlg{padding-left:1em;border-left:2px solid #3a3833;font-style:italic}
.txt strong{color:#fff;font-weight:normal;letter-spacing:.01em;text-shadow:0 0 12px #c1121f66}
.carnet{margin:1.6em 0;padding:1.2em 1.4em;background:#e2d8c1;color:#1d1612;font-family:'Brush Script MT','Segoe Script','Lucida Handwriting',cursive;font-size:1.25em;line-height:1.5;transform:rotate(-1deg);box-shadow:0 18px 40px #000a}
.carnet em{font-style:normal}
.anim{margin:2em -22px;background:#0b0c0e}
.anim img{display:block;width:100%;height:auto}
.anim figcaption{font-style:italic;font-size:14px;color:#8d877b;padding:8px 22px 0;text-align:center}
.pnav{max-width:640px;margin:10px auto 0;padding:0 22px 80px;display:grid;grid-template-columns:1fr 1fr;gap:12px}
.pn{display:block;border:1px solid #2b2a27;padding:14px 16px;color:var(--ink);text-decoration:none;min-height:44px}
.pn small{display:block;font-family:'Courier New',monospace;font-size:12px;color:#8d877b}
.pn span{font-size:16px}.pn.next{text-align:right}.pn:hover{border-color:var(--red)}
.cta{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;padding:6px 18px 10px}
.btn{display:inline-flex;align-items:center;min-height:46px;padding:0 22px;border:1px solid #3a3833;color:var(--ink);text-decoration:none;font:16px Georgia,serif;background:none;cursor:pointer}
.btn.fb{margin:0;font:16px Georgia,serif;letter-spacing:0;text-transform:none;padding:0 22px;border-color:#3a3833;color:var(--ink)}
.btn.main{background:var(--red);border-color:var(--red);color:#fff}
.btn:hover{border-color:var(--red)}
.sect{font-weight:normal;font-size:24px;text-align:center;margin:44px 0 18px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,150px),1fr));gap:14px;max-width:1100px;margin:0 auto;padding:0 18px}
.card{display:block;background:#0e0f12;border:1px solid #1f1e1b;color:var(--ink);text-decoration:none;transition:border-color .3s,transform .3s}
.card:hover{border-color:var(--red);transform:translateY(-2px)}
.card img{display:block;width:100%;height:auto}
.card small{display:block;padding:10px 14px 0;font-family:'Courier New',monospace;font-size:12px;color:#e9b863}
.card span{display:block;padding:2px 14px 14px;font-size:16px;line-height:1.3}
.note{text-align:center;color:#6d6a63;font-size:14px;padding:26px 18px 70px}
.fin{position:relative;min-height:100vh;display:flex;align-items:center;justify-content:center;overflow:hidden}
.finbg{position:absolute;inset:0;background:url(anim/13_oiseaux_fumee.svg) center/cover no-repeat;opacity:.55}
.fintxt{position:relative;text-align:center;padding:30px 22px;max-width:640px}
.fin-k{font-size:clamp(56px,14vw,110px);letter-spacing:.2em;margin:0;color:#fff;text-shadow:0 8px 40px #000}
.fintxt h2{font-weight:normal;font-style:italic;font-size:clamp(20px,4vw,28px);line-height:1.35;margin:8px 0 22px;color:#f3ede0;text-shadow:0 2px 20px #000}
.ded{color:#2a1d14;background:#e2d8c1;display:inline-block;padding:10px 18px;font-style:italic;transform:rotate(-1.5deg);margin-bottom:22px}
/* glitch mémoriel */
.gl{position:relative;display:inline-block}
.gl::before,.gl::after{content:attr(data-t);position:absolute;left:0;top:0;opacity:0;pointer-events:none}
.gl::before{color:#ff2a3a;animation:gla 7s infinite steps(1)}.gl::after{color:#59d6ff;animation:glb 7s infinite steps(1)}
@keyframes gla{0%,91%,100%{opacity:0;transform:none}92%{opacity:.8;transform:translate(-2px,1px);clip-path:inset(0 0 55% 0)}94%{opacity:.7;transform:translate(2px,0);clip-path:inset(45% 0 0 0)}}
@keyframes glb{0%,92%,100%{opacity:0;transform:none}93%{opacity:.7;transform:translate(2px,-1px);clip-path:inset(30% 0 30% 0)}95%{opacity:0}}
/* lampe torche */
#torch{position:fixed;inset:0;z-index:11;pointer-events:none;opacity:0;transition:opacity .6s;background:radial-gradient(circle 150px at var(--tx,50%) var(--ty,40%),transparent 0,rgba(3,3,4,.35) 55%,rgba(3,3,4,.94) 100%)}
body.torch #torch{opacity:1}
/* sommaire */
.toc{position:fixed;inset:0;z-index:18;background:#050506f2;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;opacity:0;pointer-events:none;transition:opacity .4s;padding:20px}
.toc.on{opacity:1;pointer-events:auto}
.toc a{color:var(--ink);text-decoration:none;font-size:clamp(18px,4.6vw,24px);padding:9px 14px;min-height:44px;display:flex;gap:14px;align-items:baseline;width:min(100%,460px)}
.toc a b{font-family:'Courier New',monospace;font-weight:normal;color:var(--red);font-size:14px;width:22px}
.toc a:hover,.toc a.cur{background:#14131a}
.toc .ib{margin-top:18px}
@media (max-width:600px){.pop{aspect-ratio:720/720}.ib{min-width:40px;height:40px;padding:0 10px;font-size:13px}.bar{gap:4px}.anim{margin:1.6em -22px}.pnav{grid-template-columns:1fr}.pn.next{text-align:left}}
@media (prefers-reduced-motion:reduce){.gl::before,.gl::after{animation:none}}
"""

APPJS = r"""
{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const store={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
/* --- pop-ups : mise à l'échelle, pliage, parallaxe --- */
function fitPop(p){const v=p.querySelector('.vp');const s=Math.min(p.clientWidth/(innerWidth<600?720:780),p.clientHeight/(innerWidth<600?700:740));v.style.transform='scale('+s+')';}
const ro=new ResizeObserver(es=>es.forEach(e=>fitPop(e.target)));$$('.pop').forEach(p=>ro.observe(p));
function setOpen(sc,o){sc.classList.toggle('closed',!o);sc.querySelector('.book').classList.toggle('closed',!o);}
$$('.pop .scene').forEach(sc=>{const b=sc.querySelector('.book');const t=()=>setOpen(sc,sc.classList.contains('closed'));
  b.addEventListener('click',t);b.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();t();}});});
const io=new IntersectionObserver(es=>es.forEach(e=>{const sc=e.target.querySelector('.scene');
  clearTimeout(sc._t);sc._t=setTimeout(()=>setOpen(sc,e.isIntersecting),e.isIntersecting?250:0);}),{threshold:.4});
$$('.pop').forEach(p=>io.observe(p));
function par(x,y){$$('.stage').forEach(st=>{st.style.setProperty('--px',(x*12).toFixed(2)+'deg');st.style.setProperty('--py',(y*-7).toFixed(2)+'deg');});}
/* --- lampe torche --- */
const torchBtn=$('#torchBtn');
function pointer(x,y){document.body.style.setProperty('--tx',x+'px');document.body.style.setProperty('--ty',y+'px');$('#torch').style.setProperty('--tx',x+'px');$('#torch').style.setProperty('--ty',y+'px');par(x/innerWidth-.5,y/innerHeight-.5);}
addEventListener('pointermove',e=>pointer(e.clientX,e.clientY));
addEventListener('touchmove',e=>{const t=e.touches[0];pointer(t.clientX,t.clientY);},{passive:true});
function torch(on){document.body.classList.toggle('torch',on);torchBtn.setAttribute('aria-pressed',on);store.set('ld-torch',on?'1':'0');}
torchBtn.onclick=()=>torch(!document.body.classList.contains('torch'));
/* --- taille du texte --- */
let fs=+store.get('ld-fs')||18;const setFs=v=>{fs=Math.max(15,Math.min(24,v));document.documentElement.style.setProperty('--fs',fs+'px');store.set('ld-fs',fs);};setFs(fs);
$('#fsm').onclick=()=>setFs(fs-1);$('#fsp').onclick=()=>setFs(fs+1);
/* --- sommaire --- */
const toc=$('.toc');$('#tocBtn').onclick=()=>toc.classList.add('on');toc.querySelector('.ib').onclick=()=>toc.classList.remove('on');
toc.addEventListener('click',e=>{if(e.target.closest('a'))toc.classList.remove('on');});
/* --- séquences vidéo --- */
const cine=document.createElement('div');cine.className='cine';
cine.innerHTML='<video playsinline controls preload="none"></video><button class="x" aria-label="Fermer">✕</button><div class="lbl"></div>';
document.body.appendChild(cine);const vid=cine.querySelector('video');
const closeCine=()=>{vid.pause();cine.classList.remove('on');};
cine.querySelector('.x').onclick=closeCine;cine.addEventListener('click',e=>{if(e.target===cine)closeCine();});vid.addEventListener('ended',closeCine);
$$('.clipbtn').forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();vid.src='media/'+b.dataset.clip;vid.poster=b.dataset.poster?'media/'+b.dataset.poster:'';
  cine.querySelector('.lbl').textContent=b.dataset.label;cine.classList.add('on');vid.currentTime=0;vid.play().catch(()=>{});}));
/* --- navigation par l'ancre --- */
const views=$$('.view');const chapN=$$('.chap').length;
function route(){let id=location.hash.slice(1)||'accueil';if(!$('#v-'+id))id='accueil';
  closeCine();views.forEach(v=>v.hidden=v.id!=='v-'+id);scrollTo(0,0);
  const m=id.match(/^chapitre-(\d+)$/);$('#where').textContent=m?'Ch. '+m[1]+'/'+chapN:(id==='fin'?'Fin':'');
  $$('.toc a').forEach(a=>a.classList.toggle('cur',a.getAttribute('href')==='#'+id));
  if(m)store.set('ld-last',m[1]);
  const last=store.get('ld-last');const r=$('#resume');if(last&&last!=='1'&&id==='accueil'){r.hidden=false;r.href='#chapitre-'+last;r.textContent='Reprendre au chapitre '+last;}
  requestAnimationFrame(()=>$$('.view:not([hidden]) .pop').forEach(fitPop));prog();}
addEventListener('hashchange',route);
function prog(){const h=document.documentElement.scrollHeight-innerHeight;$('.prog').style.width=(h>0?scrollY/h*100:0)+'%';}
addEventListener('scroll',prog,{passive:true});
addEventListener('keydown',e=>{if(e.key==='Escape'){closeCine();toc.classList.remove('on');}
  const m=location.hash.match(/chapitre-(\d+)/);if(!m||e.target.closest('input,textarea'))return;const n=+m[1];
  if(e.key==='ArrowRight')location.hash=n<chapN?'chapitre-'+(n+1):'fin';if(e.key==='ArrowLeft')location.hash=n>1?'chapitre-'+(n-1):'accueil';});
if(store.get('ld-torch')==='1')torch(true);
route();
}
"""

page = '''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>La Disparue</title>
<style>%s%s</style></head>
<body>
<div class="prog"></div>
<header class="bar"><a class="brand" href="#accueil">La <b>Disparue</b></a><span id="where" style="font:12px 'Courier New',monospace;color:#8d877b;margin-right:2px;white-space:nowrap"></span>
<button class="ib" id="fsm" aria-label="Réduire le texte">A−</button><button class="ib" id="fsp" aria-label="Agrandir le texte">A+</button>
<button class="ib" id="torchBtn" aria-pressed="false" aria-label="Lampe torche">Lampe</button><button class="ib" id="tocBtn" aria-label="Sommaire">☰</button></header>
<nav class="toc" aria-label="Sommaire"><a href="#accueil"><b>·</b>Couverture</a>%s<a href="#fin"><b>·</b>Fin</a><button class="ib">Fermer</button></nav>
<main>%s%s%s</main>
<div id="torch"></div>
<script>%s</script></body></html>''' % (POPCSS, APPCSS, toc, HOME, "".join(views), FIN, APPJS)

os.makedirs(os.path.join(OUT, "anim"), exist_ok=True)
os.makedirs(os.path.join(OUT, "media"), exist_ok=True)
for f in os.listdir(ANIM):
    if f.endswith(".svg"): shutil.copy(os.path.join(ANIM, f), os.path.join(OUT, "anim", f))
for f in os.listdir(os.path.join(POP, "media")):
    shutil.copy(os.path.join(POP, "media", f), os.path.join(OUT, "media", f))
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(page)
print("ok", len(chapters), "chapitres")
