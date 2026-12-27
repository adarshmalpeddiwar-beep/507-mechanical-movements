from models_261 import *
fl(271,273,276,277,278,279,280)
RX=lambda a,o=(0,0,0):fr((1,0,0),(0,cos(a),sin(a)),(0,-sin(a),cos(a)),o)
def car(m,part,j,M=I,sl=None): m.inst.append(dict(part=part,M=np.array(M,float),j=j,sg=1,P=None,parent=None,name='car',tx=None,show={'never':1},**({'sl':sl} if sl else {})))
def m272():
    G=kin(272)['G']; z,x,R,dl,be,rb,LR=[G[q] for q in('z','x','R','dl','be','rb','LR')]; m=Model(272,'Bevelled disk set aslant'); std_small(m); u=(-cos(be),0,sin(be)); zc=z+R
    m.part('base','Base',base(-68,92,-42,42,[('x',-13,13,56,T),('y',-46,-14,-9,18)],'507 · No. 272')); m.put('base',I)
    a=degrees(be); sl=Pos(x,zc)*Rot(0,0,90-a+0)*Pos(0,45)*Rectangle(18,34) if False else Pos(x+u[0]*45,zc+u[2]*45)*Rot(0,0,a)*Rectangle(18,34)
    st=extrude(Pos(-26,(2+zc+36)/2)*Rectangle(18,zc+34)+Pos(-30,14)*Rectangle(32,24)+sl,18); st=st-Pos(-26,z,9)*Rot(0,90,0)*Pos(0,0,-30)*cyl(HOLE/2,60)-Pos(x,zc,9)*Rot(0,0,a)*Rot(-90,0,0)*cyl(HOLE/2,120)
    m.part('st','Stand with slanting guide',st,'frame',note='printed on its side; carries the shaft and guides the rod'); m.put('st',FRONT(0,9,0)); m.part('sr','Bearing plate',plate(hull2([(0,z,12),(-8,8,5),(8,8,5)]),T,[(0,z,HOLE)],tongue=(-13,13))); m.put('sr',RIGHT(56,0,0))
    dk=rev([(0,0),(R-8,0),(R+8,16),(R+8,21),(0,21)])-Pos(0,0,8)*Rot(degrees(dl),0,0)*Pos(0,0,-30)*bore('d',60); m.part('dk','Bevelled disk',Pos(0,0,21)*Rot(180,0,0)*dk,'driver',note='its hole is 10° aslant; glued on the shaft'); m.put('dk',RIGHT(x,0,z),'t',P=RX(-dl)@fr(FX,-FY,-FZ,(0,0,13)))
    rd=cyl(rb,LR)+Pos(0,0,LR)*Sphere(rb); m.part('rd','Rod with round end',rd,'driven',note='slides down by its own weight'); n=(-sin(be),0,-cos(be)); addp(m,'rd',fr(FY,n,u,(x,0,zc)),None,1,fr(FX,-FY,-FZ,(0,0,LR)),['s',u[0],0,u[2]])
    m.part('sa','Shaft',shaft(64+42.4+15.8),'steel',note=ROD); m.put('sa',RIGHT(-42.4,0,z),'t',P=SHAFT_P); m.put('cap',LEFT(-35.3,0,z),'t',-1); crk(m,lambda q:RIGHT(64.4+q,0,z),'t',22,1)
    m.steps=['Press the stand into the base.','Pass the shaft through the stand, glue the disk on it and press the bearing plate into the base. Add collar and crank.','Let the rod down the slanting guide, round end first, until it lies on the bevelled rim.','Turn the crank: the rod goes out and in once at each turn.']; m.phis=[0,.6,1.2,1.8,2.4,3.1,3.8,4.5,5.2,5.9]; return m
def m274():
    G=kin(274)['G']; zb,c,x1,Lf,xs,rr=[G[q] for q in('zb','c','x1','Lf','xs','rr')]; m=Model(274,'Governor with parabolic arms'); std_small(m); zt=zb+12+4; m.part('base','Base with step bearing',post_base(-54,54,-46,46,33.7,[],'507 · No. 274')); m.put('base',I)
    hw=soft(cyl(20,7),.8)-bore('d',30)
    for k in range(12): hw=hw-cyl(2.2,20,-2,21*cos(k*pi/6),21*sin(k*pi/6))
    m.part('hw','Finger wheel',hw,'driver',note='glued on the spindle; spin it with a finger'); m.put('hw',UP(0,0,34),'a'); m.part('sa','Spindle',shaft(zt+9-4.5),'steel',note=ROD); m.put('sa',UP(0,0,4.5),'a',P=SHAFT_P); m.put('cap',UP(0,0,zb+4.4),'a')
    xe=x1+rr+1; n=24; off=lambda q:(q+q/c/hypot(q/c,1)*rr,rr+q*q/2/c-rr/hypot(q/c,1)); top=[off((x1+1)*(2*i/n-1)) for i in range(n+1)]; xe,ye=top[-1]; pf=poly([(-xe-6,ye+9),(-xe-1,ye+9)]+top+[(xe+1,ye+9),(xe+6,ye+9)]+[(x+ (6 if x>=0 else -6)*abs(x)/xe,y-7) for x,y in top[::-1]]); ar=extrude(pf+Pos(0,-4)*Rectangle(20,16),14)
    ar=ar-Pos(0,0,7)*Rot(-90,0,0)*Pos(0,0,-40)*bore('d',90); m.part('ar','Parabolic arms B',ar,'driver',note='glued on the spindle'); car(m,'ar','a'); addp(m,'ar',fr(FX,FZ,-FY,(0,7,zb)),parent='car')
    bl=rev([(0,0),(9,0),(12.4,3.4),(13,6),(13,10),(7,10),(7,17.35),(0,17.35)])-cyl(4.1,40,-2); m.part('bl','Half of a ball with roller',bl,'driven',note='four alike; two glued on each axle make a ball K with its roller L'); La=2*(17.4+.4+5.4+.4+7.2); m.part('pn','Cross-pin',cyl(3.95,La),'steel',note='four alike, or 8 mm rod')
    rd=hull2([(0,0,4.6),(0,Lf,4.6)])+Circle(7.5)+Pos(0,Lf)*Circle(7.5); m.part('rd','Rod F',extrude(rd,5.4)-cyl(HOLE/2,20,-2)-cyl(HOLE/2,20,-2,0,Lf),'link',note='four alike')
    sv=soft(box(-19,19,-17.3,17.3,-7,7),.8)-cyl(HOLE/2,40,-20)
    for s in(1,-1): sv=sv-Pos(s*xs,0,0)*Rot(90,0,0)*Pos(0,0,-30)*cyl(4.1,60)
    m.part('sv','Sleeve',Pos(0,0,7)*sv,'driven',note='slides freely on the spindle'); addp(m,'sv',UP(0,0,0),None,1,UP(0,0,-7),['zs',0,0,1],'car')
    for s in(1,-1):
        S=['x',s,0,0,'z',0,0,1]; Z=['zs',0,0,1]
        addp(m,'bl',fr(FX,-FZ,FY,(0,-17.4,0)),None,1,None,S,'car'); addp(m,'bl',fr(FX,FZ,-FY,(0,17.4,0)),None,1,None,S,'car'); addp(m,'pn',fr(FX,FZ,-FY,(0,La/2,0)),None,1,None,S,'car'); addp(m,'pn',fr(FX,FZ,-FY,(s*xs,La/2,0)),None,1,None,Z,'car')
        for y,M in((-17.8,fr(FX,FZ,-FY,(s*xs,-17.8,0))),(17.8,fr(-FX,FZ,FY,(s*xs,17.8,0)))): addp(m,'rd',M,'b',-s*(1 if y<0 else -1),None,Z,'car')
        for y,F in((-23.6,lambda x:fr(FX,FZ,-FY,(x,-23.6,0))),(23.6,lambda x:fr(-FX,FZ,FY,(x,23.6,0)))): addp(m,'cap',F(0),None,1,None,S,'car'); addp(m,'cap',F(s*xs),None,1,None,Z,'car')
    m.phis=[.1,2,4,7,10,13,16,19,22]; m.steps=['Glue the finger wheel on the spindle and stand it in the post of the base.','Slide on the sleeve, then glue the parabolic arms on the spindle, collar on top.','Set two half balls on each side of an arm, rollers inwards on the curve, and glue them on a cross-pin.','Join balls and sleeve with the four rods and their collars.','Spin the finger wheel: at one certain speed the balls stay at any height; a little faster and they climb, a little slower and they sink.']; return m
def m275():
    G=kin(275)['G']; ro,rf,p,z0,Lw,h,n,zr=[G[q] for q in('ro','rf','p','z0','Lw','h','n','zr')]; m=Model(275,'Worm and rack'); std_small(m); yp=14; m.part('base','Base',base(-54,54,-42,40,[('y',-38,30,yp,T)],'507 · No. 275')); m.put('base',I); FR=FRONT(0,yp+T,0)
    fp=plate(hull2([(-32,114,6),(24,114,6),(-33,8,5),(25,8,5)]),T,[],tongue=(-38,30)); Y=lambda y:yp+T-y
    fp=fp+box(-34,-20.4,40,118,T-.5,Y(-8.4)); 
    for a,b in((z0-14,z0-3),(z0+Lw+3,z0+Lw+14)): fp=fp+box(-7.6,13,a,b,T-.5,Y(-9))
    fp=fp-Pos(0,0,Y(0))*Rot(-90,0,0)*cyl(HOLE/2,300,-10); m.part('frame','Frame with two bearings and rail',fp,'frame',note='print on its back'); m.put('frame',FR)
    m.part('kp','Front rail',box(-34,-15,46,116,0,3.4),'frame',note='glued on the rail; keeps the rack in its place'); m.put('kp',FRONT(0,-8.6,0))
    zz=z0; rk=box(-20,-rf-.5,0,h,0,yp+8-.4)  # local x = X, y = Z - zr, z toward the viewer from y=yp-.2
    cut=Pos(0,0,yp-.2)*Rot(-90,0,0)*Pos(0,0,-(zr-z0))*threadsolid(ro,rf,p,h+20,1,.36,zr-z0-10) if False else None
    th=threadsolid(ro,rf,p,h+20,1,.36,zr-z0-10) # in the frame of the worm: origin at z0, world axes
    W=Location((0,0,0)); rkw=box(-20,-rf-.5,-8,yp-.2,zr-z0,zr-z0+h)-th; rkl=Rot(-90,0,0)*rkw if False else rkw.moved(Location((0,-(yp-.2),-(zr-z0)))); rkp=Rot(-90,0,0)*rkl
    m.part('rk','Rack',rkp,'driven',note='printed on its back; its teeth have the shape of the thread',tol=TOL); addp(m,'rk',fr(FX,FZ,-FY,(0,yp-.2,zr)),None,1,None,['z',0,0,1])
    m.part('wm','Worm',sleeve(ro,rf,p,Lw),'driver',note='printed upright; glued on the shaft',tol=TOL); m.put('wm',UP(0,0,z0),'t'); zt=z0+Lw+14; m.part('sa','Worm shaft',shaft(zt-(z0-14)+15.8+7.6),'steel',note=ROD); m.put('sa',UP(0,0,z0-21.6),'t',P=SHAFT_P); m.put('cap',DOWN(0,0,z0-14.3),'t',-1); crk(m,lambda q:UP(0,0,zt+.4+q),'t',24,1)
    m.steps=['Press the frame into the base.','Hold the worm between the two bearings, pass the shaft through from above and glue the worm on it. Add the collar below and the crank above.','Set the rack beside the worm, teeth in the thread, and glue the front rail on.','Turn the crank: the rack climbs or sinks.']; m.phis=[0,.4,.9,1.5,2.2,3,5,9,14,18,22,27]; return m
MODELS.update({272:m272,274:m274,275:m275})
