/* ================= REVISION 3 · movements 11–23: ropes, tackles and belts, rebuilt from Brown's plates ================= */
/* rope: nodes are points [x,z] or {c,r,s,id}; the first node is a tied end, so ang[id] (absolute turn of each sheave) follows from the rope alone */
KIN.rope=function(nodes,step=1.6){const N=nodes.map(n=>Array.isArray(n)?{c:n,r:0,s:1}:n),pts=[],ang={};let L=0;const add=(p,i)=>{if(pts.length){const q=pts[pts.length-1],d=Math.hypot(p[0]-q[0],p[1]-q[1]);if(d<1e-9)return;L+=d;}pts.push([p[0],p[1],i]);};
  const sg=[];for(let i=0;i<N.length-1;i++)sg.push(N[i].r||N[i+1].r?tanLine(N[i],N[i+1]):{p1:N[i].c,p2:N[i+1].c});add(N[0].c,0);
  for(let i=0;i<N.length-1;i++){const s=sg[i],A=N[i+1],l=Math.hypot(s.p2[0]-s.p1[0],s.p2[1]-s.p1[1]),n=Math.max(1,Math.ceil(l/6));for(let k=1;k<=n;k++)add([s.p1[0]+(s.p2[0]-s.p1[0])*k/n,s.p1[1]+(s.p2[1]-s.p1[1])*k/n],k===n?i+1:-1-i);
    if(A.r&&i<N.length-2){const o=sg[i+1].p1,a0=Math.atan2(s.p2[1]-A.c[1],s.p2[0]-A.c[0]),a1=Math.atan2(o[1]-A.c[1],o[0]-A.c[0]);let d=A.s>0?mod(a1-a0,TAU):-mod(a0-a1,TAU);if(Math.abs(d)>TAU-.02)d=0;const L0=L,m=Math.max(2,Math.ceil(Math.abs(d)*A.r/step));for(let k=1;k<=m;k++)add([A.c[0]+A.r*Math.cos(a0+d*k/m),A.c[1]+A.r*Math.sin(a0+d*k/m)],i+1);
      const Lt=L0+Math.abs(d)*A.r;L=Lt;if(A.id)ang[A.id]=a0-A.s*L0/A.r;}}
  return{pts,L,ang};};
/* tackle drawing parts */
function strap(V,c,up,dn){ctx.beginPath();capsule(V.X(c[0]),V.Z(c[1]+up),V.X(c[0]),V.Z(c[1]-dn),4.6*V.s);ctx.globalAlpha=.92;paint(C.part,C.ink,1.1);ctx.globalAlpha=1;for(const z of [up,-dn])if(z){circ(V.X(c[0]),V.Z(c[1]+z),2.1*V.s);paint(C.hi,C.ink,1.1);}circ(V.X(c[0]),V.Z(c[1]),3*V.s);paint(C.hi,C.ink,1.1);}
function peg(V,p){circ(V.X(p[0]),V.Z(p[1]),3*V.s);paint(C.part2,C.ink,1.2);}
function ring(V,p){ctx.save();ctx.strokeStyle=C.ink;ctx.lineWidth=5.5;ctx.beginPath();ctx.arc(V.X(p[0]),V.Z(p[1]-7),7*V.s,0,TAU);ctx.stroke();ctx.strokeStyle=C.brass;ctx.lineWidth=3;ctx.stroke();ctx.restore();}
function wbox(V,x,z,w,h,t){ctx.beginPath();ctx.roundRect(V.X(x-w/2),V.Z(z),w*V.s,h*V.s,5);paint(C['steel-fill'],C.ink,1.2);label(t||'LOAD',V.X(x),V.Z(z-h/2),'center');}
function roof(V,x0,x1,z){ctx.beginPath();ctx.rect(V.X(x0),V.Z(z+7),(x1-x0)*V.s,7*V.s);paint(C.part2,C.ink,1.2);ctx.save();ctx.beginPath();ctx.rect(V.X(x0),V.Z(z+7),(x1-x0)*V.s,7*V.s);ctx.clip();ctx.strokeStyle=C.muted;ctx.lineWidth=1;ctx.beginPath();for(let x=V.X(x0)-20;x<V.X(x1);x+=11){ctx.moveTo(x,V.Z(z));ctx.lineTo(x+16,V.Z(z+7));}ctx.stroke();ctx.restore();}
/* a tackle: lay(d) gives sheaves (fixed or in blocks), ropes and the load for a load raised by d. The free end is found from the rope's fixed length. */
function rig3(n,o){reg3(n,{outLabel:'Load raised, mm',G:{MA:o.MA,stroke:o.stroke,rig:o},
  at(d){const y=o.lay(d),ropes=y.ropes.map(r=>r.map(e=>{if(typeof e!=='string')return e;const id=e.slice(0,-1),s=e.slice(-1)==='+'?1:-1;return{c:y.sh[id].c,r:y.sh[id].r,s,id};}));return{y,ropes};},
  kin(phi,P,S){const e=o.stroke*(1-Math.cos(phi*.6))/2;/* the hand end moves steadily to and fro; the load follows */
    const dir=o.dir||[0,-1],pull=(b,e)=>{const r=b.ropes[b.ropes.length-1],t=r[r.length-1];return r.slice(0,-1).concat([[t[0]+dir[0]*e,t[1]+dir[1]*e]]);};
    const L=this.T||(this.T=KIN.rope(pull(this.at(0),0)).L);let lo=0,hi=e/o.MA*1.5+.5;for(let k=0;k<44;k++){const m=(lo+hi)/2;let l;try{l=KIN.rope(pull(this.at(m),e)).L;}catch(_){l=0;}if(l>L)lo=m;else hi=m;}const d=(lo+hi)/2,b=this.at(d),last=b.ropes[b.ropes.length-1],t0=last[last.length-1];
    last[last.length-1]=[t0[0]+dir[0]*e,t0[1]+dir[1]*e];const R=b.ropes.map(r=>KIN.rope(r)),j={d,e:0};for(const r of R)for(const k in r.ang)j['s'+k]=r.ang[k];for(const k in b.y.sh)j['z'+k]=b.y.sh[k].c[1];j.zl=d;const tail=last[last.length-1];j.te=e;
    return{j,d,e,y:b.y,R,tail,belts:R.map((r,i)=>({id:'r'+i,pts:r.pts.map((p,k)=>[p[0],o.yf?o.yf(i,p,k,r):0,p[1]]),travel:0,L:r.L,closed:false})),read:`hand end pulled ${e.toFixed(0)} mm · load up ${d.toFixed(1)} mm`};},
  output(){return this.g.d;},
  draw(){const g=this.g,y=g.y,V=KIN.view(o.cx||400,o.cz||512,o.sc||2.38);roof(V,o.roof[0],o.roof[1],196);if(o.pegs)for(const p of o.pegs)peg(V,p);
    if(o.under)o.under(V,g);for(const k in y.sh){const s=y.sh[k];if(s.fix){ctx.beginPath();ctx.rect(V.X(s.c[0]-2.6),V.Z(196),5.2*V.s,(196-s.c[1])*V.s);paint(C.part,C.ink,1.1);}}
    for(const k in y.sh){const s=y.sh[k];if(!s.hide)KIN.wheel(V,s.c[0],s.c[1],s.r,g.j['s'+k],s.fix?C.part2:C['steel-fill'],{hub:Math.min(7,s.r*.45),spokes:s.r>=26?4:0});}
    g.R.forEach((r,i)=>KIN.cord(r.pts.map(p=>[V.X(p[0]),V.Z(p[1])]),0,{closed:false,w:6}));
    for(const k in y.blk||{}){const b=y.blk[k];strap(V,y.sh[k].c,b[0],b[1]);}
    if(y.load)wbox(V,...y.load);if(o.over)o.over(V,g);ring(V,g.tail);label('PULL',V.X(g.tail[0])+(o.pl||22),V.Z(g.tail[1]-7),(o.pl||22)<0?'right':'left');label(o.note,400,508,'center');},
  reads(){const g=this.g;return[['Force needed',o.live?`about 1/${(g.d>1?g.e/g.d:4.7).toFixed(1)} of the load`:o.MA===1?'equal to the load':`1/${o.MA} of the load`],['Hand moves',`${g.e.toFixed(0)} mm`],['Load rises',`${g.d.toFixed(1)} mm`],...(o.rd||[])];}});}

/* 11 — quarter-twist belt. Each run leaves its pulley where the other pulley's middle plane touches it, so it always arrives square */
reg3(11,{outLabel:'Upper shaft, turns',G:{RL:26,zL:54,RU:17,zU:146,hw:4.5},
  kin(phi,P,S){const G=this.G,t=.6,a=G.RL+t,b=G.RU+t;S.t=phi*a;if(!this.path){const pts=[],w=[],add=(p,v)=>{pts.push(p);w.push(v);};const c=[a,0,G.zL],u=[0,b,G.zU];
      /* up: from the left side of the lower pulley (x=0) in the plane x=0, on to the upper pulley */const T=tanLine({c:[0,G.zL],r:0,s:1},{c:[b,G.zU],r:b,s:1});const p2=T.p2;const n=30;
      for(let k=0;k<n;k++){const f=k/n,q=PI/2*(1-smooth(f));add([0,p2[0]*f,G.zL+(p2[1]-G.zL)*f],[Math.cos(q),Math.sin(q),0]);}
      const a0=Math.atan2(p2[1]-G.zU,p2[0]-b);/* over the top towards the viewer, to y=0 */for(let k=0;k<=24;k++){const q=a0+(PI-a0)*k/24;add([0,b+b*Math.cos(q),G.zU+b*Math.sin(q)],[1,0,0]);}
      /* down: in the plane y=0 to the right side of the lower pulley */const D=tanLine({c:[0,G.zU],r:0,s:-1},{c:[a,G.zL],r:a,s:-1});for(let k=1;k<n;k++){const f=k/n,q=PI/2*smooth(f);add([D.p2[0]*f,0,G.zU+(D.p2[1]-G.zU)*f],[Math.cos(q),Math.sin(q),0]);}
      const b0=Math.atan2(D.p2[1]-G.zL,D.p2[0]-a);for(let k=0;k<40;k++){const q=b0+(-PI-b0)*k/40;add([a+a*Math.cos(q),0,G.zL+a*Math.sin(q)],[0,1,0]);}
      this.path={pts,w,L:KIN.len3(pts)};}
    return{j:{a:-phi,b:phi*a/b},belts:[{id:'belt',pts:this.path.pts,w:this.path.w,travel:S.t,L:this.path.L,flat:true}],read:`driver ${Math.round(mod(phi,TAU)*180/PI)}° · upper shaft ${(a/b).toFixed(2)}× speed, at right angles`};},
  output(){return this.g.j.b/TAU;},
  draw(){const g=this.g,G=this.G,s=2.6,V=KIN.view(250,520,s),p=this.path,a=G.RL+.6,T=S=>S;const rib=(P,W,yy)=>{const n=P.length,l=P.map((q,i)=>[P===0?0:q[0]-W[i][0]*4.5,q[2]-W[i][2]*4.5]),r=P.map((q,i)=>[q[0]+W[i][0]*4.5,q[2]+W[i][2]*4.5]);return[l,r];};
    /* front view */KIN.shaftX(V,-34,34,G.zU,4,g.j.b);KIN.drum(V,-15,15,G.zU,()=>G.RU,g.j.b,C['steel-fill'],{n:1});KIN.wheel(V,a,G.zL,G.RL-2.2,g.j.a,C['brass-fill'],{crank:15});
    const cum=[0];for(let i=0;i<p.pts.length;i++)cum.push(cum[i]+Math.hypot(...[0,1,2].map(k=>p.pts[(i+1)%p.pts.length][k]-p.pts[i][k])));
    const strip=(V2,ax,ids)=>{const mn=1.1;const L=[],R=[];for(const i of ids){const q=p.pts[i%p.pts.length],w=p.w[i%p.w.length],nx=p.pts[(i+1)%p.pts.length],dx=nx[ax]-q[ax],dz=nx[2]-q[2],l=Math.hypot(dx,dz)||1,h=Math.max(mn,Math.abs(w[ax]*-dz/l)*4.5);L.push([V2.X(q[ax]+dz/l*-h),V2.Z(q[2]+dx/l*h)]);R.push([V2.X(q[ax]-dz/l*-h),V2.Z(q[2]-dx/l*h)]);}
      poly(L.concat(R.slice().reverse()));ctx.closePath();paint(C.part2,C.ink,1.1);ctx.save();ctx.strokeStyle=C.ink;ctx.globalAlpha=.6;const m=Math.round(cum[cum.length-1]/8),h=cum[cum.length-1]/m;for(let k=0;k<m;k++){const x=mod(g.belts[0].travel+k*h,cum[cum.length-1]);let i=0;while(i<cum.length-2&&cum[i+1]<x)i++;const at=ids.findIndex(q=>q%p.pts.length===i);if(at<0)continue;ctx.beginPath();ctx.moveTo(...L[at]);ctx.lineTo(...R[at]);ctx.stroke();}ctx.restore();};
    const N=p.pts.length,rng=(a,b)=>{const o=[];for(let i=a;i<=b;i++)o.push(i);return o;};
    const iU=42;strip(V,0,rng(0,30));KIN.drum(V,-15,15,G.zU,()=>G.RU,g.j.b,C['steel-fill'],{n:1});strip(V,0,rng(iU,N+3));
    label('FRONT VIEW',V.X(a),508,'center');label('DRIVEN',V.X(-40),V.Z(G.zU),'right');label('DRIVER',V.X(66),V.Z(G.zL));
    /* side view from the left: y to the left */const Vs={s,X:y=>620-s*y,Z:V.Z};label('SIDE VIEW',Vs.X(G.RU),508,'center');const yb=q=>q;
    ctx.beginPath();ctx.rect(Vs.X(4.5),V.Z(G.zL+G.RL),9*s,2*G.RL*s);paint(C['brass-fill'],C.ink,1.2);ctx.save();ctx.strokeStyle=C.ink;for(let k=0;k<12;k++){const t=g.j.a+k*PI/6;if(Math.cos(t)<0){ctx.globalAlpha=.15-.5*Math.cos(t);ctx.beginPath();ctx.moveTo(Vs.X(4.5),V.Z(G.zL+G.RL*Math.sin(t)));ctx.lineTo(Vs.X(-4.5),V.Z(G.zL+G.RL*Math.sin(t)));ctx.stroke();}}ctx.restore();
    KIN.wheel({s,X:x=>Vs.X(x),Z:V.Z},G.RU+.6,G.zU,G.RU-2.2,-g.j.b+PI,C['steel-fill'],{hub:6});strip(Vs,1,rng(0,31));strip(Vs,1,rng(30,84));
    label('each run arrives square to the pulley it runs on to',400,488,'center');},
  reads(v){return[['Shafts','at right angles'],['Speed ratio',`1 : ${((this.G.RL+.6)/(this.G.RU+.6)).toFixed(2)}`],['Belt','turns a quarter twist on each run'],['Works','in this direction only'],['Driven speed',rpmOf(Math.abs(v))]];}});

rig3(12,{MA:1,stroke:46,roof:[-46,46],dir:[-.42,-.9075],note:'A FIXED PULLEY GAINS NO FORCE · it only changes the direction of the pull',pl:-20,lay:d=>({sh:{F:{c:[0,160],r:26,fix:1}},ropes:[[[26,84+d],'F+',[-26-.42*52,152-.9075*60]]],load:[26,84+d,40,32],hang:[26,84+d]})});
rig3(13,{MA:2,stroke:60,roof:[-46,46],pegs:[[34,196]],note:'ONE MOVABLE PULLEY · two strands share the load',lay:d=>({sh:{F:{c:[-16,168],r:20,fix:1},M:{c:[19,82+d],r:15}},ropes:[[[34,196],'M-','F+',[-36,132]]],blk:{M:[0,23]},load:[19,82-23+d-3,40,30]})});
rig3(16,{MA:4,stroke:64,roof:[-30,62],pegs:[[-16,196]],cx:372,note:'SPANISH BARTON · the second pulley hangs from its own rope over the fixed one · 4 to 1',lay:d=>({sh:{F:{c:[16,176],r:16,fix:1},M:{c:[32,136-d],r:16},P:{c:[0,66+d],r:16}},
  ropes:[[[32,136-d+24],'F+',[0,66+d+24]],[[-16,196],'P+','M-',[48,104]]],blk:{M:[24,0],P:[24,24]},load:[0,66-24-3+d,40,26]})});
rig3(17,{MA:5,stroke:45,roof:[-30,64],pegs:[[-14,196]],cx:372,note:'SPANISH BARTON, second form · the hand rope starts from the load itself · up to 5 to 1',yf:(i,p,k,r)=>{if(i!==1||p[2]>0||p[2]<-1&&k)return 0;const n=r.pts.findIndex(q=>q[2]>0);return n<1||k>=n?0:-10*Math.max(0,1-k/n/.8);},
  lay:d=>({sh:{F:{c:[28,178],r:14,fix:1},M:{c:[42,144-2*d],r:14},P:{c:[0,64+d],r:14}},ropes:[[[-14,196],'P+','F-',[42,144-2*d+22]],[[0,64+d+22],'M-',[56,112]]],blk:{M:[22,0],P:[22,22]},load:[0,64-22-3+d,40,24]}),rd:[['Why not a full 5','the sloping strand pulls partly sideways']],live:1});
rig3(18,{MA:3,stroke:54,dir:[-.43,-.9028],pl:-22,roof:[-44,44],note:'TWO FIXED PULLEYS, ONE MOVABLE · three strands hold the load',lay:d=>({sh:{F:{c:[0,172],r:20,fix:1},H:{c:[0,130],r:13,fix:1},P:{c:[0,62+d],r:13}},ropes:[[[0,62+d+21],'H+','P+','F+',[-40,122]]],blk:{P:[21,21]},load:[0,62-21-3+d,40,22]})});
rig3(19,{MA:26,stroke:36,dir:[-.33,-.944],pl:-22,roof:[-84,44],pegs:[[0,130]],cx:450,note:'EACH HANGING PULLEY TREBLES THE PULL · 2 + 6 + 18 = 26 to 1',lay:d=>({sh:{F:{c:[0,170],r:32,fix:1},M:{c:[-32,120-2*d],r:22},N:{c:[-54,82-8*d],r:16},A:{c:[16,27+d],r:16},B:{c:[-21,27+d],r:11},D:{c:[-46,27+d],r:8}},
  ropes:[[[0,130],'A+','F+',[-32,120-2*d+30]],[[-32,120-2*d-28],'B+','M+',[-54,82-8*d+24]],[[-54,82-8*d-22],'D+','N+',[-75,62]]],blk:{M:[30,28],N:[24,22]},bar:[-60,34,27+d]}),
  under(V,g){const b=g.y.bar;ctx.beginPath();ctx.roundRect(V.X(b[0]),V.Z(b[2]+7),(b[1]-b[0])*V.s,14*V.s,6);paint(C['steel-fill'],C.ink,1.2);label('LOAD',V.X(b[1]+6),V.Z(b[2]));}});
rig3(20,{MA:7,stroke:40,pl:-22,roof:[-44,46],cx:400,note:'THREE ROPES TIED TO THE LOAD · 1 + 2 + 4 = 7 to 1',lay:d=>({sh:{F:{c:[14,174],r:18,fix:1},M:{c:[-4,132-d],r:14},N:{c:[-18,94-3*d],r:14}},ropes:[[[32,40+d],'F+',[-4,132-d+22]],[[10,40+d],'M+',[-18,94-3*d+22]],[[-4,40+d],'N+',[-32,72]]],blk:{M:[22,0],N:[22,0]},load:[14,40+d+3,56,24],ties:[32,10,-4]})});
rig3(21,{MA:3,stroke:54,pl:-22,roof:[-40,46],note:'TWO ROPES TIED TO THE LOAD · 1 + 2 = 3 to 1',lay:d=>({sh:{F:{c:[12,170],r:20,fix:1},M:{c:[-8,116-d],r:16}},ropes:[[[32,40+d],'F+',[-8,116-d+24]],[[8,40+d],'M+',[-24,98]]],blk:{M:[24,0]},load:[20,40+d+3,50,24],ties:[32,8]})});
rig3(22,{MA:8,stroke:58,roof:[-52,52],pegs:[[-39,196],[-26,196],[-13,196]],note:'THREE MOVABLE PULLEYS, EACH WITH ITS OWN CORD · 2 × 2 × 2 = 8 to 1',lay:d=>({sh:{F:{c:[26,176],r:13,fix:1},A:{c:[-26,56+d],r:13},B:{c:[-13,90+2*d],r:13},D:{c:[0,124+4*d],r:13}},
  ropes:[[[-39,196],'A+',[-13,90+2*d-21]],[[-26,196],'B+',[0,124+4*d-21]],[[-13,196],'D+','F-',[39,112]]],blk:{A:[0,21],B:[0,21],D:[0,21]},load:[-26,56-21-3+d,40,20]})});

/* 14 — blocks and tackle: three sheaves side by side in each block. X runs along the axles */
reg3(14,{outLabel:'Load raised, mm',G:{MA:6,r:15,zU:170,zL:74,p:11.8,n:3,stroke:72},
  kin(phi,P,S){const G=this.G,e=G.stroke*(1-Math.cos(phi*.6))/2,x=k=>(k-1)*G.p,zu=G.zU;
    const path=(d,tz)=>{const zl=G.zL+d,pts=[[x(-1),G.r,zu-20]],arc=(X,z,a0,a1)=>{for(let k=0;k<=24;k++){const a=a0+(a1-a0)*k/24;pts.push([X,G.r*Math.cos(a),z+G.r*Math.sin(a)]);}},lin=(a,b)=>{for(let k=1;k<14;k++)pts.push(a.map((v,i)=>v+(b[i]-v)*k/14));};const at=[];
      for(let k=0;k<3;k++){lin(pts[pts.length-1],[x(k),G.r,zl]);at.push(['l'+k,pts.length]);arc(x(k),zl,0,-PI);lin(pts[pts.length-1],[x(k),-G.r,zu]);at.push(['u'+k,pts.length]);arc(x(k),zu,PI,0);}
      lin(pts[pts.length-1],[x(3),G.r,tz]);pts.push([x(3),G.r,tz]);return{pts,at};};
    const len=p=>KIN.len3(p,false);if(!this.L)this.L=len(path(0,120).pts);let lo=0,hi=20;for(let k=0;k<40;k++){const m=(lo+hi)/2;if(this.L-len(path(m,120-e).pts)<0)lo=lo,hi=hi;const v=len(path(m,120-e).pts);if(v>this.L)lo=m;else hi=m;}
    const d=(lo+hi)/2,q=path(d,120-e),j={d,te:e};const cum=[0];for(let i=1;i<q.pts.length;i++)cum.push(cum[i-1]+Math.hypot(...[0,1,2].map(k=>q.pts[i][k]-q.pts[i-1][k])));for(const [k,i] of q.at)j[k]=(k[0]==='l'?1:1)*cum[i]/G.r;
    return{j,d,e,belts:[{id:'r',pts:q.pts,travel:0,L:cum[cum.length-1],closed:false}],q,read:`hand end pulled ${e.toFixed(0)} mm · load up ${d.toFixed(1)} mm`};},
  output(){return this.g.d;},
  draw(){const g=this.g,G=this.G,V=KIN.view(290,512,2.45),zl=G.zL+g.d,w=G.p-1;roof(V,-34,40,196);
    const blk=(z,k,f)=>{for(const s of [-1,1]){ctx.beginPath();ctx.roundRect(V.X(s*(1.5*G.p+2.2)-1.8),V.Z(z+19),3.6*V.s,38*V.s,5);paint(C.part,C.ink,1.1);}for(let i=0;i<3;i++)KIN.drum(V,(i-1)*G.p-w/2,(i-1)*G.p+w/2,z,x=>G.r+2.2-Math.max(0,3.4-Math.abs(x-(i-1)*G.p))*1.1,-g.j[k+i],f,{n:10,marks:8});};
    ctx.beginPath();ctx.rect(V.X(-3),V.Z(196),6*V.s,10*V.s);paint(C.part,C.ink,1.1);
    const c=q=>q.map(p=>[V.X(p[0]),V.Z(p[2])]),P=g.q.pts,runs=(back)=>{let r=[];const o=[];for(const p of P){if((p[1]>0)===back)r.push(p);else{if(r.length>1)o.push(r);r=[];}}if(r.length>1)o.push(r);return o;};
    for(const r of runs(true))KIN.cord(c(r),0,{closed:false,w:5.5});blk(G.zU,'u',C.part2);blk(zl,'l',C['steel-fill']);for(const r of runs(false))KIN.cord(c(r),0,{closed:false,w:5.5});
    ctx.beginPath();ctx.rect(V.X(-3),V.Z(zl-19),6*V.s,7*V.s);paint(C.part,C.ink,1.1);wbox(V,0,zl-25,40,24);ring(V,[P[P.length-1][0],P[P.length-1][2]]);label('PULL',V.X(P[P.length-1][0])+26,V.Z(P[P.length-1][2]-7));label('FRONT VIEW',V.X(0),486,'center');
    const X=600,Vs={s:V.s,X:y=>X-V.s*y,Z:V.Z},Vr={s:V.s,X:y=>X+V.s*y,Z:V.Z};roof(Vr,-26,26,196);label('SIDE VIEW',X,486,'center');for(const [z,k,f] of [[G.zU,'u2',C.part2],[zl,'l2',C['steel-fill']]])KIN.wheel({s:V.s,X:x=>X-V.s*x,Z:V.Z},0,z,G.r,PI-g.j[k]*-1,f,{hub:6});
    const sp=[];const last=P.slice(g.q.at[4][1]-14);KIN.cord(last.map(p=>[Vs.X(p[1]),V.Z(p[2])]),0,{closed:false,w:5.5});wbox(Vr,0,zl-25,32,24);label('SIX STRANDS HOLD THE LOWER BLOCK · twice the number of its sheaves',400,508,'center');},
  reads(){const g=this.g;return[['Force needed','1/6 of the load'],['Hand moves',`${g.e.toFixed(0)} mm`],['Load rises',`${g.d.toFixed(1)} mm`],['Rule','divide by twice the lower sheaves']];}});

/* 15 — White's pulleys: grooves 1:3:5 below and 2:4:6 above, so each solid block turns as one */
reg3(15,{outLabel:'Load raised, mm',G:{MA:6,u:7,zU:160,zL:62,w:5.5,stroke:60,tie:112},
  kin(phi,P,S){const G=this.G,e=G.stroke*(1-Math.cos(phi*.6))/2,u=G.u;const nodes=(d,tz)=>{const o=[[-u,G.tie]];for(let k=1;k<=6;k++)o.push({c:[0,k%2?G.zL+d:G.zU],r:k*u,s:1,id:'g'+k});o.push([-6*u,tz]);return o;};
    if(!this.L)this.L=KIN.rope(nodes(0,120)).L;let lo=0,hi=20;for(let k=0;k<40;k++){const m=(lo+hi)/2;if(KIN.rope(nodes(m,120-e)).L>this.L)lo=m;else hi=m;}const d=(lo+hi)/2,R=KIN.rope(nodes(d,120-e));
    if(!this.a0){const R0=KIN.rope(nodes(0,120));this.a0=R0.ang;}const y=k=>13.75-G.w*(k-1);const pts=R.pts.map(p=>{let yy;if(p[2]>0)yy=p[2]>6?y(6):y(p[2]);else{const i=-1-p[2],a=i===0?y(0):y(i),b=y(Math.min(6,i+1));const z0=i%2?1:0;yy=null;p.i=i;p.a=a;p.b=b;}return[p[0],yy,p[1],p.i,p.a,p.b];});
    for(let i=0;i<pts.length;i++)if(pts[i][1]===null){let a=i;while(a>0&&pts[a][1]===null&&pts[a][3]===pts[i][3])a--;let b=i;while(b<pts.length-1&&pts[b][1]===null&&pts[b][3]===pts[i][3])b++;const f=(i-a)/(b-a);pts[i]._y=pts[i][4]+(pts[i][5]-pts[i][4])*f;}
    const q=pts.map(p=>[p[0],p[1]===null?p._y:p[1],p[2]]);q[0][1]=y(1);for(let i=1;i<q.length&&pts[i][3]===0;i++)q[i][1]=y(1);
    /* every groove of a block gives the same turn; use the largest */return{j:{d,te:e,lo:R.ang.g5-this.a0.g5,up:R.ang.g6-this.a0.g6},chk:[1,2,3,4,5,6].map(k=>R.ang['g'+k]-this.a0['g'+k]),d,e,R,belts:[{id:'r',pts:q,travel:0,L:R.L,closed:false}],read:`hand end pulled ${e.toFixed(0)} mm · load up ${d.toFixed(1)} mm`};},
  output(){return this.g.d;},
  draw(){const g=this.g,G=this.G,V=KIN.view(400,500,2.28),zl=G.zL+g.d;roof(V,-46,46,206);ctx.beginPath();ctx.rect(V.X(-3),V.Z(206),6*V.s,(206-G.zU)*V.s);paint(C.part,C.ink,1.1);ctx.beginPath();ctx.rect(V.X(-3),V.Z(zl),6*V.s,41*V.s);paint(C.part,C.ink,1.1);
    const st=(z,ks,a,f)=>{ks.slice().reverse().forEach((k,i)=>{circ(V.X(0),V.Z(z),(k*G.u+2.2)*V.s);paint(i%2?C.hi:f,C.ink,1.2);});ctx.save();ctx.strokeStyle=C.ink;ctx.lineWidth=1.4;for(let k=0;k<6;k++){const t=-a+k*PI/3;ctx.globalAlpha=k?.35:.9;ctx.beginPath();ctx.moveTo(V.X(0)+7*V.s*.6*Math.cos(t),V.Z(z)+7*V.s*.6*Math.sin(t));ctx.lineTo(V.X(0)+ks[2]*G.u*V.s*Math.cos(t),V.Z(z)+ks[2]*G.u*V.s*Math.sin(t));ctx.stroke();}ctx.restore();pivot(V.X(0),V.Z(z),6);};
    st(G.zU,[2,4,6],g.j.up,C.part2);st(zl,[1,3,5],g.j.lo,C['steel-fill']);KIN.cord(g.R.pts.map(p=>[V.X(p[0]),V.Z(p[1])]),0,{closed:false,w:5.5});peg(V,[-G.u,G.tie]);wbox(V,0,zl-39,44,15);ring(V,[g.R.pts[g.R.pts.length-1][0],g.R.pts[g.R.pts.length-1][1]]);
    label('PULL',V.X(-6*G.u)-22,V.Z(g.R.pts[g.R.pts.length-1][1]-7),'right');label('GROOVES 2 : 4 : 6',V.X(54),V.Z(G.zU));label('GROOVES 1 : 3 : 5',V.X(54),V.Z(zl));},
  reads(){const g=this.g;return[['Force needed','1/6 of the load'],['Hand moves',`${g.e.toFixed(0)} mm`],['Load rises',`${g.d.toFixed(1)} mm`],['Brown says 7','true if the load hangs on the 2 : 4 : 6 block']];}});

/* 23 — a belt kept evenly tight: pulley A rides in a sliding frame drawn up by a weight, and follows the lower pulley as that is raised or lowered */
reg3(23,{outLabel:'Lower pulley, turns',params:[{id:'m',type:'toggle',label:'Lower pulley',options:[[1,'Moves by itself'],[0,'Set by hand']],value:1},{id:'f',label:'Height (by hand)',min:-8,max:8,step:.5,value:0,fmt:v=>(v>0?'+':'')+v+' mm'}],
  G:{D:[-72,112],RD:22,A:[0,112],RA:12,L:[24,62],RL:17,B1:[8,172],B2:[56,172],RB:8,w:11.6,Wz:116},
  kin(phi,P,S){const G=this.G,d=KIN.step(S,phi),tgt=P.m?8*Math.sin(phi/7):P.f;if(S.v===undefined){S.v=tgt;S.t=0;}const v0=S.v;S.v=KIN.toward(S.v,tgt,Math.abs(d)*2+(P.m?1:0));const v=S.v;S.t+=d*G.RD;const A=[G.A[0],G.A[1]+v],L=[G.L[0],G.L[1]+v];
    const b1=KIN.loop([{c:G.D,r:G.RD,s:-1},{c:A,r:G.RA,s:-1}]),b2=KIN.loop([{c:A,r:G.RA,s:-1},{c:L,r:G.RL,s:-1}]);const rp=KIN.rope([[A[0],A[1]+20],{c:G.B1,r:G.RB,s:-1,id:'b1'},{c:G.B2,r:G.RB,s:-1,id:'b2'},[G.B2[0]+G.RB,G.Wz-v]]);
    if(!this.b0)this.b0={b1:b1.L,a:rp.ang};return{j:{d:-phi,a:-S.t/G.RA,l:-S.t/G.RL,b1:rp.ang.b1,b2:rp.ang.b2,v,w:-v},v,A,L,b1,b2,rp,belts:[{id:'b1',pts:to3(b1.pts),travel:S.t,L:b1.L},{id:'b2',pts:to3(b2.pts,-G.w),travel:S.t,L:b2.L},{id:'rw',pts:to3(rp.pts,-G.w/2),travel:0,L:rp.L,closed:false}],read:`lower pulley ${v>=0?'raised':'lowered'} ${Math.abs(v).toFixed(1)} mm · A follows, the belts stay tight`};},
  output(){return this.S.t/this.G.RL/TAU;},
  draw(){const g=this.g,G=this.G,V=KIN.view(410,520,2.42),c=q=>q.map(p=>[V.X(p[0]),V.Z(p[1])]);const guide=(x,z0,z1)=>{for(const s of [-1,1]){ctx.beginPath();ctx.rect(V.X(x+s*9-1.5),V.Z(z1),3*V.s,(z1-z0)*V.s);paint(C.part2,C.ink,1);}};
    guide(G.A[0],G.A[1]-22,G.A[1]+34);guide(G.L[0],G.L[1]-24,G.L[1]+14);ctx.beginPath();ctx.roundRect(V.X(g.A[0]-7.5),V.Z(g.A[1]+20),15*V.s,34*V.s,6);paint(C.part,C.ink,1.1);ctx.beginPath();ctx.roundRect(V.X(g.L[0]-7.5),V.Z(g.L[1]+9),15*V.s,18*V.s,6);paint(C.part,C.ink,1.1);
    KIN.wheel(V,...G.D,G.RD,g.j.d,C['brass-fill'],{crank:13,hub:7});KIN.wheel(V,...g.A,G.RA,g.j.a,C.part2,{hub:5});KIN.cord(c(g.b1.pts),g.belts[0].travel*V.s);KIN.wheel(V,...g.L,G.RL,g.j.l,C['steel-fill'],{hub:6});
    ctx.save();ctx.globalAlpha=.001;ctx.restore();KIN.cord(c(g.b2.pts),g.belts[1].travel*V.s);for(const [b,k] of [[G.B1,'b1'],[G.B2,'b2']])KIN.wheel(V,...b,G.RB,g.j[k],C.part2,{hub:4});KIN.cord(c(g.rp.pts),0,{closed:false,w:5});peg(V,[g.A[0],g.A[1]+20]);
    wbox(V,G.B2[0]+G.RB,G.Wz-g.v,30,30,'C');label('A',V.X(g.A[0]-19),V.Z(g.A[1]-12),'center');label('B',V.X(G.B1[0]-14),V.Z(G.B1[1]+6),'center');label('B',V.X(G.B2[0]+16),V.Z(G.B2[1]+6),'center');label('DRIVER',V.X(G.D[0]),V.Z(G.D[1]-34),'center');label('LOWER PULLEY · its shaft rises and falls',V.X(G.L[0]),V.Z(G.L[1]-34),'center');
    linArrow(V.X(G.L[0]+30),V.Z(g.L[1]),.01,C.steel);},
  reads(){const g=this.g,b=this.b0;return[['Lower pulley',`${g.v>=0?'+':''}${g.v.toFixed(1)} mm`],['Weight C',`${g.v>0?'down':'up'} ${Math.abs(g.v).toFixed(1)} mm`],['Belt tension','set by the weight alone'],['First belt changes',`${(g.b1.L-b.b1).toFixed(2)} mm`]];}});
