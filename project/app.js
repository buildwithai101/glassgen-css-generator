// GlassGen — live glassmorphism CSS generator. No libraries. tick(dt) advances animation deterministically (used by the video renderer).
const $=id=>document.getElementById(id);
const PRE={aurora:{bg:'linear-gradient(135deg,#312e81,#0ea5e9)',c:['#22d3ee','#a78bfa','#34d399']},
 sunset:{bg:'linear-gradient(135deg,#7f1d1d,#f97316)',c:['#fb7185','#fbbf24','#f472b6']},
 ocean:{bg:'linear-gradient(135deg,#064e3b,#2563eb)',c:['#2dd4bf','#60a5fa','#a3e635']}};
const S={blur:16,op:18,rad:24,bd:35,preset:'aurora',t:0,toast:0,copyGlow:0};
function css(){return `background: rgba(255,255,255,${(S.op/100).toFixed(2)});
backdrop-filter: blur(${S.blur}px) saturate(140%);
border: 1px solid rgba(255,255,255,${(S.bd/100).toFixed(2)});
border-radius: ${S.rad}px;
box-shadow: 0 8px 32px rgba(0,0,0,.25);`}
function colorize(txt){return txt.split('\n').map(l=>{const i=l.indexOf(':');return `<span class="p">${l.slice(0,i)}</span>:${l.slice(i+1).replace(/(rgba?\([^)]*\)|\d+px|\d+\.\d+|blur|saturate)/g,'<span class="v">$1</span>')}`}).join('\n')}
function apply(){const r=document.documentElement.style;
 r.setProperty('--blur',S.blur+'px');r.setProperty('--op',S.op/100);r.setProperty('--rad',S.rad+'px');r.setProperty('--bd',S.bd/100);r.setProperty('--bg',PRE[S.preset].bg);
 $('v-blur').textContent=S.blur+'px';$('v-op').textContent=S.op+'%';$('v-rad').textContent=S.rad+'px';$('v-bd').textContent=S.bd+'%';
 ['blur','op','rad','bd'].forEach(k=>$(k).value=S[k]);
 document.querySelectorAll('#presets button').forEach(b=>b.classList.toggle('on',b.dataset.p===S.preset));
 PRE[S.preset].c.forEach((c,i)=>$('o'+(i+1)).style.background=`radial-gradient(circle at 35% 35%,${c},transparent 70%)`);
 $('code').innerHTML=colorize(css());}
function set(k,v){S[k]=+v;apply()}function setPreset(p){S.preset=p;apply()}
function copy(){try{navigator.clipboard&&navigator.clipboard.writeText(css()).catch(()=>{})}catch(e){}S.toast=1.6}
function tick(dt){S.t+=dt;
 const t=S.t,w=2*Math.PI/30;[['o1',3,2,40,-10],['o2',2,3,150,80],['o3',4,2,210,10]].forEach(([id,sx,sy,x0,y0],i)=>{ // periodic (30 s) so the reel loops seamlessly
  $(id).style.transform=`translate(${x0+Math.sin(t*w*sx+i*2)*70}px,${y0+Math.cos(t*w*sy+i)*50}px)`});
 if(S.toast>0){S.toast=Math.max(0,S.toast-dt);const u=S.toast;$('toast').style.opacity=Math.min(1,u*4,(1.6-u)*8);$('toast').style.transform=`translateX(-50%) translateY(${(1-Math.min(1,(1.6-u)*8))*14}px)`}else $('toast').style.opacity=0;
 $('copy').style.transform=`scale(${S.toast>1.2?.96:1})`}
['blur','op','rad','bd'].forEach(k=>$(k).oninput=e=>set(k,e.target.value));
document.querySelectorAll('#presets button').forEach(b=>b.onclick=()=>setPreset(b.dataset.p));
$('copy').onclick=copy;
apply();tick(0);
let last=performance.now();(function loop(n){if(!window.__manual){tick(Math.min(.05,(n-last)/1000))}last=n;requestAnimationFrame(loop)})(last);
window.GG={set,setPreset,copy,tick,S,manual:()=>window.__manual=true};
