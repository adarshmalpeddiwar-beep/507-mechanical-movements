from models_351 import *
fl(363,367,369,370)
hol=lambda x,y,z,ax,r,L: {'x':Pos(x,y,z)*Rot(0,90,0),'y':Pos(x,y,z)*Rot(-90,0,0),'z':Pos(x,y,z)}[ax]*Cylinder(r,L)
def rot2(o,x): return np.array(o,float)
def m361():
    G=kin(361)['G']; zu,zl,R,rb,rp,x0,sh,xL,xR,xd,pv=[G[q] for q in('zu','zl','R','rb','rp','x0','sh','xL','xR','xd','pv')]; m=Model(361,'Clutch of two pins'); std_small(m)
    m.part('base','Base',base(-82,82,-36,36,[('x',-20,20,x,T) for x in(xL,xR)],'507 · No. 361')); m.put('base',I); o=hull2([(0,zu,13),(-14,8,6),(14,8,6)])
    m.part('sl','Left plate',plate(o,T,[(0,zu,HOLE),(0,zl,HOLE)],tongue=(-20,20))); m.put('sl',RIGHT(xL,0,0)); m.part('sr','Right plate',plate(o,T,[(0,zu,HOLE),(0,zl,HOLE)],tongue=(-20,20))-box(-12.1,-5.9,pv-6.1,pv+6.1,-1,9)); m.put('sr',RIGHT(xR,0,0))
    prof=lambda w:[(0,0),(R+3.5,0),(R+3.5,2),(R,4),(R,6),(R+3.5,8),(R+3.5,10)]
    m.part('pu','Upper pulley',rev(prof(0)+[(0,10)])-bore('d',30),'driver',note='glued on the shaft'); m.put('pu',RIGHT(x0-4.5-5,0,zu),'p'); L=xR+T+16.4-(xL-9); m.part('su','Upper shaft',shaft(L),'steel',note=ROD); m.put('su',RIGHT(xL-9,0,zu),'p',P=SHAFT_P); m.put('cap',LEFT(xL-.4,0,zu),'p',-1); crk(m,lambda q:RIGHT(xR+T+.4+q,0,zu),'p',26,1)
    lp=rev(prof(0)+[(11,10),(11,16),(8,16),(8,22),(11,22),(11,25),(0,25)])-cyl(4.3,60,-9)-cyl(3.05,9,-1,0,rb); m.part('lp','Loose pulley with pin-hole',lp,'driver',note='turns freely on the lower shaft'); X=['x',1,0,0]; add(m,'lp',RIGHT(x0-5,0,zl),'p',sl=X)
    m.part('pa','Pin of the pulley',cyl(2.95,14.4),'steel',note='or 6 mm rod, glued into the pulley'); add(m,'pa',RIGHT(x0-11.5,0,zl),'p',fr(FX,FY,FZ,(0,rb,0)),X)
    m.part('dg','Arm on the shaft',extrude(hull2([(0,0,9),(0,rb,6)]),7)-bore('d',30)-cyl(3.05,20,-1,0,rb),'driven',note='glued on the lower shaft'); m.put('dg',RIGHT(xd,0,zl),'w'); m.part('pb','Pin of the arm',cyl(2.95,13),'steel',note='or 6 mm rod, glued into the arm'); m.put('pb',RIGHT(xd,0,zl),'w',P=fr(FX,FY,FZ,(0,rb,0)))
    m.part('s2','Lower shaft',shaft(xR+T+9-(xL-22)),'steel',note=ROD); m.put('s2',RIGHT(xL-22,0,zl),'w',P=SHAFT_P); m.put('cap',LEFT(xL-.4,0,zl),'w',-1); m.put('cap',RIGHT(xR+T+.4,0,zl),'w')
    px=x0-sh*.5+14; bk=box(px-7,xR+T,-12,-6,pv-6,pv+6)+hol(px,-18.5,pv,'y',3.95,13.4); bk=bk&box(px-7,99,-26,0,0,300); m.part('bk','Bracket with pivot',Rot(-90,0,0)*Pos(-px,6,-pv)*bk,'frame',note='glued into the right plate; printed with the pivot up'); m.put('bk',fr(FX,FZ,-FY,(px,-6,pv)))
    H=pv-zl; lv=extrude(hull2([(0,0,7),(0,42,5)])+hull2([(0,0,7),(0,-H,5)]),5)-cyl(4.25,20,-5)+cyl(2.6,4.2,-4.1,0,-H); m.part('lv','Shifting lever',Pos(0,0,5)*Rot(180,0,0)*lv,'link',note='its pin runs in the groove of the loose pulley'); m.inst.append(dict(part='lv',M=np.array(FRONT(px,-12.6,pv),float),j='l',sg=1,P=np.array(fr(FX,-FY,-FZ,(0,0,5)),float),parent=None,name=None,tx=None,show=None)); m.put('cap',FRONT(px,-17.8,pv))
    m.hw=['Round belt or cord loop, 3 mm, about 36 cm long.']; m.steps=['Glue the pins into the loose pulley and into the arm.','Set the upper shaft in both plates and glue the upper pulley on it. Pass the lower shaft through the left plate, glue on the arm with its pin to the right, slide on the loose pulley with its pin to the left, and press both plates into the base.','Lay the belt round both pulleys. Glue the bracket into the right plate and hang the lever on it, its pin in the groove of the loose pulley.','Turn the crank and move the lever: when the pulley stands to the left, its pin takes the arm with it.']; m.pins={'bk'}; m.phis=[0,2,4,5.3,6,7,8.2,9.4,11,13,16,19.5,21,25]; return m
MODELS[361]=m361
def m362():
    G=kin(362)['G']; zl,zu,r,A,xc,xL,xm,xR,Rd,w,xd=[G[q] for q in('zl','zu','r','A','xc','xL','xm','xR','Rd','w','xd')]; m=Model(362,'Traverse by an oblique groove'); std_small(m); x2=xm-4
    m.part('base','Base',base(-98,104,-36,36,[('x',-18,18,xL,T),('x',-18,18,x2,T),('x',-18,18,xR,T)],'507 · No. 362')); m.put('base',I); m.part('sl','Tall plate',plate(hull2([(0,zu,13),(-12,8,6),(12,8,6)]),T,[(0,zu,HOLE),(0,zl,HOLE)],tongue=(-18,18)),note='two alike'); m.put('sl',RIGHT(xL,0,0)); m.put('sl',RIGHT(x2,0,0)); m.part('sr','Short plate',plate(hull2([(0,zl,13),(-12,8,6),(12,8,6)]),T,[(0,zl,HOLE)],tongue=(-18,18))); m.put('sr',RIGHT(xR,0,0))
    sp=Spline(*[Vector(r*cos(pi/2+a),r*sin(pi/2+a),24-A*sin(a)) for a in [2*pi*i/48 for i in range(48)]],periodic=True); cy=cyl(r,48)-sweep(Plane(origin=sp@0,z_dir=sp%0)*Circle(3.4),path=sp)
    m.part('cy','Cylinder with oblique groove',cy-bore('d',70),'driver',note='glued on the shaft'); m.put('cy',RIGHT(xc-24,0,zl),'c'); a=x2-9; m.part('s2','Lower shaft',shaft(xR+T+16.4-a),'steel',note=ROD); m.put('s2',RIGHT(a,0,zl),'c',P=SHAFT_P); m.put('cap',LEFT(x2-.4,0,zl),'c',-1); crk(m,lambda q:RIGHT(xR+T+.4+q,0,zl),'c',24,1)
    X=['x',1,0,0]; m.part('su','Upper shaft',shaft(xc+6-(xL-26)),'steel',note=ROD+'; it must slide easily'); add(m,'su',RIGHT(xL-26,0,zu),None,SHAFT_P,X)
    d=rev([(0,0),(Rd,0),(Rd,2),(Rd-2,4),(Rd-2,w-4),(Rd,w-2),(Rd,w),(0,w)])-cyl(Rd-8,w-6,6)+cyl(9,w); m.part('dr','Drum',d-bore('d',80),'driven',note='glued on the upper shaft'); add(m,'dr',RIGHT(xd-w/2,0,zu),sl=X)
    h=zu-(zl+r-2.0); pb=box(-7,7,-7,7,0,12); m.part('pb','End block',pb-bore('d',40)-hol(0,-6,6,'y',2.45,14),'driven',note='glued on the end of the shaft'); add(m,'pb',RIGHT(xc-6,0,zu),sl=X); m.part('pn','Pin',cyl(2.4,h-4)-0*1 if False else rev([(0,0),(1,0),(2.4,1.4),(2.4,h-4.2),(0,h-4.2)]),'steel',note='or 5 mm rod with a rounded end; glued into the block'); add(m,'pn',UP(xc,0,zl+r-2.0),sl=X)
    m.steps=['Press the two tall plates into the base. Slide the upper shaft through them with the drum between, glue the drum on it and the block with its pin on the right-hand end, pin down.','Pass the lower shaft through the middle plate, glue the cylinder on it, press in the short plate and add collar and crank; the pin stands in the groove.','Turn the crank: the drum goes to and fro.']; m.phis=[0,.6,1.2,1.8,2.4,3.1,3.8,4.6,5.4]; return m
MODELS[362]=m362
def jsk(n,phis):
    return kin(n,{},phis) if False else None
def m364():
    G=kin(364)['G']; n,N,Rs,rr,H_,Rw,xs,zc,dp,xw=[G[q] for q in('n','N','Rs','rr','H','Rw','xs','zc','dp','xw')]; m=Model(364,'Rollers in oblique grooves'); std_small(m)
    ztop=zc-H_/2-.5; m.part('base','Base with bearing post',base(-72,96,-50,50,[('y',xs-20,xs+20,8,T)],'507 · No. 364')+rev([(0,3),(16,3),(16,14),(9,24),(9,ztop),(0,ztop)]).moved(Location((xw,0,0)))-cyl(HOLE/2,300,7,xw)); m.put('base',I)
    m.part('st','Bearing plate',plate(hull2([(xs,zc,13),(xs-14,8,6),(xs+14,8,6)]),T,[(xs,zc,HOLE)],[(xs,zc,8,1.7)],tongue=(xs-20,xs+20))); m.put('st',FRONT(0,16,0))
    w=cyl(26,12)-bore('d',30)
    for k in range(n): w=w-Pos(0,0,6)*Rot(0,0,360/n*k)*Rot(0,90,0)*cyl(2.65,30,13)
    m.part('sw','Small wheel',w,'driver',note='glued on its shaft'); m.put('sw',FRONT(xs,6,zc),'s',-1); m.part('sd','Stud with head',cyl(3.6,1.2)+cyl(2.6,Rs+5-13.4),'steel',note='eight alike: roller on, then glued into the small wheel'); m.part('ro','Friction roller',cyl(rr-.05,10)-cyl(2.8,20,-3),'link',note='eight alike, they turn on the studs')
    for k in range(n):
        a=2*pi*k/n; c,s=cos(a),sin(a); m.put('sd',FRONT(xs,6,zc),'s',-1,P=fr((-s,c,0),(0,0,-1),(-c,-s,0),((Rs+5.2)*c,(Rs+5.2)*s,6))); m.put('ro',FRONT(xs,6,zc),'s',-1,P=fr((-s,c,0),(0,0,1),(c,s,0),((Rs-6)*c,(Rs-6)*s,6)))
    m.part('s1','Short shaft',shaft(16.4+6+12+1.7+T+9-6),'steel',note=ROD); m.put('s1',FRONT(xs,25,zc),'s',-1,P=SHAFT_P); m.put('cap',fr(-FX,FZ,FY,(xs,16.3,zc)),'s'); crk(m,lambda q:FRONT(xs,-6.4-q,zc),'s',18,-1)
    # grooves: what the rollers sweep in the frame of the large wheel
    h=H_/2+5; a0=asin(h/Rs); f=lambda z:(lambda u:u*u*(3-2*u)*.5+u*.5)(max(0,min(1,.5-z/(H_+10)))); cut=None; M=13
    for i in range(M):
        z=-h*.96+2*h*.96*i/(M-1); a=asin(z/Rs); w=f(z)*2*pi/N; o=np.array([xs-xw+(Rs-7.5)*cos(a),0,(Rs-7.5)*sin(a)]); d=np.array([cos(a),0,sin(a)]); q=np.array(rotz(w),float)[:3,:3]; o=q@o; d=q@d; c=Plane(origin=tuple(o),z_dir=tuple(d))*extrude(Circle(rr+.3),13.6); cut=c if cut is None else cut+c
    lw=cyl(Rw,H_,-H_/2)
    for k in range(N): lw=lw-Rot(0,0,360/N*k)*cut
    lw=lw+cyl(8,H_/2+6)-Pos(0,0,-H_/2)*bore('d',60); m.part('lw','Large wheel, 12 oblique grooves',Pos(0,0,H_/2)*lw,'driven',note='glued on its shaft',tol=(.05,.2)); m.put('lw',UP(xw,0,zc-H_/2),'w'); m.part('s2','Upright shaft',shaft(H_+6+50),'steel',note=ROD); m.put('s2',UP(xw,0,zc-H_/2-50),'w',P=SHAFT_P)
    m.steps=['Slip a roller on each stud and glue the eight studs into the small wheel.','Glue the small wheel on its shaft, pass the shaft through the bearing plate from the front, add the collar behind and press the plate into the base. Add the crank.','Glue the large wheel on its shaft and lower it into the post, a roller in one of its grooves.','Turn the crank: each roller moves the large wheel on by one groove, 30°.']; m.phis=[0,.1,.2,.3,.39,.5,.6,.7,.79,1,1.2]; return m
MODELS[364]=m364
def m365():
    G=kin(365)['G']; g,rr,rd,zc,xp,lz=[G[q] for q in('g','rr','rd','zc','xp','lz')]; yo=rr+rd; m=Model(365,'Rod between two oblique rollers'); std_small(m); c,s=cos(g),sin(g)
    m.part('base','Base with guide',base(-68,68,-44,44,[('x',-34,34,-xp-8,T),('x',-34,34,xp,T)],'507 · No. 365')+cyl(14,25,5)-cyl(rd+.45,60,7)); m.put('base',I)
    d=(c,0,s); X=(0,1,0); Yv=tuple(np.cross(d,X)); 
    pl=plate(poly([(-34,8),(34,8),(34,128),(14,150),(-14,150),(-34,128)]),T,[],tongue=(-34,34)); pw=fr(FY,FZ,FX,(xp,0,0))
    # slanting bearing holes, cut in the frame of the right-hand plate (x=Y, y=Z, z=X-xp)
    for sg in(-1,1): e=(0,-sg*s,c); q=(sg*yo,zc-sg*0+(-sg)*(xp+4)*s/c,4); pl=pl-Plane(origin=q,z_dir=e)*extrude(Circle(HOLE/2),30,both=True)
    pl=pl-box(-10.1,10.1,137.9,146.1,-1,9); m.part('sp','Side plate with slanting bearings',pl,note='two alike, one turned round'); m.put('sp',pw); m.put('sp',fr(-FY,FZ,-FX,(-xp,0,0)))
    m.part('tb','Upper guide',box(-xp-8,xp+8,-10,10,0,8)-cyl(rd+.45,20,-3),'frame',note='its ends fit the windows of the side plates'); m.put('tb',UP(0,0,138))
    m.part('rl','Roller',cyl(rr,68)-bore('d',90),'driver',note='two alike, glued on the shafts; a rubber tube over them grips better'); m.part('sa','Roller shaft',shaft(161),'steel',note='two alike; '+ROD)
    e1=60.5
    for sg,j in((-1,-1),(1,1)):
        dd=np.array((c,0,-sg*s)); F=lambda t,dr=1: np.array(fr(X,tuple(np.cross(dd*dr,X)),tuple(dd*dr),tuple(np.array([0,sg*yo,zc])+dd*t)),float); m.put('rl',F(-34),'f',j); m.put('sa',F(-e1-14),'f',j,P=SHAFT_P); m.put('cap',F(-e1,-1),'f',-j)
        if sg>0: m.put('cap',F(e1),'f',j)
        else: crk(m,lambda q,F=F:F(70+q),'f',22,-1)
    m.part('rd','Rod',cham(cyl(rd-.05,lz),[],.1) if False else soft(cyl(rd-.05,lz),.8),'driven'); add(m,'rd',UP(0,0,zc-lz/2),'r',sl=['z',0,0,1])
    m.hw=['Two pieces of rubber tube, 3 mm less than the rollers inside, if the rod slips.']; m.steps=['Pass each shaft slantwise through the bearings of both plates with its roller between them, glue the rollers in the middle, and fit the upper guide into the windows. Press everything into the base.','Add collars and the crank on the front shaft.','Push the rod down between the rollers from above; it should be lightly pinched.','Turn the crank to and fro: the rod climbs or sinks and turns as it goes.']; m.phis=[0,1,2,3.14,4.3,5.5,7,9.4,11]; return m
MODELS[365]=m365
def m366():
    G=kin(366)['G']; zc,Rb,Rs,Zb,Zs,mo,zl,xp,ar,U,z0,xb,zt=[G[q] for q in('zc','Rb','Rs','Zb','Zs','m','zl','xp','arm','u','z0','xb','zt')]; m=Model(366,'Drilling machine'); std_small(m)
    m.part('base','Base with work-table',base(-88,96,-44,48,[('y',-48,28,32,T),('x',-13.5,13.5,xb,T)],'507 · No. 366')+box(-16,16,-14,14,5,13)-cyl(4,20,8)); m.put('base',I); bo=32+14.8
    pl=plate(poly([(-48,8),(28,8),(28,150),(-20,184),(-48,184)]),T,[(xp,zl,HOLE),(xp,zt,HOLE)],[(xp,zl,7.5,bo),(xp,zt,7.5,bo)],[],[(xp,zl),(xp,zt)],(-48,28))
    for a,r in((46,HOLE/2),(129,7.35)): pl=pl+box(-12,12,a,a+8,7.9,52)-Pos(0,a-3,40)*Rot(-90,0,0)*cyl(r,20)
    m.part('fp','Frame',pl,'frame',note='printed on its back'); m.put('fp',FRONT(0,40,0)); L=T+bo+.2+5+.2+7.6; m.part('ax','Lever axle',axle(L),'steel',note='two alike; '+BOLTN)
    for z in(zl,zt): m.put('ax',FRONT(xp,40,z)); m.put('cap',FRONT(xp,40-L+7.4,z))
    m.part('sr','Bearing plate',plate(hull2([(0,zc,13),(-7,8,6),(7,8,6)]),T,[(0,zc,HOLE)],tongue=(-13.5,13.5))); m.put('sr',RIGHT(xb,0,0)); hp=xb-.6-Rs
    m.part('gb','Large bevel gear, 28 teeth',bevelg(Rb,Zb,mo,6,hp,'d',atan2(Rb,Rs)),'driver',note='glued on the crank-shaft'); m.put('gb',LEFT(Rs+hp,0,zc),'c',-1); m.part('s1','Crank-shaft',shaft(xb+T+16.4-(Rs+2)),'steel',note=ROD); m.put('s1',RIGHT(Rs+2,0,zc),'c',P=SHAFT_P); crk(m,lambda q:RIGHT(xb+T+.4+q,0,zc),'c',26,1)
    hu=26; gs=bevelg(Rs,Zs,mo,6,hu,'d',atan2(Rs,Rb),hr=6.95)+cyl(4.8,hu+5.6); gs=Rot(0,0,180/Zs)*gs-Pos(0,0,-1)*scale(bore('d',60),(1.05,1.05,1)); m.part('gs','Small bevel gear, 14 teeth',gs,'driven',note='turns in the upper shelf; the drill-shaft must slide in it'); PH=np.array(rotz(pi/Zs),float); m.put('gs',DOWN(0,0,zc+Rb+hu),'s',-1,np.array(rotz(pi),float)); m.part('rn','Ring',cyl(10,4.4)-cyl(7.05,9,-2),'small',note='glued on the hub of the small gear, above the shelf'); m.put('rn',UP(0,0,137.4),'s')
    Z=['u',0,0,1]; m.part('sp','Drill-shaft',shaft(157.8),'steel',note=ROD); add(m,'sp',UP(0,0,31.2),'s',SHAFT_P,Z); m.part('dr','Drill',rev([(0,0),(.5,0),(3,6),(3,9),(7,9),(7,22),(0,22)])-Pos(0,0,9.2)*bore('d',40),'small',note='glued on the drill-shaft'); add(m,'dr',UP(0,0,z0-10),'s',sl=Z)
    b0=zl+U/2; m.part('sw','Swivel',cyl(8,12)-cyl(4.3,30,-5)+hol(0,-13.7,6,'y',2.95,13.8),'link',note='the drill-shaft turns in it'); add(m,'sw',UP(0,0,b0-6),sl=Z); add(m,'cap',UP(0,0,b0+6.3),'s',sl=Z); add(m,'cap',DOWN(0,0,b0-6.3),'s',sl=Z,sg=-1)
    def lever(x1,slot): 
        p=extrude(hull2([(-ar,0,6),(x1,0,6)]),5)-cyl(4.25,20,-5)-cyl(2.55,20,-5,-ar)
        return p-extrude(hull2([(ar-3,0,3.2),(ar+.8,0,3.2)]),30,both=True) if slot else p
    m.part('ul','Upper lever',lever(ar+4,1),'link'); m.put('ul',FRONT(xp,-15,zl),'t'); m.part('tr','Treadle',lever(118,0),'driver',note='press its long end down'); m.put('tr',FRONT(xp,-15,zt),'t')
    m.part('ln','Rod',extrude(hull2([(0,0,5),(0,zl-zt,5)]),4)-cyl(2.75,20,-5)-cyl(2.75,20,-5,0,zl-zt),'link'); add(m,'ln',FRONT(xp-ar,-10.6,zt),sl=['rx',1,0,0,'rz',0,0,1]); m.part('pn','Rod pin',cyl(5,1.6)+cyl(2.5,11),'steel',note='two alike, glued into the levers')
    for z in(zl,zt): add(m,'pn',FRONT(xp-ar,-8.8,z),sl=['rx',1,0,0,'rz',0,0,1])
    m.steps=['Push the small bevel gear up through the upper shelf of the frame and glue the ring on its hub. Press the frame into the base.','Slide the drill-shaft down through the small gear and the lower shelf, with the swivel and its two collars at the top, and glue on the drill.','Pass the crank-shaft through the bearing plate, glue the large bevel gear on it, press the plate into the base and add the crank.','Glue the rod between the two levers with its pins, put the levers on their axles, the pin of the swivel in the slot, and add the collars.','Turn the crank and press down the treadle: the turning drill goes down.']; m.phis=[0,.35,.9,1.6,2.4,3.3,4.1,5.2,6.5,7.9]; return m
MODELS[366]=m366
def m368():
    G=kin(368)['G']; xc,zs,R,Z,mo,rp,r,z0,z1,xp,xl,xr=[G[q] for q in('xc','zs','R','Z','m','rp','r','z0','z1','xp','xl','xr')]; m=Model(368,'Spiral line on a cylinder'); std_small(m)
    m.part('base','Base with step bearing',base(-96,92,-40,44,[('x',-26,26,xl,T),('x',-26,26,xr,T)],'507 · No. 368')+cyl(9,z0-8-5,5,xc)-cyl(HOLE/2,60,7,xc)); m.put('base',I); m.part('lg','Leg',plate(Pos(0,57)*Rectangle(52,110),T,[],tongue=(-26,26)),note='two alike'); m.put('lg',RIGHT(xl,0,0)); m.put('lg',RIGHT(xr,0,0))
    tb=box(xl,xr+T,-26,26,0,6)+box(xp-9,xp+9,rp-8,26,0,18)-box(xp-4.25,xp+4.25,rp-2.5,rp+8.3,-20,40)-box(xp-9.1,xp+9.1,-9,rp-2.4,5.9,40)-cyl(HOLE/2,20,-5,xc)-box(xp-4.25,xp+4.25,rp-12,rp,-20,40)
    for x in(4,xr): tb=tb-box(x-.1,x+T+.1,-13.1,13.1,3,9)
    m.part('tb','Table with guide',tb,'frame',note='glued on the two legs'); m.put('tb',UP(0,0,112)); m.part('br','Bearing',plate(hull2([(0,zs-115,11),(-8,5,5),(8,5,5)])+Pos(0,5)*Rectangle(26,10),T,[(0,zs-115,HOLE)]),note='two alike, glued into the table'); m.put('br',RIGHT(4,0,115)); m.put('br',RIGHT(xr,0,115))
    hv=22.6; m.part('gv','Bevel gear on the crank-shaft, 20 teeth',bevelg(R,Z,mo,6,hv,'d',pi/4),'driver',note='glued on the shaft'); m.put('gv',LEFT(xc+R+hv,0,zs),'c',-1); hh=zs-R-118.4; m.part('gh','Bevel gear on the cylinder, 20 teeth',Rot(0,0,180/Z)*(bevelg(R,Z,mo,6,hh,'d',pi/4)+cyl(4.8,hh+5.6))-bore('d',60),'driven',note='glued on the shaft of the cylinder'); m.put('gh',UP(xc,0,118.4),'s'); m.part('s1','Crank-shaft',shaft(xr+T+16.4-(xc+R+2)),'steel',note=ROD); m.put('s1',RIGHT(xc+R+2,0,zs),'c',P=SHAFT_P); crk(m,lambda q:RIGHT(xr+T+.4+q,0,zs),'c',24,1)
    m.part('sg','Spur gear, 12 teeth',extrude(poly(G['gp']),10)-bore('d',30),'driver',note='glued on the shaft, in gear with the rack'); m.put('sg',RIGHT(xp-5,0,zs),'c'); m.part('cy','Cylinder',soft(cyl(r,z1-z0+8),.8)-bore('d',99),'link',note='glued on its shaft; wrap paper round it'); m.put('cy',UP(xc,0,z0-4),'s'); m.part('s2','Shaft of the cylinder',shaft(zs-R+3-9),'steel',note=ROD); m.put('s2',UP(xc,0,9),'s',P=SHAFT_P)
    rk=extrude(poly(G['rk']),8)+box(-rp-5+0,8,-6,6,0,10)-hol(-rp,0,5,'z',2.55,40); S=['z',0,0,1]; m.part('rk','Rack with arm',rk,'driven'); add(m,'rk',RIGHT(xp-4,rp,z0),sl=S); lp=xp+6-(xc+r+.6); m.part('pt','Marking point',rev([(0,0),(.5,0),(2.45,9),(2.45,lp),(0,lp)]),'steel',note='or a thin pencil; glued into the arm'); add(m,'pt',RIGHT(xc+r+.6,0,z0),sl=S)
    m.steps=['Glue the cylinder on its shaft, stand it in the step of the base, press in the legs and glue the table on them. Glue the bevel gear on the top of the shaft.','Push the rack up through the guide of the table, its teeth towards the front, and glue the marking point into its arm.','Set the crank-shaft in its two bearings with the second bevel gear and the spur gear, glue the bearings into the table with all the teeth in gear, and add the crank.','Wrap paper round the cylinder and turn the crank: the point draws a spiral.']; m.phis=[0,.7,1.4,2.1,2.8,3.5,4.2,5,6]; return m
MODELS[368]=m368
