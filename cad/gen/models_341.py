from models_331 import *
fl(341,342,343,344,345,346,348,349,350)
def m347():
    G=kin(347)['G']; zc,al,R,rb,ln,W=[G[q] for q in('zc','al','R','rb','ln','W')]; m=Model(347,'Disk engine'); std_small(m); t=tan(al)
    m.part('base','Base',base(-146,44,-46,46,[('x',-26,26,W-8,T),('x',-26,26,-W,T),('x',-16,16,-96,T),('x',-16,16,-122,T)],'507 · No. 347'))
    m.put('base',I)
    o=2.5/cos(al)+.4; hr=5/cos(al)+.6; r0=rb+.35; a1=al+asin(o*cos(al)/r0); a2=pi/2-al-asin(hr*cos(al)/r0); am=al+asin(o*cos(al)/(R+1.6))
    P=[(r0*cos(a1+(a2-a1)*i/14),r0*sin(a1+(a2-a1)*i/14)) for i in range(15)]+[(W*t+hr,W),(54,W),(54,0),(R+1.6,0)]+[((R+1.6)*cos(am*i/8),(R+1.6)*sin(am*i/8)) for i in range(1,9)]
    h=rev(P); foot=box(-26,26,2-zc,-44,W-8,W)
    for id,nm,sg,M in(('hr','Cylinder head, right',1,LEFT(W,0,zc)),('hl','Cylinder head, left',-1,RIGHT(-W,0,zc))):
        q=(h-(box(-99,-12,-99,99,-9,99) if sg>0 else box(12,99,-99,99,-9,99)))+foot-(cyl(R+1.7,W-6,-1)&box(-99,99,-99,-30,-9,99))*1 if False else (h-(box(-99,-12,-99,99,-9,99) if sg>0 else box(12,99,-99,99,-9,99)))+foot
        m.part(id,nm,Pos(0,0,W)*Rot(0,180,0)*q,'link',note='cut open in front to show the disk; the hollow of the ball seat holds the ball'); m.put(id,M)
    m.part('sr','Bearing plate',plate(hull2([(0,zc,12),(-11,8,5),(11,8,5)]),T,[(0,zc,HOLE)],tongue=(-16,16)),note='two alike'); m.put('sr',RIGHT(-96,0,0)); m.put('sr',RIGHT(-122,0,0))
    n=np.array([cos(al),0,sin(al)]); Y=np.array([0,1.,0]); X=np.cross(Y,n); at=lambda s:tuple(np.array([0,0,zc])+n*s)
    M0=np.array(fr(tuple(X),tuple(Y),tuple(n),(0,0,zc)),float); F0=np.array(RIGHT(-84,0,zc),float); L0=np.linalg.inv(F0)@M0
    # fly-wheel with the slanting hole for the rod
    fw=cyl(50,10)-cyl(41,20,-2)+cyl(11,10)
    for k in range(4): fw=fw+Rot(0,0,90*k)*box(0,44,-5,5,0,7)
    re=(ln+1)*t; fw=fw+cyl(11,10,0,0,-re)
    d=(0,sin(al),cos(al)); pt=(0,0,84); fw=fw-Plane(origin=(0,-84*t+0.0,0),x_dir=(1,0,0),z_dir=d)*extrude(Circle(4.3),99,both=True)-bore('d',60)
    m.part('fw','Fly-wheel with crank-arm',fw,'driver',note='glued on the shaft; the piston-rod turns in its slanting hole'); m.inst.append(dict(part='fw',M=F0,j='c',sg=-1,P=None,parent=None,name='fw',tx=None,show=None))
    m.part('rg','Distance ring',cyl(8,3.6)-cyl(HOLE/2,9,-2),'small'); m.put('rg',RIGHT(-87.8,0,zc))
    ch=lambda part,P=None: m.inst.append(dict(part=part,M=L0,j='c',sg=1,P=None if P is None else np.array(P,float),parent='fw',name=None,tx=None,show=None))
    dk=cyl(R,2.5)+(Sphere(rb)&box(-20,20,-20,20,0,20))-cyl(4.1,50,-9); m.part('dk','Half of the disk with half ball',dk,'driven',note='two alike, glued back to back on the rod'); ch('dk'); ch('dk',fr(FX,-FY,-FZ,(0,0,0)))
    m.part('ro','Piston-rod',cyl(3.95,ln+7+45),'steel',note='or 8 mm rod'); ch('ro',fr(FX,FY,FZ,(0,0,-ln-7)))
    m.part('kn','End knob',soft(cyl(7,10),1)-cyl(4.1,8,-1),'small',note='glued on the free end of the rod'); ch('kn',fr(FX,FY,FZ,(0,0,38.2)))
    m.part('sa','Shaft',shaft(64),'steel',note=ROD); m.put('sa',RIGHT(-138.6,0,zc),'c',-1,P=SHAFT_P); crk(m,lambda q:LEFT(-122.4-q,0,zc),'c',24,1)
    m.steps=['Glue the two halves of the disk back to back on the rod, 85 mm from its left end.','Press the left cylinder head into the base, pass the rod through it so that the ball sits in its seat, and press in the right head.','Glue the fly-wheel on its shaft and slip on the distance ring. Pass the shaft through the two bearing plates while the end of the piston-rod goes into the slanting hole of the fly-wheel, and press the plates into the base.','Glue the knob on the free end of the rod, add the crank and turn it: the disk rolls round between the two cones.']; m.phis=[0,.7,1.4,2.1,2.8,3.5,4.2,4.9,5.6]; return m
MODELS[347]=m347
