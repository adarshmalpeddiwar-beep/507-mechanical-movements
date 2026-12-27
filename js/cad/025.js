(function(){const K=window.CAD.K,PK=window.PK,M4=K.M4,PI=Math.PI,TAU=2*PI;const mod=(a,n)=>((a%n)+n)%n;const ropeThru=(...a)=>window.MB.ropeThru(...a);
/* ===== older printable models that share these forms ===== */
const U=PK.U,{Sh}=PK;
const v2=(a)=>[Math.cos(a),Math.sin(a),0];
/* 31 worm and worm wheel */
{const m=2,p=PI*m,rp=6,Zw=30,Rw=m*Zw/2,Hw=U.BT+12,Hc=Hw+rp+Rw,lam=Math.atan(p/(TAU*rp)),hw=8;
 for(const n of [202])PK.defS(n,{summary:n===202?'Brown’s modified worm and wheel: a single-start worm on a level shaft turns a 30-tooth wheel whose teeth lie along the thread, one tooth per turn of the worm, a steady and powerful 30 : 1 drive that cannot run backwards.':'A single-start worm on a level shaft drives a 30-tooth wheel above it. The wheel’s teeth are set at the worm’s lead angle so they lie along the thread. One turn of the worm moves the wheel one tooth: a 30 : 1 reduction that the wheel cannot drive backwards.',cam:{yaw:0.7,pitch:0.35},
  base:()=>[U.plate(-38,-20,38,46),U.wall(-2*p-4,0,'x',[[0,Hw]],18,5,Hw+6),U.wall(2*p+4,0,'x',[[0,Hw]],18,5,Hw+6),U.wall(0,14,'y',[[0,Hc]],18),U.wall(0,38,'y',[[0,Hc]],18)],
  parts:[{id:'wm',name:'Worm (single start)',role:'driver',mesh:U.worm(rp,p,4*p)},{id:'wh',name:'Worm wheel, 30 teeth',role:'driven',mesh:U.helical(Rw,Zw,hw,-hw*Math.tan(lam)/Rw,{seg:3})},
    {id:'sw',name:'Worm shaft',mesh:U.shaft(4*p+30)},{id:'sh',name:'Wheel shaft',mesh:U.shaft(50)},{id:'k',name:'Hand crank',role:'driver',mesh:U.crank()},{id:'col',name:'Collar',role:'small',qty:2,mesh:U.collar()}],
  pose(phi){const w=phi/Zw;return{wm:U.at([-2*p,0,Hw],[1,0,0],phi,[0,0,1]),wh:U.at([0,-hw/2,Hc],[0,1,0],w,[0,0,-1]),sw:U.shaftAt([-5,0,Hw],[1,0,0],phi),sh:U.shaftAt([0,21,Hc],[0,1,0],w),
    k:U.at([-2*p-14,0,Hw],[-1,0,0],-phi,[0,0,1]),col:[U.at([2*p+8,0,Hw],[1,0,0],phi),U.at([0,42,Hc],[0,1,0],w)]};},
  read:phi=>`worm ${(phi/TAU).toFixed(2)} turns · wheel ${(phi/TAU/Zw*360).toFixed(1)}°`,drive:'Turn the crank: thirty turns of the worm turn the wheel once. Try turning the wheel instead: it locks.'});}
/* ---------- planar models (canvas px, S mm/px) ---------- */
PK._S(0.3);
const pxPoly=(pts,holes=[[0,0]])=>({o:pts,h:holes.map(h=>Sh.hole(h[0],h[1],h[2]))});
/* 30, 38 non-circular gear pairs straight from the simulation's pitch curves */
for(const n of [209,429]){const sim=window.MB.OLD[n];if(!sim)continue;sim.ensurePC();const d=sim.d,F1=[400-d/2,265],F2=[400+d/2,265];const tc=window.MB.toothedCurve;
  PK.def(n,{S:0.3,summary:n===429?'Holly’s rotary engine: two elliptical pistons geared together on their foci turn in a close-fitting case. Steam pressing on the long side of one ellipse turns both; the pair stay in contact all the way round, so the steam is carried round and out. (Printed here as the two geared ellipses.)':n===209?'Two lobed wheels whose pitch curves are exact rolling partners, with teeth cut along them so the motion carries on past the points where plain rolling contact would slip: the driven wheel speeds up and slows down twice a turn.':n===30?'Two rounded-square gears whose pitch curves are exact rolling partners, so the teeth stay in mesh all the way round. The driven gear speeds up and slows down four times a turn.':'A gear that is round for half a turn and bulged for the rest, with its exact rolling partner: the driven gear runs at a steady speed for half the turn and a changing speed for the rest.',
    parts:[{id:'a',name:'Driving gear',role:'driver',layer:0,shape:pxPoly(tc(sim.pcA,0)),bosses:[[sim.pcA.P[0][0]*0.5,0,14,3.5]]},{id:'b',name:'Driven gear',role:'driven',layer:0,shape:pxPoly(tc(sim.pcB,sim.phB))}],
    ground:[[F1[0],F1[1],0,0],[F2[0],F2[1],0,0]],pose:g=>({a:[F1[0],F1[1],g.phi],b:[F2[0],F2[1],PI+g.a2]}),drive:'Turn the knob on the orange gear and watch the blue one speed up and slow down.'});}
/* 35 elliptical gear, pinion on a slide kept in mesh by a rubber band; 221/201/222 swing-arm versions */
for(const n of [221,222]){const sim=window.MB.OLD[n];if(!sim||!sim.pc)continue;const pc=sim.pc(),Rp=sim.Rp,F=sim.F,slot=n===35,tc=window.MB.toothedCurve;
  const R0=PK.runner(n);const g0=R0.at(0);const Q=sim.Q||[F[0]+200,F[1]-215];
  PK.def(n,{S:0.3,summary:slot?'An elliptical gear on a pin drives a 12-tooth pinion whose pin rides in a slide. A rubber band pulls the slide toward the gear, so the pinion follows the changing radius and stays in mesh; its speed rises and falls twice a turn.':'An irregular gear drives a pinion carried on a swinging arm. The arm lets the pinion follow the changing radius, and the pinion speeds up and slows down as it goes.',
    parts:[{id:'a',name:'Driving gear',role:'driver',layer:1,shape:pxPoly(tc(pc,0)),bosses:[[-30,0,14,3.5]]},{id:'p',name:'Pinion, 12 teeth',role:'driven',layer:1,shape:S=>S.gear(Rp,12)},
      slot?{id:'sl',name:'Slide',role:'link',layer:0,shape:S=>S.rect(44,34,0,0,[]),pins:[[-6,0,1]],bosses:[[14,0,10,2.2]]}:{id:'arm',name:'Swinging arm',role:'link',layer:0,shape:S=>S.bar(Math.hypot(g0.P[0]-Q[0],g0.P[1]-Q[1]),12),pins:[[Math.hypot(g0.P[0]-Q[0],g0.P[1]-Q[1]),0,1]]}],
    ground:slot?[[F[0],F[1],1,1],[F[0]+60,F[1]-46,1,1]]:[[F[0],F[1],1,1],[Q[0],Q[1],0,0]],
    fixed:slot?[{shape:S=>S.rect(330,10,F[0]+225,F[1]-22),l1:0},{shape:S=>S.rect(330,10,F[0]+225,F[1]+22),l1:0},{shape:S=>S.rect(14,54,F[0]+392,F[1]),l1:0}]:[],
    pose(g){const o={a:[F[0],F[1],g.phi],p:[g.P[0],g.P[1],g.pa]};if(slot)o.sl=[g.P[0]+6,g.P[1],0];else o.arm=[Q[0],Q[1],Math.atan2(g.P[1]-Q[1],g.P[0]-Q[0])];return o;},
    hardware:slot?['A small rubber band from the peg on the slide to the peg beside the gear, so it pulls the pinion into mesh.']:[],drive:'Turn the knob on the orange gear.'});}
/* 36, 192–194 mangle wheels: pins on a closed track at the pinion's exact pitch; the pinion's axle runs down into a groove that
   follows the track (an outer guide ring and an island, both glued to the wheel), so it keeps in mesh as it passes outside and inside */
for(const n of [192,193,194,371]){const sim=window.MB.OLD[n];if(!sim||!sim.geo)continue;const G=sim.geo,O=[400,300],S0=0.42;PK._S(S0);
 const pins=G.pins.map(p=>[p[0],p[1],PK.TH+PK.GAP-0.3,1.4]),Rw=G.Rw,gw=(PK.PINR*2+0.8)/S0,axR=PK.PINR,Hb=O[1]-G.Rm,win=G.q+(axR+0.6)/S0;
 const pin=K.merge(K.cyl(axR-0.05,0,PK.zl(4)-PK.zl(1)+3,24),K.cyl(5,PK.zl(4)-PK.zl(1)+3,PK.zl(4)-PK.zl(1)+10,32));
 PK.def(n,{S:S0,summary:({36:'A mangle wheel with a single row of pins. The pinion turns steadily one way; it drives the wheel round from outside the row, climbs round the end pin, and drives it back from inside. Its axle runs in a groove that follows the row, so it can never jump out of mesh.',
   192:'A mangle wheel whose outer and inner rows of pins are far apart, joined by round ends. Outside the outer row the wheel turns slowly; inside the inner row, faster: the speed changes through each swing. The pinion’s axle follows a groove beside the pins.',
   193:'A mangle wheel that swings nearly a whole turn each way: slowly while the pinion works outside the outer row of pins, faster while it works inside the inner row. The pinion’s axle follows a groove round the pin track.',
   194:'A mangle wheel with one row of pins, so the speed is the same both ways. The steadily turning pinion drives from outside the row one way and from inside it the other; its axle runs in a groove round the row.'})[n],
  parts:[{id:'w',name:'Mangle wheel',role:'driven',layer:0,shape:S=>S.disk(Rw,[[0,0]],120)},
   {id:'go',name:'Guide ring (glue to the wheel)',role:'driven',layer:1,shape:S=>({o:S.circle(Rw,120),h:[S.hole(0,0),G.loop(gw/2,40).slice().reverse()]})},
   {id:'gi',name:'Pin island (glue to the wheel)',role:'driven',layer:1,shape:S=>({o:G.loop(-gw/2,40),h:[]}),bosses:pins},
   {id:'p',name:`Pinion, ${G.Z} teeth`,role:'driver',layer:2,shape:S=>({o:S.gearOutline(G.rp,G.Z,{backlash:0.5}),h:[S.hole(0,0,(axR+0.05)/S0)]})},
   {id:'ax',name:'Pinion axle with knob (glue in the pinion)',role:'driver',layer:1,mesh:pin},
   {id:'br',name:'Bridge with window',role:'frame',layer:3,shape:S=>({o:[[O[0]-win-30,O[1]-Rw-34],[O[0]+win+30,O[1]-Rw-34],[O[0]+win+30,Hb+win+26],[O[0]-win-30,Hb+win+26]],h:[S.hole(O[0]-win-14,O[1]-Rw-18),S.hole(O[0]+win+14,O[1]-Rw-18),S.circle(win,64,O[0],Hb)]})}],
  ground:[[O[0],O[1],0,1],[O[0]-win-14,O[1]-Rw-18,3,3],[O[0]+win+14,O[1]-Rw-18,3,3]],
  pose(g){const P=[O[0]+g.pc[0],O[1]+g.pc[1]];return{w:[O[0],O[1],g.w],go:[O[0],O[1],g.w],gi:[O[0],O[1],g.w],p:[P[0],P[1],g.a],ax:[P[0],P[1],g.a],br:[0,0,0]};},
  drive:'Turn the pinion by the knob on its axle: the wheel swings one way, pauses while the pinion rounds the end of the track, then swings back.'});}
PK._S(0.3);
/* 40, 41 oblique and V-shaped teeth on parallel pins */
/* 44 stepped gears: three thin gears per wheel, each set on by a third of a tooth */
/* 45 grooved friction gearing */
/* 46 fusee and barrel on upright pins; the cord leaves the cone higher (smaller radius) while the spring is strong */
})();
