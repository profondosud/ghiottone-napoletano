#!/usr/bin/env python3
"""Genera il sito in docs/ a partire da data/ e src/.  Uso: python3 build.py"""
import sys,json,hashlib,shutil,re
from html import escape as e
from pathlib import Path
R=Path(__file__).parent; sys.path.insert(0,str(R/"data"))
from menu import *; from site_data import *; from texts import T
O=R/"docs"; LI={"es":0,"it":1,"en":2}
for f in ("style.css","app.js"): shutil.copy(R/"src"/f,O/"assets"/f)
V=hashlib.md5((R/"src/style.css").read_bytes()+(R/"src/app.js").read_bytes()).hexdigest()[:8]
RIDGE="C105 212 228 124 305 54C342 117 382 136 430 136C544 136 561 10 663 10C772 12 860 124 1000 264"
SKY=f'M0 0V278{RIDGE}V0Z'; LAND=f'M0 278{RIDGE}V301H0Z'
PAGES=[("home",""),("carta","carta/"),("sedes","sedes/")]
DIM={"mortadella":(1920,1280),"fritti":(1920,1280),"masa":(1344,816),"fachada":(1014,452),"postres":(1317,896)}
from urllib.parse import quote_plus
def price(p,l): return (f"€{p:.2f}" if l=="en" else f"{p:.2f} €".replace(".",","))
def eur(s,l):
    s2=s.replace(",",".") if l=="en" else s
    if l!="en": return s2+" €"
    return ("+€"+s2[1:]) if s2[0]=="+" else "€"+s2
def fone(t): return f"+{t[:2]} {t[2:5]} {t[5:7]} {t[7:9]} {t[9:]}" if t[2]=="9" else f"+{t[:2]} {t[2:5]} {t[5:8]} {t[8:]}"
IC=dict(
 wa='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20l1.3-4A8 8 0 1 1 8.300 18.900z"/><path d="M9 9.200c.4 2.700 2.900 5.200 5.800 5.700l1.100-1.600-2-1.100-.9.800c-.9-.5-1.600-1.200-2-2.100l.8-.9-1.100-1.900z"/></svg>',
 tel='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3.500h3l1.500 4-2 1.500a12 12 0 0 0 6.500 6.500l1.500-2 4 1.500v3c0 1.100-.9 2-2 2A16.500 16.500 0 0 1 4 5.500c0-1.100.9-2 2-2z"/></svg>',
 map='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s7-6.200 7-11.500a7 7 0 0 0-14 0C5 14.800 12 21 12 21z"/><circle cx="12" cy="9.500" r="2.500"/></svg>')
def img(n,alt,base,sizes="100vw",lazy=True,cls=""):
    w,h=DIM.get(n,(1344,896)); m="" if n=="fachada" else f"{base}assets/img/{n}-m.webp 1080w, "
    return f'<img class="{cls}" src="{base}assets/img/{n}-{"s" if n=="fachada" else "m"}.webp" srcset="{base}assets/img/{n}-s.webp 640w, {m}{base}assets/img/{n}-l.webp {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}" '+('loading="lazy" decoding="async">' if lazy else 'fetchpriority="high">')
def maps(s): 
    from urllib.parse import quote_plus as q
    return "https://www.google.com/maps/search/?api=1&amp;query="+q(f"Il Ghiottone Napoletano {s['via']} {s['cap']}")

def shell(l,key,body,base,title,desc):
    t=T[l]; home={"es":base,"it":base+"it/","en":base+"en/"}[l] or "./"
    path=dict(PAGES)[key]; h=home if home!="./" else ""
    lang="".join(f'<a href="{(base+("" if k=="es" else k+"/")+path) or "./"}" hreflang="{k}" lang="{k}"{" aria-current=true" if k==l else ""}>{k.upper()}</a>' for k in T)
    alt="".join(f'<link rel="alternate" hreflang="{k}" href="{DOMAIN}/{"" if k=="es" else k+"/"}{path}">' for k in T)
    ld=[{"@context":"https://schema.org","@type":"Restaurant","name":f"Il Ghiottone Napoletano · {s['nome']}","servesCuisine":["Neapolitan","Italian","Pizza"],"telephone":"+"+s["tel"],"email":EMAIL,"url":DOMAIN,"hasMenu":f"{DOMAIN}/carta/","image":f"{DOMAIN}/assets/img/mortadella-l.webp","address":{"@type":"PostalAddress","streetAddress":s["via"],"postalCode":s["cap"][:5],"addressLocality":s["cap"][6:],"addressCountry":"ES"},**({"openingHours":["Mo-Th 20:00-23:30","Fr-Su 13:30-16:00","Fr-Su 20:00-"+s["chiude_we"]]})} for s in SEDI]
    cfg=json.dumps(dict(sedi={s["id"]:dict(tel=s["tel"],nome=s["nome"],h=ore(s)) for s in SEDI},t={k:t[k] for k in("abierto","cerrado","hasta","abre","platos","rClosed","rReq","rDirReq","rNota","rNota2")},lang=l),ensure_ascii=False)
    cur=lambda k:' aria-current="page"' if k==key else ''
    second=f'<a class="bb-a" href="{h}carta/">{t["carta"]}</a>' if key!="carta" else f'<a class="bb-a" href="{h}sedes/">{t["sedes"]}</a>'
    sede_r="".join(f'<label><input type="radio" name="sede" value="{s["id"]}"{" checked" if i==0 else ""}><span>{e(s["nome"])}</span></label>' for i,s in enumerate(SEDI))
    intro='try{if(!location.hash&&!sessionStorage.getItem("i")&&!matchMedia("(prefers-reduced-motion:reduce)").matches){sessionStorage.setItem("i",1);i=1;d.classList.add("intro")}}catch(e){}' if key=="home" else ""
    logo=(O/"assets/img/logo.svg").read_text(); cl=iter(["l g","l w","l r","b1","b2","nap","vol"])
    logo=re.sub("<path",lambda m:f'<path class="{next(cl)}"',logo).replace(' role="img" aria-label="Il Ghiottone Napoletano"','')
    lay=re.findall(r'<path class="[^"]*"[^>]*/>',logo); assert len(lay)==7
    sv=lambda c,*k:f'<svg class="{c}" viewBox="40 360 1968 576">{"".join(lay[x] for x in k)}</svg>'
    logo='<div class="ins">'+sv("y-g",0)+sv("y-w",1,2)+sv("y-1",3)+sv("y-2",4)+sv("y-n",5)+sv("y-v",6)+'</div>'
    splash=f'<div class="intro-s" aria-hidden="true"><div>{logo}<p>{t["wel"].rsplit(" Ghiottone",1)[0]}</p></div><svg class="hem" viewBox="0 0 1000 300" preserveAspectRatio="none"><path d="{SKY}"/></svg></div>' if key=="home" else ""
    return f'''<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
{'<meta name="robots" content="noindex">' if DEMO else ''}
<link rel="canonical" href="{DOMAIN}/{"" if l=="es" else l+"/"}{path}">{alt}
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{DOMAIN}/assets/img/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:url" content="{DOMAIN}/{"" if l=="es" else l+"/"}{path}"><meta property="og:site_name" content="Il Ghiottone Napoletano"><meta name="twitter:card" content="summary_large_image"><meta property="og:type" content="restaurant">
<meta name="theme-color" content="#0b0a0a"><link rel="icon" href="{base}assets/img/icon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{base}assets/img/icon-180.png">
<link rel="preload" href="{base}assets/fonts/bricolage.woff2" as="font" type="font/woff2" crossorigin>
<script>(function(d){{d.classList.add("js");if(!matchMedia("(hover:hover) and (min-width:900px)").matches)d.classList.add("lite");var i=0;{intro}setTimeout(function(){{d.classList.add("ready");d.classList.remove("intro")}},i?6000:2600)}})(document.documentElement)</script>
<link rel="stylesheet" href="{base}assets/style.css?v={V}">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
</head>
<body class="p-{key}">
{splash}<a class="skip" href="#main">{t["saltar"]}</a>
<header class="nav"><a class="logo" href="{home}"><img src="{base}assets/img/logo.svg" width="1968" height="576" alt="Il Ghiottone Napoletano"></a>
<nav class="nav-l" aria-label="{t["menu"]}"><a href="{h}carta/"{cur("carta")}>{t["carta"]}</a><a href="{home}#historia">{t["hist"]}</a><a href="{home}#galeria">{t["gal"]}</a><a href="{h}sedes/"{cur("sedes")}>{t["sedes"]}</a></nav>
<div class="langs">{lang}</div><button class="btn nav-r" data-book>{t["reservar"]}</button>
<button class="burger" aria-expanded="false" aria-controls="mm" aria-label="{t["menu"]}"><i></i><i></i></button></header>
<div class="mm" id="mm" inert><nav aria-label="{t["menu"]}"><a href="{h}carta/"{cur("carta")}>{t["carta"]}</a><a href="{home}#historia">{t["hist"]}</a><a href="{home}#galeria">{t["gal"]}</a><a href="{h}sedes/"{cur("sedes")}>{t["sedes"]}</a><button data-book>{t["reservar"]}</button></nav>
<div class="mm-f">{"".join(f'<a href="tel:+{s["tel"]}"><b>{e(s["nome"])}</b>{fone(s["tel"])}</a>' for s in SEDI)}<div class="langs">{lang}</div></div></div>
<main id="main">{body}</main>
<footer class="foot"><img src="{base}assets/img/logo-full.svg" width="1968" height="728" alt="Il Ghiottone Napoletano, Ristorante Pizzeria" loading="lazy"><p>{t["pie"]}</p>
<div class="foot-l"><a href="{INSTAGRAM}" rel="noopener">Instagram</a><a href="{FACEBOOK}" rel="noopener">Facebook</a><a href="mailto:{EMAIL}">{EMAIL}</a></div><p class="foot-c">© 2026 Il Ghiottone Napoletano</p></footer>
<div class="bb">{second}<button class="bb-b" data-book>{t["reservar"]}</button></div>
<dialog class="sheet" id="book" aria-labelledby="bk-h"><form method="dialog" novalidate>
<div class="sh-h"><h2 id="bk-h">{t["rH"]}</h2><button type="button" class="x" data-close aria-label="{t["cerrar"]}"></button></div>
<fieldset class="seg"><legend>{t["rQ"]}</legend><div><label><input type="radio" name="tipo" value="mesa" checked><span>{t["rMesa"]}</span></label><label><input type="radio" name="tipo" value="llevar"><span>{t["rLlevar"]}</span></label><label><input type="radio" name="tipo" value="dom"><span>{t["rDom"]}</span></label></div></fieldset>
<fieldset class="seg"><legend>{t["rSede"]}</legend><div>{sede_r}</div></fieldset>
<div class="row f-mesa"><span class="lb" id="lp">{t["rPers"]}</span><div class="step" role="group" aria-labelledby="lp"><button type="button" data-st="-1" aria-label="{t["menos"]}">−</button><input type="number" name="pers" value="2" min="1" max="60" inputmode="numeric" aria-labelledby="lp"><button type="button" data-st="1" aria-label="{t["mas"]}">+</button></div></div>
<div class="two"><label class="fl">{t["rDia"]}<input type="date" name="dia" required></label><label class="fl">{t["rHora"]}<select name="hora"></select></label></div>
<p class="err" data-e="hora" hidden></p>
<label class="fl f-ped" hidden>{t["rPed"]}<textarea name="ped" rows="2" placeholder="2 Margherita, 1 Arancino…"></textarea></label>
<label class="fl f-dir" hidden>{t["rDir"]}<input name="dir" autocomplete="street-address"></label><p class="err" data-e="dir" hidden></p>
<label class="fl">{t["rNom"]}<input name="nom" autocomplete="name"></label><p class="err" data-e="nom" hidden></p>
<button type="submit" class="btn btn-wa">{IC["wa"]}{t["rSend"]}</button><p class="note" data-note>{t["rNota"]}</p>
</form></dialog>
<script id="cfg" type="application/json">{cfg}</script>
<script defer src="{base}assets/app.js?v={V}" data-base="{base}"></script>
</body></html>'''

def sedi_html(l,base,tag="h3"):
    t=T[l]; out=""
    for s in SEDI:
        hrs=(f'<p class="now" data-now="{s["id"]}"></p><dl><div><dt>{t["lj"]}</dt><dd>20:00–23:30</dd></div><div><dt>{t["vd"]}</dt><dd>13:30–16:00<br>20:00–{s["chiude_we"]}</dd></div></dl>')
        t2=f'<a class="t2" href="tel:+{s["tel2"]}">{t["fijo"]} {fone(s["tel2"])}</a>' if s["tel2"] else ""
        out+=f'''<article class="sede" id="{s["id"]}"><{tag}>{e(s["nome"])}</{tag}><address>{e(s["via"])}<br>{e(s["cap"])}</address>{hrs}
<a class="big" href="tel:+{s["tel"]}">{fone(s["tel"])}</a>{t2}
<div class="acts"><a class="btn btn-wa" href="https://wa.me/{s["tel"]}" rel="noopener">{IC["wa"]}{t["wa"]}</a><a class="btn btn-o" href="tel:+{s["tel"]}">{IC["tel"]}{t["llamar"]}</a><a class="btn btn-o" href="{maps(s)}" rel="noopener">{IC["map"]}{t["mapa"]}</a></div></article>'''
    return out
def pedido(l,base,link=True):
    from urllib.parse import quote
    t=T[l]; h={"es":base,"it":base+"it/","en":base+"en/"}[l]
    b="".join(f'<a class="btn btn-wa" href="https://wa.me/{s["tel"]}?text={quote(f"Hola, quiero hacer un pedido en {s['nome']}:"+chr(10))}" rel="noopener">{IC["wa"]}{e(s["nome"])}</a>' for s in SEDI)
    a=f'<a class="lk" href="{h}carta/?m=t">{t["domA"]}</a>' if link else ""
    return f'<div class="dom"{" id=pedido" if link else ""}><h3>{t["domH"]}</h3><p>{t["domP"]}</p><div class="ped">{b}</div>{a}</div>'
def cta(l): 
    t=T[l]
    return f'<section class="cta"><svg class="edge" viewBox="0 0 1000 300" aria-hidden="true"><path d="{LAND}"/></svg><div class="cta-i"><h2 data-split>{t["ctaH"]}</h2><div class="ppl">{"".join(f"<button data-book={n}>{n}</button>" for n in range(2,9))}<button data-book="9" data-more aria-label="{t["masde"]}">+</button></div><p>{t["ctaP"]}</p></div></section>'

def find(n):
    return next(i for s in MENU for i in s["items"] if i["n"]==n)
def desc(i,l,td=False):
    if "ing" in i:
        x=", ".join(ING[k][LI[l]] for k in i["ing"]); return x[0].upper()+x[1:]
    d=i["td"] if td and i["td"] else i["d"]; return d[LI[l]]

GAL=["sala","fachada","panuozzo","rigatoni","bruschetta","pesto","postres"]
def home(l,base):
    t=T[l]; h={"es":base,"it":base+"it/","en":base+"en/"}[l]
    dishes=[("montanara","Tris di Montanara"),("carbonara","Carbonara"),("burrata","Burrata"),("cannolo","Cannolo Siciliano")]
    allit={i["n"]:i for q in MENU if q["id"]!="pizzas" for i in q["items"]}; bur=allit["Burrata Croccante"]
    cards="".join(f'<li class="dish"><div class="ph">{img(a,n,base,"(min-width:900px) 46vw, 84vw")}</div><div class="cap"><h3>{e(n)}</h3><p>{e(desc(bur,l,True) if n=="Burrata" else desc(allit[n],l))}</p></div></li>' for a,n in dishes)
    return f'''<section class="hero"><div class="pin">
<div class="photo"><picture><source media="(max-width:899px)" srcset="{base}assets/img/hero-movil-900.webp 900w, {base}assets/img/hero-movil-1400.webp 1400w" sizes="128vw" width="1920" height="1280">{img("mortadella",t["foto"],base,"108vw",False)}</picture></div>
<div class="ground" aria-hidden="true"><svg viewBox="0 0 1000 300" preserveAspectRatio="none"><path d="{LAND}"/></svg><i></i></div>
<div class="sky"><div class="sky-t"><h1 class="h-{l}"><span>{t["h1"][0]}</span> <span>{t["h1"][1]}</span></h1><p class="lead">{t["lead"]}</p></div>
<svg class="ridge" viewBox="0 0 1000 300" preserveAspectRatio="none" aria-hidden="true"><path class="fill" d="{SKY}"/><path class="line" pathLength="1" d="M0 278{RIDGE}"/></svg></div>
<div class="hero-b"><a class="btn" href="{h}carta/">{t["ver"]}</a><button class="btn btn-g" data-book>{t["reservar"]}</button></div>
</div></section>
<section class="man" id="historia"><h2 data-split>{t["wel"]}</h2><p class="wel">{t["welP"]}</p><p class="mp" data-man>{t["man"]}</p></section>
<section class="masa"><div class="masa-ph img-r">{img("masa",t["ver3"][0][0],base,"(min-width:900px) 58vw, 100vw")}</div><div class="masa-t"><h2><b data-count="72">72</b><span>{t["masaH"]}</span></h2><p>{t["masaP"]}</p></div>
<ul class="facts">{"".join(f"<li><b>{a}</b>{b}</li>" for a,b in t["masaF"])}</ul></section>
<section class="ver"><h2 data-split>{t["verH"]}</h2><ol>{"".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a,b in t["ver3"])}</ol></section>
<section class="platos"><div class="hd"><h2 data-split>{t["platosH"]}</h2><a class="lk" href="{h}carta/">{t["todos"]}</a></div><ul class="rail" tabindex="0" aria-label="{t["platosH"]}">{cards}</ul><div class="bar" aria-hidden="true"><i></i></div></section>
<section class="band"><div class="band-ph">{img("fritti",t["bandP"],base)}</div><svg class="edge" viewBox="0 0 1000 300" aria-hidden="true"><path d="{SKY}"/></svg><div class="band-t"><h2 data-split>{t["bandH"][0]}<br>{t["bandH"][1]}</h2><p>{t["bandP"]}</p><a class="btn btn-g" href="{h}carta/#entrantes">{t["bandA"]}</a></div></section>
<section class="gal" id="galeria"><h2 data-split>{t["galH"]}</h2><ul>{"".join(f'<li><button data-ph="{i}">{img(n,a,base,"(min-width:900px) 50vw, 100vw" if i==0 else "(min-width:900px) 25vw, 50vw")}</button></li>' for i,(n,a) in enumerate(zip(GAL,t["galA"])))}</ul></section>
<section class="rev" id="resenas"><svg class="edge" viewBox="0 0 1000 300" aria-hidden="true"><path d="{LAND}"/></svg><div class="rev-i"><h2 data-split>{t["revH"]}</h2>
<div class="rev-g"><p class="nota"><b>{GOOGLE[0].replace(",",".") if l=="en" else GOOGLE[0]}</b><span>{t["revG"].format(n=GOOGLE[1].replace(".",",") if l=="en" else GOOGLE[1])}</span></p><a class="lk" href="{maps(SEDI[0])}" rel="noopener">{t["revA"]}</a></div>
<ul class="rl" tabindex="0" aria-label="{t["revH"]}">{"".join(f'<li><blockquote lang="{g}">{e(x)}</blockquote><p><b>{e(n)}</b>{src}, {d[:4]}</p></li>' for src,(n,g,d,x) in sorted([("Google",r) for r in REVIEWS]+[(t["fonteW"],r) for r in TESTIMONI],key=lambda r:r[1][1]!=("it" if l=="it" else "es")))}</ul>
<figure class="cert"><img src="{base}assets/img/restaurant-guru-2023.webp" width="828" height="1210" alt="{t["cert"]}" loading="lazy" decoding="async"><figcaption>{t["cert"]}</figcaption></figure></div></section>
<section class="sedes"><h2 data-split>{t["sedesH"]}</h2><div class="sedes-g">{sedi_html(l,base)}</div>
{pedido(l,base)}</section>{cta(l)}
<dialog class="lbx" aria-label="{t["gal"]}"><img alt=""><p></p><button class="x" data-lb="0" aria-label="{t["cerrar"]}"></button><button class="ar pv" data-lb="-1" aria-label="{t["ant"]}"></button><button class="ar nx" data-lb="1" aria-label="{t["sig"]}"></button></dialog>'''

def carta(l,base):
    t=T[l]; i3=LI[l]
    def items(s,m):
        o=""
        for i in s["items"]:
            p=i[m]
            if p is None: continue
            al="".join(f'<abbr title="{ALLERGENS[a][i3]}">{ALLERGENS[a][i3]}</abbr>' for a in i["a"])
            d=desc(i,l,m=="t")
            hot=f'<em class="hot">{t["pica"]}</em>' if i.get("hot") else ""
            o+=f'<li class="it" data-a="{" ".join(map(str,i["a"]))}"><h3>{e(i["n"])}{hot}</h3><b>{price(p,l)}{f"<small>{t["ud"]}</small>" if i.get("u") else ""}</b>'+(f'<p>{e(d)}</p>' if d else "")+(f'<p class="al">{al}</p>' if al else "")+'</li>'
        return o
    def drinks(g): return "".join(f'<div class="dg"><h3>{n[i3]}</h3><ul>{"".join(f"<li><span>{a[i3]}</span><b>{eur(b,l)}</b></li>" for a,b in x)}</ul></div>' for n,x in g)
    def mode(m):
        pre="" if m=="p" else "t-"; secs=[s for s in MENU if any(i[m] is not None for i in s["items"])]
        chips="".join(f'<a href="#{pre}{s["id"]}">{(s.get("tt") if m=="t" and s.get("tt") else s["t"])[i3]}</a>' for s in secs)+f'<a href="#{pre}bebidas">{t["bebidas"]}</a>'
        b=f'<nav class="chips" aria-label="{t["carta"]}"><div>{chips}</div></nav>'
        for s in secs:
            tt=(s.get("tt") if m=="t" and s.get("tt") else s["t"])[i3]
            b+=f'<section class="cat" id="{pre}{s["id"]}"><div class="cat-h"><div class="img-r">{img(s["img"],tt,base,"(min-width:900px) 34vw, 100vw")}</div><h2>{tt}</h2>'+(f'<p>{t["extra"]}</p>' if s["id"]=="pizzas" else "")+f'</div><ul class="its">{items(s,m)}</ul><p class="none" hidden>{t["nada"]}</p></section>'
        b+=f'<section class="cat cat-d" id="{pre}bebidas"><div class="cat-h"><h2>{t["bebidas"]}</h2></div><div class="dgs">{drinks(DRINKS if m=="p" else DRINKS_T)}</div></section>'
        return f'<div class="mode" data-m="{m}" id="m-{m}"{" hidden" if m=="t" else ""}><p class="mn">{t["localN"] if m=="p" else t["llevarN"]}</p>{pedido(l,base,False) if m=="t" else ""}{b}</div>'
    used=sorted({a for s in MENU for i in s["items"] for a in i["a"]})
    fil="".join(f'<label><input type="checkbox" value="{a}"><span>{ALLERGENS[a][i3]}</span></label>' for a in used)
    return f'''<section class="ph-h"><h1 data-split>{t["cartaH"]}</h1>
<div class="sw" role="group" aria-label="{t["carta"]}"><button aria-pressed="true" data-mode="p">{t["local"]}</button><button aria-pressed="false" data-mode="t">{t["llevar"]}</button><i></i></div>
<details class="fil"><summary>{t["sin"]}<span data-n></span></summary><p>{t["sinP"]}</p><div class="fil-c">{fil}</div><p class="av">{t["aviso"]}</p><button type="button" class="lk" data-clear hidden>{t["limpiar"]}</button></details><p class="sr" aria-live="polite" data-live></p></section>
{mode("p")}{mode("t")}<p class="fin">{t["aviso"]}<br>{t["noext"]}</p>{cta(l)}'''

def sedes(l,base):
    t=T[l]; h={"es":base,"it":base+"it/","en":base+"en/"}[l]
    return f'''<section class="ph-h ph-s"><h1 data-split>{t["sedesH1"]}</h1></section><div class="fach"><div class="img-r">{img("fachada",t["galA"][1],base,"(min-width:900px) 58vw, 100vw",False)}</div><div class="img-r">{img("sala",t["galA"][0],base,"(min-width:900px) 40vw, 100vw",False)}</div></div>
<section class="sedes"><div class="sedes-g">{sedi_html(l,base,"h2")}</div>{pedido(l,base)}</section>{cta(l)}'''

for l in T:
    for k,p in PAGES:
        d=O/("" if l=="es" else l)/p; d.mkdir(parents=True,exist_ok=True)
        base="../"*((l!="es")+(p!=""))
        t=T[l]; ti,de={"home":(t["title"],t["desc"]),"carta":(t["cartaT"],t["cartaD"]),"sedes":(t["sedesT"],t["sedesD"])}[k]
        (d/"index.html").write_text(shell(l,k,{"home":home,"carta":carta,"sedes":sedes}[k](l,base),base,ti,de).replace(" €","\u00a0€"),encoding="utf-8")
(O/".nojekyll").write_text("")
(O/"robots.txt").write_text("User-agent: *\nAllow: /\n"+("" if DEMO else f"Sitemap: {DOMAIN}/sitemap.xml\n"))
(O/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{DOMAIN}/{'' if l=='es' else l+'/'}{p}</loc></url>" for l in T for _,p in PAGES)+"</urlset>")
print("ok",V)

t404="".join(f'<p lang="{k}">{x}</p>' for k,x in (("es","Esta página ya no está en la carta."),("it","Questa pagina non è più nel menù."),("en","This page is off the menu.")))
(O/"404.html").write_text(f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>404 · Il Ghiottone Napoletano</title><style>body{{margin:0;min-height:100vh;display:grid;place-content:center;justify-items:center;gap:14px;background:#0b0a0a;color:#fff;font:600 19px/1.4 system-ui;text-align:center;padding:24px}}svg{{width:min(80vw,460px);margin-bottom:20px}}p{{margin:0}}a{{margin-top:22px;background:#df1a22;color:#fff;padding:16px 28px;border-radius:14px;text-decoration:none}}</style></head><body>{(O/"assets/img/logo.svg").read_text()}{t404}<a href="{DOMAIN}/">Home</a></body></html>''',encoding="utf-8")
