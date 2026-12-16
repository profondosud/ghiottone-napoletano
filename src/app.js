(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],root=document.documentElement;
const C=JSON.parse($("#cfg").textContent),T=C.t,me=document.currentScript||$("script[data-base]");
const RED=matchMedia("(prefers-reduced-motion: reduce)").matches,FINE=matchMedia("(hover:hover) and (min-width:900px)").matches;

/* ---------- ora di Valencia, aperto/chiuso ---------- */
const madrid=()=>{const p=Object.fromEntries(new Intl.DateTimeFormat("en-GB",{timeZone:"Europe/Madrid",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",minute:"2-digit",hourCycle:"h23"}).formatToParts(new Date).map(x=>[x.type,x.value]));
  const iso=`${p.year}-${p.month}-${p.day}`;return{iso,min:+p.hour*60+ +p.minute,dow:new Date(iso+"T12:00Z").getUTCDay()}};
const hm=m=>String(Math.floor(m/60)%24).padStart(2,"0")+":"+String(m%60).padStart(2,"0");
const now=()=>{const n=madrid();
  $$("[data-now]").forEach(e=>{const H=C.sedi[e.dataset.now].h,h=H[n.dow],on=h.find(([a,b])=>n.min>=a&&n.min<b),next=h.find(([a])=>a>n.min)||H[(n.dow+1)%7][0];e.classList.toggle("on",!!on);e.textContent=on?`${T.abierto}, ${T.hasta} ${hm(on[1])}`:`${T.cerrado}, ${T.abre} ${hm(next[0])}`})};
now();setInterval(now,60000);

/* ---------- menu mobile ---------- */
const mm=$("#mm"),bg=$(".burger"),nav=$(".nav");
const menu=o=>{mm.classList.toggle("on",o);mm.inert=!o;nav.classList.toggle("menu",o);bg.setAttribute("aria-expanded",o);document.body.style.overflow=o?"hidden":""};
bg.onclick=()=>menu(!mm.classList.contains("on"));addEventListener("keydown",e=>{if(e.key==="Escape"&&mm.classList.contains("on")){menu(false);bg.focus()}});
$$("a",mm).forEach(a=>a.addEventListener("click",()=>menu(false)));
addEventListener("pageshow",e=>{if(e.persisted)menu(false)});

/* ---------- nav e barra in basso ---------- */
const LITE=root.classList.contains("lite"),CARTA=!!$(".sw"),bb=$(".bb"),hero=$(".hero"),cta=$(".cta");let ly=scrollY,limit=60,vw=0,ctaIn=false,tick=0;
const size=()=>{if(innerWidth===vw)return;vw=innerWidth;limit=hero?hero.offsetHeight-innerHeight*.9:60};size();addEventListener("resize",size,{passive:true});addEventListener("load",()=>{vw=0;size()});
const onS=()=>{tick=0;const y=scrollY,lock=mm.classList.contains("on");
  if(Math.abs(y-ly)>6||y<60){const up=(y>ly||(LITE&&CARTA))&&y>limit&&y>120&&!lock;nav.classList.toggle("up",up);root.classList.toggle("nav-on",!up);ly=y}
  nav.classList.toggle("solid",y>(LITE?24:limit)&&!lock);bb.classList.toggle("on",y>limit&&!ctaIn)};
new IntersectionObserver(e=>{ctaIn=e[e.length-1].isIntersecting;onS()},{rootMargin:"-45% 0px -50% 0px"}).observe(cta);
root.classList.add("nav-on");addEventListener("scroll",()=>{tick||(tick=requestAnimationFrame(onS))},{passive:true});onS();

if(hero)$$("[data-home],.logo").forEach(e=>e.addEventListener("click",v=>{if(v.metaKey||v.ctrlKey)return;v.preventDefault();menu(false);scrollTo({top:0,behavior:RED?"auto":"smooth"})}));

/* ---------- prenotazione -> WhatsApp ---------- */
const dlg=$("#book"),f=$("form",dlg),out=f.elements.pers,dia=f.elements.dia,hora=f.elements.hora;let pers=2;
const err=(k,m)=>{const e=$(`[data-e=${k}]`,f);e.hidden=!m;e.textContent=m||""};
const slots=()=>{const n=madrid(),s=C.sedi[f.elements.sede.value],dow=new Date((dia.value||n.iso)+"T12:00Z").getUTCDay(),keep=hora.value;
  const h=s.h[dow],o=[];
  for(const[a,b]of h)for(let m=a;m<=b-30;m+=15)if(dia.value!==n.iso||m>n.min+15)o.push(hm(m));
  hora.innerHTML=o.map(x=>`<option>${x}</option>`).join("");
  if(o.includes(keep))hora.value=keep;else if(o.includes("21:00"))hora.value="21:00";
  hora.disabled=!o.length;err("hora",o.length?"":T.rClosed)};
const tipo=()=>{const t=f.elements.tipo.value;$(".f-mesa",f).hidden=t!=="mesa";$(".f-ped",f).hidden=t==="mesa";$(".f-dir",f).hidden=t!=="dom";err("dir");$("[data-note]",f).textContent=t==="mesa"?T.rNota:T.rNota2};
const setP=n=>{pers=Math.min(60,Math.max(1,Math.round(n)||1));out.value=pers};
const open=n=>{menu(false);if(n)setP(n);const i=madrid().iso;dia.min=i;if(!dia.value||dia.value<i)dia.value=i;slots();dlg.showModal()};
out.addEventListener("change",()=>setP(+out.value));out.addEventListener("focus",()=>out.select());
$$("[data-book]").forEach(b=>b.addEventListener("click",()=>{if("more"in b.dataset){f.elements.tipo.value="mesa";tipo()}open(+b.dataset.book||0);if("more"in b.dataset)out.focus()}));
$$("[data-st]",f).forEach(b=>b.onclick=()=>setP(pers+ +b.dataset.st));
$("[data-close]",dlg).onclick=()=>dlg.close();dlg.addEventListener("click",e=>{if(e.target===dlg)dlg.close()});
f.addEventListener("change",e=>{if(["sede","dia"].includes(e.target.name))slots();if(e.target.name==="tipo")tipo()});
f.addEventListener("submit",e=>{e.preventDefault();setP(+out.value);const v=f.elements,t=v.tipo.value,s=C.sedi[v.sede.value],nom=v.nom.value.trim(),dir=v.dir.value.trim();
  err("nom",nom?"":T.rReq);err("dir",t==="dom"&&!dir?T.rDirReq:"");if(!hora.value){slots();return}
  if(!nom)return v.nom.focus();if(t==="dom"&&!dir)return v.dir.focus();
  const d=new Intl.DateTimeFormat("es-ES",{weekday:"long",day:"numeric",month:"long",timeZone:"UTC"}).format(new Date(dia.value+"T12:00Z")),ped=v.ped.value.trim();
  const q={mesa:`quiero reservar mesa para ${pers} ${pers===1?"persona":"personas"}`,llevar:"quiero hacer un pedido para recoger",dom:"quiero hacer un pedido a domicilio"}[t];
  const m=[`Hola, ${q} en ${s.nome}.`,`Día: ${d}`,`Hora: ${hora.value}`,t!=="mesa"&&ped?`Pedido: ${ped}`:"",t==="dom"?`Dirección: ${dir}`:"",`Nombre: ${nom}`].filter(Boolean).join("\n");
  const u=`https://wa.me/${s.tel}?text=${encodeURIComponent(m)}`;window.__wa=u;if(!window.open(u,"_blank","noopener"))0;dlg.close()});

/* ---------- carta ---------- */
if($(".sw")){
  const modes=$$(".mode"),chk=$$(".fil-c input"),clr=$("[data-clear]"),cnt=$("[data-n]"),live=$("[data-live]");
  const setM=(m,push)=>{modes.forEach(x=>x.hidden=x.dataset.m!==m);$$(".sw button").forEach(b=>b.setAttribute("aria-pressed",b.dataset.mode===m));if(push)history.replaceState(null,"",m==="t"?"?m=t":location.pathname);filt();window.ScrollTrigger&&ScrollTrigger.refresh()};
  const filt=()=>{const off=chk.filter(c=>c.checked).map(c=>c.value);let n=0;
    $$(".cat:not(.cat-d)").forEach(s=>{let k=0;$$(".it",s).forEach(i=>{const a=(i.dataset.a||"").split(" "),h=off.some(o=>a.includes(o));i.hidden=h;if(!h)k++});$(".none",s).hidden=k>0;if(!s.closest(".mode").hidden)n+=k});
    cnt.textContent=off.length||"";clr.hidden=!off.length;live.textContent=`${n} ${T.platos}`};
  $$(".sw button").forEach(b=>b.onclick=()=>setM(b.dataset.mode,true));chk.forEach(c=>c.onchange=()=>{filt();window.ScrollTrigger&&ScrollTrigger.refresh()});clr.onclick=()=>{chk.forEach(c=>c.checked=false);filt()};
  setM(new URLSearchParams(location.search).get("m")==="t"||location.hash.startsWith("#t-")?"t":"p");
  if(location.hash)requestAnimationFrame(()=>{const e=document.getElementById(location.hash.slice(1));e&&e.scrollIntoView()});
  const spy=()=>{const m=modes.find(x=>!x.hidden);let cur;$$(".cat",m).forEach(s=>{if(s.getBoundingClientRect().top<200)cur=s.id});
    $$(".chips a",m).forEach(a=>{const on=a.hash==="#"+cur;if(on&&!a.classList.contains("on")){const p=a.parentElement;p.scrollTo({left:a.offsetLeft-p.clientWidth/2+a.clientWidth/2,behavior:RED?"auto":"smooth"})}a.classList.toggle("on",on)})};
  let st=0;addEventListener("scroll",()=>{st||(st=requestAnimationFrame(()=>{st=0;spy()}))},{passive:true});spy();
}
/* ---------- galleria ---------- */
const lb=$(".lbx");if(lb){const bs=$$("[data-ph]"),im=$("img",lb);let k=0;
  const show=i=>{k=(i+bs.length)%bs.length;const s=$("img",bs[k]);im.src=s.src.replace(/-[sml]\.webp/,"-l.webp");im.alt=s.alt;$("p",lb).textContent=s.alt};
  bs.forEach((b,i)=>b.onclick=()=>{show(i);lb.showModal()});$$("[data-lb]",lb).forEach(b=>b.onclick=()=>+b.dataset.lb?show(k+ +b.dataset.lb):lb.close());
  lb.addEventListener("keydown",e=>{if(e.key==="ArrowRight")show(k+1);if(e.key==="ArrowLeft")show(k-1)});lb.addEventListener("click",e=>{if(e.target===lb)lb.close()});
  let x0;lb.addEventListener("touchstart",e=>x0=e.touches[0].clientX,{passive:true});lb.addEventListener("touchend",e=>{const d=e.changedTouches[0].clientX-x0;if(Math.abs(d)>45)show(k+(d<0?1:-1))})}
/* ---------- intro ---------- */
const sp0=$(".intro-s"),introDone=new Promise(ok=>{if(!root.classList.contains("intro")||!sp0)return ok();
  sp0.addEventListener("pointerdown",()=>sp0.classList.add("go"));sp0.addEventListener("animationstart",e=>{if(e.target===sp0)setTimeout(ok,150)});
  sp0.addEventListener("animationend",e=>{if(e.target===sp0)root.classList.remove("intro")});setTimeout(ok,4200)});
/* ---------- rail ---------- */
const rail=$(".rail");if(rail){const b=$(".bar i"),s=()=>{b.style.transform=`translateX(${rail.scrollLeft/(rail.scrollWidth-rail.clientWidth||1)*300}%)`};rail.addEventListener("scroll",s,{passive:true})}

/* ---------- animazioni ---------- */
const done=()=>root.classList.add("ready");
if(RED){introDone.then(done);return}
const fontsOk=Promise.race([document.fonts.ready,new Promise(r=>setTimeout(r,700))]);

/* Telefoni e tablet: niente librerie. Ogni comparsa parte una volta sola e usa solo transform/opacity (scheda grafica);
   lo scorrimento della hero e' in CSS (animation-timeline), quindi non passa da JavaScript. */
if(LITE){
  const words=h=>{let n=0;const go=e=>[...e.childNodes].forEach(c=>{if(c.nodeType===3&&c.textContent.trim()){const f=document.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(x=>{if(!x)return;if(!x.trim())return f.append(" ");const a=document.createElement("span"),b=document.createElement("i");a.className="w";b.textContent=x;b.style.setProperty("--i",n++);a.append(b);f.append(a)});c.replaceWith(f)}else if(c.nodeType===1)go(c)});go(h);return $$(".w>i",h)};
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting||e.boundingClientRect.top<0){e.target.classList.add("in");io.unobserve(e.target)}}),{rootMargin:"0px 0px -6% 0px"});
  const see=(e,c,d)=>{e.classList.add(c);if(d)e.style.setProperty("--d",d+"s");io.observe(e)};
  $$("[data-split]").forEach(h=>{words(h);see(h,"wt")});
  $$("[data-man],.wel,.masa h2,.masa-t p,.rev-g,.cert,.sede,.dom,.band-t>p,.band-t>a").forEach(e=>see(e,"rv"));
  $$(".img-r,.band-ph").forEach(e=>see(e,"rz"));
  [".facts li",".ver li",".gal li",".ppl button",".dish",".rl li"].forEach(q=>$$(q).forEach((e,i)=>see(e,"rv",Math.min(i%4,3)*.06)));
  const H=hero&&words($(".hero h1")),g=$(".ground"),a=(e,k,o)=>e.animate(k,{fill:"backwards",easing:"cubic-bezier(.22,1,.36,1)",...o});
  const was=root.classList.contains("intro");
  if(hero&&!was)H.forEach(w=>w.style.transform="translateY(135%)");
  Promise.all([introDone,fontsOk]).then(()=>{
    if(!hero){done();return}
    if(was||scrollY>40){done();g.remove();H.forEach(w=>w.style.transform="");return}
    const sky=$(".sky"),rg=$(".ridge");g.style.display="block";g.style.top=sky.offsetHeight-rg.clientHeight+"px";$("svg",g).style.height=rg.clientHeight+"px";done();
    H.forEach((w,i)=>{w.style.transform="";a(w,[{transform:"translateY(135%)"},{transform:"none"}],{duration:750,delay:i*45})});
    a($(".lead"),[{opacity:0,transform:"translateY(14px)"},{opacity:1,transform:"none"}],{duration:600,delay:200});
    $(".ridge .line").animate([{strokeDashoffset:1.05},{strokeDashoffset:0}],{duration:650,easing:"ease-in-out",fill:"backwards"});
    g.animate([{transform:"none"},{transform:"translateY(101%)"}],{duration:750,delay:450,easing:"cubic-bezier(.65,0,.35,1)",fill:"both"}).onfinish=()=>g.remove();
    a($(".photo img"),[{transform:"scale(1.14)"},{transform:"none"}],{duration:1100,delay:450});
    $$(".hero-b>*").forEach((b,i)=>a(b,[{opacity:0,transform:"translateY(24px)"},{opacity:1,transform:"none"}],{duration:550,delay:500+i*60}));
  });
  return}

/* Computer: GSAP */
const js=n=>new Promise(r=>{const s=document.createElement("script");s.async=false;s.src=me.dataset.base+"assets/js/"+n+".min.js";s.onload=s.onerror=r;document.head.append(s)});
const libs=Promise.all(["gsap","ScrollTrigger","SplitText"].map(js));
const start=()=>{
if(!window.gsap||!window.SplitText){done();return}
gsap.registerPlugin(ScrollTrigger,SplitText);ScrollTrigger.config({ignoreMobileResize:true});
if(FINE){const s=document.createElement("script");s.src=me.dataset.base+"assets/js/lenis.min.js";s.onload=()=>{const l=new Lenis({lerp:.11,anchors:true,prevent:n=>!!n.closest?.("dialog")});l.on("scroll",ScrollTrigger.update);gsap.ticker.add(t=>l.raf(t*1e3));gsap.ticker.lagSmoothing(0);dlg.addEventListener("close",()=>l.start())};document.head.append(s)}
  if(hero){
    const g=$(".ground"),sky=$(".sky"),ridge=$(".ridge"),line=$(".ridge .line"),fast=sessionStorage.getItem("g")?1.7:1.15;try{sessionStorage.setItem("g",1)}catch{}
    const lay=()=>{const t=sky.offsetHeight-ridge.clientHeight;g.style.top=t+"px";$("svg",g).style.height=ridge.clientHeight+"px"};lay();
    const sp=SplitText.create(".hero h1 span",{type:"words",mask:"words",wordsClass:"spw"});
    gsap.set(g,{display:"block"});gsap.set(line,{strokeDashoffset:1.05});gsap.set(".hero-b",{visibility:"visible"});done();
    gsap.timeline({defaults:{ease:"expo.out"},onComplete:()=>{g.remove()}})
      .from(sp.words,{yPercent:135,duration:1,stagger:.06},0)
      .from(".lead",{opacity:0,y:18,duration:.8},.35)
      .to(line,{strokeDashoffset:0,duration:1.25,ease:"power2.inOut"},.15)
      .to(g,{yPercent:101,duration:1.15,ease:"power3.inOut"},1.05)
      .from(".photo img",{scale:1.22,y:50,duration:1.6},1.1)
      .from(".hero-b>*",{y:40,opacity:0,duration:.8,stagger:.08},1.35).timeScale(fast);
    gsap.timeline({defaults:{ease:"none"},scrollTrigger:{trigger:hero,start:"top top",end:"bottom bottom",scrub:true,invalidateOnRefresh:true}})
      .to(sky,{y:()=>-sky.offsetHeight-20,duration:.8},0)
      .to(".photo",{y:()=>FINE?0:-innerHeight*.12,scale:FINE?1.08:1.34,duration:1},0);
  }else done();
  $$("[data-split]").forEach(h=>SplitText.create(h,{type:"lines,words",mask:"lines",linesClass:"spl",autoSplit:true,onSplit:s=>gsap.from(s.words,{yPercent:135,duration:1.1,ease:"expo.out",stagger:.05,scrollTrigger:{trigger:h,start:"top 90%",once:true}})}));
  $$("[data-man]").forEach(p=>{const s=SplitText.create(p,{type:"words"});gsap.fromTo(s.words,{opacity:.2},{opacity:1,stagger:.1,ease:"none",scrollTrigger:{trigger:p,start:"top 78%",end:"bottom 55%",scrub:true}})});
  $$(".img-r").forEach(b=>{const i=$("img",b);gsap.fromTo(b,{clipPath:"inset(0 0 100% 0)"},{clipPath:"inset(0 0 0% 0)",duration:1.3,ease:"expo.out",scrollTrigger:{trigger:b,start:"top 88%",once:true}});gsap.from(i,{scale:1.16,duration:1.6,ease:"expo.out",scrollTrigger:{trigger:b,start:"top 88%",once:true}})});
  $$("[data-count]").forEach(e=>{const o={v:0};gsap.to(o,{v:+e.dataset.count,duration:1.8,ease:"power2.out",onUpdate:()=>e.textContent=Math.round(o.v),scrollTrigger:{trigger:e,start:"top 88%",once:true}})});
  const up=(s,t,x={})=>gsap.utils.toArray(s).length&&gsap.from(s,{y:46,opacity:0,duration:1,ease:"expo.out",stagger:.09,scrollTrigger:{trigger:t||s,start:"top 88%",once:true},...x});
  up(".facts li",".facts");up(".dish",".rail",{y:0,x:90});up(".ver li",".ver ol");up(".rl li",".rl");up(".gal li",".gal ul",{scale:.94,y:60});$(".cert")&&gsap.from(".cert img",{rotate:9,y:120,opacity:0,duration:1.2,ease:"expo.out",scrollTrigger:{trigger:".cert",start:"top 92%",once:true}});up(".ppl button",".ppl",{scale:.7});$$(".sede").forEach(s=>up([s],s));
  if($(".band-ph img"))gsap.fromTo(".band-ph img",{scale:1.14},{scale:1,ease:"none",scrollTrigger:{trigger:".band",start:"top bottom",end:"top top",scrub:true}});
  $$(".cta .edge,.rev .edge").forEach(e=>gsap.from(e,{yPercent:28,ease:"none",scrollTrigger:{trigger:e,start:"top bottom",end:"top 35%",scrub:true}}));
  if(FINE)$$(".btn,.ppl button").forEach(b=>{const x=gsap.quickTo(b,"x",{duration:.5,ease:"power3"}),y=gsap.quickTo(b,"y",{duration:.5,ease:"power3"});b.addEventListener("pointermove",e=>{const r=b.getBoundingClientRect();x((e.clientX-r.left-r.width/2)*.18);y((e.clientY-r.top-r.height/2)*.25)});b.addEventListener("pointerleave",()=>{x(0);y(0)})});
};
Promise.all([introDone,libs,fontsOk]).then(start);
})();
