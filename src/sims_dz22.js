/* ================= REVISION 3 · 165 waved wheel, 167 drum turned by a sliding rod ================= */
const reg3=KIN.reg3,FX=KIN.fx,{Cc,Ch,Cr,Cn}=KIN.fm;
KIN.groove3(167,1,24,'the stud pushes on the sloping sides of the groove: rod to and fro, drum round and round',{W:66,xL:-66,xR:54,xa:32,xb:40});
reg3(165,{outLabel:'Bar, mm',G:{R:24,ri:17.5,ro:29.5,N:3,h:12,rr:7,z0:44.4,zv:69,zp:81.3,xp:110,xb:46,ys:4.2,za:112,yt:18},
  f(a){return this.G.h/2*(1-Math.cos(this.G.N*a));},
  rod(a){const G=this.G;let m=0;for(let k=-28;k<=28;k++){const d=k/28*G.rr;m=Math.max(m,this.f(a+d/G.R)+Math.sqrt(G.rr*G.rr-d*d));}return m;},
  kin(phi,P,S){const G=this.G,w=phi*.5,zc=G.zv+this.rod(-w)+.3,L=G.xp-G.R,t=Math.asin((zc-G.zp)/L),z=G.zp+(G.xp-G.xb)*Math.sin(t),up=this.rod(-w-.01)>this.rod(-w);const l=S.w===undefined?0:w-S.w;S.w=w;S.r=(S.r||0)+l*G.R/G.rr;return{j:{w,t:-t,z,r:S.r},zc,z,t,up,belts:[],read:`bar ${(z-G.zp).toFixed(1)} mm, ${up?'rising':'sinking'}`};},output(){return this.g.z-this.G.zp;},
  draw(){const g=this.g,G=this.G,V=KIN.view(330,470,2.75),X=V.X,Z=V.Z,br=C['brass-fill'];KIN.floor(V,-44,132,6);
    KIN.flatPart(V,this._p||(this._p={role:'frame',pr:[Ch([[G.xp,G.zp,14],[G.xb+6,G.za+4,18],[G.xb,8,6],[122,8,6]],0,8),Cn(Ch([[80,44,10],[104,44,10],[92,58,10]],-1,99))]}),0,0,0);
    ctx.beginPath();ctx.rect(X(-9),Z(44),18*V.s,38*V.s);paint(C.part,C.ink,1.2);ctx.beginPath();ctx.rect(X(-4),Z(G.za+22),8*V.s,(G.za+22-60)*V.s);paint(C.hi,C.ink,1.1);
    /* crown: back half first, then the front */const n=120;for(const pass of [0,1])for(let i=0;i<n;i++){const T=k=>pass?PI+k/n*PI:k/n*PI,h=t=>G.zv+this.f(t-g.j.w),a=T(i),b=T(i+1),r=G.ro,p=[[r*Math.cos(a),G.z0],[r*Math.cos(a),h(a)],[r*Math.cos(b),h(b)],[r*Math.cos(b),G.z0]];poly(p.map(v=>[X(v[0]),Z(v[1])]));ctx.closePath();const f=pass?br:C.part2;paint(f,f,.6);ctx.beginPath();ctx.moveTo(X(p[1][0]),Z(p[1][1]));ctx.lineTo(X(p[2][0]),Z(p[2][1]));ctx.strokeStyle=C.ink;ctx.lineWidth=pass?1.5:.9;ctx.stroke();if(!pass&&i===n-1){ctx.beginPath();ctx.rect(X(-4),Z(G.za+22),8*V.s,(G.za+22-G.zv+4)*V.s);paint(C.hi,C.ink,1.1);}}
    ctx.beginPath();ctx.moveTo(X(-G.ro),Z(G.zv+this.f(PI-g.j.w)));ctx.lineTo(X(-G.ro),Z(G.z0));ctx.lineTo(X(G.ro),Z(G.z0));ctx.lineTo(X(G.ro),Z(G.zv+this.f(-g.j.w)));paint(null,C.ink,1.5);
    ctx.beginPath();ctx.rect(X(-14),Z(G.za+8),(G.xb+32)*V.s,8*V.s);paint(C.part,C.ink,1.3);
    /* roller seen edge on, lever, bar */const c=Math.cos(g.t),s=Math.sin(g.t),W=(u,v)=>[X(G.xp-u*c-v*s),Z(G.zp+u*s*1-(-v)*c)],L=G.xp-G.R;const rc=(u0,u1,v,f)=>{poly([W(u0,v),W(u1,v),W(u1,-v),W(u0,-v)]);ctx.closePath();paint(f,C.ink,1.2);};rc(L+4,L-4,G.rr,C['steel-fill']);rc(L-4,L-9,2.9,C.hi);
    KIN.flatPart(V,this._b||(this._b={role:'driven',pr:[Cc(0,0,8,0,5.6),Cr(-6,6,-56,0,0,5.6)]}),G.xb,g.z,0);KIN.flatPart(V,this._g||(this._g={role:'frame',pr:[Cr(-11,11,-9,9,0,1,1)]}),G.xb,45,0);
    KIN.flatPart(V,this._l||(this._l={role:'link',pr:[Ch([[0,0,10],[-(L-14),0,6]],0,6)]}),G.xp,G.zp,-g.t);KIN.hub(V,G.xp,G.zp,0);circ(X(G.xb),Z(g.z),3.9*V.s);paint(C.hi,C.ink,1.1);
    {const q=Math.cos(g.j.w)*22;ctx.beginPath();ctx.rect(X(Math.min(0,q)-6),Z(G.za+16.6),(Math.abs(q)+12)*V.s,8*V.s);paint(C.brass,C.ink,1.1);ctx.beginPath();ctx.rect(X(q-6.5),Z(G.za+32),13*V.s,15*V.s);paint(C.hi,C.ink,1.1);}
    label('WHEEL WITH WAVED EDGE · driver',X(0),Z(30),'center');label('ROLLER',X(20),Z(103),'center');label('SWINGING ROD',X(90),Z(98),'center');label('UPRIGHT BAR',X(G.xb+16),Z(28));label('every wave lifts the roller once: the rod swings and the bar goes up and down',400,511,'center');},
  reads(){const g=this.g;return[['Waves','3'],['Strokes of the bar','3 a turn'],['Stroke','9 mm'],['Now',g.up?'rising':'sinking']];}});
