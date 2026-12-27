from models_271 import *
def strip(m,id,name,L,w,t,qty,note):
    m.part(id,name,box(-w/2,w/2,0,L,0,t),'steel',note=note)
    for _ in range(qty): m.inst.append(dict(part=id,M=np.array(UP(0,0,30),float),j=None,sg=1,P=None,parent=None,name=None,tx=None,show={'never':1}))
fl(281,282,283,284,286,288,289)
MODELS[290]=lambda: flatmodel(290,post=lambda m,F: strip(m,'sp','Spring C',34,5.6,.6,1,'print it in PETG, or use a piece of 0.4 mm spring steel'))
AXX=lambda x,z:fr(FY,FZ,FX,(x,0,z)) # local z along +X, local y up
def m285():
    G=kin(285)['G']; z,r,ro,rf,p,L,xk=[G[q] for q in('z','r','ro','rf','p','L','xk')]; m=Model(285,'Tail-stock of a lathe'); std_small(m)
    tr=lambda c: poly([(-15-c,8),(15+c,8),(15+c,9),(7+c,17+c),(7+c,40),(-7-c,40),(-7-c,17+c),(-15-c,9)])
    bd=base(-84,84,-36,36,[],'507 · No. 285')+box(-84,84,-28,28,4,26); bd=bd-(Location((-90,0,0),(0,0,0))*(Plane(origin=(0,0,0),x_dir=(0,1,0),z_dir=(1,0,0))*extrude(tr(0),200))); m.part('base','Bed',bd,note='with a slot for the bolt'); m.put('base',I)
    b=soft(box(-52,58,-24,24,26,36),.6)+(box(-52,30,-20,20,30,z)+Pos(0,0,0)*(Plane(origin=(-52,0,z),x_dir=(0,1,0),z_dir=(1,0,0))*extrude(Circle(24),82)))
    b=b-Plane(origin=(-60,0,z),x_dir=(0,1,0),z_dir=(1,0,0))*extrude(Circle(r+.25),120)-box(-60,24,-6.8,6.8,20,28)-cyl(3.1,60,20,xk,0)-cyl(3.3,40,z,-20,0)-Pos(-20,0,0)*hexa(10.3,z+r+5.2-z,z)-cyl(3.4,40,20,46,0)
    sc=[(18*cos(a),z+18.5*sin(a)) for a in(pi/4,3*pi/4,5*pi/4,7*pi/4)]
    for y,h in sc: b=b-Plane(origin=(14,y,h),x_dir=(0,1,0),z_dir=(1,0,0))*extrude(Circle(1.3),30)
    m.part('bo','Body of the tail-stock',Pos(0,0,-26)*b,'frame',note='printed on its foot'); m.put('bo',UP(0,0,26))
    m.part('st','Guide strip',box(-34,34,-6.6,6.6,0,7.6),'small',note='glued under the foot; keeps the body in line'); m.put('st',UP(-16,0,20.2))
    m.part('ky','Key',cyl(2.95,z-r+2.4-28.2),'small',note='glued into the foot; its end runs in the groove of the spindle'); m.put('ky',UP(xk,0,28.2))
    ts=extrude(poly([(-14.7,0),(14.7,0),(14.7,1),(6.7,8.8),(-6.7,8.8),(-14.7,1)]),26)-Pos(0,0,13)*Rot(-90,0,0)*Pos(0,0,-1)*hexa(10.4,5)-Pos(0,0,13)*Rot(-90,0,0)*cyl(3.3,30,-2); m.part('ts','Sliding block for the bolt',ts,'small',note='holds the head of an M6 bolt'); m.put('ts',fr(FY,FZ,FX,(33,0,8.2)))
    kn=soft(cyl(10,10.5),.8)-cyl(3.3,20,-1)-hexa(10.3,5.2,-1)
    for k in range(8): kn=kn-cyl(2,20,-2,10.8*cos(k*pi/4),10.8*sin(k*pi/4))
    m.part('kn','Knob nut',kn,'small',note='with an M6 nut inside'); m.put('kn',UP(46,0,36.3))
    cl=soft(hull2([(0,0,9),(36,0,5)]) and extrude(hull2([(0,0,9),(36,0,5)]),8),.6)-cyl(3.3,20,-1)-hexa(10.3,4.2,4); m.part('cl','Clamp handle',cl,'driver',note='on an M6 bolt, 30 mm long'); m.put('cl',UP(-20,0,z+26))
    sp=rev([(0,0),(r-3,0),(r,3),(r,L),(0,L)])-Pos(0,0,25)*cyl(ro+.6,37.2)-Pos(0,0,30)*threadsolid(ro,rf,p,26,1,.36,30)-box(-3.4,3.4,-r-1,-r+3.2,L-54,L-12)-cyl(4.1,9,-1)
    m.part('sp','Spindle',sp,'driven',note='printed on its front end; the thread is at the back',tol=TOL); m.inst.append(dict(part='sp',M=np.array(AXX(-62,z),float),j=None,sg=1,P=None,parent=None,name=None,tx=None,show=None,sl=['s',1,0,0]))
    ce=rev([(0,0),(8,0),(8,1),(0,15)])-cyl(4.1,6.2,-1); m.part('ce','Centre',ce,'steel',note='glued into the spindle'); m.inst.append(dict(part='ce',M=np.array(fr(FY,-FZ,-FX,(-62,0,z)),float),j=None,sg=1,P=None,parent=None,name=None,tx=None,show=None,sl=['s',1,0,0])); m.part('dw','Dowel',cyl(3.95,12.4),'small',note='glued into spindle and centre'); m.inst.append(dict(part='dw',M=np.array(AXX(-66.9,z),float),j=None,sg=1,P=None,parent=None,name=None,tx=None,show=None,sl=['s',1,0,0]))
    m.part('sc','Screw',sleeve(ro,rf,p,56),'driver',note='printed upright; glued on the shaft',tol=TOL); m.put('sc',AXX(-34,z),'t'); m.part('co','Collar of the screw',cyl(12.6,7)-bore('d',20),'driver',note='glued on the shaft; it takes the thrust'); m.put('co',RIGHT(22.4,0,z),'t')
    cp=cyl(24,8)-cyl(HOLE/2,20,-1)
    for y,h in sc: cp=cp-cyl(1.7,20,-1,y,h-z)-cyl(3.2,20,5,y,h-z)
    m.part('cp','End plate',cp,'frame',note='held by four screws'); m.put('cp',AXX(30,z))
    hw=soft(cyl(32,8),1)-bore('d',30)+cyl(3.88,30.4,0,24,0)
    for k in(1,2,3): hw=hw-cyl(8,30,-2,19*cos(k*pi/2),19*sin(k*pi/2))
    m.part('hw','Hand-wheel',hw,'driver'); H=AXX(38.4,z); m.put('hw',H,'t'); m.part('grip','Grip',grip(),'small'); m.put('grip',H,'t',1,fr(FX,FY,FZ,(24,0,8.4))); m.put('cap',H,'t',1,fr(FX,FY,FZ,(24,0,23.3))); m.put('cap',AXX(46.7,z),'t')
    m.part('sa','Shaft',shaft(88),'steel',note=ROD); m.put('sa',RIGHT(-34,0,z),'t',P=SHAFT_P)
    m.hw=['Two M6 bolts (35 and 30 mm) with three nuts.','Four M3 x 12 mm screws for the end plate.']
    m.steps=['Glue the key and the guide strip into the foot of the body. Push an M6 nut into the pocket above the bore.','Glue screw, collar and shaft together. Turn the spindle on the screw, put both into the bore with the groove on the key, and screw on the end plate.','Fit the hand-wheel, grip and collars, and glue the centre into the spindle.','Slide the block with its bolt into the bed, set the body on it and tighten the knob. Screw the clamp handle in from above.','Turn the hand-wheel to move the centre, and hold it with the clamp handle.']; m.phis=[0,2,5,9,14,19,24,30]; return m
def m287():
    K=kin(287); G=K['G']; zt,rc,rb=G['zt'],G['rc'],G['rb']; m=Model(287,'Governor with balls on flat springs'); std_small(m); m.part('base','Base with step bearing',post_base(-54,54,-46,46,24,[],'507 · No. 287')); m.put('base',I)
    hw=soft(cyl(22,8.4),.8)-bore('d',30)
    for k in range(12): hw=hw-cyl(2.4,20,-2,23*cos(k*pi/6),23*sin(k*pi/6))
    m.part('hw','Finger wheel',hw,'driver',note='glued on the spindle'); m.put('hw',UP(0,0,24.4),'a'); m.part('sa','Spindle',shaft(zt+18-4.5),'steel',note=ROD); m.put('sa',UP(0,0,4.5),'a',P=SHAFT_P); m.put('cap',UP(0,0,zt+9.4),'a')
    tri=extrude(poly([(2*10.9*cos(pi/3+k*2*pi/3),2*10.9*sin(pi/3+k*2*pi/3)) for k in range(3)]),15)&cyl(14,40,-5)
    def holes(s,z0):
        for k in range(3): s=s-Rot(0,0,120*k)*Pos(0,0,z0)*Rot(0,90,0)*cyl(1.3,20,5.5)
        return s
    m.part('uc','Upper collar',holes(tri,7.5)-bore('d',40),'driver',note='glued on the spindle'); m.put('uc',UP(0,0,zt-6),'a')
    sv=holes(Pos(0,0,9)*tri,16.5)+cyl(17,4)+rev([(0,3),(13,3),(10,6),(10,7),(12.4,9.4),(0,9.4)]); sv=sv-cyl(HOLE/2,60,-2); m.part('sv','Sleeve',sv,'driven',note='slides freely on the spindle; a fork in its groove works the valve'); car(m,'uc','a'); addp(m,'sv',UP(0,0,-24),None,1,None,['zs',0,0,1],'car')
    hb=rev([(0,.5),(rb-.05,.5),(9.4,3.42),(8,6),(6,8),(3.4,9.4),(0,9.4)]).moved(Location((0,0,-.5))); h1=hb-cyl(1.7,30,-2)-cyl(3.2,30,5.4); h2=hb-cyl(1.7,30,-2)-hexa(5.9,30,5.2); m.part('h1','Outer half of a ball',h1,'driven',note='print it solid'); m.part('h2','Inner half of a ball',h2,'driven',note='with an M3 nut'); m.part('cl','Clip',soft(box(-5.4,5.4,-5.8,5.8,0,3),.4)-cyl(1.7,20,-2),'small',note='holds a spring on collar or sleeve')
    for k in range(3):
        a=2*pi*k/3; u=(cos(a),sin(a),0); v=(-sin(a),cos(a),0); w=(sin(a),-cos(a),0); q=['r',u[0],u[1],0,'zm',0,0,1]
        addp(m,'h1',fr(v,FZ,u,(.5*u[0],.5*u[1],0)),None,1,None,q,'car'); addp(m,'h2',fr(w,FZ,tuple(-c for c in u),(-.5*u[0],-.5*u[1],0)),None,1,None,q,'car')
        R=rc+.5; addp(m,'cl',fr(v,FZ,u,(R*u[0],R*u[1],zt+1.5)),None,1,None,None,'car'); addp(m,'cl',fr(v,FZ,u,(R*u[0],R*u[1],-7.5)),None,1,None,['zs',0,0,1],'car')
    strip(m,'fs','Flat spring',124,8,.8,3,'print it flat in PETG with holes drilled 3 mm, or use 0.4 mm spring steel')
    m.hw=['Nine M3 screws: six 10 mm, three 20 mm, and three nuts.','Three flat springs, 8 mm wide and 124 mm long (0.4 mm spring steel), or the printed ones.']
    m.steps=['Glue the finger wheel on the spindle and stand it in the post of the base. Slide on the sleeve and glue the upper collar on the spindle.','Screw two half balls on the middle of each spring.','Screw both ends of every spring to collar and sleeve with the clips, so that the springs stand a little bent outwards.','Spin the finger wheel: the balls fly out, the springs bend and the sleeve is drawn up.']; m.phis=[0,1.5,3,5,7,9,10.5,12,15,18,20]; return m
MODELS.update({285:m285,287:m287})
