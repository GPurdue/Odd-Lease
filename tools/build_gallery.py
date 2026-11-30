import json,re,pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1]
src=open(ROOT/'src'/'index.html').read()
js=src[src.index('<script>')+8:]
head=js[js.index('(()=>{')+6:js.index('/* ---------- Traits')]
seg1=js[js.index('/* ---------- Traits'):js.index('/* ---------- Persistence')]
seg2=js[js.index('/* ---------- Odd-flat room decorations'):js.index('/* ---------- Boot')]
gem=json.load(open(ROOT/'art'/'gemini'/'converted_set.json'))
gemjs='const GEM='+json.dumps({k:{'p':v['p'],'m':v['m']} for k,v in gem.items()})+';'
page=r'''<title>Wickery Lane Gallery</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Pixelify+Sans:wght@700&family=Fredoka:wght@500;600;700&family=Figtree:wght@400;600&display=swap">
<style>
/* Layout: one column of sections; each section is a wrap-around grid of specimen cards on a night-sky ground. Single deliberate dark theme, like the game. */
:root{--sky:#161932;--panel:#23274a;--panel-hi:#2e335d;--edge:#3b4072;--ink:#f6eddc;--muted:#b7accb;--lamp:#ffc66e;--lamp-soft:#ffe2a6;
  --display:"Fredoka","Figtree",system-ui,sans-serif;--pixel:"Pixelify Sans","Courier New",monospace;--body:"Figtree",system-ui,sans-serif;color-scheme:dark}
*{box-sizing:border-box}[hidden]{display:none!important}
body{margin:0;background:var(--sky);color:var(--ink);font-family:var(--body);font-size:14px;line-height:1.45;
  padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:18px 40px}
#sky{position:fixed;left:0;top:0;z-index:-1;pointer-events:none;image-rendering:pixelated}
.wrap{max-width:1100px;margin:0 auto;display:flex;flex-direction:column;gap:22px}
h1{font-family:var(--pixel);color:var(--lamp-soft);font-size:28px;margin:0;text-shadow:0 2px 0 #47241f}
.intro{color:var(--muted);max-width:62ch;margin:4px 0 0}
.bar{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;display:flex;flex-wrap:wrap;gap:8px;align-items:center;background:#161932ee;padding:8px 0;border-bottom:1px solid var(--edge)}
.bar button{font:600 13px var(--display);color:var(--ink);background:var(--panel);border:2px solid var(--edge);border-radius:6px;padding:6px 10px;cursor:pointer}
.bar button[aria-pressed="true"]{border-color:var(--lamp);color:var(--lamp-soft)}
.bar .lbl{font-size:12px;color:var(--muted);margin-left:6px}
.bar a{color:var(--muted);font-size:13px}
section h2{font-family:var(--display);font-weight:700;font-size:20px;margin:0 0 2px;color:var(--lamp-soft)}
section .sub{color:var(--muted);margin:0 0 10px;font-size:13px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px}
.card{background:var(--panel);border:2px solid var(--edge);border-radius:8px;padding:10px;display:flex;flex-direction:column;gap:8px;min-width:0}
.card.t2{border-color:#b4b6c4}.card.t3{border-color:#6fd96a}.card.t5{border-color:#4fa8ff}.card.t7{border-color:#bb7dff}
.card h3{font-family:var(--display);font-size:16px;margin:0;display:flex;justify-content:space-between;gap:6px;align-items:baseline}
.card h3 small{font-family:var(--body);font-weight:400;font-size:12px;color:var(--muted)}
.stage{display:flex;gap:8px;align-items:flex-end}
.room{border-radius:4px;display:grid;place-items:end center;overflow:hidden;flex:none}
.bg-lit .room{background:radial-gradient(circle at 50% 30%,#ffd994,#e79e4f 55%,#8a4a2c)}
.bg-dark .room{background:#0d0f22}
.bg-none .room{background:repeating-conic-gradient(#3a3e66 0 25%,#2c3054 0 50%) 0 0/12px 12px}
.room.big{width:144px;height:144px}
.room.mid{width:76px;height:76px}
img{image-rendering:pixelated}
.vars{display:flex;flex-wrap:wrap;gap:6px}
.var{display:flex;flex-direction:column;align-items:center;gap:2px;font-size:10.5px;color:var(--muted)}
.strip{display:flex;flex-wrap:wrap;gap:3px}
.strip .room{width:40px;height:40px}
.strip .lab{font-size:10px;color:var(--muted);width:100%}
.meta{font-size:12px;color:var(--muted)}
.tag{display:inline-block;font-size:10.5px;padding:0 5px;border-radius:3px;color:#1a1426;font-weight:600}
.wide{grid-column:1/-1}
.scene-row{display:flex;flex-wrap:wrap;gap:16px}
.mini{width:300px;max-width:100%}
.mini img{width:100%;display:block}
.bricks{height:60px;background-size:72px 36px;image-rendering:pixelated;margin:0 2.2%}
.fxroom{width:96px;height:88px;position:relative}
.fxroom{display:grid;place-items:center}.fxroom img{position:static}
#gem{grid-template-columns:repeat(auto-fill,minmax(min(100%,340px),1fr))}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.pair .var{min-width:0}
.pair .room.big{width:100%;height:auto;aspect-ratio:1}
.pair .var{font-size:10.5px}
#hidden{position:absolute;left:-9999px;top:0;width:300px}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<canvas id="sky" aria-hidden="true"></canvas>
<main class="wrap">
  <header><h1>Wickery Lane Gallery</h1>
  <p class="intro">Every graphic in The Odd Lease, drawn live by the game’s own code. Residents loop their idle animations here exactly as they do in the building, with each frame laid out underneath.</p></header>
  <div class="bar" id="bar">
    <button type="button" id="playBtn" aria-pressed="true">Playing</button>
    <span class="lbl">Background</span>
    <button type="button" data-bg="lit" aria-pressed="true">Lamplit room</button>
    <button type="button" data-bg="dark" aria-pressed="false">Dark</button>
    <button type="button" data-bg="none" aria-pressed="false">Checker</button>
    <span class="lbl">Speed</span>
    <button type="button" data-sp="170" aria-pressed="true">Game</button>
    <button type="button" data-sp="500" aria-pressed="false">Slow</button>
  </div>
  <section><h2>Residents</h2><p class="sub">Card outline shows rent tier. Under each: the 8 idle frames, the blink frame, and the variants the game uses (unhappy, fancy dress hat, unmet silhouette).</p><div class="grid" id="residents"></div></section>
  <section><h2>You and the roof cat</h2><p class="sub">The tenant in flat 1B, and the cat that wanders the ridge.</p><div class="grid" id="others"></div></section>
  <section><h2>Odd flats</h2><p class="sub">Room overlays for the five odd flat types, 4 frames each.</p><div class="grid" id="odd"></div></section>
  <section><h2>Neighbour effects</h2><p class="sub">Drawn on the side facing the neighbour who causes them. Shown here from the left or top.</p><div class="grid" id="fx"></div></section>
  <section><h2>Event effects</h2><p class="sub">Room overlays for each night’s event. Fancy dress adds hats to residents instead.</p><div class="grid" id="ev"></div></section>
  <section><h2>Building</h2><p class="sub">Roof and street, normal and during a power cut, plus the small pieces.</p><div class="grid" id="bld"></div></section>
  <section><h2>Gemini conversions</h2><p class="sub">The AI-generated set, converted on Gemini’s exact 3-pixel grid with a clean palette (static, not yet animated), next to the current sprite.</p><div class="grid" id="gem"></div></section>
</main>
<div id="hidden"><section class="scene" id="scene"><div id="stars"></div><div class="moon"></div><div id="roofWrap"></div><div id="building"><div id="grid"></div></div><div id="street"></div></section></div>
<script>
(()=>{
'''+head+seg1+seg2+gemjs+r'''
let animTick=0, playing=true, speed=170, timer;
const RES=TYPE_IDS;
const blinkOn=(t,o)=>((t+o)%8)>=6&&Math.floor((t+o*7)/8)%3===0;
function room(cls,src,attrs=''){return '<div class="room '+cls+'"><img alt="" src="'+src+'" '+attrs+'></div>';}
// Residents
$('#residents').innerHTML=RES.map((t,i)=>{
  const T=TYPES[t], r=rentOf(t);
  let strip=''; for(let f=0;f<8;f++) strip+=room('',spr(t,false,f,false));
  strip+=room('',spr(t,false,6,true));
  return '<article class="card t'+r+'"><h3>'+T.name+'<small>'+T.kind+' · pays '+r+'</small></h3>'+
   '<div class="stage">'+room('big',spr(t,false,0,false),'data-a="'+t+'" data-o="'+i*3+'"')+
   '<div class="vars"><div class="var">'+room('mid',spr(t,false,0,false),'data-a="'+t+'" data-o="'+i*3+'" data-sad="1"')+'unhappy</div>'+
   '<div class="var">'+room('mid',spr(t,false,0,false,true),'data-a="'+t+'" data-o="'+i*3+'" data-h="1"')+'fancy dress</div>'+
   '<div class="var">'+room('mid',spr(t,true))+'unmet</div></div></div>'+
   '<div class="strip"><span class="lab">Frames 1–8 · blink</span>'+strip+'</div>'+
   '<p class="meta">'+T.blurb+'</p></article>';}).join('');
// You + cat
drawScenery();
$('#others').innerHTML='<article class="card"><h3>You<small>the new tenant</small></h3><div class="stage">'+room('big',spr('you',false,0,false),'data-a="you" data-o="0"')+
  '<div class="vars"><div class="var">'+room('mid',spr('you',false,0,false,true),'data-a="you" data-o="0" data-h="1"')+'fancy dress</div></div></div>'+
  '<div class="strip"><span class="lab">Frames 1–8 · blink</span>'+[0,1,2,3,4,5,6,7].map(f=>room('',spr('you',false,f,false))).join('')+room('',spr('you',false,6,true))+'</div></article>'+
  '<article class="card"><h3>Roof cat<small>sits, flicks, walks</small></h3><div class="stage">'+room('big',catImg('sit0'),'data-cat="1"')+'</div>'+
  '<div class="strip"><span class="lab">Sit · tail flick · walk A · walk B</span>'+['sit0','sit1','walk0','walk1'].map(k=>room('',catImg(k))).join('')+'</div></article>';
// Odd flats
const ODDN={cosy:'Cosy',damp:'Damp',haunted:'Haunted',draughty:'Draughty',poky:'Poky'};
$('#odd').innerHTML=Object.keys(DECO).map(k=>'<article class="card"><h3>'+ODDN[k]+'</h3><div class="stage"><div class="room fxroom"><img alt="" data-deco="'+k+'" src="'+deco(k,0)+'"></div></div>'+
  '<div class="strip"><span class="lab">Frames 1–4</span>'+[0,1,2,3].map(f=>'<div class="room" style="width:52px;height:48px"><img alt="" style="width:52px;height:48px" src="'+deco(k,f)+'"></div>').join('')+'</div></article>').join('');
// Neighbour effects
const FXL=[['noise:L','Noise','loud neighbour'],['drizzle:L','Drizzle','Nimbus next door'],['drip:T','Drips','leaky tub above'],['dust:T','Dust','wings or pellets above'],['thud:T','Thuds','heavy footsteps above'],['smoke:B','Smoke','Ember below'],['stink:L','Stink','Mrs Grubb'],['heat:L','Heat','fire nearby'],['glare:L','Glare','a glowing neighbour'],['hearts:L','Hearts','any good effect'],['box:packing','Packing boxes','about to move out'],['box:new','New boxes','just moved in']];
$('#fx').innerHTML=FXL.map(([k,n,d])=>'<article class="card"><h3>'+n+'<small>'+d+'</small></h3><div class="stage"><div class="room fxroom"><img alt="" data-fx="'+k+'" src="'+fxImg(k,0)+'"></div></div></article>').join('');
// Event effects
const EVL=[['power','Power cut'],['cold','Cold snap'],['heat','Heatwave'],['pipe','Burst pipe'],['party','Party'],['inspect','Inspector'],['moon','Full moon']];
$('#ev').innerHTML=EVL.map(([k,n])=>'<article class="card"><h3>'+n+'</h3><div class="stage"><div class="room fxroom"><img alt="" data-fx="ev:'+k+'" src="'+fxImg('ev:'+k,0)+'"></div></div></article>').join('');
// Building
const ri=$('#roofImg'), si=$('#streetImg'), bt=$('#building').style.backgroundImage;
const bunt=document.querySelector('#building canvas.bunting');
$('#bld').innerHTML=['lit','dark'].map(m=>'<article class="card wide"><h3>'+(m==='lit'?'Normal night':'Power cut')+'</h3><div class="mini"><img alt="" src="'+ri.dataset[m]+'"><div class="bricks" style="background-image:'+bt.replace(/"/g,"'")+'"></div><img alt="" src="'+si.dataset[m]+'"></div></article>').join('')+
  '<article class="card"><h3>Moon</h3><div class="room mid" style="background:#161932;place-items:center"><img alt="" style="width:48px" src="'+document.querySelector('.moon').style.backgroundImage.slice(5,-2)+'"></div></article>'+
  '<article class="card"><h3>Bunting<small>party and fancy dress</small></h3><img alt="" style="width:100%" src="'+(bunt?bunt.toDataURL():'')+'"></article>'+
  '<article class="card"><h3>Brick tile</h3><div class="bricks" style="height:72px;margin:0;background-image:'+bt.replace(/"/g,"'")+'"></div></article>';
// Gemini
for(const k in GEM) SPR['g_'+k]={p:GEM[k].p,m:GEM[k].m,raw:true};
$('#gem').innerHTML=Object.keys(GEM).map(k=>{const t=k; const nm=TYPES[t]?TYPES[t].name:'You';
  return '<article class="card"><h3>'+nm+'</h3><div class="pair"><div class="var">'+room('big',spr(t,false,0,false),'data-a="'+t+'" data-o="0"')+'current</div><div class="var">'+room('big',spr('g_'+k))+'Gemini</div></div></article>';}).join('');
// Show every image at a whole-number multiple of its true pixel size, so no pixel is dropped or doubled
function fitImg(img){
  const box=img.parentElement, unit=img.naturalWidth>=120?4:1, art=img.naturalWidth/unit, artH=img.naturalHeight/unit;
  const tw=(box.clientWidth||art)-4, th=(box.clientHeight||artH)-4;
  const k=Math.max(1,Math.floor(Math.min(tw/art,th/artH)));
  img.style.width=(art*k)+'px'; img.style.height=(artH*k)+'px'; img.dataset.fit='1';
}
function fitAll(){document.querySelectorAll('.room img,.fxroom img').forEach(img=>{ if(img.complete&&img.naturalWidth) fitImg(img); else img.addEventListener('load',()=>fitImg(img),{once:true}); });}
fitAll(); addEventListener('resize',fitAll);
// Animation loop
function step(){
  animTick++;
  document.querySelectorAll('img[data-a]').forEach(img=>{const t=img.dataset.a,o=+img.dataset.o; let f=(animTick+o)%8; if(img.dataset.sad&&f%2) f-=1;
    img.src=spr(t,false,f,blinkOn(animTick,o),img.dataset.h==='1');});
  document.querySelectorAll('img[data-deco]').forEach(img=>img.src=deco(img.dataset.deco,(animTick>>1)%4));
  document.querySelectorAll('img[data-fx]').forEach(img=>img.src=fxImg(img.dataset.fx,animTick%4));
  document.querySelectorAll('img[data-cat]').forEach(img=>{const c=Math.floor(animTick/12)%2; img.src=catImg(c?(animTick%2?'walk0':'walk1'):(Math.floor(animTick/4)%2?'sit0':'sit1'));});
}
function run(){clearInterval(timer); if(playing) timer=setInterval(step,speed);}
$('#playBtn').addEventListener('click',e=>{playing=!playing; e.currentTarget.setAttribute('aria-pressed',playing); e.currentTarget.textContent=playing?'Playing':'Paused'; run();});
document.querySelectorAll('[data-bg]').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('[data-bg]').forEach(x=>x.setAttribute('aria-pressed',x===b)); document.body.className='bg-'+b.dataset.bg;}));
document.querySelectorAll('[data-sp]').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('[data-sp]').forEach(x=>x.setAttribute('aria-pressed',x===b)); speed=+b.dataset.sp; run();}));
document.body.className='bg-lit';
drawSky();
const reduce=(()=>{try{return matchMedia('(prefers-reduced-motion: reduce)').matches;}catch(e){return false;}})();
if(reduce){playing=false; $('#playBtn').setAttribute('aria-pressed','false'); $('#playBtn').textContent='Paused';}
run();
})();
</script>
'''
open(ROOT/'src'/'gallery.html','w').write(page)
print(len(page))
