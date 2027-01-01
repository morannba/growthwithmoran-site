/* growthwithmoran v2: terrain engine + scroll motion. No libraries. */
/* Runs after the first paint, so the headline never waits for the contour maths. */
const __gwm=()=>{
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
const C = {deep:'#0d2a21', mist:'169,194,180', coral:'255,91,61', paper:'247,248,243', ink:'13,42,33'};
const RTL=document.dir==='rtl';
const label=(x,t,X,Y)=>{x.save();x.translate(X,Y);if(RTL)x.scale(-1,1);x.textAlign=RTL?'right':'left';x.fillText(t,RTL?-14:14,4);x.restore()};
const sm = (a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)};

/* ---------- terrain: a height field and its contour lines (marching squares) ---------- */
function makeField(hills, wob=1){
  return (x,y)=>{
    let v=0;
    for(const [cx,cy,s,a] of hills) v+=a*Math.exp(-((x-cx)**2+(y-cy)**2)/(2*s*s));
    v+=wob*(0.05*Math.sin(x*8.3+y*2.9)*Math.cos(y*6.7-x*2.1)+0.025*Math.sin(x*21+1.3)*Math.sin(y*17+.4));
    return v;
  };
}
function contours(field, w, h, levels, cell=7){
  const cols=Math.ceil(w/cell)+1, rows=Math.ceil(h/cell)+1, g=new Float32Array(cols*rows);
  for(let j=0;j<rows;j++)for(let i=0;i<cols;i++)g[j*cols+i]=field(i*cell/w, j*cell/h);
  const T={1:[[3,2]],2:[[2,1]],3:[[3,1]],4:[[0,1]],5:[[3,0],[2,1]],6:[[0,2]],7:[[3,0]],8:[[3,0]],9:[[0,2]],10:[[3,2],[0,1]],11:[[0,1]],12:[[3,1]],13:[[2,1]],14:[[3,2]]};
  return levels.map(t=>{
    const seg=[];
    for(let j=0;j<rows-1;j++)for(let i=0;i<cols-1;i++){
      const a=g[j*cols+i],b=g[j*cols+i+1],c=g[(j+1)*cols+i+1],d=g[(j+1)*cols+i];
      const k=(a>t)*8+(b>t)*4+(c>t)*2+(d>t);
      if(!k||k===15)continue;
      const e=n=>n===0?[i+(t-a)/(b-a),j]:n===1?[i+1,j+(t-b)/(c-b)]:n===2?[i+(t-d)/(c-d),j+1]:[i,j+(t-a)/(d-a)];
      for(const [p,q] of T[k]){const P=e(p),Q=e(q);seg.push(P[0]*cell,P[1]*cell,Q[0]*cell,Q[1]*cell)}
    }
    return {t,seg:new Float32Array(seg)};
  });
}
function strokeSeg(ctx, s){ctx.beginPath();for(let i=0;i<s.length;i+=4){ctx.moveTo(s[i],s[i+1]);ctx.lineTo(s[i+2],s[i+3])}ctx.stroke()}
function fit(cv){const r=cv.getBoundingClientRect(),d=Math.min(2,devicePixelRatio||1);cv.width=Math.round(r.width*d);cv.height=Math.round(r.height*d);const x=cv.getContext('2d');x.setTransform(d,0,0,d,0,0);return {x,w:r.width,h:r.height}}
const LEVELS=Array.from({length:16},(_,i)=>0.06+i*0.062);

/* ---------- hero: layered contours with depth parallax (scroll + pointer) ---------- */
const hero=document.querySelector('[data-terrain=hero]');
if(hero){
  const field=makeField([[.74,.42,.17,.95],[.9,.85,.12,.5],[.42,.18,.14,.42],[.2,.75,.2,.3],[.58,.72,.09,.35]]);
  let S, mx=0,my=0,tx=0,ty=0;
  const build=()=>{S=fit(hero);S.lv=contours(field,S.w*1.1,S.h*1.15,LEVELS,S.w<700?6:8)};
  const draw=()=>{
    const {x,w,h,lv}=S, y0=scrollY; tx+=(mx-tx)*.06; ty+=(my-ty)*.06;
    x.clearRect(0,0,w,h);
    lv.forEach((L,i)=>{
      const depth=i/lv.length;
      x.save();
      x.translate(-w*.05 - tx*depth*28, -h*.07 - y0*(.08+depth*.42) - ty*depth*20);
      const top=i>=lv.length-3;
      x.strokeStyle=top?`rgba(${C.coral},${.55+depth*.4})`:`rgba(${C.mist},${.1+depth*.28})`;
      x.lineWidth=top?1.4:(i%4===0?1.2:.7);
      strokeSeg(x,L.seg); x.restore();
    });
    if(!RM)requestAnimationFrame(draw);
  };
  build(); draw();
  addEventListener('resize',()=>{build();if(RM)draw()});
  addEventListener('pointermove',e=>{mx=e.clientX/innerWidth-.5;my=e.clientY/innerHeight-.5},{passive:true});
}

/* ---------- route: signals -> contours -> a marked point -> a drawn route ---------- */
const route=document.querySelector('[data-terrain=route]');
if(route){
  const sec=route.closest('.route'), lbl=JSON.parse(route.dataset.labels||'[]'), meter=[...sec.querySelectorAll('.meter b')];
  const field=makeField([[.68,.4,.13,1],[.3,.66,.17,.55],[.86,.78,.1,.35],[.45,.2,.1,.3]],.7);
  let S,dots,peak,path;
  const build=()=>{
    S=fit(route); const {w,h}=S, mob=w<720;
    S.lv=contours(field,w,h,LEVELS,mob?6:8);
    let r=7; dots=[];
    const n=mob?260:520;
    for(let k=0;k<n;k++){r=(r*9301+49297)%233280;const u=r/233280;r=(r*9301+49297)%233280;const v=r/233280;r=(r*9301+49297)%233280;
      const fx=u, fy=v, e=field(fx,fy);dots.push({x:fx*w,y:fy*h,e,sx:(r/233280)*w,sy:-40-(u*v*h)})}
    peak={x:.68*w,y:.4*h-(mob?h*.12:0)};
    if(mob)peak.y=.4*h;
    const p0={x:w*.04,y:h*.96};
    path=[p0,{x:w*.22,y:h*.8},{x:w*.34,y:h*.86},{x:w*.48,y:h*.66},{x:w*.56,y:h*.58},{x:peak.x-w*.03,y:peak.y+h*.08},peak];
  };
  const pt=(t)=>{ // point along the polyline
    const L=[];let tot=0;for(let i=1;i<path.length;i++){const d=Math.hypot(path[i].x-path[i-1].x,path[i].y-path[i-1].y);L.push(d);tot+=d}
    let d=t*tot;for(let i=0;i<L.length;i++){if(d<=L[i]){const f=d/L[i];return {x:path[i].x+(path[i+1].x-path[i].x)*f,y:path[i].y+(path[i+1].y-path[i].y)*f,i}}d-=L[i]}
    return {...path[path.length-1],i:L.length-1};
  };
  let last=-1;
  const draw=()=>{
    const r=sec.getBoundingClientRect(), span=r.height-innerHeight;
    const p=RM?1:Math.min(1,Math.max(0,-r.top/span));
    if(Math.abs(p-last)<.0005){requestAnimationFrame(draw);return}
    last=p;
    const {x,w,h,lv}=S;
    x.fillStyle=C.deep;x.fillRect(0,0,w,h);
    // phase 1: signals land
    const a1=sm(.0,.2,p), dim=1-sm(.42,.6,p)*.75, land=sm(.04,.3,p);
    for(const d of dots){
      const X=d.sx+(d.x-d.sx)*land, Y=d.sy+(d.y-d.sy)*land, s=1+d.e*3.2;
      x.fillStyle=d.e>.78&&p>.3?`rgba(${C.coral},${a1*dim})`:`rgba(${C.mist},${a1*dim*(.35+d.e*.6)})`;
      x.fillRect(X-s/2,Y-s/2,s,s);
    }
    // phase 2: the ground appears, level by level
    lv.forEach((L,i)=>{
      const a=sm(.28+i*.012,.4+i*.012,p); if(a<=0)return;
      const top=i>=lv.length-3;
      x.strokeStyle=top?`rgba(${C.coral},${a*sm(.45,.55,p)*.95 + a*.2})`:`rgba(${C.mist},${a*(.16+i/lv.length*.3)})`;
      x.lineWidth=i%4===0?1.2:.7; strokeSeg(x,L.seg);
    });
    // phase 3: a decision marks one point
    const pin=sm(.52,.62,p);
    if(pin>0){
      const py=peak.y-(1-pin)*120;
      x.globalAlpha=pin;
      x.strokeStyle=`rgba(${C.coral},.5)`;x.lineWidth=1;
      for(let k=1;k<=3;k++){const rr=(k*16+((p*900)%16))*pin;x.beginPath();x.arc(peak.x,peak.y,rr,0,7);x.stroke()}
      x.fillStyle=`rgb(${C.coral})`;x.beginPath();x.moveTo(peak.x,py);x.lineTo(peak.x-9,py-16);x.arc(peak.x,py-22,10,Math.PI*.82,Math.PI*.18);x.closePath();x.fill();
      x.fillStyle=C.deep;x.beginPath();x.arc(peak.x,py-22,3.6,0,7);x.fill();
      x.globalAlpha=1;
    }
    // phase 4: the route is drawn toward it, with stops on the way
    const rp=sm(.68,.96,p);
    if(rp>0){
      const end=pt(rp);
      x.strokeStyle=`rgb(${C.paper})`;x.lineWidth=2.2;x.setLineDash([2,7]);x.lineCap='round';
      x.beginPath();x.moveTo(path[0].x,path[0].y);for(let i=1;i<=end.i;i++)x.lineTo(path[i].x,path[i].y);x.lineTo(end.x,end.y);x.stroke();x.setLineDash([]);
      [1,3,5].forEach((k,n)=>{if(end.i>=k){const q=path[k];x.fillStyle=`rgb(${C.paper})`;x.fillRect(q.x-5,q.y-5,10,10);
        if(lbl[n]){x.font='500 14px "IBM Plex Sans","IBM Plex Sans Hebrew",sans-serif';x.fillStyle=`rgba(${C.paper},.9)`;label(x,lbl[n],q.x,q.y+1)}}});
    }
    meter.forEach((b,i)=>b.classList.toggle('on',p>=[0,.45,.66][i]&&p<([.45,.66,2][i])));
    requestAnimationFrame(draw);
  };
  build(); requestAnimationFrame(draw);
  addEventListener('resize',()=>{build();last=-1});
}

/* ---------- small contour glyphs, one terrain per instrument ---------- */
document.querySelectorAll('canvas[data-glyph]').forEach((cv,n)=>{
  const S=fit(cv), k=+cv.dataset.glyph;
  const f=makeField([[.3+((k*37)%40)/100,.35+((k*53)%40)/100,.18+(k%3)*.05,1],[.7-((k*29)%30)/100,.7-((k*13)%30)/100,.14,.6]],.5);
  const lv=contours(f,S.w,S.h,[.12,.26,.4,.54,.68,.82],2);
  lv.forEach((L,i)=>{S.x.strokeStyle=i>=5?`rgb(${C.coral})`:`rgba(${C.ink},${.3+i*.1})`;S.x.lineWidth=i>=5?1.4:.8;strokeSeg(S.x,L.seg)});
});

/* ---------- closing: calm terrain with slow drift ---------- */
const cl=document.querySelector('[data-terrain=close]');
if(cl){
  const field=makeField([[.2,.55,.2,.9],[.55,1,.2,.6],[.95,.25,.15,.5]],.8);
  let S;
  const build=()=>{S=fit(cl);S.lv=contours(field,S.w,S.h*1.3,LEVELS,9)};
  const draw=()=>{
    const r=cl.getBoundingClientRect(); const {x,w,h,lv}=S;
    if(r.bottom>0&&r.top<innerHeight){
      x.clearRect(0,0,w,h);
      lv.forEach((L,i)=>{x.save();x.translate(0,-h*.15+r.top*(.05+i/lv.length*.25));x.strokeStyle=`rgba(${C.mist},${.06+i/lv.length*.2})`;x.lineWidth=.8;strokeSeg(x,L.seg);x.restore()});
    }
    if(!RM)requestAnimationFrame(draw);
  };
  build();draw();addEventListener('resize',()=>{build();if(RM)draw()});
}


/* ---------- page-hero figure: a survey sheet with marked points, drifting in depth ---------- */
document.querySelectorAll('canvas[data-terrain=figure]').forEach(cv=>{
  const seed=+(cv.dataset.seed||3), lbl=JSON.parse(cv.dataset.labels||'[]'), dark=!!cv.closest('.dark');
  const H=[[.55,.45,.16,1],[.25+seed%3*.1,.7,.13,.55],[.85,.2+seed%4*.1,.12,.5],[.4,.32,.1,.35]];
  const field=makeField(H,.8); let S;
  const marks=H.slice(0,lbl.length).map(h=>({x:h[0],y:h[1]}));
  const build=()=>{S=fit(cv);S.lv=contours(field,S.w,S.h*1.2,LEVELS,S.w<600?6:8)};
  const draw=()=>{
    const r=cv.getBoundingClientRect(),{x,w,h,lv}=S;
    if(r.bottom>0&&r.top<innerHeight){
      x.clearRect(0,0,w,h); const sc=-r.top;
      lv.forEach((L,i)=>{const d=i/lv.length;x.save();x.translate(0,-h*.1+sc*(.04+d*.3));
        const top=i>=lv.length-2;x.strokeStyle=top?`rgba(${C.coral},.9)`:dark?`rgba(${C.mist},${.1+d*.3})`:`rgba(${C.ink},${.08+d*.3})`;x.lineWidth=top?1.4:.8;strokeSeg(x,L.seg);x.restore()});
      marks.forEach((m,i)=>{const X=m.x*w, Y=m.y*h*1.2-h*.1+sc*.34;
        x.fillStyle=i?(dark?`rgb(${C.paper})`:`rgb(${C.ink})`):`rgb(${C.coral})`;x.fillRect(X-4,Y-4,8,8);
        x.font='500 13px "IBM Plex Sans","IBM Plex Sans Hebrew",sans-serif';label(x,lbl[i],X,Y)});
    }
    if(!RM)requestAnimationFrame(draw);
  };
  build();draw();addEventListener('resize',()=>{build();if(RM)draw()});
});

/* ---------- panels inside map sheets: each layer its own ground ---------- */
document.querySelectorAll('canvas[data-panel]').forEach(cv=>{
  const k=+cv.dataset.panel, S=fit(cv);
  const f=makeField([[.7-k*.12,.35+k*.08,.16,1],[.25+k*.15,.6,.12,.6],[.85,.85-k*.1,.1,.5]],.9);
  contours(f,S.w,S.h,LEVELS,8).forEach((L,i)=>{S.x.strokeStyle=i>=14?`rgba(${C.coral},.8)`:`rgba(${C.mist},${.06+i*.016})`;S.x.lineWidth=.8;strokeSeg(S.x,L.seg)});
  let r=11+k;for(let n=0;n<(k===0?160:k===3?14:40);n++){r=(r*9301+49297)%233280;const u=r/233280;r=(r*9301+49297)%233280;const v=r/233280;
    const X=u*S.w,Y=v*S.h*.6;S.x.fillStyle=f(u,v*.6)>.6?`rgb(${C.coral})`:`rgba(${C.mist},.7)`;
    if(k===3){S.x.strokeStyle=`rgba(${C.paper},.7)`;S.x.beginPath();S.x.arc(X,Y,6+u*10,0,7);S.x.stroke()}
    else if(k===2){S.x.fillRect(X,Y,24+u*60,1.5)}
    else if(k===1){S.x.fillRect(X-4,Y-4,8,8)}
    else S.x.fillRect(X-1.5,Y-1.5,3,3)}
});

/* ---------- map sheets slide in and stack as you scroll ---------- */
document.querySelectorAll('.layers').forEach(sec=>{
  const sh=[...sec.querySelectorAll('.sheet')], n=sh.length;
  const go=()=>{const r=sec.getBoundingClientRect(),p=RM?1:Math.min(1,Math.max(0,-r.top/(r.height-innerHeight)));
    sh.forEach((s,i)=>{const t=i===0?1:sm((i-1)/(n-1)*.9,(i-.15)/(n-1)*.9,p);const under=n-1-i;const depth=Math.max(0,Math.min(n-1,(p*(n-1)/.9))-i);
      s.style.transform=`translate(${(1-t)*0}px,${(1-t)*110}%) scale(${1-Math.max(0,depth)*.04}) translateY(${-Math.max(0,depth)*22}px)`;s.style.opacity=i===0?1:Math.min(1,t*1.4);s.style.zIndex=i});};
  addEventListener('scroll',go,{passive:true});go();
});

/* ---------- simple parallax: data-par (vertical) and data-parx (horizontal) ---------- */
const par=[...document.querySelectorAll('[data-par],[data-parx]')];
if(par.length&&!RM){
  const go=()=>par.forEach(el=>{const r=el.parentElement.getBoundingClientRect();const c=(r.top+r.height/2-innerHeight/2);
    const y=el.dataset.par?c*-(+el.dataset.par):0, x=el.dataset.parx?c*(+el.dataset.parx)*(document.dir==='rtl'?-1:1):0, rot=el.dataset.rot?` rotate(${(+el.dataset.rot)+c*.004}deg)`:'';
    el.style.transform=`translate(${x}px,${y}px)${rot}`});
  addEventListener('scroll',go,{passive:true});go();
}

/* ---------- statement: words light up as you read down ---------- */
document.querySelectorAll('[data-read]').forEach(el=>{
  const hot=(el.dataset.hot||'').split('|');
  el.innerHTML=el.textContent.trim().split(/\s+/).map(w=>`<span class="w${hot.some(h=>h&&w.replace(/[.,:]/g,'')===h)?' hot':''}">${w}</span>`).join(' ');
  const ws=[...el.children];
  const go=()=>{const r=el.getBoundingClientRect();const p=RM?1:Math.min(1,Math.max(0,(innerHeight*.85-r.top)/(r.height+innerHeight*.35)));const n=Math.round(p*ws.length);ws.forEach((w,i)=>w.classList.toggle('lit',i<n))};
  addEventListener('scroll',go,{passive:true});go();
});

/* ---------- rows of names slide against each other ---------- */
const rows=[...document.querySelectorAll('.row')];
if(rows.length&&!RM){
  const go=()=>rows.forEach((r,i)=>{const b=r.parentElement.getBoundingClientRect();const p=(innerHeight-b.top)/(innerHeight+b.height);const dir=(i%2?1:-1)*(document.dir==='rtl'?-1:1);r.style.transform=`translateX(${(dir*(p*28)-(i%2?28:0))}%)`});
  addEventListener('scroll',go,{passive:true});go();
}

/* ---------- reveals, header state, menu ---------- */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -12% 0px'});
document.querySelectorAll('.rv').forEach(el=>io.observe(el));
const hdr=document.querySelector('.hdr'); let ly=0;
const darks=[...document.querySelectorAll('.dark,.coral')];
const hdrState=()=>{
  const y=scrollY, overDark=darks.some(d=>{const r=d.getBoundingClientRect();return r.top<=40&&r.bottom>40});
  hdr.classList.toggle('on-dark',overDark); hdr.classList.toggle('solid',!overDark&&y>20);
  hdr.classList.toggle('hide',y>ly&&y>400&&!document.body.classList.contains('menu')); ly=y;
};
addEventListener('scroll',hdrState,{passive:true});hdrState();
document.querySelector('.burger')?.addEventListener('click',e=>{const o=document.body.classList.toggle('menu');e.currentTarget.setAttribute('aria-expanded',o)});

/* ---------- contact form (Web3Forms) ---------- */
/* remember the first landing URL's utm_* for the session, so a lead that browses before writing keeps its source */
let src='';try{if(/utm_/.test(location.search)&&!sessionStorage.getItem('gwm_src'))sessionStorage.setItem('gwm_src',location.search.slice(1));src=sessionStorage.getItem('gwm_src')||''}catch(x){src=location.search.slice(1)}
document.querySelectorAll('form.f').forEach(f=>f.addEventListener('submit',async e=>{
  e.preventDefault(); const m=f.querySelector('.msg'), d=Object.fromEntries(new FormData(f));
  m.textContent=f.dataset.sending;
  try{
    const r=await fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify({access_key:f.dataset.key,subject:(/utm_source=linkedin/i.test(src)?'[LinkedIn lead] ':'')+'growthwithmoran.com: '+(d.company||d.name||''),from_name:'growthwithmoran.com',replyto:d.email,...d,page:location.pathname+location.search,source:src})});
    if(!r.ok)throw 0; m.textContent=f.dataset.ok; f.reset();
    try{gtag('event','generate_lead',{form:'contact'})}catch(x){}
    try{const li=document.body.dataset.liConv;if(li&&window.lintrk)lintrk('track',{conversion_id:+li})}catch(x){}
  }catch(x){m.textContent=f.dataset.err}
}));
};
requestAnimationFrame(()=>setTimeout(__gwm,0));
