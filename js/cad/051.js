(function(){const K=window.CAD.K,PK=window.PK,M4=K.M4,PI=Math.PI,TAU=2*PI;const mod=(a,n)=>((a%n)+n)%n;const ropeThru=(...a)=>window.MB.ropeThru(...a);
/* ===== printable models 51–80 ===== */
const U=PK.U,{Sh}=PK;PK._S(0.3);
const pxPoly=(pts,holes=[[0,0]])=>({o:pts,h:holes.map(h=>Sh.hole(h[0],h[1],h[2]))});
const studShape=(rs)=>Sh.disk(rs);
/* ---------- Geneva-type one-tooth drives 68, 69, 241 ---------- */
for(const n of [241,211,212,213,214,215,364,398]){const sim=window.MB.SIMS[n];if(!sim||!sim.wheel)continue;const w=sim.wheel(),D=sim.D,Wc=sim.Wc,lk=window.MB.lockDiskPts;
  const parts=[{id:'w',name:n>=212?'Star wheel, four slots and one blank place':`Driven wheel, ${sim.N} slots`,role:'driven',layer:1,shape:pxPoly(w.pts)},{id:'a',name:sim.tooth?'Driving arm with tooth':'Driving arm with pin',role:'driver',layer:0,shape:S=>S.lever([[0,0,18],[sim.r,0,14]],[[0,0]]),bosses:[[sim.r,0,PK.TH+PK.GAP,sim.pr*0.3],[-14,0,16,3.5]]}];
  if(sim.lock)parts.push({id:'l',name:'Locking disk',role:'driver',layer:1,shape:pxPoly(lk(sim.RL,sim.d,sim.Ro+4)),note:'glue onto the arm, cut-out over the tooth'});
  const ext={364:'A small wheel with a roller steps a larger wheel round by its slots: each turn of the small wheel the roller enters a slot and moves the large wheel one twelfth of a turn, and between steps the small wheel’s round rim sits in a hollow of the large wheel and locks it.',398:'A stop-start drive: the pin on the driving arm enters one of four slots and turns the wheel a quarter turn; for the rest of the turn the round rim of the locking cam sits in a hollow of the wheel and holds it still.'};
  PK.def(n,{S:0.3,summary:ext[n]?ext[n]:n>=212?'A Geneva stop, as used to limit the winding of a watch. The finger on the arbor moves the star one place per turn while the arbor’s round rim locks it between steps; the fifth place on the star has no slot, so after four steps the finger meets solid rim and the arbor can turn no further.':n===211?'A Geneva drive: the pin on the arm enters one of four slots and turns the wheel a quarter turn; for the rest of the turn the round rim of the locking disk sits in a hollow of the wheel and holds it still.':sim.lock?`A one-tooth drive with a locking rim. The tooth on the arm enters a slot and turns the wheel one ${sim.N}th of a turn; for the rest of the turn the round rim of the locking disk sits in a hollow of the wheel and holds it still.`:'A single tooth on the arm enters a slot and turns the wheel one sixth of a turn, once per revolution.',
    parts,ground:[[D[0],D[1],0,sim.lock?1:0],[Wc[0],Wc[1],1,1]],pose(g){const ar=g.a??g.phi,o={w:[Wc[0],Wc[1],g.w],a:[D[0],D[1],ar]};if(sim.lock)o.l=[D[0],D[1],ar];return o;},drive:'Turn the arm by its knob.'});}
/* ---------- lever-and-pawl ratchets (73, 75, 79 and later users), from the simulation's own layout ---------- */
function leverPawlModel(n){const sim=window.MB.SIMS[n];if(!sim||!sim.o)return;const o=sim.o;if(o.rack)return;const O=o.O||[380,300],N=o.N||20,rr=90,rt=112,dir=sim.P&&sim.P.dir!==undefined?sim.P.dir:1,L=rt+90,sawR=window.MB.sawR;
  const arms=o.double?[0,PI]:[0];const Cc=[O[0]+260,O[1]-60];const ha=PI*0.9,HQ=[O[0]+(rt+50)*Math.cos(ha-0.4),O[1]+(rt+50)*Math.sin(ha-0.4)];
  const parts=[{id:'w',name:`Ratchet wheel, ${N} teeth`,role:'driven',layer:1,shape:S=>S.ratchet(rt,N,rt-rr,-dir)},
    {id:'lv',name:o.double?'Lever with two arms':'Lever',role:'link',layer:0,shape:S=>S.lever(o.double?[[0,-L,8],[0,rt+40,8],[0,0,16]]:[[0,-L,8],[0,0,16]],[[0,0]]),pins:[[0,-(rt+40),1],...(o.double?[[0,rt+40,1]]:[]),...(o.crank?[[0,-L,1]]:[])]},
    {id:'p',name:'Driving pawl',role:'link',layer:1,qty:arms.length,shape:S=>S.lever([[0,0,7],[44,0,5]],[[0,0]])},{id:'h',name:'Holding pawl',role:'link',layer:1,shape:S=>S.lever([[0,0,7],[50,0,5]],[[0,0]])}];
  const ground=[[O[0],O[1],0,1],[HQ[0],HQ[1],1,1]];
  if(o.crank){parts.push({id:'cd',name:'Crank disk',role:'driver',layer:0,shape:S=>S.disk(50),pins:[[40,0,1]],bosses:[[-30,0,12,3.5]]},{id:'rod',name:'Connecting rod',role:'link',layer:1,shape:S=>S.bar(Math.hypot(Cc[0]-O[0],Cc[1]-O[1]+L),10)});ground.push([Cc[0],Cc[1],0,0]);}
  else parts[1].bosses=[[0,-L+10,14,3.5]];
  PK.def(n,{S:0.3,summary:o.double?'A lever with two arms carries a pawl on each: whichever way it swings, one pawl is pushing, so the ratchet wheel turns on both strokes. A holding pawl stops it running back.':'A lever swinging on the wheel’s own centre carries a pawl that pushes the ratchet round on the forward stroke and slides back over the teeth on the return; a holding pawl stops the wheel running back.'+(o.crank?' A crank and connecting rod rock the lever.':''),
    parts,ground,
    pose(g,s){const out={w:[O[0],O[1],-dir*s.w*-1*-1*-1],lv:[O[0],O[1],g.a+PI/2*0],p:[],h:null};
      const tip=(ta)=>{const r=sawR(ta-dir*s.w,N,rr,rt);return[O[0]+r*Math.cos(ta),O[1]+r*Math.sin(ta)];};
      for(const off of arms){const la=-PI/2+g.a+off,H=[O[0]+(rt+40)*Math.cos(la),O[1]+(rt+40)*Math.sin(la)],T=tip(la+0.32*dir);out.p.push([H[0],H[1],Math.atan2(T[1]-H[1],T[0]-H[0])]);}
      const T=tip(ha);out.h=[HQ[0],HQ[1],Math.atan2(T[1]-HQ[1],T[0]-HQ[0])];
      if(o.crank){const pin=[Cc[0]+40*Math.cos(g.phi),Cc[1]+40*Math.sin(g.phi)],la=-PI/2+g.a,E=[O[0]+L*Math.cos(la),O[1]+L*Math.sin(la)];out.cd=[Cc[0],Cc[1],g.phi];out.rod=[pin[0],pin[1],Math.atan2(E[1]-pin[1],E[0]-pin[0])];}
      return out;},drive:o.crank?'Turn the crank disk by its knob.':'Rock the lever by its knob.'});}
for(const n of [155,235,284,415,389])leverPawlModel(n);
/* ---------- double-pawl lever (77, 78) ---------- */
for(const n of [206,236]){const sim=window.MB.SIMS[n];if(!sim)continue;const C0=sim.Cc,A=sim.A,N=sim.N,sawR=window.MB.sawR;const H0=sim.H(0);const LaH=Math.hypot(H0[0]-A[0],H0[1]-A[1]);
  PK.def(n,{S:0.3,summary:'A lever hung beside the ratchet carries two pawls on one pin. On one stroke the upper pawl pushes the teeth, on the other the lower, hooked pawl pulls them, so the wheel keeps turning the same way on both strokes.',
    parts:[{id:'w',name:`Ratchet wheel, ${N} teeth`,role:'driven',layer:1,t:2,shape:S=>S.ratchet(sim.rt,N,sim.rt-sim.rr,1)},{id:'lv',name:'Rocking lever',role:'driver',layer:0,shape:S=>S.lever([[0,0,14],[LaH*1.25,0,8]],[[0,0]]),pins:[[LaH,0,2]],bosses:[[LaH*1.22,0,14,3.5]]},
      {id:'pu',name:'Upper pawl (pushes)',role:'link',layer:1,shape:S=>S.lever([[0,0,7],[150,0,5]],[[0,0]])},{id:'pl',name:'Lower pawl (hooked, pulls)',role:'link',layer:2,shape:S=>S.lever([[0,0,7],[150,0,5]],[[0,0]])}],
    ground:[[C0[0],C0[1],1,2],[A[0],A[1],0,0]],
    pose(g,s){const H=g.H,o={w:[C0[0],C0[1],-s.W],lv:[A[0],A[1],Math.atan2(H[1]-A[1],H[0]-A[0])]};for(const [id,sg] of [['pu',-1],['pl',1]]){const ta=sg*0.72,r=sawR(ta+s.W,N,sim.rr,sim.rt)+1,T=[C0[0]+r*Math.cos(ta),C0[1]+r*Math.sin(ta)];o[id]=[H[0],H[1],Math.atan2(T[1]-H[1],T[0]-H[0])];}return o;},drive:'Rock the lever by its knob.'});}
/* ---------- 55 wheel with outer and inner teeth driving two pinions ---------- */
{const O=[400,260];for(const n of [200])PK.def(n,{S:0.25,summary:'One wheel carries teeth on its rim and a ring of teeth inside. A pinion on the rim turns five times as fast the opposite way; a pinion inside the ring turns three times as fast the same way, so one wheel gives two different speeds.',
  parts:[{id:'w',name:'Wheel, 60 outer teeth',role:'driver',layer:1,shape:S=>S.gear(150,60,{lighten:false}),bosses:[[120,0,12,3.5]]},{id:'r',name:'Inner ring, 36 teeth (glue under the wheel)',role:'driver',layer:0,shape:S=>({o:S.circle(118,96),h:S.ring(90,36,118).h})},
    {id:'a',name:'Outer pinion, 12 teeth',role:'driven',layer:1,shape:S=>S.gear(30,12)},{id:'b',name:'Inner pinion, 12 teeth',role:'driven',layer:0,shape:S=>S.gear(30,12)}],
  ground:[[O[0],O[1],0,1],[O[0]+180,O[1],1,1],[O[0]-60,O[1],0,0,false]],
  pose(g){return{w:[O[0],O[1],g.phi],r:[O[0],O[1],g.phi+PI/36],a:[O[0]+180,O[1],g.a+PI/12],b:[O[0]-60,O[1],g.b]};},drive:'Turn the big wheel by its knob; watch the two pinions.'});}
/* ---------- 56 back-gear throw-out ---------- */
/* ---------- 57 sun, planets and ring ---------- */
/* ---------- 58, 59, 60 belt shifting between fast and loose pulleys ---------- */
/* ---------- 61, 62 bevel differential with a carrier ring ---------- */
for(const n of [226,495,503,506]){const Z=18,Rp=18,d=PI/4,f=7,Hc=U.BT+Rp+20,zt=f*Math.cos(d),Lp=Rp/Math.tan(d),Rr=Lp+12;
  const carrier=K.merge(K.prism(K.circle(Rr+5,64),[K.circle(Rr-3,64)],-3,3),...[0,PI].map(a=>K.xf(K.prism([[-4,-3],[4,-3],[4,3],[-4,3]],[],Lp-zt-4,Rr),K.M4.mul(K.M4.Rz(a),K.M4.mul(K.M4.Ry(PI/2),K.M4.T(0,0,0))))));
  PK.defS(n,{summary:({226:'Six bevels on a turning frame: one side wheel is held, the frame carries the pinions round it, and the other side wheel runs at twice the frame’s speed.',495:'Bevel epicyclic gearing: one side bevel held, the carrier with its two pinions driven, and the other side bevel turned at twice the carrier speed.',503:'A bevel differential: two side bevels and two pinions on a carrier ring. The carrier always turns at the average of the two side bevels.',506:'The epicyclic train driven from both ends: the carrier runs at the mean of the two side bevels, so the drives add or subtract.'})[n]||(n===61?'A bevel differential: two side bevels on one axis and two pinions on a carrier ring between them. Turn the left shaft with the right one held and the carrier turns at half speed; turn both together and it turns with them. Brown used it for single and double speed.':'The same differential with the second side wheel driven too (Brown by a belt): the carrier runs at the average of the two side wheels, so adding or subtracting the second drive changes the output speed.'),
    cam:{yaw:0.35,pitch:0.35},base:()=>[U.plate(-78,-Rr-14,78,Rr+14),U.wall(-Lp-8,0,'x',[[0,Hc]]),U.wall(-62,0,'x',[[0,Hc]]),U.wall(Lp+8,0,'x',[[0,Hc]]),U.wall(62,0,'x',[[0,Hc]])],
    parts:[{id:'a',name:'Left bevel (input)',role:'driver',mesh:U.bevel(Rp,Z,d,f)},{id:'b',name:'Right bevel',role:'driven',mesh:U.bevel(Rp,Z,d,f)},{id:'p',name:'Pinion (turns on the carrier spoke)',role:'link',qty:2,mesh:U.bevel(Rp,Z,d,f,{bore:'round'})},
      {id:'c',name:'Carrier ring with two spokes',role:'driven',mesh:carrier,note:'print flat; the spokes are the pinion axles'},{id:'sa',name:'Left shaft',mesh:U.shaft(60)},{id:'sb',name:'Right shaft',mesh:U.shaft(60)},{id:'ka',name:'Crank, left',role:'driver',mesh:U.crank()},{id:'kb',name:'Crank, right',role:'driver',mesh:U.crank()}],
    pose(phi,g){const a=g.a||0,b=g.b||0,c=g.c||0,rd=[0,Math.cos(c),Math.sin(c)];return{a:U.at([-Lp,0,Hc],[1,0,0],a,[0,0,1]),b:U.at([Lp,0,Hc],[-1,0,0],-b+PI/Z,[0,0,1]),
      p:[1,-1].map(s=>U.at([rd[0]*s*Lp,rd[1]*s*Lp,Hc+rd[2]*s*Lp],[-rd[0]*s,-rd[1]*s,-rd[2]*s],s*(a-c),[1,0,0])),c:K.M4.mul(K.M4.mul(K.M4.T(0,0,Hc),K.M4.Rx(c)),K.M4.Ry(PI/2)),
      sa:U.shaftAt([-Lp-26,0,Hc],[1,0,0],a),sb:U.shaftAt([Lp+26,0,Hc],[1,0,0],b),ka:U.at([-66,0,Hc],[-1,0,0],-a),kb:U.at([66,0,Hc],[1,0,0],b)};},
    read:(phi,g)=>`left ${((g.a||0)/TAU).toFixed(2)} · right ${((g.b||0)/TAU).toFixed(2)} · carrier ${((g.c||0)/TAU).toFixed(2)} turns`,drive:'Turn one crank, then both, and watch the carrier ring.'});}
})();
