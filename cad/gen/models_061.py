from flat import *
from models_041 import bevelg,fpul,belt_parts,drv,cranks,ptr_d,flats
from models_011 import wormhalves,poly,teeth
MODELS={}
def F(*ns):
    for n in ns: MODELS[n]=(lambda n=n:flatmodel(n))
F(63,65,68,69,70,71)
R180=np.diag([-1,1,-1,1.]) # half a turn about the front-back axis: a worm that lay above the wheel comes to lie below
def wormwheel(W,off):
    Z,mo,R,rw,w=W['Z'],W['m'],W['R'],W['rw'],W['w']; tw=w*tan(atan(mo/2/rw))/R; pts=teeth(Z,mo,.22); a=loft([poly(pts),Pos(0,0,w)*Rot(0,0,degrees(tw))*poly(pts)],ruled=True); return Rot(0,0,degrees(-tw/2)+off)*a
def wheel64(F,q):
    W=F['worm']; a=wormwheel(W,degrees(-pi/2+pi/W['Z'])); 
    for p in q['pr'][1:-1]: a+=solid([p])
    return a-bore('round',60)
def wormparts(m,W,below=True,crank=22,xi=36,dirc=1):
    mo,rw,Lw,zw=W['m'],W['rw'],W['len'],W['zw']; hel,sec,p,rf_,ro=wormhalves(rw,mo,Lw); th=sweep(sec,path=hel,is_frenet=True); th=Rot(0,0,360*((.75-Lw/2/p)%1))*th; wm=(th+cyl(rf_,Lw+2*p,-p))&cyl(ro+1,Lw); wm=wm-bore('d',300)
    m.part('wa','Worm, first half',Rot(90,0,0)*(wm&box(-40,40,0,40,-1,99)),'driver',note='print both halves flat side down and glue them round the shaft'); m.part('wb','Worm, second half',Rot(-90,0,0)*(wm&box(-40,40,-40,0,-1,99)),'driver')
    B=R180 if below else np.eye(4); C=lambda M:UP(0,0,zw)@B@UP(0,0,-zw)@M
    o=hull2([(0,zw,9.3),(-4.3,8,5),(4.3,8,5)]); m.part('sr','Worm bearing',plate(o,T,[(0,zw,HOLE)],tongue=(-9.3,9.3)),note='two alike'); m.put('sr',RIGHT(xi,0,0)); m.put('sr',LEFT(-xi,0,0))
    e=19 if crank else 15; xs=-xi-T-9; Ls=2*xi+2*T+9+e; m.part('sa','Worm shaft',shaft(Ls),'steel',note='or 8 mm rod with a flat filed on it'); m.put('sa',C(RIGHT(xs if not below else -(xi+T+e),0,zw)),'w',P=SHAFT_P)
    for id,s in (('wa',1),('wb',-1)): m.put(id,C(RIGHT(-Lw/2,0,zw)),'w',P=np.linalg.inv(np.array([[1,0,0,0],[0,0,-s,0],[0,s,0,0],[0,0,0,1.]])))
    sgR=-1 if below else 1 # sense of the shaft joint seen along +X
    m.put('cap',RIGHT(Lw/2+.4,0,zw),'w',sgR); m.put('cap',LEFT(-Lw/2-.4,0,zw),'w',-sgR); m.part('crank','Crank arm',crank_d(crank),'driver'); m.part('grip','Crank grip',grip(),'small'); std_small(m)
    f=lambda q:RIGHT(xi+T+.4+q,0,zw); Q=rotz(pi) if below else np.eye(4); m.put('crank',f(0),'w',sgR,P=Q); m.put('grip',f(0),'w',sgR,P=Q@fr(FX,FY,FZ,(crank,0,8.4))); m.put('cap',f(0),'w',sgR,P=Q@fr(FX,FY,FZ,(crank,0,23.3))); m.put('cap',f(8.3),'w',sgR); m.put('cap',LEFT(-xi-T-.4,0,zw),'w',-sgR)
def worm3(n): return flatmodel(n,make={'wheel':wheel64},post=lambda m,F:wormparts(m,F['worm']),xs=[('x',-9.3,9.3,36,T),('x',-9.3,9.3,-36-T,T)])
for n in(64,66,67): MODELS[n]=lambda n=n:worm3(n)
# ---------- 61, 62 bevel differential inside a pulley ----------
def diff(n):
    k=kin(n); G=k['G']; zl,zu,R,ri,mo,Zs,Zp,X,wp,xL,xR=[G[q] for q in('zl','zu','R','ri','m','Zs','Zp','X','w','xL','xR')]; m=Model(n,['Two-speed drive with a bevel differential','Differential drive with a second band'][n-61]); zr=(zl+zu)/2; f=[(-24,8,6),(24,8,6)]; sq=box(-5.15,5.15,zr-5.15,zr+5.15,-1,20)
    m.part('base','Base',base(xL-30,xR+T+30,-50,50,[('x',-30,30,x,T) for x in(xL,xR)],f'507 · No. {n}')); m.part('sd','Bearing plate',plate(hull2([(0,zu,14)]+f),T,[(0,zu,HOLE),(0,zl,HOLE)],tongue=(-30,30),extra=[sq]),note='two alike'); m.put('base',I); m.put('sd',RIGHT(xL,0,0)); m.put('sd',RIGHT(xR,0,0))
    a=atan(Zs/Zp); hb=5; m.part('p0','Loose pulley',fpul(R,wp,'round'),'small',note='turns freely on the shaft'); m.put('p0',RIGHT(X[0]-wp/2,0,zl),'l')
    n_=6; pr=[(0,0)]+[(R-.35*(2*i/n_-1)**2,wp*i/n_) for i in range(n_+1)]+[(ri,wp),(ri,4.5),(0,4.5)]; cup=rev(pr)
    for i in range(5): cup-=cyl(5.5,9,-1,19*cos(i*2*pi/5),19*sin(i*2*pi/5))
    m.part('p1','Middle pulley, fixed',cup-bore('d',30),'driven',note='open side up'); m.put('p1',RIGHT(X[1]-wp/2,0,zl),'s')
    F_=7; gA=bevelg(Zs*mo/2,Zs,mo,F_,X[1]-wp/2+4.5+.1,'d',a) if False else None; back=-(X[1]-wp/2+4.5); hA=back-Zp-.1; m.part('ga','Bevel wheel, 18 teeth',bevelg(Zs*mo/2,Zs,mo,F_,hA,'d',a),'driven',note='fixed on the shaft against the middle pulley'); m.put('ga',RIGHT(-Zp-hA,0,zl),'s')
    ring=rev([(ri,0)]+[(R-.35*(2*i/n_-1)**2,wp*i/n_) for i in range(n_+1)]+[(ri,wp)]); hol=lambda y0,y1:Pos(0,0,wp/2)*(Rot(-90,0,0)*cyl(2.55,y1-y0,y0)); ring-=hol(-60,60); m.part('p2','Right pulley, ring that carries the pinions',ring,'link',note='the two pins pass through it'); K=RIGHT(-wp/2,0,zl); m.put('p2',K,'c',name='car')
    hubb=soft(cyl(9.3,11.4),.4)-cyl(HOLE/2,30,-1); hubb-=Pos(0,0,5.7)*(Rot(-90,0,0)*cyl(2.55,60,-30)); m.part('hb','Pin block',hubb,'link',note='runs free on the shaft between the bevel wheels'); m.put('hb',RIGHT(-5.7,0,zl),'c')
    hp=ri-.75-Zs; g=bevelg(Zp*mo/2,Zp,mo,F_,hp,'round',pi/2-a,hr=6); g=bevelg(Zp*mo/2,Zp,mo,F_,hp,'tube',pi/2-a,hr=6) if False else None
    def pin_(b): 
        import models_041 as M4; old=M4.bore; M4.bore=lambda k_,h:cyl(2.75,h+2,-1)
        try: return bevelg(Zp*mo/2,Zp,mo,F_,hp,'x',pi/2-a,hr=6)
        finally: M4.bore=old
    m.part('pn','Bevel pinion, 12 teeth',pin_(0),'link',note='two alike; free on their pins'); Lp=R-.6-5; pin=(Rot(0,90,0)*cyl(2.45,Lp))&box(-1,Lp+1,-9,9,-2.1,9); m.part('pp','Pinion pin',Pos(0,0,2.1)*pin,'steel',note='two alike; or 5 mm rod')
    for s in(1,-1): # carrier frame: local y is world z, local x is world y; pinion axis along local ±y
        m.put('pn',fr((0,0,1),(s,0,0),(0,s,0),(0,0,0))@fr(FX,FY,FZ,(0,0,0)) if False else fr((0,0,1),(-s,0,0),(0,-s,0),(0,s*(Zs+hp),wp/2)),'p',1,parent='car'); m.put('pp',fr((0,s,0),(0,0,s),(1,0,0),(-2.1,s*5,wp/2)),parent='car')
    if n==61:
        rd,xd,zq=G['rd'],G['xd'],G['zq']; h=30-Zp; b=bevelg(Zs*mo/2,Zs,mo,F_,h,'round',a)+rev([(HOLE/2,0),(rd+2,0),(rd+2,.8),(rd,2.2),(rd,h-4),(HOLE/2,h-4)]); m.part('gb','Third wheel with brake drum',b,'driven',note='turns freely on the shaft; drum down on the bed'); m.put('gb',LEFT(30,0,zl),'b',-1)
        w=box(-7,7,-7,7,0,14)-box(-4.9,4.9,-1,1,-1,20)-cyl(3.2,30,-1,0,0); w=box(-6.5,6.5,-7,7,0,13); w=cham(w,w.edges().filter_by(Axis.Z),1.5); w=w-box(-4.9,4.9,-1,1.2,2,20); m.part('wt','Weight',w,'driven',note='clamp the end of the brake band in its slot; add washers for more weight'); m.put('wt',UP(xd,-rd-.6,zq)); an=box(-7,7,-6,6,0,3)+box(-6.5,6.5,-4,4,0,9); an=an-box(-4.9,4.9,-1,1.2,1.5,20); m.part('an','Band anchor',an,'frame',note='glue it to the base'); m.put('an',UP(xd,rd+.6,6)); m.part('br','Brake band',box(0,k['frames'][0]['L'][1],-4.5,4.5,0,1),'belt','TPU','flat strip, 9 mm wide; a strip of cloth works too',hidden=True)
    else:
        x4,rb=G['x4'],G['rb']; h=x4+wp/2-Zp; b=bevelg(Zs*mo/2,Zs,mo,F_,h,'round',a)+rev(pr)-cyl(HOLE/2,60,-1); 
        for i in range(5): b-=cyl(3.4,4.4,-.01,23.8*cos(i*2*pi/5),23.8*sin(i*2*pi/5))
        m.part('gb','Fourth pulley with the third wheel',b,'driven',note='turns freely on the shaft; web down on the bed'); m.put('gb',LEFT(x4+wp/2,0,zl),'b',-1); m.part('dq','Small drum',rev([(0,0)]+[(rb-.35*(2*i/6-1)**2,wp*i/6) for i in range(7)]+[(0,wp)])-bore('d',30),'driver'); m.put('dq',RIGHT(x4-wp/2,0,zu),'d')
        for x,id,nm in((0,'b2o','Small belt, open'),(1,'b2x','Small belt, crossed')): L=kin(n,{'x':x})['frames'][0]['L'][1]; m.part(id,nm,flat_ring(L),'belt','TPU',f'{L:.0f} mm loop, 9 mm wide',hidden=True,show={'x':x})
    m.put('cap',RIGHT((30 if n==61 else G['x4']+wp/2)+.2,0,zl),'s'); cranks(m); L=xR+T-xL+9+17; m.part('ss','Lower shaft',shaft(L),'steel',note='or 8 mm rod with a flat filed on it'); m.put('ss',RIGHT(xL-9,0,zl),'s',P=SHAFT_P); m.put('cap',LEFT(xL-.4,0,zl),'s',-1); m.put('ptr',RIGHT(xR+T+.4,0,zl),'s'); m.put('cap',RIGHT(xR+T+6.8,0,zl),'s')
    G2=dict(G,z1=zu,x0=X[0],pw=14,R=R); drv(m,G2,xL,xR+T,-1,43,3); belt_parts(m,k['frames'][0]['L'][0],zr,xL,xR+T,ys=R+.6); m.phis=[0,.7,1.6,2.5]; m.checkP=[{'k':q,'x':x} for q in(0,1,2) for x in((0,1) if n==62 else (0,))] if n==62 else [{'k':q} for q in(0,1,2)]
    if n==62: m.variants=dict(id='x',label='Small band',options=[[0,'Open'],[1,'Crossed']],value=0)
    m.steps=['Push the two pins through the ring of the right pulley, thread a bevel pinion on each, and press them into the pin block.','On the lower shaft put, from the left, the loose pulley, the middle pulley and its bevel wheel, the ring with its pinions, and the '+('third wheel with the brake drum.' if n==61 else 'fourth pulley with the third wheel.'),'Set the wide drum on the upper shaft, put the belt round both and through the fork, slide the fork on the tie bar, and press both plates into the base.','Lay the brake band over the drum: one end in the anchor glued to the base, the other in the weight. Add crank, pointer and collars.' if n==61 else 'Put the small belt round the small drum and the fourth pulley, open or crossed. Add crank, pointer and collars.','Turn the crank and slide the fork: loose, simple speed, '+('double speed.' if n==61 else 'and double speed less (open) or plus (crossed) the turning of the third wheel.')]; return m
MODELS[61]=lambda:diff(61); MODELS[62]=lambda:diff(62)

F(72,73,75,76,77,78,79,80,81,82,84,85,86,88,89,90,91,92,93,94,96,97,98,99,100,101)
def m74():
    k=kin(74); G=k['G']; mo,Zc,Za,nT,F_,zl,xl,xr,zbr=[G[q] for q in('m','Zc','Za','nT','F','zl','xl','xr','zbr')]; Rc,Ra=Zc*mo/2,Za*mo/2; dc=atan(Rc/Ra); m=Model(74,'Part-toothed bevel wheel driving two others by turns'); T_=T
    ten=[box(s*15-5.2,s*15+5.2,zbr-.2,zbr+8.2,-1,20) for s in(-1,1)]; ped=zl-Ra-16-.4; bx=(xl+xr+T)/2
    m.part('base','Base',base(xl-26,xr+T+26,-44,44,[('x',-26,26,xl,T),('x',-26,26,xr,T)],'507 · No. 74',peds=[(0,0,9,ped)],holes=[(0,0,8.3)],hexes=[(0,0)]),note='the pedestal carries the part-toothed wheel')
    o=hull2([(0,zl,20),(-20,zbr+11,5),(20,zbr+11,5),(-20,8,6),(20,8,6)]); m.part('sl','Side plate',plate(o,T,[(0,zl,HOLE)],tongue=(-26,26),extra=ten),note='two alike'); m.put('base',I); m.put('sl',RIGHT(xl,0,0)); m.put('sl',RIGHT(xr,0,0))
    a,b=xl-bx,xr+T-bx; br=box(a+8,b-8,-20,20,0,8)
    for s in(-1,1): br+=box(a,b,s*15-5,s*15+5,0,8)
    m.part('br','Bridge bearing',br+Pos(-bx,0,0)*cyl(9,12)-Pos(-bx,0,0)*cyl(HOLE/2,40,-1),note='its tabs fit both side plates'); m.put('br',UP(bx,0,zbr))
    hub=16; g=bevelg(Rc,Zc,mo,F_,hub,'d',dc,hr=20.5); c,s_=cos(dc),sin(dc); Ha=Ra; Re=Rc/s_; kk=(Re-F_)/Re; q=lambda p:(p[0]*kk,Ha-(Ha-p[1])*kk); n=lambda t_:(Rc+t_*c,t_*s_); rt=n(-1.2*mo-.05); root=Pos(0,0,hub)*rev([(0,-6),(rt[0]-6,-6),(rt[0],-1.2*mo*s_-.35),rt,q(rt),(0,q(rt)[1])]); smooth=(Pos(0,0,0)*g)&(root+cyl(20.5,hub-4))
    w=make_face(Polyline((0,0),*[(90*cos(t),90*sin(t)) for t in np.linspace(pi/2-(nT-1)/2*2*pi/Zc-pi/Zc,pi/2+(nT-1)/2*2*pi/Zc+pi/Zc,24)],close=True)); wedge=Pos(0,0,-1)*extrude(w,90); g0=Rot(0,0,90+(0 if nT%2 else 180/Zc))*g; sm=Rot(0,0,90+(0 if nT%2 else 180/Zc))*smooth
    dcut=lambda p:(p+cyl(4.6,hub+3))-(Rot(0,0,0)*dbore(80,-1)); wd=lambda h:Pos(0,0,-1)*extrude(make_face(Polyline((0,0),*[(90*cos(t),90*sin(t)) for t in np.linspace(pi/2-h,pi/2+h,24)],close=True)),90); pt=n(-.5*mo); low=Pos(0,0,hub)*rev([(0,-6),(pt[0]-6,-6),(pt[0]+2,-1.2*mo*s_-.35),pt,q(pt),(0,q(pt)[1])]); cw=dcut((g0&wd((nT-2)*pi/Zc))+(g0&wedge&low)+sm); m.part('gc','Part-toothed bevel wheel C, 15 teeth',cw,'driver',note='teeth up; the first and last tooth are cut low so that they enter cleanly'); m.put('gc',UP(0,0,zl-Ra-hub),'c')
    ha=6; ga=bevelg(Ra,Za,mo,F_,ha,'d',pi/2-dc,hr=9); m.part('ga','Bevel wheel, 18 teeth',ga,'driven',note='two alike'); K=rotz(-pi/2)
    m.put('ga',RIGHT(-Rc-ha,0,zl)@K,'a'); m.put('ga',LEFT(Rc+ha,0,zl)@K,'b',-1); La=-xl-Rc+4+18; Ls=Rc-4; x0=-Rc+6; L=x0-(xl-18); m.part('sa','Level shaft',shaft(L),'steel',note='two alike; '+'or 8 mm rod with a flat filed on it')
    m.put('sa',RIGHT(xl-18,0,zl)@K,'a',P=SHAFT_P); m.put('sa',LEFT(-(xl-18)-(0),0,zl)@K,'b',-1,P=SHAFT_P); m.part('ptr','Pointer',ptr_d(),'driven'); std_small(m)
    for F0,j,sg in((LEFT,'a',-1),(RIGHT,'b',1)):
        X=xl if F0 is LEFT else xr+T; e=-1 if F0 is LEFT else 1; m.put('ptr',F0(X+e*.4,0,zl)@rotz(pi/2),j,sg); m.put('cap',F0(X+e*6.8,0,zl),j,sg); IN=RIGHT if F0 is LEFT else LEFT; Xi=xl+T if F0 is LEFT else xr; m.put('cap',IN(Xi-e*.3,0,zl) if False else (RIGHT(xl+T+.3,0,zl) if F0 is LEFT else LEFT(xr-.3,0,zl)),j,-sg)
    zt=zbr+12.3; z0=8.5; m.part('sc','Upright shaft',shaft(zt+7.2+8.4+7.8-z0),'steel',note='or 8 mm rod with a flat filed on it'); m.put('sc',UP(0,0,z0),'c',P=SHAFT_P); m.put('cap',DOWN(0,0,zbr-.3),'c',-1); m.part('crank','Crank arm',crank_d(28),'driver'); m.part('grip','Crank grip',grip(),'small'); U=UP(0,0,zt+.1); m.put('crank',U,'c'); m.put('grip',U,'c',P=fr(FX,FY,FZ,(28,0,8.4))); m.put('cap',U,'c',P=fr(FX,FY,FZ,(28,0,23.3))); m.put('cap',UP(0,0,zt+8.4),'c')
    m.steps=['Press the upright shaft into wheel C and stand it in the pedestal of the base.','Push a level shaft through each side plate with a bevel wheel inside, a collar on both sides of the plate and a pointer outside.','Fit the bridge between the side plates over the upright shaft, press the plates into the base, and check that the teeth meet.','Add the collar and crank on top. Turn it steadily: the left wheel turns and rests, then the right wheel turns the other way and rests.']; m.phis=[0,.2,.3,.4,.8,1.6,2.5,2.8,2.9,3.0,3.2,3.4,3.5,4.4,5.5,6]; return m
MODELS[74]=m74
