(function(){const K=window.CAD.K,PK=window.PK,M4=K.M4,PI=Math.PI,TAU=2*PI;const mod=(a,n)=>((a%n)+n)%n;const ropeThru=(...a)=>window.MB.ropeThru(...a);
/* ===== printable models 81–115 ===== */
const U=PK.U,{Sh}=PK;PK._S(0.3);
const pxPoly=(pts,holes=[[0,0]])=>({o:pts,h:holes.map(h=>Sh.hole(h[0],h[1],h[2]))});
const rotPts=(pts,a,dx=0,dy=0)=>pts.map(([x,y])=>[x*Math.cos(a)-y*Math.sin(a)+dx,x*Math.sin(a)+y*Math.cos(a)+dy]);
/* offset a closed polyline (px) by d along its normals */
function offsetLoop(pts,d){const n=pts.length,o=[];let A=0;for(let i=0;i<n;i++){const a=pts[i],b=pts[(i+1)%n];A+=a[0]*b[1]-b[0]*a[1];}const s=A>0?1:-1;
  for(let i=0;i<n;i++){const p=pts[(i-1+n)%n],q=pts[(i+1)%n],t=[q[0]-p[0],q[1]-p[1]],l=Math.hypot(t[0],t[1])||1;o.push([pts[i][0]+s*t[1]/l*d,pts[i][1]-s*t[0]/l*d]);}return o;}
/* plate with a groove (not through): solid lower layer, upper layer with the groove cut (island kept) */
function pip(pt,poly){let c=false;for(let i=0,j=poly.length-1;i<poly.length;j=i++){const a=poly[i],b=poly[j];if((a[1]>pt[1])!==(b[1]>pt[1])&&pt[0]<(b[0]-a[0])*(pt[1]-a[1])/(b[1]-a[1])+a[0])c=!c;}return c;}
function groovedPlate(outline,center,w,holes=[[0,0]]){const out=offsetLoop(center,w/2),inn=offsetLoop(center,-w/2);const O1=pip(holes[0]||[0,0],out)?out:inn;/* make sure 'out' is the larger loop */
  const area=q=>{let a=0;for(let i=0;i<q.length;i++){const u=q[i],v=q[(i+1)%q.length];a+=u[0]*v[1]-v[0]*u[1];}return Math.abs(a);};const big=area(out)>area(inn)?out:inn,small=big===out?inn:out;
  const hin=holes.filter(h=>pip(h,small)),hout=holes.filter(h=>!pip(h,big));const H=hs=>hs.map(h=>Sh.hole(h[0],h[1],h[2]));
  return K.merge(PK.ext({o:outline,h:H(holes)},0,2.2),PK.ext({o:outline,h:[...H(hout),big]},2.2,PK.TH),PK.ext({o:small,h:H(hin)},2.2,PK.TH));}
const peg=(r=2,h=PK.TH+PK.GAP+2)=>K.cyl(r,0,h,20);
/* ---------- 95 swash plate ---------- */
{const al=0.38,R=34,H0=U.BT+30;const disk=K.merge(K.prism(K.circle(R,64),[U.octa(U.SH+0.12)],-2,2));
 for(const n of [272])PK.defS(n,{summary:n===272?'A bevelled disk cam: the disk is set aslant on its shaft, so a rod resting on its face in guides is pushed up and let down once every turn.':'An oblique (swash) disk on an upright shaft: a rod resting on it, held in guides, rises and falls once per turn as the tilted face passes under it.',cam:{yaw:0.6,pitch:0.4},
  base:()=>{const x=R*0.75,tab=z=>K.prism([[x-8,-16],[x+8,-16],[x+8,8],[x-8,8]],[K.circle(2.9,20,x,0)],z,z+4);return[U.plate(-44,-30,44,30),U.post(0,0,H0-16,U.BT+2),K.box(16,5,0,108,x,-18),tab(76),tab(104)];},
  parts:[{id:'d',name:'Swash disk on its hub',role:'driver',mesh:K.merge(disk,K.prism(K.circle(5,24),[K.circle(U.SHB,24)],-14,0))},{id:'r',name:'Push rod with rounded foot',role:'driven',mesh:K.merge(K.cyl(2.4,0,70,20),K.lathe([[0.01,-3],[3,-2],[3.5,0],[0.01,0]],20))},{id:'k',name:'Knob',role:'driver',mesh:K.cyl(4,0,8,24)}],
  pose(phi){const n=[Math.sin(al)*Math.cos(phi),Math.sin(al)*Math.sin(phi),Math.cos(al)],x=R*0.75,h=H0-(x*n[0])/n[2];return{d:U.at([0,0,H0],n,phi,[Math.cos(phi),Math.sin(phi),0]),r:K.M4.T(x,0,h+2),k:K.M4.T(0,0,H0+4)};},
  read:phi=>'rod rises and falls once a turn',drive:'Turn the disk; the rod goes up and down.'});}
/* ---------- screws: threaded rod in end bearings, a nut that cannot turn rides along ---------- */
function screwModel(n,o){const p=o.p||4,rp=5,L=o.L||90,H=U.BT+12,nutL=12,thOf=o.th||((g)=>g.th??g.phi);
  const parts=[{id:'sc',name:o.screwName||'Lead screw',role:'driver',mesh:U.worm(rp,p,L,o.wopt||{})},{id:'n',name:'Nut (internal thread)',role:'driven',mesh:U.nut(rp,p,nutL,20,20,o.wopt||{})},{id:'s',name:'Shaft through the screw',mesh:U.shaft(L+40)},{id:'k',name:'Hand crank',role:'driver',mesh:U.crank()}];
  if(o.extra)parts.push(...o.extra.parts);
  PK.defS(n,{summary:o.summary,cam:{yaw:0.5,pitch:0.45},
    base:()=>[U.plate(-L/2-22,-24,L/2+22,24),U.wall(-L/2-6,0,'x',[[0,H]],18,5,H+8),U.wall(L/2+6,0,'x',[[0,H]],18,5,H+8),K.box(L,4,U.BT,U.BT+2,0,-12),K.box(L,4,U.BT,U.BT+2,0,12),...(o.extra&&o.extra.base?o.extra.base(H):[])],
    parts,
    pose(phi,g,sim){const th=thOf(g,sim),x=Math.max(-L/2+nutL,Math.min(L/2-nutL,p*th/TAU*(o.k||1)))-nutL/2;const out={sc:U.at([-L/2,0,H],[1,0,0],th,[0,0,1]),n:K.M4.mul(K.M4.T(x,0,H),K.M4.mul(K.M4.Ry(PI/2),K.M4.Rz(PI/2))),s:U.shaftAt([0,0,H],[1,0,0],th),k:U.at([-L/2-14,0,H],[-1,0,0],-th,[0,0,1])};
      if(o.extra&&o.extra.pose)Object.assign(out,o.extra.pose(th,x+nutL/2,H,g));return out;},
    read:(phi,g,)=>'',drive:'Turn the crank: the nut travels one thread pitch per turn.'});}
screwModel(111,{summary:'The differential (micrometer) screw: one rod has two threads of different pitch. It screws through the fixed nut with one and carries the moving nut with the other, so each turn moves the carriage by only the difference of the pitches: very fine and very strong.',k:0.15});
screwModel(266,{summary:'Two screws of different pitch on one spindle: one works in the fixed frame, the other in the moving bearing, so each turn moves the bearing by only the difference of the pitches.',k:0.15});
screwModel(285,{summary:'A screw moving the lathe spindle along: each turn advances it by the pitch.'});
/* ---------- 112 Persian drill ---------- */
{const lead=26,rp=4,L=80;
 PK.defS(112,{summary:'The Persian drill: the stock has a very steep thread and turns freely in its head. Sliding the button up and down the stock spins it first one way and then the other.',cam:{yaw:0.5,pitch:0.25},
  base:()=>[U.plate(-24,-24,24,24),U.post(0,0,U.BT+8,U.BT+3)],
  parts:[{id:'st',name:'Drill stock (steep thread)',role:'driven',mesh:U.worm(rp,lead,L,{depth:1.6})},{id:'b',name:'Button (nut)',role:'driver',mesh:U.nut(rp,lead,8,16,16,{depth:1.6})},{id:'h',name:'Head (turns freely on top)',role:'frame',mesh:K.lathe([[2.4,0],[8,0],[8,6],[2.4,6]],40)}],
  pose(phi,g){const a=(g.a||0)*TAU,y=(g.y||0);return{st:K.M4.mul(K.M4.T(0,0,U.BT+3),K.M4.Rz(a)),b:K.M4.T(0,0,U.BT+18+y*44),h:K.M4.T(0,0,U.BT+3+L+0.5)};},drive:'Hold the head, slide the button up and down: the stock spins back and forth.'});}
/* ---------- 113 rack and pinion, 114 part pinion in a double rack frame, 115 two wheels on a double rack, 84 cam-shifted frame ---------- */
{const P=[400,220],m=6,y=P[1]+60;PK.def(113,{S:0.3,summary:'Rack and pinion: turning the 20-tooth pinion moves the rack straight; pushing the rack turns the pinion.',
  parts:[{id:'p',name:'Pinion, 20 teeth',role:'driver',layer:0,shape:S=>S.gear(60,20),bosses:[[36,0,14,3.5]]},{id:'r',name:'Rack',role:'driven',layer:0,shape:S=>{const R=S.rack(-300,300,m,28,{c0:0});return{o:R.o,h:[]};}}],
  ground:[[P[0],P[1],0,0]],fixed:[{shape:S=>S.rect(620,8,400,y+1.25*m+28+6),l1:0}],
  pose(g){return{p:[P[0],P[1],g.th+PI/2+PI/20],r:[400+g.x,y,0]};},drive:'Turn the pinion by its knob, or slide the rack.'});}
{const P=[400,260],r=50,m=5;
 for(const n of [114,199])PK.def(n,{S:0.3,summary:'A pinion with teeth on half its rim works inside a frame with a rack along the top and another along the bottom. It drives the frame one way with the upper rack, then the other way with the lower: steady turning becomes straight back-and-forth motion.',
  parts:[{id:'p',name:'Half-toothed pinion',role:'driver',layer:0,shape:S=>{const o=S.gearOutline(r,20),rr=r-1.25*m;return{o:o.map(q=>{const t=Math.atan2(q[1],q[0]);if(Math.sin(t)<=0.02)return q;const R=Math.min(Math.hypot(q[0],q[1]),rr);return[R*Math.cos(t),R*Math.sin(t)];}),h:[S.hole(0,0)]};},bosses:[[0,-25,14,3.5]]},
    {id:'f',name:'Double rack frame',role:'driven',layer:0,shape:S=>{const xl=140,xr=660,c0=400,up=S.rack(-260,260,m,0,{c0:0,down:true}),lo=S.rack(-260,260,m,0,{c0:0});return{o:[[xl-16-400,-r-36],[xr+16-400,-r-36],[xr+16-400,r+36],[xl-16-400,r+36]],h:[[[-260,-r+1.25*m],[260,-r+1.25*m],[260,r-1.25*m],[-260,r-1.25*m]]]};}},
    {id:'tr',name:'Upper rack strip (glue in the frame)',role:'driven',layer:0,shape:S=>{const R=S.rack(-260,260,m,10,{c0:0,down:true});return{o:R.o,h:[]};}},{id:'br',name:'Lower rack strip (glue in the frame)',role:'driven',layer:0,shape:S=>{const R=S.rack(-260,260,m,10,{c0:0});return{o:R.o,h:[]};}}],
  ground:[[P[0],P[1],0,0]],fixed:[{shape:S=>S.rect(40,8,60,P[1]-r-46),l1:0},{shape:S=>S.rect(40,8,60,P[1]+r+46),l1:0}],
  pose(g){return{p:[P[0],P[1],g.phi],f:[P[0]+g.x,P[1],0],tr:[P[0]+g.x,P[1]-r,0],br:[P[0]+g.x,P[1]+r,0]};},drive:'Turn the pinion by its knob.'});}
{const R=60,Z=24,m=2*R/Z,y0=270;PK.def(115,{S:0.3,summary:'Two equal wheels, one above and one below, drive a rack toothed on both edges. Each side of the rack gets the same force and speed.',
  parts:[{id:'a',name:'Upper wheel',role:'driver',layer:0,shape:S=>S.gear(R,Z),bosses:[[36,0,14,3.5]]},{id:'b',name:'Lower wheel',role:'driver',layer:0,shape:S=>S.gear(R,Z)},
    {id:'r',name:'Double rack',role:'driven',layer:0,shape:S=>{const L=230,up=S.rack(-L,L,m,0,{c0:0}).o.filter((p,i,a)=>i<a.length-2),dn=S.rack(-L,L,m,0,{c0:0,down:true}).o;return{o:[...up.map(([x,yy])=>[x,yy-18]),...dn.filter((p,i,a)=>i<a.length-2).map(([x,yy])=>[x,yy+18]).reverse()],h:[]};}}],
  ground:[[400,y0-R-18,0,0],[400,y0+R+18,0,0]],fixed:[{shape:S=>S.rect(30,8,120,y0-24),l1:0},{shape:S=>S.rect(30,8,120,y0+24),l1:0},{shape:S=>S.rect(30,8,680,y0-24),l1:0},{shape:S=>S.rect(30,8,680,y0+24),l1:0}],
  pose(g){const a=g.x/R;return{a:[400,y0-R-18,a+PI/2],b:[400,y0+R+18,-a+PI/2+PI/Z],r:[400+g.x,y0,0]};},drive:'Turn one wheel by its knob; the rack slides and turns the other.'});}
for(const n of [139]){const sim=window.MB.SIMS[n];const P=[400,270],rp=50,m=5;
 PK.def(n,{S:0.3,summary:n===84?'A frame with a rack on the inside of its top and another on its bottom hangs from a rod. Raising or lowering the rod puts the turning pinion into one rack or the other (or neither), so the frame is driven left, right or not at all: Brown’s link from a governor to a throttle.':'A pinion works inside a frame with racks top and bottom; the frame rises and falls so the pinion engages each rack in turn and drives it back and forth.',
  parts:[{id:'p',name:'Pinion, 20 teeth',role:'driver',layer:0,shape:S=>S.gear(rp,20),bosses:[[30,0,14,3.5]]},{id:'f',name:'Rack frame',role:'driven',layer:0,shape:S=>({o:[[-260,-rp-50],[260,-rp-50],[260,rp+56],[-260,rp+56]],h:[[[-250,-rp-6.25],[250,-rp-6.25],[250,rp+12+6.25],[-250,rp+12+6.25]]]})},
    {id:'tr',name:'Upper rack (glue in)',role:'driven',layer:0,shape:S=>({o:S.rack(-250,250,m,4,{c0:0,down:true}).o,h:[]})},{id:'br',name:'Lower rack (glue in)',role:'driven',layer:0,shape:S=>({o:S.rack(-250,250,m,4,{c0:0}).o,h:[]})}],
  ground:[[P[0],P[1],0,0]],
  pose(g){const dy=g.top?0:-12,c=g.top?0:PI*m/2;return{p:[P[0],P[1],g.phi],f:[P[0]+g.x,P[1]+dy,0],tr:[P[0]+g.x+c,P[1]+dy-rp,0],br:[P[0]+g.x+c,P[1]+dy+rp+12,0]};},drive:'Turn the pinion; shift the frame up or down to change which rack it drives.'});}

})();
