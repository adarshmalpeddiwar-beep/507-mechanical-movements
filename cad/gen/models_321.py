from models_311 import *
fl(322,324,325,326,327,328,329)
def h321(m,F): never(m,'bs',"Spring S S'",extrude(rib2([(0,0),(8,9),(18,12.5),(28,9),(36,0)],1.1),5),'print it in PETG, lying flat, and bend it between the two pins')
def rib2(p,t):
    from shapely.geometry import LineString
    g=LineString(p).buffer(t/2,cap_style=2); return poly(list(g.exterior.coords)[:-1])
MODELS[321]=lambda: flatmodel(321,post=h321)
def m323():
    G=kin(323)['G']; L,W,R,xw,zc=[G[q] for q in('L','W','R','xw','zc')]; m=Model(323,'Rolling parallel ruler'); std_small(m); zz=4
    m.part('bd','Drawing-board',soft(box(-100,100,-66,66,0,4),.5),'frame',note='or use any board or sheet of paper'); m.put('bd',I)
    h=11+.0; ru=box(-88,88,-22,22,.8,5)
    for s in(-1,1): ru=ru-box(*sorted((s*60.5,s*79.5)),-9.9,9.9,-1,9)
    for x in(-84,-52,52,84): ru=ru+box(x-4,x+4,-7,7,4.9,19)
    ru=Pos(0,0,-.8)*(ru-RIGHTB(h)); m.part('ru','Ruler B',ru,'driver',note='the axle snaps into the four bearings from above')
    S=lambda M,**k: m.inst.append(dict(dict(part=None,M=np.array(M,float),j=None,sg=1,P=None,parent=None,name=None,tx=None,show=None,sl=['y',0,1,0]),**k)); S(UP(0,0,zz+.8),part='ru')
    pts=[(cos(i*pi/36)*(11 if i%2 else 10.4),sin(i*pi/36)*(11 if i%2 else 10.4)) for i in range(72)]; w=extrude(poly(pts),10)-bore('d',30); m.part('wh','Wheel A',w,'driven',note='two alike, glued on the axle'); Rr=lambda x: fr(FY,FZ,FX,(x,0,zz+h)); S(Rr(-75),part='wh',j='r'); S(Rr(65),part='wh',j='r')
    m.part('sa','Axle C',shaft(182),'steel',note=ROD); S(RIGHT(-91,0,zz+h),part='sa',j='r',P=np.array(SHAFT_P))
    m.part('kn','Finger-roll',soft(cyl(5.8,40),.5)-bore('d',60),'driven',note='glued on the axle'); S(Rr(-20),part='kn',j='r')
    m.steps=['Glue the finger-roll and the two wheels on the axle.','Press the axle from above into the four bearings of the ruler, the wheels in their windows: they stand out a little below.','Press the ruler down lightly and roll it over the paper.']; m.phis=[0,.4,.8,1.6,2.4,3.2,4,4.7,5.5]; return m
def RIGHTB(h): # bearings open at the top, a little narrower than the axle, so that it snaps in
    a=None
    for x in(-90,-60,40,75): 
        c=Plane(origin=(x,0,h),x_dir=(0,1,0),z_dir=(1,0,0))*extrude(Circle(HOLE/2)+Pos(0,10)*Rectangle(7.3,20),16); a=c if a is None else a+c
    return a
MODELS[323]=m323
def m330():
    G=kin(330)['G']; zs,r,L,e,zg=[G[q] for q in('zs','r','L','e','zg')]; m=Model(330,'Piston-rod prolonged into a guide, with forked connecting-rod'); std_small(m)
    b=base(-40,92,-46,58,[('x',-16,16,26,T),('x',-16,16,66,T),('y',-24,24,36,T)],'507 · No. 330')+cyl(15,50,6)-cyl(8.6/2,80,-1); m.part('base','Base with cylinder',b); m.put('base',I)
    m.part('sr','Bearing plate',plate(hull2([(0,zs,12),(-11,8,5),(11,8,5)]),T,[(0,zs,HOLE)],tongue=(-16,16)),note='two alike'); m.put('sr',RIGHT(26,0,0)); m.put('sr',RIGHT(66,0,0))
    gd=plate(hull2([(0,zg,11),(-19,8,5),(19,8,5)]),T,[],tongue=(-24,24))+Pos(0,zg,T-.1)*box(-5,5,-6,6,0,30)+Pos(0,zg-6,44)*Rot(-90,0,0)*cyl(8,12) - Pos(0,zg-20,44)*Rot(-90,0,0)*cyl(HOLE/2,40); m.part('gd','Stand with guide A',gd,'frame',note='printed on its back'); m.put('gd',FRONT(0,44,0) if False else fr(FX,FZ,tuple(-c for c in FY),(0,44,0)))
    SL=dict(sl=['z',0,0,1]); put=lambda pid,M,**k: m.inst.append(dict(dict(part=pid,M=np.array(M,float),j=None,sg=1,P=None,parent=None,name=None,tx=None,show=None),**k))
    pr=cyl(3.95,72+e-.0)-Pos(0,0,72)*Rot(0,90,0)*cyl(2.1,30,-15); m.part('pr','Piston-rod',pr,'driven',note='or 8 mm rod; the cross-pin goes through its hole'); put('pr',UP(0,0,-72),**SL)
    m.part('cp','Cross-pin',cyl(2,36),'steel',note='or 4 mm rod'); put('cp',RIGHT(-18,0,0),**SL)
    # connecting-rod lies in its own plane: local x along the shaft, local y upwards
    s=None
    for a,b in((-17,-11),(11,17)):
        q=box(a,b,-7,68,-5,5); s=q if s is None else s+q
    s=s+box(-17,17,60,69,-5,5)+box(-3.5,3.5,68,L,-5,5)+Pos(-3.5,L,0)*Rot(0,90,0)*cyl(8,7)-Pos(-20,L,0)*Rot(0,90,0)*cyl(HOLE/2,60)-Pos(-20,0,0)*Rot(0,90,0)*cyl(2.15,60); s=s&box(-30,30,-20,L+20,-5,8.2); m.part('cr','Forked connecting-rod',Pos(0,0,5)*s,'link',note='printed lying down')
    # turns about the cross-pin (world X); hinge frame: z along +X
    H=fr(FY,FZ,FX,(0,0,0)); put('cr',H,j='a',sg=-1,P=np.array(fr((0,0,1),(0,1,0),(-1,0,0),(5,0,0))),**SL)
    # crank web with pin, shaft, fly-wheel
    w=extrude(hull2([(0,0,9),(0,r,8)]),6)-bore('d',30)+cyl(3.9,20.6,-14.6,0,r); w=w; m.part('wb','Crank with pin',extrude(hull2([(0,0,9),(0,r,8)]),6)-bore('d',30)-cyl(4.1,30,-3,0,r),'driver',note='glued on the shaft'); W=lambda x: fr(FY,FZ,FX,(x,0,zs)); m.put('wb',W(19),'c',-1); m.part('kp','Crank-pin',cyl(3.95,30.4),'steel',note='or 8 mm rod; glued into the crank'); m.put('kp',W(-5.4),'c',-1,fr(FX,FY,FZ,(0,r,0))); 
    fw=cyl(40,8)-cyl(32,20,-2)+cyl(10,8)
    for k in range(4): fw=fw+Rot(0,0,90*k)*box(0,35,-4,4,0,6)
    m.part('fw','Fly-wheel',fw-bore('d',30),'driver',note='glued on the shaft'); m.put('fw',W(42),'c',-1); m.part('sa','Shaft',shaft(74+.4+6.4+9.4-19),'steel',note=ROD); m.put('sa',RIGHT(19,0,zs),'c',-1,P=SHAFT_P); crk(m,lambda q:RIGHT(74.4+q,0,zs),'c',24,-1)
    m.steps=['Press the guide stand and the first bearing plate into the base. Glue the crank with its pin on the shaft.','Pass the shaft through the first plate, put on the fly-wheel, press in the second plate and add the crank handle.','Lower the piston-rod through the guide A into the cylinder. Put the fork round it, push the cross-pin through fork and rod, and hang the upper eye on the crank-pin.','Turn the crank.']; m.phis=[0,.5,1,1.5,2,2.6,3.1,3.7,4.3,4.8,5.4,6]; return m
MODELS[330]=m330
