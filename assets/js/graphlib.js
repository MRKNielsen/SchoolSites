/* ============================================================
   graphlib.js - SVG graph helpers for the Year 11 Methods decks that draw
   coordinate-plane figures (year11-methods/chapter-2, chapter-3).

   Load straight before the deck's own <script> (classic script, not
   deferred). Do not load it together with probgfx.js - both define Graph.

     Graph(svgId, opts)   axes + grid, then .curve .line .hline .vline .seg
                          .arrow .point .opoint .label .angle .poly .area
     G(svgId, listId, axesOpts, layers)   declarative builder; a layer with
                          s:N appears once N steps of list #listId are shown
     stageSync(listId, [[element, minSteps], ...])
     piece, rightAngle, explore, setText, setHTML, el, fmt, palette consts

   Colours are token references (var(--accent) ...); el() moves any
   var()/color-mix() fill, stroke, stop-color or font-family into the
   element's style, because a presentation attribute can't hold one. No hex
   literals in the decks that use it. Steps are followed through
   data-shown, which deck.js keeps on every .steps list.
   ============================================================ */
const PI=Math.PI, NS='http://www.w3.org/2000/svg';
const STYLE_PROPS={fill:1,stroke:1,'stop-color':1,'font-family':1};
function themed(v){return typeof v==='string'&&(v.indexOf('var(')===0||v.indexOf('color-mix(')===0);}
function el(n,a,p){const e=document.createElementNS(NS,n);let st='';for(const k in a){if(STYLE_PROPS[k]&&themed(a[k]))st+=k+':'+a[k]+';';else e.setAttribute(k,a[k]);}if(st)e.setAttribute('style',(e.getAttribute('style')||'')+st);if(p)p.appendChild(e);return e;}
function fmt(v,dp){const k=Math.pow(10,dp==null?2:dp);const r=Math.round(v*k)/k;let s=String(r);if(s==='-0')s='0';return s.replace('-','−');}
const BLUE='var(--accent)',RED='var(--neg)',AMBER='var(--accent-warm)',GREY='var(--c-slate-300)',INK='var(--ink)',PURP='var(--cas)',GREEN='var(--pos)',MUTED='var(--muted)',PAPER='var(--card)';
const SANS="'Source Sans 3',sans-serif", SERIF="'STIX Two Text',Georgia,serif";
let uid=0;
class Graph{
  constructor(svgId,opts={}){
    this.svg=document.getElementById(svgId);
    const vb=this.svg.getAttribute('viewBox').split(' ').map(Number);
    this.W=vb[2];this.H=vb[3];
    this.xMin=opts.xMin??-3;this.xMax=opts.xMax??3;
    this.yMin=opts.yMin??-3;this.yMax=opts.yMax??3;
    this.padL=opts.padL??34;this.padR=opts.padR??14;this.padT=opts.padT??12;this.padB=opts.padB??26;
    this.xTicks=opts.xTicks||null;
    this.id='clip'+(++uid);
    this.defs=el('defs',{},this.svg);
    const clip=el('clipPath',{id:this.id},this.defs);
    el('rect',{x:this.padL,y:this.padT,width:this.W-this.padL-this.padR,height:this.H-this.padT-this.padB},clip);
    this.gGrid=el('g',{},this.svg);
    this.gFill=el('g',{'clip-path':'url(#'+this.id+')'},this.svg);
    this.gCurves=el('g',{'clip-path':'url(#'+this.id+')'},this.svg);
    this.gMarks=el('g',{},this.svg);
    this.drawGrid(opts);
  }
  X(x){return this.padL+(x-this.xMin)/(this.xMax-this.xMin)*(this.W-this.padL-this.padR);}
  Y(y){return this.H-this.padB-(y-this.yMin)/(this.yMax-this.yMin)*(this.H-this.padT-this.padB);}
  drawGrid(opts={}){
    const cGrid='var(--line)', cMajor='color-mix(in srgb, var(--ink) 20%, var(--card))', cInk=INK, cMuted=MUTED;
    const tick=(x,y,anchor,txt)=>{el('text',{x:x,y:y,'text-anchor':anchor,'font-size':13.5,fill:cMuted,'font-family':SANS},this.gGrid).textContent=txt;};
    const num=v=>String(Math.round(v*100)/100).replace('-','−');
    if(!opts.noGrid){
      if(this.xTicks){
        this.xTicks.forEach(([x,lab])=>{
          el('line',{x1:this.X(x),y1:this.padT,x2:this.X(x),y2:this.H-this.padB,stroke:(lab?cMajor:cGrid),'stroke-width':1},this.gGrid);
          if(lab) tick(this.X(x),this.H-this.padB+16,'middle',lab);
        });
      } else {
        const xStep=opts.xStep||(this.xMax-this.xMin>14?2:1);
        for(let x=Math.ceil(this.xMin/xStep-1e-9)*xStep;x<=this.xMax+1e-9;x+=xStep){
          el('line',{x1:this.X(x),y1:this.padT,x2:this.X(x),y2:this.H-this.padB,stroke:cGrid,'stroke-width':1},this.gGrid);
          if(Math.abs(x)>1e-9&&!opts.noXLabels) tick(this.X(x),this.H-this.padB+16,'middle',num(x));
        }
      }
      const yStep=opts.yStep|| (this.yMax-this.yMin>14?4:(this.yMax-this.yMin>7?2:1));
      for(let y=Math.ceil(this.yMin/yStep-1e-9)*yStep;y<=this.yMax+1e-9;y+=yStep){
        el('line',{x1:this.padL,y1:this.Y(y),x2:this.W-this.padR,y2:this.Y(y),stroke:cGrid,'stroke-width':1},this.gGrid);
        if(Math.abs(y)>1e-9&&!opts.noYLabels) tick(this.padL-7,this.Y(y)+4,'end',num(y));
      }
    }
    if(this.yMin<=0&&this.yMax>=0){
      el('line',{x1:this.padL,y1:this.Y(0),x2:this.W-this.padR,y2:this.Y(0),stroke:cInk,'stroke-width':1.6},this.gGrid);
      if(opts.names!==false) el('text',{x:this.W-this.padR-4,y:this.Y(0)-7,'text-anchor':'end','font-size':15,'font-style':'italic',fill:cInk,'font-family':SERIF},this.gGrid).textContent=opts.xName||'x';
    }
    if(this.xMin<=0&&this.xMax>=0){
      el('line',{x1:this.X(0),y1:this.padT,x2:this.X(0),y2:this.H-this.padB,stroke:cInk,'stroke-width':1.6},this.gGrid);
      if(opts.names!==false) el('text',{x:this.X(0)+8,y:this.padT+13,'font-size':15,'font-style':'italic',fill:cInk,'font-family':SERIF},this.gGrid).textContent=opts.yName||'y';
    }
  }
  /* path over [from,to]; lifts the pen at non-finite values and across asymptote jumps */
  pathFor(fn,from,to){
    const a=(from==null?this.xMin:from), b=(to==null?this.xMax:to), N=600, R=this.yMax-this.yMin;
    let d='', pen=false, py=null;
    for(let i=0;i<=N;i++){
      const x=a+(b-a)*i/N, y=fn(x);
      if(!isFinite(y)){pen=false;py=null;continue;}
      if(py!==null && Math.abs(y-py)>3*R && ((y>this.yMax&&py<this.yMin)||(y<this.yMin&&py>this.yMax))) pen=false;
      const yc=Math.max(this.yMin-4*R,Math.min(this.yMax+4*R,y));
      d+=(pen?'L':'M')+this.X(x).toFixed(1)+','+this.Y(yc).toFixed(1); pen=true; py=y;
    }
    return d;
  }
  curve(fn,a={}){return el('path',Object.assign({d:this.pathFor(fn,a.from,a.to),fill:'none',stroke:a.stroke||BLUE,'stroke-width':a.width||3,'stroke-dasharray':a.dash||'none','stroke-linecap':'round','stroke-linejoin':'round'},a.extra||{}),this.gCurves);}
  line(fn,a={}){return this.curve(fn,Object.assign({width:2.4},a));}
  hline(y,a={}){return el('line',{x1:this.padL,y1:this.Y(y),x2:this.W-this.padR,y2:this.Y(y),stroke:a.stroke||AMBER,'stroke-width':a.width||1.8,'stroke-dasharray':a.dash||'6 5'},this.gCurves);}
  vline(x,a={}){return el('line',{x1:this.X(x),y1:this.padT,x2:this.X(x),y2:this.H-this.padB,stroke:a.stroke||AMBER,'stroke-width':a.width||1.8,'stroke-dasharray':a.dash||'6 5'},this.gCurves);}
  seg(x1,y1,x2,y2,a={}){return el('line',{x1:this.X(x1),y1:this.Y(y1),x2:this.X(x2),y2:this.Y(y2),stroke:a.stroke||INK,'stroke-width':a.width||2,'stroke-dasharray':a.dash||'none','stroke-linecap':'round'},a.top?this.gMarks:this.gCurves);}
  marker(color){const id=this.id+'m'+color.replace(/[^a-zA-Z0-9]/g,'');if(!this.svg.querySelector('#'+id)){const m=el('marker',{id:id,viewBox:'0 0 10 10',refX:8.5,refY:5,markerWidth:7,markerHeight:7,orient:'auto-start-reverse'},this.defs);el('path',{d:'M0,0 L10,5 L0,10 z',fill:color},m);}return 'url(#'+id+')';}
  arrow(x1,y1,x2,y2,a={}){const c=a.stroke||RED;const l=el('line',{x1:this.X(x1),y1:this.Y(y1),x2:this.X(x2),y2:this.Y(y2),stroke:c,'stroke-width':a.width||2.2,'marker-end':this.marker(c)},this.gMarks);if(a.both)l.setAttribute('marker-start',this.marker(c));return l;}
  point(x,y,color,r){return el('circle',{cx:this.X(x),cy:this.Y(y),r:r||5,fill:color||INK,stroke:PAPER,'stroke-width':1.6},this.gMarks);}
  opoint(x,y,color,r){return el('circle',{cx:this.X(x),cy:this.Y(y),r:r||5,fill:PAPER,stroke:color||INK,'stroke-width':2.2},this.gMarks);}
  label(x,y,txt,color,o={}){const t=el('text',{x:this.X(x)+(o.dx||0),y:this.Y(y)+(o.dy||0),'font-size':o.size||15,fill:color||INK,'font-family':o.serif?SERIF:SANS,'font-weight':o.weight||600,'text-anchor':o.anchor||'start','paint-order':'stroke',stroke:PAPER,'stroke-width':3.5,'stroke-linejoin':'round'},this.gMarks);if(o.italic)t.setAttribute('font-style','italic');t.textContent=txt;return t;}
  /* angle arc in pixel space (true angle only on square axes): from deg0 to deg1 anticlockwise, centred (x0,y0) */
  angle(x0,y0,deg0,deg1,r,a={}){const cx=this.X(x0),cy=this.Y(y0),t0=deg0*PI/180,t1=deg1*PI/180;
    const p=el('path',{d:'M'+(cx+r*Math.cos(t0)).toFixed(1)+','+(cy-r*Math.sin(t0)).toFixed(1)+' A'+r+','+r+' 0 '+((deg1-deg0)>180?1:0)+' 0 '+(cx+r*Math.cos(t1)).toFixed(1)+','+(cy-r*Math.sin(t1)).toFixed(1),fill:'none',stroke:a.stroke||RED,'stroke-width':a.width||2.2},this.gMarks);
    if(a.label){const tm=(t0+t1)/2,rr=r+(a.off||13);const t=el('text',{x:cx+rr*Math.cos(tm),y:cy-rr*Math.sin(tm)+5,'text-anchor':'middle','font-size':a.size||16,'font-style':'italic','font-family':SERIF,fill:a.stroke||RED,'font-weight':700},this.gMarks);t.textContent=a.label;}
    return p;}
  poly(pts,a={}){return el('polygon',{points:pts.map(p=>this.X(p[0]).toFixed(1)+','+this.Y(p[1]).toFixed(1)).join(' '),fill:a.fill||BLUE,'fill-opacity':a.opacity==null?0.14:a.opacity,stroke:a.stroke||'none','stroke-width':a.width||1.2},this.gFill);}
  area(fn,a,b,o={}){const N=160,pts=[[a,0]];for(let i=0;i<=N;i++){const x=a+(b-a)*i/N;pts.push([x,fn(x)]);}pts.push([b,0]);return this.poly(pts,o);}
}
/* draw fn on a sub-range (use for branches either side of an asymptote) */
function piece(g,fn,x0,x1,stroke,width,dash){return g.curve(fn,{from:x0,to:x1,stroke:stroke||BLUE,width:width||3,dash:dash});}
/* small right-angle marker where a line of slope m meets its perpendicular at (a,y0) — needs square axes */
function rightAngle(g,a,y0,m,L){
  if(!isFinite(m)||Math.abs(m)<0.06) return;
  L=L||13;
  var px=g.X(a), py=g.Y(y0);
  var tx=g.X(a+1)-px, ty=g.Y(y0+m)-py; var tl=Math.hypot(tx,ty); tx/=tl; ty/=tl;
  var nx=g.X(a+1)-px, ny=g.Y(y0-1/m)-py; var nl=Math.hypot(nx,ny); nx/=nl; ny/=nl;
  var Ax=px+tx*L, Ay=py+ty*L, Bx=px+nx*L, By=py+ny*L, Cx=px+(tx+nx)*L, Cy=py+(ty+ny)*L;
  return el('path',{d:'M'+Ax.toFixed(1)+','+Ay.toFixed(1)+' L'+Cx.toFixed(1)+','+Cy.toFixed(1)+' L'+Bx.toFixed(1)+','+By.toFixed(1),fill:'none',stroke:INK,'stroke-width':1.6},g.gMarks);
}
/* ---- paged-step helpers for decks written against the older per-deck sync code ----
   __shownNow(list)  the steps showing in the part on screen (li.shown, not hidden by
                     deck.js's part paging) - what the old decks counted
   __watchBtn(btn,fn) run fn whenever the list behind a reveal button changes, whether
                     the button, the arrow keys or the reset on leaving a slide moved it
   window.__partGraphs[listId] = [fn, ...]  same, registered by list id              */
function __shownNow(list){return list?Array.prototype.filter.call(list.querySelectorAll(':scope > li.shown'),function(li){return li.style.display!=='none';}):[];}
window.__partGraphs=window.__partGraphs||{};
(function(){
  const watched=new WeakSet();
  function watch(list,fn){
    if(!list)return;
    fn.__w=(fn.__w||new WeakSet());
    if(fn.__w.has(list))return; fn.__w.add(list);
    new MutationObserver(function(){fn();}).observe(list,{attributes:true,attributeFilter:['data-shown']});
  }
  window.__watchList=watch;
  window.__watchBtn=function(btn,fn){if(btn)watch(document.getElementById(btn.dataset.steps),fn);};
  function arm(){
    document.querySelectorAll('.steps[id]').forEach(function(list){
      if(watched.has(list))return; watched.add(list);
      new MutationObserver(function(){(window.__partGraphs[list.id]||[]).forEach(function(f){f();});}).observe(list,{attributes:true,attributeFilter:['data-shown']});
    });
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',arm);else arm();
})();
/* stageSync for a list that pages by part: counts only the steps of the part on screen */
function stageSyncPart(listId,pairs){
  const list=document.getElementById(listId);
  pairs.forEach(function(p){p[0].classList.add('glayer');p[0].style.transition='opacity .4s ease';});
  function sync(){const n=__shownNow(list).length;pairs.forEach(function(p){p[0].style.opacity=(n>=p[1])?'1':'0';});}
  if(list)window.__watchList(list,sync);
  sync();
}
const resetters=[];
function resetAll(){resetters.forEach(r=>r());}
/* fade graph layers in as the steps of a worked example are revealed: pairs = [[svgElement, minStepsShown], ...] */
function stageSync(listId,pairs){
  const list=document.getElementById(listId);
  pairs.forEach(p=>{p[0].classList.add('glayer');p[0].style.transition='opacity .4s ease';});
  function sync(){const n=+(list&&list.dataset.shown||0);pairs.forEach(p=>{p[0].style.opacity=(n>=p[1])?'1':'0';});}
  /* deck.js keeps data-shown on the list: follow it, whether the button or the keys moved it */
  if(list)new MutationObserver(sync).observe(list,{attributes:true,attributeFilter:['data-shown']});
  sync();
}
/* slider-driven explorer: rebuilds the svg whenever a slider moves. build(v) gets {sliderId:value} */
function explore(svgId,ids,build){
  const svg=document.getElementById(svgId);
  function run(){svg.innerHTML='';const v={};ids.forEach(id=>{const e=document.getElementById(id);v[id]=+e.value;const o=document.getElementById(id+'-out');if(o)o.textContent=fmt(+e.value);});build(v);}
  ids.forEach(id=>document.getElementById(id).addEventListener('input',run)); run();
}
function setText(id,t){const e=document.getElementById(id);if(e)e.textContent=t;}
function setHTML(id,t){const e=document.getElementById(id);if(e)e.innerHTML=t;}


/* ===== declarative graph builder: G(svgId, stepsListId|null, axesOpts, layers) =====
   layer kinds: curve{f,from,to,c,dash,w} vline{x} hline{y} seg{x1,y1,x2,y2} pt{x,y,c,t,dx,dy,a} open{x,y,c} lab{x,y,t,c,dx,dy,a,size}
   every layer may carry s = number of steps that must be shown before it appears (default 0 = always) */
const COL={blue:BLUE,red:RED,amber:AMBER,ink:INK,grey:GREY,green:GREEN,purp:PURP,muted:MUTED};
function G(svgId,listId,opts,layers){
  const g=new Graph(svgId,opts), pairs=[];
  const C=c=>COL[c]||c||BLUE;
  layers.forEach(L=>{
    const out=[];
    if(L.k==='curve') out.push(g.curve(L.f,{from:L.from,to:L.to,stroke:C(L.c),dash:L.dash,width:L.w}));
    else if(L.k==='vline') out.push(g.vline(L.x,{stroke:C(L.c||'amber')}));
    else if(L.k==='hline') out.push(g.hline(L.y,{stroke:C(L.c||'amber')}));
    else if(L.k==='seg') out.push(g.seg(L.x1,L.y1,L.x2,L.y2,{stroke:C(L.c||'ink'),dash:L.dash,width:L.w}));
    else if(L.k==='pt'||L.k==='open'){
      out.push(L.k==='pt'?g.point(L.x,L.y,C(L.c||'red'),L.r):g.opoint(L.x,L.y,C(L.c||'red'),L.r));
      if(L.t) out.push(g.label(L.x,L.y,L.t,C(L.c||'red'),{dx:L.dx==null?9:L.dx,dy:L.dy==null?-9:L.dy,anchor:L.a,size:L.size}));
    }
    else if(L.k==='lab') out.push(g.label(L.x,L.y,L.t,C(L.c||'ink'),{dx:L.dx||0,dy:L.dy||0,anchor:L.a,size:L.size,italic:L.italic,serif:L.serif}));
    else if(L.k==='arrow') out.push(g.arrow(L.x1,L.y1,L.x2,L.y2,{stroke:C(L.c||'red')}));
    if(L.s) out.forEach(e=>pairs.push([e,L.s]));
  });
  if(listId&&pairs.length) stageSync(listId,pairs);
  return g;
}

