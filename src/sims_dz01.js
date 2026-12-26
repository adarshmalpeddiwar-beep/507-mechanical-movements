/* ================= REVISION 3 · movements 1–10, rebuilt from Brown's plates =================
   One source of truth: kin(phi,P,S) returns joint angles (rad) and belt paths in real millimetres (X right, Y away from the viewer, Z up).
   The 2D drawing, the 3D viewer and the CAD generator (cad/gen) all read the same geometry (SIMS[n].G) and the same kin(). */
const KIN=(()=>{
const hyp=Math.hypot;
/* closed or open path round circles {c:[x,z],r,s}; s=+1: angle increasing (anticlockwise with z up) */
function loop(Cs,o={}){const closed=o.closed!==false,step=o.step||1.6,n=Cs.length,segs=[],pts=[];
  for(let i=0;i<(closed?n:n-1);i++)segs.push(tanLine(Cs[i],Cs[(i+1)%n]));
  let L=0;const add=(x,z,i)=>{if(pts.length){const q=pts[pts.length-1],d=hyp(x-q[0],z-q[1]);if(d<1e-7)return;}pts.push([x,z,i]);};
  const wrap=[];
  for(let i=0;i<n;i++){const K=Cs[i],inn=closed?segs[(i-1+n)%n]:segs[i-1],out=segs[i];
    const a0=inn?Math.atan2(inn.p2[1]-K.c[1],inn.p2[0]-K.c[0]):o.a0,a1=out?Math.atan2(out.p1[1]-K.c[1],out.p1[0]-K.c[0]):o.a1;
    let d=K.s>0?mod(a1-a0,TAU):-mod(a0-a1,TAU);if(Math.abs(d)>TAU-0.03)d=0;wrap.push({a0,d});L+=Math.abs(d)*K.r;
    const m=Math.max(1,Math.ceil(Math.abs(d)*K.r/step));for(let k=0;k<=m;k++){const a=a0+d*k/m;add(K.c[0]+K.r*Math.cos(a),K.c[1]+K.r*Math.sin(a),i);}
    if(out){const l=hyp(out.p2[0]-out.p1[0],out.p2[1]-out.p1[1]);L+=l;const q=Math.max(1,Math.ceil(l/6));for(let k=1;k<q;k++)add(out.p1[0]+(out.p2[0]-out.p1[0])*k/q,out.p1[1]+(out.p2[1]-out.p1[1])*k/q,-1-i);}}
  if(closed&&hyp(pts[0][0]-pts[pts.length-1][0],pts[0][1]-pts[pts.length-1][1])<1e-6)pts.pop();
  return{pts,L,segs,wrap};}
function len3(p,closed=true){let s=0;for(let i=0;i<p.length-(closed?0:1);i++){const a=p[i],b=p[(i+1)%p.length];s+=hyp(b[0]-a[0],b[1]-a[1],b[2]-a[2]);}return s;}
/* open-belt length for flat belts */
const openL=(a,b,C)=>{const g=Math.asin((a-b)/C);return 2*Math.sqrt(C*C-(a-b)**2)+(PI+2*g)*a+(PI-2*g)*b;};
function mate(a,L,C){let lo=2,hi=80;for(let k=0;k<70;k++){const m=(lo+hi)/2;if(openL(a,m,C)>L)hi=m;else lo=m;}return(lo+hi)/2;}
const step=(S,phi)=>{if(S.last===undefined)S.last=phi;const d=phi-S.last;S.last=phi;return d;};
const toward=(v,t,m)=>v+Math.max(-m,Math.min(m,t-v));

/* ---------- 2D drawing: wheels, cords, belts, drums ---------- */
function view(cx,cz,s){return{s,X:x=>cx+s*x,Z:z=>cz-s*z};}
function wheel(V,x,z,Rp,a,fill,o={}){const s=V.s,cx=V.X(x),cy=V.Z(z),Ro=(Rp+2.2)*s,rh=(o.hub||9)*s,ri=(Rp-6.5)*s,sp=o.spokes??(Rp>=24?4:0),t=-a;
  ctx.beginPath();ctx.moveTo(cx+Ro,cy);ctx.arc(cx,cy,Ro,0,TAU);
  if(sp){const w0=3.6*s,w1=2.7*s,r0=rh+1.2*s;for(let k=0;k<sp;k++){const b0=t+k*TAU/sp,b1=b0+TAU/sp,q=Math.asin(Math.min(.9,w0/r0)),e=Math.asin(w1/ri);
      ctx.moveTo(cx+r0*Math.cos(b0+q),cy+r0*Math.sin(b0+q));ctx.lineTo(cx+ri*Math.cos(b0+e),cy+ri*Math.sin(b0+e));ctx.arc(cx,cy,ri,b0+e,b1-e);ctx.lineTo(cx+r0*Math.cos(b1-q),cy+r0*Math.sin(b1-q));ctx.arc(cx,cy,r0,b1-q,b0+q,true);ctx.closePath();}}
  else for(let k=0;k<3;k++){const b=t+k*TAU/3,rr=(Rp*0.5+2.4)*s,h=Math.max(1.1,Rp*0.11)*s;ctx.moveTo(cx+rr*Math.cos(b)+h,cy+rr*Math.sin(b));ctx.arc(cx+rr*Math.cos(b),cy+rr*Math.sin(b),h,0,TAU);}
  paint(fill,C.ink,1.3);
  ctx.save();ctx.strokeStyle=C.ink;ctx.lineWidth=.8;ctx.globalAlpha=.55;ctx.beginPath();ctx.arc(cx,cy,(Rp-2.1)*s,0,TAU);ctx.stroke();ctx.restore();
  if(sp){circ(cx,cy,rh);paint(fill,C.ink,1.1);}
  if(o.crank){const r=(o.crank)*s,px=cx+r*Math.cos(t),py=cy+r*Math.sin(t);ctx.beginPath();capsule(cx,cy,px,py,5.2*s);paint(C.brass,C.ink,1.1);circ(px,py,3.6*s);paint(C.hi,C.ink,1.1);}
  circ(cx,cy,4*s);paint(C.hi,C.ink,1.2);circ(cx,cy,1.6);paint(C.ink);}
/* arc-length walker for a drawn polyline */
function walk(p,closed){const L=[0],n=p.length,m=closed?n:n-1;for(let i=0;i<m;i++){const a=p[i],b=p[(i+1)%n];L.push(L[i]+hyp(b[0]-a[0],b[1]-a[1]));}const T=L[m];
  return{T,at(s){if(closed)s=mod(s,T);if(s<0||s>T)return null;let lo=0,hi=m;while(hi-lo>1){const k=(lo+hi)>>1;if(L[k]<=s)lo=k;else hi=k;}const a=p[lo],b=p[(lo+1)%n],f=(s-L[lo])/((L[lo+1]-L[lo])||1);return[a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f,Math.atan2(b[1]-a[1],b[0]-a[0])];}};}
/* twisted cord; the lay marks are fixed to the cord, so they show its true speed */
function cord(p,travel,o={}){const w=o.w||7,closed=o.closed!==false;ctx.save();ctx.lineJoin='round';ctx.lineCap=closed?'butt':'round';poly(p);if(closed)ctx.closePath();
  ctx.strokeStyle=C.ink;ctx.lineWidth=w+2;ctx.stroke();ctx.strokeStyle=o.fill||C.part2;ctx.lineWidth=w;ctx.stroke();
  const W_=walk(p,closed),n=Math.max(4,Math.round(W_.T/9)),h=W_.T/n;ctx.strokeStyle=C.ink;ctx.lineWidth=1.1;ctx.globalAlpha=.7;ctx.beginPath();
  const t0=closed?travel:mod(travel,h);for(let k=0;k<n;k++){const q=W_.at(t0+k*h);if(!q)continue;const a=q[2]+0.85,r=w*0.62;ctx.moveTo(q[0]-r*Math.cos(a),q[1]-r*Math.sin(a));ctx.lineTo(q[0]+r*Math.cos(a),q[1]+r*Math.sin(a));}ctx.stroke();ctx.restore();}
/* drum lying along X, seen from the front (-Y). rf: radius along x. ang: turn about +X, angle measured from +Y toward +Z */
function drum(V,x0,x1,z,rf,ang,fill,o={}){const N=o.n||18,up=[],dn=[];for(let i=0;i<=N;i++){const x=x0+(x1-x0)*i/N,r=rf(x);up.push([V.X(x),V.Z(z+r)]);dn.push([V.X(x),V.Z(z-r)]);}
  poly(up.concat(dn.reverse()));ctx.closePath();paint(fill,C.ink,1.3);
  ctx.save();ctx.strokeStyle=C.ink;ctx.lineWidth=.9;const m=o.marks||12;for(let k=0;k<m;k++){const t=ang+k*TAU/m,c=-Math.cos(t);if(c<=0.04)continue;ctx.globalAlpha=.12+.5*c;ctx.beginPath();for(let i=0;i<=N;i++){const x=x0+(x1-x0)*i/N,y=V.Z(z+rf(x)*Math.sin(t));i?ctx.lineTo(V.X(x),y):ctx.moveTo(V.X(x),y);}ctx.lineWidth=k===0?2.6:.9;ctx.stroke();}ctx.restore();}
function shaftX(V,x0,x1,z,r,ang,fill){drum(V,x0,x1,z,()=>r,ang,fill||C.part,{n:1,marks:4});}
/* front half of a flat belt running over two horizontal drums: pts = 3D path, centre xb(p), half width hw */
function flatFront(V,pts,travel,hw,L){const f=pts.map((p,i)=>({p,i}));const seq=f.filter(q=>q.p[1]<=0.001);const n=pts.length;
  /* keep path order starting where y turns negative */let st=0;for(let i=0;i<n;i++)if(pts[i][1]<=0.001&&pts[(i-1+n)%n][1]>0.001){st=i;break;}
  const run=[];for(let k=0;k<n;k++){const p=pts[(st+k)%n];if(p[1]>0.001)break;run.push([(st+k)%n,p]);}if(run.length<2)return;
  const l=run.map(r=>[V.X(r[1][0]-hw),V.Z(r[1][2])]),r=run.map(r=>[V.X(r[1][0]+hw),V.Z(r[1][2])]);poly(l.concat(r.reverse()));ctx.closePath();paint(C.part2,C.ink,1.3);
  const cum=[0];for(let i=0;i<n;i++){const a=pts[i],b=pts[(i+1)%n];cum.push(cum[i]+hyp(b[0]-a[0],b[1]-a[1],b[2]-a[2]));}const T=cum[n],m=Math.round(T/9),h=T/m;
  ctx.save();ctx.strokeStyle=C.ink;ctx.lineWidth=1;ctx.globalAlpha=.6;let j=0;const ss=[];for(let k=0;k<m;k++)ss.push([mod(travel+k*h,T),k]);ss.sort((a,b)=>a[0]-b[0]);
  for(const [s,k] of ss){while(j<n-1&&cum[j+1]<s)j++;const a=pts[j],b=pts[(j+1)%n],u=(s-cum[j])/((cum[j+1]-cum[j])||1),y=a[1]+(b[1]-a[1])*u;if(y>0)continue;const x=a[0]+(b[0]-a[0])*u,z=a[2]+(b[2]-a[2])*u,q=k===0?hw:hw*0.55;ctx.lineWidth=k===0?3:1;ctx.beginPath();ctx.moveTo(V.X(x-q),V.Z(z));ctx.lineTo(V.X(x+q),V.Z(z));ctx.stroke();}ctx.restore();}
function standard(V,x,z0,z1,w=6){ctx.beginPath();ctx.rect(V.X(x-w/2),V.Z(z1),w*V.s,(z1-z0)*V.s);paint(C.part,C.ink,1.1);}
function floor(V,x0,x1,z){ctx.beginPath();ctx.rect(V.X(x0),V.Z(z),(x1-x0)*V.s,6*V.s);paint(C.part,C.ink,1.1);}
const turnArrow=(V,x,z,r,dir,col)=>{const c=[V.X(x),V.Z(z)],R=r*V.s;dir>0?arcArrow(c[0],c[1],R,-1.15,-2.0,col):arcArrow(c[0],c[1],R,-2.0,-1.15,col);};
return{loop,len3,openL,mate,step,toward,view,wheel,cord,drum,shaftX,flatFront,standard,floor,walk,turnArrow,hyp};
})();
const to3=(pts,y=0)=>pts.map(p=>[p[0],typeof y==='function'?y(p):y,p[1]]);
const SIMS_OLD={};/* earlier versions, still read by old CAD chunks */
function reg3(n,o){o.num=n;o.fresh=function(){return{};};o.reset=function(){this.S={};};o.S={};if(SIMS_NEW[n]&&!SIMS_OLD[n])SIMS_OLD[n]=SIMS_NEW[n];
  o.update=function(phi){this.g=this.kin(phi,this.P,this.S);this.g.phi=phi;};return reg(o);}

/* ===== 1 · 2 — open and crossed belt ===== */
function pair3(n,crossed){reg3(n,{outLabel:'Driven pulley, turns',params:[{id:'rb',label:'Driven pulley diameter',min:32,max:68,step:4,value:crossed?60:40,fmt:v=>v+' mm'}],
  G:{A:[0,150],B:[0,60],RA:30,crossed},
  kin(phi,P,S){const G=this.G,rb=P.rb/2,d=KIN.step(S,phi);S.b=(S.b||0)+d*(crossed?-1:1)*G.RA/rb;S.t=(S.t||0)+d*G.RA;
    /* wheel A turns clockwise (seen from the front) */const lp=KIN.loop([{c:G.A,r:G.RA,s:-1},{c:G.B,r:rb,s:crossed?1:-1}]);
    const y=crossed?(p=>{if(p[2]>=0)return 0;const a=lp.segs[-1-p[2]],L=KIN.hyp(a.p2[0]-a.p1[0],a.p2[1]-a.p1[1]),f=KIN.hyp(p[0]-a.p1[0],p[1]-a.p1[1])/L;return(p[2]===-1?1:-1)*1.75*Math.sin(PI*f)**2;}):0;
    return{j:{a:-phi,b:-S.b},rb,L:lp.L,lp,belts:[{id:'belt',pts:to3(lp.pts,y),travel:S.t,L:lp.L}],read:`driver ${Math.round(mod(phi,TAU)*180/PI)}° · driven ${crossed?'reversed, ':''}${(G.RA/rb).toFixed(2)}× speed`};},
  output(){return this.S.b/TAU;},
  draw(){const g=this.g,G=this.G,V=KIN.view(400,520,2.45);const c=g.lp.pts.map(p=>[V.X(p[0]),V.Z(p[1])]);
    KIN.wheel(V,...G.B,g.rb,g.j.b,C['steel-fill']);KIN.wheel(V,...G.A,G.RA,g.j.a,C['brass-fill'],{crank:17});
    if(crossed){/* draw the rear strand first so the crossing reads correctly */KIN.cord(c,g.belts[0].travel*V.s);const s=g.lp.segs[1],p1=[V.X(s.p1[0]),V.Z(s.p1[1])],p2=[V.X(s.p2[0]),V.Z(s.p2[1])];/* front strand over the crossing */
      const s0=g.lp.segs[0];ctx.save();const mx=V.X(0),mz=(()=>{const f=(0-s.p1[0])/(s.p2[0]-s.p1[0]);return V.Z(s.p1[1]+(s.p2[1]-s.p1[1])*f);})();ctx.beginPath();const a=Math.atan2(p2[1]-p1[1],p2[0]-p1[0]);const q=t=>[mx+t*Math.cos(a),mz+t*Math.sin(a)],nx=-Math.sin(a)*5.4,ny=Math.cos(a)*5.4;const u=q(-13),v=q(13);ctx.moveTo(u[0]+nx,u[1]+ny);ctx.lineTo(v[0]+nx,v[1]+ny);ctx.lineTo(v[0]-nx,v[1]-ny);ctx.lineTo(u[0]-nx,u[1]-ny);ctx.closePath();ctx.clip();
      const k0=g.lp.pts.findIndex(p=>p[2]===-2),W0=KIN.walk(c,true);let L0=0;for(let i=0;i<k0-1;i++)L0+=KIN.hyp(c[i+1][0]-c[i][0],c[i+1][1]-c[i][1]);
      KIN.cord([p1,p2],g.belts[0].travel*V.s-L0,{closed:false});ctx.restore();}
    else KIN.cord(c,g.belts[0].travel*V.s);
    KIN.turnArrow(V,...G.A,G.RA+9,-1,C.brass);KIN.turnArrow(V,...G.B,g.rb+9,crossed?1:-1,C.steel);
    label('DRIVER',V.X(48),V.Z(G.A[1]));label('DRIVEN',V.X(48),V.Z(G.B[1]));},
  reads(v){const g=this.g;return[['Speed ratio',`1 : ${(this.G.RA/g.rb).toFixed(2)}`],['Driven turns',crossed?'opposite way':'same way'],['Belt length',`${g.L.toFixed(0)} mm`],['Driven speed',rpmOf(Math.abs(v))]];}});}
pair3(1,false);pair3(2,true);

/* ===== 3 — shafts at right angles, two guide pulleys side by side, one for each leaf of the belt ===== */
reg3(3,{outLabel:'Driven drum, turns',G:{A:[130,112],RA:26,Gd:[0,114],Rg:12,Rb:15,Bz:36},
  kin(phi,P,S){const G=this.G,o=Math.max(1.2,2);const d=KIN.step(S,phi);S.t=(S.t||0)+d*G.RA;
    if(!this.path){const xs=G.Gd[0]-G.Rg,A={c:G.A,r:G.RA},Q={c:G.Gd,r:G.Rg};const pts=[];const add=(x,y,z)=>pts.push([x,y,z]);
      /* the cord climbs from the drum at y=-Rb, goes over guide 1 to the top of A, round A, back over guide 2 and down at y=+Rb, under the drum */
      const t1=tanLine({...Q,s:-1},{...A,s:-1}),t2=tanLine({...A,s:-1},{...Q,s:1});
      const arc=(c,r,a0,a1,f)=>{const n=Math.ceil(Math.abs(a1-a0)*r/1.6);for(let k=0;k<=n;k++){const a=a0+(a1-a0)*k/n;f(c[0]+r*Math.cos(a),c[1]+r*Math.sin(a),a);}};
      for(let z=G.Bz;z<G.Gd[1];z+=5)add(xs,-G.Rb,z);
      const b1=Math.atan2(t1.p1[1]-G.Gd[1],t1.p1[0]-G.Gd[0]);arc(G.Gd,G.Rg,PI,b1,(x,z)=>add(x,-G.Rb,z));
      const lin=(p,q,y0,y1)=>{for(let k=1;k<24;k++){const f=k/24;add(p[0]+(q[0]-p[0])*f,y0+(y1-y0)*f,p[1]+(q[1]-p[1])*f);}};
      lin(t1.p1,t1.p2,-G.Rb,0);const c0=Math.atan2(t1.p2[1]-G.A[1],t1.p2[0]-G.A[0]);let c1=Math.atan2(t2.p1[1]-G.A[1],t2.p1[0]-G.A[0]);if(c1>c0)c1-=TAU;arc(G.A,G.RA,c0,c1,(x,z)=>add(x,0,z));
      lin(t2.p1,t2.p2,0,G.Rb);let e0=Math.atan2(t2.p2[1]-G.Gd[1],t2.p2[0]-G.Gd[0]);arc(G.Gd,G.Rg,e0,PI,(x,z)=>add(x,G.Rb,z));
      for(let z=G.Gd[1]-3;z>G.Bz;z-=5)add(xs,G.Rb,z);arc([0,G.Bz],G.Rb,0,-PI,(y,z)=>add(xs,y,z));pts.pop();
      this.path={pts,L:KIN.len3(pts),t1,t2,xs};}
    /* drum B turns about +X: its lowest cord point moves from +Y to -Y */const q=S.t;
    return{j:{a:-q/G.RA,g1:-q/G.Rg,g2:q/G.Rg,b:-q/G.Rb},belts:[{id:'belt',pts:this.path.pts,travel:q,L:this.path.L}],read:`driver ${Math.round(mod(phi,TAU)*180/PI)}° · drum ${(G.RA/G.Rb).toFixed(2)}× speed, axis at right angles`};},
  output(){return this.S.t/this.G.Rb/TAU;},
  draw(){const g=this.g,G=this.G,V=KIN.view(120,455,2.35),p=this.path,b=g.belts[0];
    /* front view */label('FRONT VIEW',V.X(60),496,'center');
    const c=b.pts.map(q=>[V.X(q[0]),V.Z(q[2])]);
    KIN.shaftX(V,p.xs-28,p.xs+26,G.Bz,4,g.j.b);KIN.drum(V,p.xs-13,p.xs+13,G.Bz,()=>G.Rb+2.2,g.j.b,C['steel-fill'],{n:1});
    KIN.wheel(V,...G.A,G.RA,g.j.a,C['brass-fill'],{crank:16});
    /* rear leaf, then rear guide, front guide, front leaf */
    const iA=b.pts.findIndex(q=>q[1]>0.01),cut=(i0,i1)=>c.slice(i0,i1);let l=0;const cum=[0];for(let i=1;i<c.length;i++)cum.push(l+=KIN.hyp(c[i][0]-c[i-1][0],c[i][1]-c[i-1][1]));
    const iB=b.pts.findIndex((q,i)=>i>iA&&q[2]<G.Bz-0.01),T=b.travel*V.s;
    KIN.cord(cut(iA-1,iB),T-cum[iA-1],{closed:false});
    KIN.wheel(V,G.Gd[0],G.Gd[1],G.Rg,g.j.g1,C.part2,{hub:5});KIN.cord(cut(0,iA),T,{closed:false});
    label('TWO GUIDE PULLEYS, SIDE BY SIDE',V.X(-32),V.Z(142));label('DRIVER',V.X(G.A[0]),V.Z(G.A[1]-44),'center');label('DRIVEN',V.X(p.xs+34),V.Z(G.Bz));
    /* side view from the left: Y runs to the left */
    const X=665,s=2.35,Vs={s,X:y=>X-s*y,Z:V.Z};label('SIDE VIEW',X,496,'center');
    KIN.wheel(Vs,0,G.Bz,G.Rb,-g.j.b,C['steel-fill'],{hub:6});
    ctx.beginPath();ctx.rect(X-34*s,V.Z(G.Gd[1]+4),68*s,8*s);paint(C.part,C.ink,1.1);
    for(const sg of [-1,1]){const x=Vs.X(sg*G.Rb),gz=G.Gd[1],r=G.Rg+2.2;ctx.beginPath();ctx.rect(x-5.5*s,V.Z(gz+r),11*s,2*r*s);paint(C.part2,C.ink,1.2);
      ctx.save();ctx.strokeStyle=C.ink;const an=sg<0?g.j.g1:g.j.g2;for(let k=0;k<6;k++){const t=an+k*PI/3;if(Math.cos(t)<0){ctx.globalAlpha=.15-.55*Math.cos(t);ctx.beginPath();ctx.moveTo(x-5.5*s,V.Z(gz+r*Math.sin(t)));ctx.lineTo(x+5.5*s,V.Z(gz+r*Math.sin(t)));ctx.stroke();}}ctx.restore();}
    const low=[];for(let k=0;k<=24;k++){const a=-PI*k/24;low.push([Vs.X(G.Rb*Math.cos(a)),V.Z(G.Bz+G.Rb*Math.sin(a))]);}
    const top=G.Gd[1]+G.Rg;const side=[[Vs.X(G.Rb),V.Z(top)],...low,[Vs.X(-G.Rb),V.Z(top)]];const lT=cum[b.pts.findIndex((q,i)=>i>iA&&q[2]<=G.Gd[1])]; KIN.cord(side,T-lT,{closed:false});
    label('ONE FOR EACH LEAF OF THE BELT',X,V.Z(142),'center');},
  reads(v){return[['Shafts','at right angles'],['Speed ratio',`1 : ${(this.G.RA/this.G.Rb).toFixed(2)}`],['Guide pulleys','turn opposite ways'],['Driven speed',rpmOf(Math.abs(v))]];}});

/* ===== 4 — right angles, both axes in one plane: crossed cord, two guides, one full turn round the upright whorl ===== */
reg3(4,{outLabel:'Upright spindle, turns',params:[{id:'x',type:'toggle',label:'Belt',options:[[1,'Crossed'],[0,'Open']],value:1}],
  G:{D:[0,160],RD:28,GL:[-62,54],GR:[62,59],Rg:12,Rw:10,lift:5},
  path(x){this.cache=this.cache||{};if(this.cache[x])return this.cache[x];const G=this.G,s=x?-1:1;
    const D={c:G.D,r:G.RD,s},l={c:G.GL,r:G.Rg,s:1},r={c:G.GR,r:G.Rg,s:1};const tl=tanLine(D,l),tr=tanLine(r,D),pts=[];const add=(a,b,c)=>pts.push([a,b,c]);
    const arc=(c,R,a0,a1,sg)=>{let d=sg>0?mod(a1-a0,TAU):-mod(a0-a1,TAU);const n=Math.ceil(Math.abs(d)*R/1.6);for(let k=0;k<=n;k++){const a=a0+d*k/n;add(c[0]+R*Math.cos(a),0,c[1]+R*Math.sin(a));}};
    const ang=(p,c)=>Math.atan2(p[1]-c[1],p[0]-c[0]);const lin=(p,q,yo)=>{const n=20;for(let k=1;k<n;k++){const f=k/n;add(p[0]+(q[0]-p[0])*f,yo*Math.sin(PI*f)**2,p[1]+(q[1]-p[1])*f);}};
    arc(G.D,G.RD,ang(tr.p2,G.D),ang(tl.p1,G.D),s);lin(tl.p1,tl.p2,x?-1.75:0);arc(G.GL,G.Rg,ang(tl.p2,G.GL),-PI/2,1);
    const z0=G.GL[1]-G.Rg,z1=G.GR[1]-G.Rg;for(let xx=G.GL[0]+5;xx<-0.5;xx+=5)add(xx,0,z0);
    /* full turn round the whorl (axis at y=-Rw): starts at its back, comes round the front, climbing one cord pitch */
    const n=48;pts.wi=pts.length;for(let k=0;k<=n;k++){const a=PI/2-TAU*k/n,f=k/n;add(G.Rw*Math.cos(a),-G.Rw+G.Rw*Math.sin(a),z0+(z1-z0)*(f-Math.sin(TAU*f)/TAU));}pts.we=pts.length;
    for(let xx=5;xx<G.GR[0]-0.5;xx+=5)add(xx,0,z1);arc(G.GR,G.Rg,-PI/2,ang(tr.p1,G.GR),1);lin(tr.p1,tr.p2,x?1.75:0);
    return this.cache[x]={pts,L:KIN.len3(pts),tl,tr,z0,z1};},
  kin(phi,P,S){const G=this.G,d=KIN.step(S,phi),p=this.path(P.x);S.t=(S.t||0)+d*G.RD;const sg=P.x?-1:1;/* the cord always runs the same way round the guides and whorl, so the driver turns the other way when the belt is open */
    S.d=(S.d||0)+d*sg;return{j:{d:S.d,gl:S.t/G.Rg,gr:S.t/G.Rg,w:-S.t/G.Rw},belts:[{id:P.x?'beltx':'belto',pts:p.pts,travel:S.t,L:p.L}],read:`driver ${Math.round(mod(phi,TAU)*180/PI)}° · spindle ${(G.RD/G.Rw).toFixed(2)}× speed`,wrap:p};},
  output(){return this.S.t/this.G.Rw/TAU;},
  draw(){const g=this.g,G=this.G,V=KIN.view(400,500,2.5),b=g.belts[0],p=b.pts,c=p.map(q=>[V.X(q[0]),V.Z(q[2])]),T=b.travel*V.s;
    const zc=(g.wrap.z0+g.wrap.z1)/2,wf=C['steel-fill'];
    const rect=(x,z0,z1,f)=>{ctx.beginPath();ctx.rect(V.X(-x),V.Z(z1),2*x*V.s,(z1-z0)*V.s);paint(f,C.ink,1.2);};
    const cum=[0];for(let i=1;i<c.length;i++)cum.push(cum[i-1]+KIN.hyp(c[i][0]-c[i-1][0],c[i][1]-c[i-1][1]));
    KIN.wheel(V,...G.D,G.RD,g.j.d,C['brass-fill'],{crank:17});KIN.wheel(V,...G.GL,G.Rg,g.j.gl,C.part2,{hub:5});KIN.wheel(V,...G.GR,G.Rg,g.j.gr,C.part2,{hub:5});
    /* outer run: whorl exit -> right guide -> driver -> left guide -> whorl entry */
    const nw=p.wi,ne=p.we,run=c.slice(ne-1).concat(c.slice(0,nw+1));const off=cum[ne-1];
    KIN.cord(run,T-off*1,{closed:false});
    if(this.P.x){/* front strand at the crossing (the one leaving the driver, y<0) */const a=g.wrap.tl,q1=[V.X(a.p1[0]),V.Z(a.p1[1])],q2=[V.X(a.p2[0]),V.Z(a.p2[1])],f=(0-a.p1[0])/(a.p2[0]-a.p1[0]),m=[q1[0]+(q2[0]-q1[0])*f,q1[1]+(q2[1]-q1[1])*f],t=Math.atan2(q2[1]-q1[1],q2[0]-q1[0]);
      ctx.save();ctx.translate(...m);ctx.rotate(t);ctx.beginPath();ctx.rect(-14,-4.8,28,9.6);ctx.rotate(-t);ctx.translate(-m[0],-m[1]);ctx.clip();const i0=p.findIndex(q=>q[1]<-1e-6);KIN.cord([q1,q2],T-cum[i0-1],{closed:false});ctx.restore();}
    /* whorl on its upright spindle */rect(4,8,zc+34,C.part);rect(13,zc+7,zc+11,wf);rect(13,zc-11,zc-7,wf);rect(8.6,zc-7,zc+7,wf);
    ctx.save();ctx.strokeStyle=C.ink;for(let k=0;k<8;k++){const t=g.j.w+k*PI/4;if(Math.sin(t)<0){ctx.globalAlpha=.15-.5*Math.sin(t);for(const [r,a,e] of [[13,zc+7,zc+11],[13,zc-11,zc-7],[8.6,zc-7,zc+7]]){ctx.beginPath();ctx.moveTo(V.X(r*Math.cos(t)),V.Z(a));ctx.lineTo(V.X(r*Math.cos(t)),V.Z(e));ctx.stroke();}}}ctx.restore();
    /* the turn of cord that shows on the front of the whorl */const fr=[];for(let i=nw;i<ne;i++)if(p[i][1]<=-G.Rw+0.2)fr.push(i);KIN.cord(fr.map(i=>c[i]),T-cum[fr[0]],{closed:false});
    /* pointer on the spindle top */{const a=g.j.w,x=16*Math.cos(a);ctx.beginPath();capsule(V.X(0),V.Z(zc+37),V.X(x),V.Z(zc+37),4);paint(C.steel,C.ink,1.1);circ(V.X(x),V.Z(zc+37),6);paint(wf,C.ink,1.1);}
    KIN.turnArrow(V,...G.D,G.RD+9,this.P.x?-1:1,C.brass);label('DRIVER',V.X(46),V.Z(G.D[1]));label('GUIDE',V.X(G.GL[0]),V.Z(G.GL[1]-21),'center');label('GUIDE',V.X(G.GR[0]),V.Z(G.GR[1]-21),'center');label('UPRIGHT SPINDLE',V.X(0),V.Z(zc+45),'center');label('one full turn of cord',V.X(0),V.Z(1),'center');},
  reads(v){return[['Shafts','at right angles, in one plane'],['Belt',this.P.x?`crossed: ${(this.wrapDeg()).toFixed(0)}° round the driver`:`open: ${(this.wrapDeg()).toFixed(0)}° round the driver`],['Speed ratio',`1 : ${(this.G.RD/this.G.Rw).toFixed(2)}`],['Spindle speed',rpmOf(Math.abs(v))]];},
  wrapDeg(){const G=this.G,p=this.path(this.P.x),a0=Math.atan2(p.tr.p2[1]-G.D[1],p.tr.p2[0]-G.D[0]),a1=Math.atan2(p.tl.p1[1]-G.D[1],p.tl.p1[0]-G.D[0]);return(this.P.x?mod(a0-a1,TAU):mod(a1-a0,TAU))*180/PI;}});

/* ===== 5 — open belt with a movable tightening pulley ===== */
reg3(5,{outLabel:'Driven pulley, turns',params:[{id:'e',type:'toggle',label:'Tightening pulley',options:[[2,'Automatic'],[1,'Pressed'],[0,'Released']],value:2}],
  G:{A:[0,152],RA:30,B:[0,62],RB:20,Pv:[-42,66],arm:[9.5,42],RT:11,rel:0.36,hand:[-34,-24]},
  T(q){const G=this.G,c=Math.cos(q),s=Math.sin(q);return[G.Pv[0]+G.arm[0]*c-G.arm[1]*s,G.Pv[1]+G.arm[0]*s+G.arm[1]*c];},
  shape(q,h){const G=this.G,A={c:G.A,r:G.RA,s:-1},B={c:[G.B[0],G.B[1]-h],r:G.RB,s:-1},I={c:this.T(q),r:G.RT,s:1};
    /* left strand: does the tightener touch it? */const t=tanLine(B,A),u=[t.p2[0]-t.p1[0],t.p2[1]-t.p1[1]],l=KIN.hyp(...u),n=[-u[1]/l,u[0]/l],dd=(I.c[0]-t.p1[0])*n[0]+(I.c[1]-t.p1[1])*n[1];
    return KIN.loop(dd<G.RT-0.02?[A,B,I]:[A,B]);},
  Lbelt(){return this._L||(this._L=this.shape(0,0).L);},
  kin(phi,P,S){const G=this.G,d=KIN.step(S,phi),ad=Math.abs(d);const tgt=P.e===2?(mod(phi/TAU,7)<4.2?1:0):P.e;if(S.e===undefined){S.e=tgt;S.sp=tgt;S.b=0;S.t=0;}
    S.e=KIN.toward(S.e,tgt,ad*1.1);const grip=S.e>0.985?1:0;S.sp+=(grip-S.sp)*Math.min(1,ad*(grip?1.5:0.9));S.t+=d*G.RA*grip;S.b+=d*S.sp*G.RA/G.RB;
    const q=G.rel*(1-smooth(S.e)),L=this.Lbelt();let h=0;if(this.shape(q,0).L<L-0.01){let lo=0,hi=40;for(let k=0;k<30;k++){const m=(lo+hi)/2;if(this.shape(q,m).L>L)hi=m;else lo=m;}h=lo;}
    const lp=this.shape(q,h),has=lp.wrap.length===3;if(S.i===undefined)S.i=0;if(has&&grip)S.i+=d*G.RA/G.RT;
    return{j:{a:-phi,b:-S.b,lev:q,i:S.i},q,h,grip,lp,sp:S.sp,belts:[{id:'belt',pts:to3(lp.pts),travel:S.t,L:lp.L}],read:grip?`belt tight · driven pulley at ${Math.round(S.sp*100)} % speed`:`belt slack by ${(L-this.shape(q,0).L).toFixed(1)} mm · driven pulley ${S.sp>.03?'coasting':'at rest'}`};},
  output(){return this.S.b/TAU;},
  draw(){const g=this.g,G=this.G,V=KIN.view(420,522,2.45),T=this.T(g.q),c=g.lp.pts.map(p=>[V.X(p[0]),V.Z(p[1])]);
    KIN.wheel(V,...G.B,G.RB,g.j.b,C['steel-fill']);KIN.wheel(V,...G.A,G.RA,g.j.a,C['brass-fill'],{crank:17});
    const co=Math.cos(g.q),si=Math.sin(g.q),H=[G.Pv[0]+G.hand[0]*co-G.hand[1]*si,G.Pv[1]+G.hand[0]*si+G.hand[1]*co];
    ctx.beginPath();capsule(V.X(H[0]),V.Z(H[1]),V.X(G.Pv[0]),V.Z(G.Pv[1]),9);paint(C.part2,C.ink);ctx.beginPath();capsule(V.X(G.Pv[0]),V.Z(G.Pv[1]),V.X(T[0]),V.Z(T[1]),11);paint(C.part2,C.ink);circ(V.X(H[0]),V.Z(H[1]),13);paint(C.brass,C.ink);
    KIN.cord(c,g.belts[0].travel*V.s);KIN.wheel(V,...T,G.RT,g.j.i,C.hi,{hub:5});pivot(V.X(G.Pv[0]),V.Z(G.Pv[1]),7);
    label('DRIVER',V.X(46),V.Z(G.A[1]));label('DRIVEN',V.X(46),V.Z(G.B[1]));label('TIGHTENING PULLEY B',V.X(T[0]-22),V.Z(T[1]+4),'right');
    label(g.grip?'B PRESSED AGAINST THE BELT · drives':'B LET GO · belt hangs slack, the driver slips inside it',V.X(0),506,'center');},
  reads(){const g=this.g;return[['Drive',g.grip?'engaged':'released'],['Belt length',`${this.Lbelt().toFixed(0)} mm (constant)`],['Slack',`${Math.max(0,this.Lbelt()-this.shape(g.q,0).L).toFixed(1)} mm`],['Driven speed',`${(g.sp*100).toFixed(0)} % of full`]];}});

/* ===== 6 — lever fixed to a semicircular segment; one belt, its ends tied to the segment, works two pulleys ===== */
reg3(6,{outLabel:'Pulley angle, degrees',G:{O:[0,150],RS:40,P1:[-54,62],P2:[54,62],RP:20,amp:0.44,over:-0.22,lev:82},
  path(a){const G=this.G,lp=KIN.loop([{c:G.O,r:G.RS,s:1},{c:G.P2,r:G.RP,s:-1},{c:G.P1,r:G.RP,s:-1},{c:G.O,r:G.RS,s:1}],{closed:false,a0:PI-G.over+a,a1:TAU+G.over+a});return lp;},
  kin(phi,P,S){const G=this.G,a=G.amp*Math.sin(phi),lp=this.path(a),pr=-a*G.RS/G.RP;
    /* the two strands cross in front of the segment: small sideways offsets keep them apart */const y=p=>{if(p[2]!==-1&&p[2]!==-3)return 0;const s=lp.segs[-1-p[2]],L=KIN.hyp(s.p2[0]-s.p1[0],s.p2[1]-s.p1[1]),f=KIN.hyp(p[0]-s.p1[0],p[1]-s.p1[1])/L;return(p[2]===-1?-1:1)*1.75*Math.sin(PI*f)**2;};
    return{j:{s:a,p1:pr,p2:pr},a,pr,lp,belts:[{id:'belt',pts:to3(lp.pts,y),travel:0,L:lp.L,closed:false}],read:`lever ${(a*180/PI).toFixed(0)}° · both pulleys ${(pr*180/PI).toFixed(0)}°`};},
  output(){return this.g.pr*180/PI;},
  draw(){const g=this.g,G=this.G,V=KIN.view(400,520,2.35),c=g.lp.pts.map(p=>[V.X(p[0]),V.Z(p[1])]),O=[V.X(G.O[0]),V.Z(G.O[1])],s=V.s;
    KIN.wheel(V,...G.P1,G.RP,g.j.p1,C['steel-fill']);KIN.wheel(V,...G.P2,G.RP,g.j.p2,C['steel-fill']);
    ctx.save();ctx.translate(...O);ctx.rotate(-g.a);const Ro=(G.RS+2.2)*s,Ri=(G.RS-6)*s;
    ctx.beginPath();ctx.arc(0,0,Ro,0,PI);ctx.closePath();
    for(let k=0;k<5;k++){const b0=PI*k/5,b1=PI*(k+1)/5,r0=12*s,q=Math.asin(2.8/12),e=Math.asin(2.2*s/Ri);ctx.moveTo(r0*Math.cos(b0+q),r0*Math.sin(b0+q));ctx.lineTo(Ri*Math.cos(b0+e),Ri*Math.sin(b0+e));ctx.arc(0,0,Ri,b0+e,b1-e);ctx.lineTo(r0*Math.cos(b1-q),r0*Math.sin(b1-q));ctx.arc(0,0,r0,b1-q,b0+q,true);ctx.closePath();}
    paint(C['brass-fill'],C.ink,1.3);ctx.beginPath();capsule(-G.lev*s,0,G.lev*s,0,4.2*s);paint(C['brass-fill'],C.ink,1.3);for(const q of [-1,1]){circ(q*G.lev*s,0,6.5*s);paint(C.brass,C.ink,1.2);}circ(0,0,10*s);paint(C['brass-fill'],C.ink,1.2);ctx.restore();pivot(...O,8);
    const L=c.length,T=0;/* the belt is tied to the segment, so its marks move with it */KIN.cord(c,T,{closed:false});
    {/* front strand over the crossing */const a=g.lp.segs[0],b=g.lp.segs[2];const p=[a.p1,a.p2,b.p1,b.p2].map(q=>[V.X(q[0]),V.Z(q[1])]);const d1=[p[1][0]-p[0][0],p[1][1]-p[0][1]],d2=[p[3][0]-p[2][0],p[3][1]-p[2][1]],D=d1[0]*d2[1]-d1[1]*d2[0],t=((p[2][0]-p[0][0])*d2[1]-(p[2][1]-p[0][1])*d2[0])/D,m=[p[0][0]+d1[0]*t,p[0][1]+d1[1]*t],an=Math.atan2(d1[1],d1[0]);
      ctx.save();ctx.translate(...m);ctx.rotate(an);ctx.beginPath();ctx.rect(-14,-4.8,28,9.6);ctx.rotate(-an);ctx.translate(-m[0],-m[1]);ctx.clip();const i1=g.lp.pts.findIndex(q=>q[2]<0);KIN.cord(c.slice(0,g.lp.pts.findIndex(q=>q[2]===1)+1),T,{closed:false});ctx.restore();}
    for(const q of [c[0],c[L-1]]){circ(q[0],q[1],6);paint(C.brass,C.ink,1.2);}
    label('LEVER AND SEGMENT, ONE PIECE',V.X(0),V.Z(210),'center');label('ONE BELT, BOTH ENDS TIED TO THE SEGMENT',V.X(0),506,'center');},
  reads(){const g=this.g;return[['Lever',`${(g.a*180/PI).toFixed(0)}°`],['Pulleys',`${(g.pr*180/PI).toFixed(0)}°, together`],['Turn ratio',`1 : ${(this.G.RS/this.G.RP).toFixed(1)}, reversed`],['Belt length',`${g.lp.L.toFixed(1)} mm (constant)`]];}});

/* ===== flat belts between two parallel shafts, seen from the front ===== */
/* path in the Y–Z plane at x; top radius r1 (driver, turns so that its front face moves down), lower radius r2; slopes tilt the belt to lie on a cone */
KIN.flat=function(x,zu,zl,r1,r2,o={}){const t=0.6+(o.lift||0),lp=KIN.loop([{c:[0,zu],r:r1+t,s:1},{c:[0,zl],r:r2+t,s:1}],{step:1.6});/* (y,z), angle from +Y toward +Z increasing: over the top toward -Y (front), then down the front */
  const b1=o.b1||0,b2=o.b2||0,C1=[0,zu],C2=[0,zl];const wv=[];const pts=lp.pts.map(p=>{let w;const rad=(c,b)=>{const l=KIN.hyp(p[0]-c[0],p[1]-c[1]);return[Math.cos(b),Math.sin(b)*(p[0]-c[0])/l,Math.sin(b)*(p[1]-c[1])/l];};
    if(p[2]===0)w=rad(C1,b1);else if(p[2]===1)w=rad(C2,b2);else{const s=lp.segs[-1-p[2]],L=KIN.hyp(s.p2[0]-s.p1[0],s.p2[1]-s.p1[1]),f=KIN.hyp(p[0]-s.p1[0],p[1]-s.p1[1])/L,e=p[2]===-1?1:-1;/* normal along the strand is about -Y (front) or +Y (back) */const B=p[2]===-1?b1+(b2-b1)*f:b2+(b1-b2)*f;w=[Math.cos(B),-e*Math.sin(B),0];}
    wv.push(w);return[x,p[0],p[1]];});return{pts,w:wv,L:lp.L};};

/* ===== 7 — three pulleys and two bevel gears: start, stop and reverse an upright shaft ===== */
reg3(7,{outLabel:'Upright shaft, turns',params:[{id:'f',type:'toggle',label:'Belt on',options:[[3,'Automatic'],[-1,'Left'],[0,'Middle'],[1,'Right']],value:3}],
  G:{zl:50,zu:142,R:24,xm:86,pw:13,Z:20,m:2,hw:4.5,Rp:20,xs:[-46,45,127]},
  kin(phi,P,S){const G=this.G,d=KIN.step(S,phi),ad=Math.abs(d);const u=mod(phi/TAU,16);const tgt=P.f===3?(u<5?1:u<8?0:u<13?-1:0):P.f;
    if(S.x===undefined){S.x=tgt;S.sp=tgt;S.lo=tgt===0?1:0;S.th=0;S.l=0;S.t=0;}
    S.x=KIN.toward(S.x,tgt,ad*0.45);const on=Math.round(S.x);/* which pulley carries most of the belt */
    /* the gears are always all in mesh; the belt decides which side is driven. Slip while taking up, friction brings it to rest on the loose pulley */
    S.sp+=(on-S.sp)*Math.min(1,ad*(on?1.3:0.7));S.lo+=((on===0?1:0)-S.lo)*Math.min(1,ad*(on===0?2:0.5));S.th+=d*S.sp;S.l+=d*S.lo;S.t+=d*(G.R+.6);
    const xb=G.xm+S.x*G.pw,b=KIN.flat(xb,G.zu,G.zl,G.R,G.R);
    /* turning about +X: driver +; right pulley+shaft a+gear A turn by th, left pulley+hollow shaft b+gear B by -th, upright shaft C by +th about +Z */
    return{j:{d:phi,a:S.th,b:-S.th,ga:S.th,gb:S.th,c:S.th,gc:-S.th,l:S.l,fx:S.x*G.pw},on,xb,sp:S.sp,belts:[{id:'belt',pts:b.pts,w:b.w,travel:S.t,L:b.L,flat:true}],
      read:on===0?`belt on the loose pulley · upright shaft ${Math.abs(S.sp)>.03?'running down':'at rest'}`:`belt on the ${on>0?'right':'left'} pulley · gear ${on>0?'A':'B'} drives, upright shaft ${on>0?'forward':'reversed'} (${Math.round(Math.abs(S.sp)*100)} %)`};},
  output(){return this.S.th/TAU;},
  bevel(V,ax,ang,fill){/* ax: 'A' left, 'B' right (axis X), 'C' above (axis Z). teeth from the true cone, projected */const G=this.G,R=G.Rp,m=G.m,k=1-9/(R*Math.SQRT2),zl=G.zl,ah=m*Math.SQRT1_2*.95,dh=m*1.2*Math.SQRT1_2;
    const map=(ax==='C')?((h,r,t)=>[r*Math.cos(t),-r*Math.sin(t),zl+R-h]):(ax==='A'?((h,r,t)=>[-R+h,r*Math.cos(t),zl+r*Math.sin(t)]):((h,r,t)=>[R-h,-r*Math.cos(t),zl+r*Math.sin(t)]));
    const s2=q=>[V.X(q[0]),V.Z(q[2])],quad=(a,f,al)=>{poly(a.map(s2));ctx.closePath();ctx.globalAlpha=1;paint(f,C.ink,.9);};
    /* blank at the root cone */const rb=R-dh,hb=-dh,re=(R-dh)*k,he=R-(R+dh)*k;const e=[],top=ax==='C';
    const sil=(h,r)=>top?[[V.X(-r),V.Z(zl+R-h)],[V.X(r),V.Z(zl+R-h)]]:(()=>{const x=ax==='A'?-R+h:R-h;return[[V.X(x),V.Z(zl-r)],[V.X(x),V.Z(zl+r)]];})();
    const back=sil(-6,rb-2),big=sil(hb,rb),sm=sil(he,re);poly([back[0],big[0],sm[0],sm[1],big[1],back[1]]);ctx.closePath();paint(fill,C.ink,1.2);
    const T=[];for(let i=0;i<G.Z;i++){const t=ang+(i+(ax==='C'?.5:0))*TAU/G.Z;const dep=map(0,R,t)[1];T.push([dep,t]);}T.sort((a,b)=>b[0]-a[0]);
    const wt=.36*TAU/G.Z/2,wr=.62*TAU/G.Z/2;const ro=R+ah,ho=ah,oo=ro*k,hoo=R-(R-ah)*k;
    for(const [dep,t] of T){if(dep>3)continue;/* root quad then tip land */quad([map(hb,rb,t-wr),map(ho,ro,t-wt),map(hoo,oo,t-wt),map(he,re,t-wr)],fill);quad([map(hb,rb,t+wr),map(ho,ro,t+wt),map(hoo,oo,t+wt),map(he,re,t+wr)],fill);quad([map(ho,ro,t-wt),map(ho,ro,t+wt),map(hoo,oo,t+wt),map(hoo,oo,t-wt)],C.hi);}},
  draw(){const g=this.g,G=this.G,V=KIN.view(238,495,2.55),zl=G.zl,zu=G.zu,w=G.pw-1;const f3='brass-fill',f2='steel-fill';
    KIN.shaftX(V,-54,142,zl,4,g.j.a);/* hollow shaft b */KIN.shaftX(V,24,66,zl,7,g.j.b,C.part2);
    ctx.beginPath();ctx.rect(V.X(-4),V.Z(168),8*V.s,(168-zl-G.Rp)*V.s);paint(C.part,C.ink,1.2);ctx.save();ctx.strokeStyle=C.ink;for(let k=0;k<4;k++){const t=g.j.c+k*PI/2;if(Math.sin(t)<0){ctx.globalAlpha=.2-.6*Math.sin(t);ctx.beginPath();ctx.moveTo(V.X(4*Math.cos(t)),V.Z(168));ctx.lineTo(V.X(4*Math.cos(t)),V.Z(zl+G.Rp+6));ctx.stroke();}}ctx.restore();
    this.bevel(V,'A',g.j.ga,C[f2]);this.bevel(V,'B',g.j.gb,C[f2]);this.bevel(V,'C',g.j.gc,C[f2]);
    const pu=(k,a,f)=>KIN.drum(V,G.xm+k*G.pw-w/2,G.xm+k*G.pw+w/2,zl,x=>G.R-.5*((x-G.xm-k*G.pw)/(w/2))**2,a,f,{n:8});pu(-1,g.j.b,C[f2]);pu(0,g.j.l,C.part);pu(1,g.j.a,C[f2]);
    KIN.shaftX(V,40,148,zu,4,g.j.d);KIN.drum(V,G.xm-20,G.xm+20,zu,()=>G.R,g.j.d,C[f3],{n:1});
    const b=g.belts[0];KIN.flatFront(V,b.pts,b.travel,G.hw,b.L);
    /* belt fork */{const x=g.xb,z=(zl+zu)/2;bar(V.X(x),V.Z(z),V.X(150),V.Z(z),8,C.part);for(const q of [-1,1]){ctx.beginPath();ctx.rect(V.X(x+q*(G.hw+2.2)-1.6),V.Z(z+5),3.2*V.s,10*V.s);paint(C.part2,C.ink,1.1);}linArrow(V.X(154),V.Z(z),0.01,C.brass);label('BELT FORK',V.X(128),V.Z(z+9));}
    label('A',V.X(-34),V.Z(zl+24),'center');label('B',V.X(34),V.Z(zl+24),'center');label('C',V.X(10),V.Z(zl+32));label('a',V.X(-50),V.Z(zl+10),'center');label('b',V.X(50),V.Z(zl+13),'center');
    label('FAST ON b',V.X(G.xm-G.pw-8),V.Z(zl-32),'center');label('LOOSE',V.X(G.xm),V.Z(zl-32),'center');label('FAST ON a',V.X(G.xm+G.pw+8),V.Z(zl-32),'center');label('DRIVING DRUM',V.X(G.xm),V.Z(zu+34),'center');label('UPRIGHT SHAFT',V.X(-10),V.Z(150),'right');
    if(Math.abs(g.sp)>.05)linArrow(V.X(0),V.Z(176),(g.sp>0?26:-26),C.steel);},
  reads(){const g=this.g;return[['Belt on',['left: fast on hollow shaft b','middle: loose','right: fast on shaft a'][g.on+1]],['Driving gear',g.on>0?'A':g.on<0?'B':'none'],['Upright shaft',Math.abs(g.sp)<.03?'at rest':g.sp>0?'forward':'reversed'],['Shaft speed',`${(Math.abs(g.sp)*100).toFixed(0)} %`]];}});

/* ===== 8 — stepped speed pulleys: every step uses the same belt ===== */
const SP={zl:54,zu:144,C:90,xs:52,hw:4.5};
function belt2(sim,V,g){const b=g.belts[0];KIN.flatFront(V,b.pts,b.travel,SP.hw,b.L);}
function frame2(V){KIN.floor(V,-66,66,0);for(const x of [-SP.xs,SP.xs])KIN.standard(V,x,0,166,8);}
function fork2(V,x){const z=(SP.zl+SP.zu)/2;ctx.beginPath();ctx.rect(V.X(-SP.xs),V.Z(z+4),2*SP.xs*V.s,8*V.s);paint(C.part,C.ink,1.1);return()=>{for(const q of [-1,1]){ctx.beginPath();ctx.rect(V.X(x+q*(SP.hw+2.3)-1.8),V.Z(z+6),3.6*V.s,12*V.s);paint(C.brass,C.ink,1.1);}};}
reg3(8,{outLabel:'Driven shaft, turns',params:[{id:'s',type:'toggle',label:'Belt on step',options:[[9,'Auto'],[0,'1'],[1,'2'],[2,'3'],[3,'4']],value:9}],
  get G(){if(this._G)return this._G;const r1=[31,25,19,13],L=KIN.openL(22,22,SP.C);return this._G={...SP,r1,r2:r1.map(a=>KIN.mate(a,L,SP.C)),L,w:14,x0:-28};},
  kin(phi,P,S){const G=this.G,d=KIN.step(S,phi),ad=Math.abs(d);const tgt=P.s===9?[0,1,2,3,2,1][Math.floor(mod(phi/TAU,24)/4)]:P.s;if(S.k===undefined){S.k=tgt;S.a2=0;S.t=0;}
    S.k=KIN.toward(S.k,tgt,ad*.55);const i=Math.min(2,Math.floor(S.k)),f=smooth(S.k-i),mix=q=>q[i]+(q[i+1]-q[i])*f,ra=mix(G.r1),rb=mix(G.r2),x=G.x0+G.w*(S.k+.5);
    S.a2+=d*(ra+.6)/(rb+.6);S.t+=d*(ra+.6);const b=KIN.flat(x,G.zu,G.zl,ra,rb);
    return{j:{a:phi,b:S.a2},ra,rb,x,L:b.L,k:S.k,belts:[{id:'belt',pts:b.pts,w:b.w,travel:S.t,L:b.L,flat:true}],read:`step ${Math.round(S.k)+1} · driven shaft ${((ra+.6)/(rb+.6)).toFixed(2)}× driver speed`};},
  output(){return this.S.a2/TAU;},
  draw(){const g=this.g,G=this.G,V=KIN.view(400,498,2.75);frame2(V);
    KIN.shaftX(V,-70,62,G.zu,4,g.j.a);KIN.shaftX(V,-62,70,G.zl,4,g.j.b);
    for(let k=0;k<4;k++){const x=G.x0+k*G.w;KIN.drum(V,x,x+G.w,G.zu,()=>G.r1[k],g.j.a,C['brass-fill'],{n:1});KIN.drum(V,x,x+G.w,G.zl,()=>G.r2[k],g.j.b,C['steel-fill'],{n:1});}
    belt2(this,V,g);label('DRIVER',V.X(-74),V.Z(G.zu),'right');label('DRIVEN',V.X(76),V.Z(G.zl));},
  reads(v){const g=this.g;return[['Belt on step',`${Math.round(g.k)+1} of 4`],['Speed ratio',`1 : ${((g.ra+.6)/(g.rb+.6)).toFixed(2)}`],['Belt length',`${this.G.L.toFixed(0)} mm on every step`],['Driven speed',rpmOf(Math.abs(v))]];}});

/* ===== 9 · 10 — cone pulleys: straight cones, and cones shaped so that the belt stays equally tight ===== */
function cones3(n,shaped){reg3(n,{outLabel:'Speed ratio',params:[{id:'m',type:'toggle',label:'Belt fork',options:[[1,'Automatic'],[0,'Set by hand']],value:1},{id:'f',label:'Belt position (by hand)',min:0,max:100,step:1,value:30,fmt:v=>v+' % along'}],
  G:{...SP,H:80,ra:31,rb:13,shaped},
  rad(x){const G=this.G,f=clamp((x+G.H/2)/G.H,0,1);if(!shaped)return[G.ra+(G.rb-G.ra)*f,G.rb+(G.ra-G.rb)*f];
    /* the driven shaft must lose speed in proportion to the winding diameter: r2/r1 rises in equal steps, at constant belt length */
    const L=this.L0||(this.L0=KIN.openL(G.ra,G.rb,G.C)),i0=G.rb/G.ra,i=i0+(1/i0-i0)*f;let lo=4,hi=60;for(let k=0;k<50;k++){const m=(lo+hi)/2;if(KIN.openL(m,i*m,G.C)>L)hi=m;else lo=m;}return[lo,i*lo];},
  slope(x){const a=this.rad(x-.5),b=this.rad(x+.5);return[Math.atan(b[0]-a[0]),Math.atan(b[1]-a[1])];},
  kin(phi,P,S){const G=this.G,d=KIN.step(S,phi),ad=Math.abs(d),lim=G.H/2-6;const tgt=P.m?-lim*Math.cos(phi/9):-lim+2*lim*P.f/100;if(S.x===undefined){S.x=tgt;S.a2=0;S.t=0;}
    S.x=KIN.toward(S.x,tgt,ad*7);const x=S.x,[ra,rb]=this.rad(x),[b1,b2]=this.slope(x),r=(ra+.6)/(rb+.6);S.a2+=d*r;S.t+=d*(ra+.6);const b=KIN.flat(x,G.zu,G.zl,ra,rb,{b1,b2,lift:.35/* the belt bears on its wide edge, so its middle rides slightly proud */});
    const Lm=this.Lm||(this.Lm=(()=>{const q=this.rad(0);return KIN.openL(q[0],q[1],G.C);})());
    return{j:{a:phi,b:S.a2,fx:x},ra,rb,x,r,dL:KIN.openL(ra,rb,G.C)-Lm,belts:[{id:'belt',pts:b.pts,w:b.w,travel:S.t,L:b.L,flat:true}],read:`belt ${Math.round((x+lim)/(2*lim)*100)} % along · driven shaft ${r.toFixed(2)}× driver speed`};},
  output(){return this.g.r;},
  draw(){const g=this.g,G=this.G,V=KIN.view(400,498,2.75),h=G.H/2;frame2(V);const top=fork2(V,g.x);
    KIN.shaftX(V,-70,62,G.zu,4,g.j.a);KIN.shaftX(V,-62,70,G.zl,4,g.j.b);
    KIN.drum(V,-h,h,G.zu,x=>this.rad(x)[0],g.j.a,C['brass-fill']);KIN.drum(V,-h,h,G.zl,x=>this.rad(x)[1],g.j.b,C['steel-fill']);
    belt2(this,V,g);top();label('DRIVER',V.X(-74),V.Z(G.zu),'right');label('DRIVEN',V.X(76),V.Z(G.zl));label('BELT FORK',V.X(-60),V.Z(G.zl+G.C/2),'right');},
  reads(){const g=this.g;return[['Speed ratio',`1 : ${g.r.toFixed(2)}`],['Belt slack or stretch',shaped?'none: cones are shaped for it':`${Math.abs(g.dL).toFixed(1)} mm from the middle`],['Change','smooth, no steps'],['Shape',shaped?'concave driver, convex driven':'straight cones']];}});}
cones3(9,false);cones3(10,true);
