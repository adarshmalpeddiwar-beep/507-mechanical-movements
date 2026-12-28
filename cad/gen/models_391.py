from models_381 import *
fl(391,392,394,395,396,397,398)
def m393():
    G=kin(393)['G']; R,zc,t,g,rb,zs=[G[q] for q in('R','zc','t','g','rb','zs')]; m=Model(393,'Machine for polishing lenses'); std_small(m); W=lambda h:26-12*(h-6)/(zs+28)
    b=base(-64,64,-46,56,[('y',-22,22,44,T)],'507 · No. 393')+cyl(30,zc-5.9,5.9)-cyl(4.1,30,zc-16); m.part('base','Base with block for the lens',b); m.put('base',I)
    m.part('ln','Lens',(Sphere(R)&cyl(60,60))+cyl(3.95,14,-14)if False else (Sphere(R)&cyl(60,60))-cyl(4.1,9,-1),'steel',note='stands for the glass; print it with a fine layer height'); m.put('ln',UP(0,0,zc)); m.part('pg','Peg',cyl(3.95,22),'small'); m.put('pg',UP(0,0,zc-14.5))
    st=extrude(poly([(-22,2.2),(22,2.2),(22,18.6),(26-1.6,18.7),(14,zs+34),(-14,zs+34),(-24.4,18.7),(-22,18.6)]),T)-Pos(0,0,-1)*extrude(Pos(0,zs+6)*Rectangle(20.3,12.3),20); m.part('st','Stand',st,'frame'); m.put('st',fr(FX,FZ,-FY,(0,44+T,0)))
    br=soft(box(-12,12,-12,44,0,12),.6)+box(-10,10,43,44+T,0,12)-cyl(HOLE/2,20,-2); m.part('br','Bearing',br,'frame',note='its tab is glued into the stand'); m.put('br',UP(0,0,zs))
    ax=np.array([sin(g),0,cos(g)]); bq=ax*(R+t+9); L=zc; bz=bq[2]+zc; P0=(bq[0]+9*ax[0],0,bz+9*ax[2]); P1=(0,0,zs-14); d=np.array(P1)-np.array(P0); ln=float(np.linalg.norm(d)); rod=Plane(origin=P0,z_dir=tuple(d))*cyl(5,ln); so=Plane(origin=(bq[0],0,bz),z_dir=tuple(ax),x_dir=(0,1,0))*(cyl(9,14,-2)-Sphere(rb+.25)-cyl(rb+.25,9,-9)); he=cyl(9,18,zs-23)-cyl(4.05,30,zs-11)
    m.part('ar','Bent arm with socket',flip(Pos(0,0,-(zs-5))*((rod+so+he)-cyl(4.05,13,zs-17)),0),'driver',note='print it standing on its head, with supports under the socket'); m.put('ar',UP(0,0,zs-5),'a',P=np.array(FL(0),float))
    m.part('sh','Shaft',cyl(3.95,48)&box(-9,9,-3.2,9,-1,60),'steel',note='glued into the arm; or 8 mm rod with a flat'); m.put('sh',UP(0,0,zs-16.5),'a'); m.part('co','Collar',cyl(8,5)-dbore(9,-1),'small'); m.put('co',UP(0,0,zs+12.2),'a'); crk(m,lambda q:UP(0,0,zs+17.4+q),'a',30,1)
    dome=(Sphere(R+t)-Sphere(R+.2))&(Pos(0,0,0)*rev([(0,0),(60*sin(1.02),60*cos(1.02)),(60*sin(1.02),60),(0,60)])); cu=dome+cyl(3.4,8.5,R+t-1.2)+Pos(0,0,R+t+9)*Sphere(rb); q0=cu.bounding_box().min.Z; m.part('cu','Polishing cup with ball',Pos(0,0,-q0)*cu,'driven',note='line it with thin felt; support inside the cup')
    m.inst.append(dict(part='cu',M=np.eye(4),j='s',sg=1,P=None,parent='tilt',name=None,tx=None,show=None)); F=fr((cos(g),0,-sin(g)),FY,(sin(g),0,cos(g)),(0,0,0)); m.inst[-1:-1]=[]; c=m.inst.pop(); i=[q for q in m.inst if q['part']=='ln'][0]
    ar=[q for q in m.inst if q['part']=='ar'][0]; ar['name']='arm'; addp(m,'cu',np.array(UP(0,0,zc-(zs-5)),float)@np.array(F,float),'s',1,np.array(UP(0,0,q0),float),None,'arm')
    m.steps=['Press the stand into the base, glue the tab of the bearing into it and peg the lens on its block.','Set the cup on the lens. Glue the shaft into the bent arm, lead it up through the bearing, the socket over the ball, and add collar and crank.','Turn the crank: the cup wanders round the lens and slowly turns about itself.']; m.phis=[0,1,2.4,4,6,8.5,11]; return m
MODELS[393]=m393
def m399():
    G=kin(399)['G']; X,p,ro,rf,H,Ls,U,r=[G[q] for q in('X','p','ro','rf','H','L','U','r')]; m=Model(399,'Screw link for chains'); f=r-.8
    bow=Pos(0,0,H)*(Rot(90,0,0)*(Rot(0,0,0)*Torus(X,r)))&box(-99,99,-99,99,H,H+99); b=bow+cyl(r,H-28.8+.01,28.8,-X)+cyl(r,H-Ls+.01,Ls,X); b=b&box(-99,99,-f,f,-99,200); b=b-cyl(3.1,14,Ls-1,X); lay=Pos(0,0,f)*(Rot(-90,0,0)*b); Pl=np.linalg.inv(np.array([[1,0,0,0],[0,0,1,0],[0,-1,0,f],[0,0,0,1.]]))
    m.part('ha','Half of the link',lay,'link',note='two alike; print them solid, lying on the flat'); D=np.array(fr(-FX,FY,-FZ,(0,0,0)),float); E=np.eye(4); HS=[(E,['u',0,0,1]),(D,['d',0,0,1])]
    for M,s in HS: add(m,'ha',M,None,Pl,s)
    sc=threadsolid(ro,rf,p,Ls+3,1,0,-3)+cyl(3.0,12,Ls-.01); m.part('sc','Screw',Pos(0,0,3)*sc,'steel',tol=TOL,note='two alike; print standing, glue the peg into the leg'); 
    SM=[M@np.array(UP(X,0,0),float) for M,s in HS]
    for q,(M,s) in enumerate(HS): add(m,'sc',SM[q],None,np.array(UP(0,0,-3),float),s)
    nu=Pos(0,0,-10)*hexa(22,42)-cyl(8.2,40,1.9); nu=nu-threadsolid(ro,rf,p,16,1,.33,-12); m.part('nu','Swivel-nut',Pos(0,0,10)*nu,'driver',tol=TOL,note='two alike')
    ca=cyl(8.05,3.2,28.9)+cyl(10.6,2,32)-cyl(r+.3,20,20); m.part('ca','Cap of the nut',flip(ca,34),'driver',note='two alike; glued into the nut after the head is on'); hd=cyl(7.6,3.2)-cyl(2.1,9,2.4) if False else cyl(7.6,3.1); m.part('hd','Head of the leg',hd+cyl(2.5,8,3.09),'small',note='two alike; its peg is glued into the leg')
    lg=m.parts['ha']; b2=b-cyl(2.6,9,28.7,-X); lg['solid']=Pos(0,0,f)*(Rot(-90,0,0)*b2)
    for q,(M,s) in enumerate(HS):
        MN=M@np.array(UP(-X,0,0),float); Pm=mesh_thr(SM[1-q],MN,p); add(m,'nu',MN,'n',Pm@np.array(UP(0,0,-10),float),s); add(m,'ca',MN,'n',np.array(FL(34),float),s); add(m,'hd',MN,None,np.array(UP(0,0,25.65),float),s)
    m.part('ri','Chain ring',Pos(0,0,3.3)*(Torus(15,4)&box(-99,99,-99,99,-3.3,3.3)),'driven',note='two alike, for the ends of the chain; or real chain'); z=H+X+5.6
    for M,s in HS: add(m,'ri',M@np.array(fr(FY,FZ,FX,(0,0,z)),float),None,np.array(UP(0,0,-3.3),float),s)
    m.steps=['Glue the screws into the short legs.','Hang a chain ring in each half. Slide a cap on each long leg, glue the head into its end, draw the nut over it and glue the cap into the nut.','Bring the halves together and turn both nuts, a little at a time each.']; m.phis=[0,1,3,5,7,9,11,13]; return m
MODELS[399]=m399
def m400():
    G=kin(400)['G']; zb,zs,xc,xp,rc,ed=[G[q] for q in('zb','zs','xc','xp','rc','ed')]; m=Model(400,'Four-motion feed of a sewing machine'); std_small(m)
    b=base(-100,92,-40,44,[('y',-80,46,32,T),('x',-14,14,0,T),('x',-14,14,58,T)],'507 · No. 400'); m.part('base','Base',b); m.put('base',I)
    w=box(-94,56,18.7,zb+9,0,T)+box(-80,46,2.2,19,0,T)+box(-94,-86,20,zb+9,T-.01,50); w=w+Pos(-86,zb,T+32)*(Rot(0,90,0)*cyl(2.9,8,-.5)); gb=box(-44,0,zb-10,zb-5.3,T-.01,53)+box(-44,0,zb-10,zb-1,T-.01,30.6)+box(-44,0,zb-10,zb-2,49.4,53); m.part('wa','Back wall with guide',w+gb,'frame',note='print it lying on its back; the guide stands up'); m.put('wa',fr(FX,FZ,-FY,(0,40,0)))
    A=box(-50,-39.5,-9,9,-5,5)+box(-40,22,-9,-4.4,-5,5)+box(-40,22,4.4,9,-5,5)+box(16,22,-9,9,-7.7,-4.8)+box(17,22,-2,2,-12.5,-7)+cyl(2,7.7,-12.5,22,0); A=A+Pos(-52,0,0)*(Rot(0,90,0)*cyl(2.9,6,-3)); A=A-hol(xp,0,0,'y',2.05,40); m.part('ba','Forked bar A',flip(A,5),'link',note='print it upside down'); add(m,'ba',UP(0,0,zb),P=np.array(FL(5),float),sl=['x',1,0,0])
    te=[(-4,-4.5),(90,-4.5),(90,5)]
    for i in range(7,-1,-1): te+= [(62.4+i*3.4,8),(61+i*3.4,5)]
    te.append((-4,5)); fe=extrude(poly(te),8)-cyl(2.2,20,-2); m.part('fe','Feeder B with teeth',fe,'driven'); add(m,'fe',fr(FX,FZ,-FY,(xp,0,zb)),'b',np.array(UP(0,0,-4),float),['x',1,0,0]); m.inst[-1]['sg']=-1; m.part('pn','Pivot pin',cyl(2,18),'steel',note='or 4 mm rod'); add(m,'pn',fr(FX,FZ,-FY,(xp,9,zb)),sl=['x',1,0,0])
    ca=extrude(poly([(rc[i]*cos(pi/2-i*pi/90),rc[i]*sin(pi/2-i*pi/90)) for i in range(179,-1,-2)]),9); N=90; P=lambda r,i,z:(r*cos(pi/2-(i%N)*2*pi/N),r*sin(pi/2-(i%N)*2*pi/N),z); h=[ed[2*i]-xc for i in range(N)]; fs=[]; q=lambda *v:fs.append(make_face(Polyline(*v,close=True)))
    for i in range(N):
        j=(i+1)%N; q(P(15,i,1),P(15,j,1),P(15,j,h[j]),P(15,i,h[i])); q(P(10.5,i,1),P(10.5,j,1),P(10.5,j,h[j]),P(10.5,i,h[i])); q(P(10.5,i,1),P(10.5,j,1),P(15,j,1),P(15,i,1)); q(P(10.5,i,h[i]),P(10.5,j,h[j]),P(15,j,h[j])); q(P(10.5,i,h[i]),P(15,j,h[j]),P(15,i,h[i]))
    tu=Solid(Shell(fs)); tu=tu if tu.volume>0 else Solid(tu.wrapped.Reversed()); ca=ca+tu-bore('d',40); m.part('ca','Cam C',flip(ca,9),'driver',note='radial cam lifts, end cam pushes'); m.put('ca',RIGHT(xc,0,zs),'c',P=np.array(FL(9),float))
    bp=extrude(poly([(-14,2.2),(14,2.2),(14,18.6),(9.6,zs+2),(5,zs+7.4),(-5,zs+7.4),(-9.6,zs+2),(-14,18.6)]),T)-Pos(0,zs)*cyl(HOLE/2,20,-2); m.part('bp','Bearing',bp,'frame',note='two alike')
    for x in(0,58): m.put('bp',RIGHT(x,0,0))
    m.part('sh','Shaft',shaft(T+58+16.4+9),'steel',note=ROD); m.put('sh',RIGHT(-9,0,zs),'c',P=SHAFT_P); m.put('cap',LEFT(-.4,0,zs),'c',-1); crk(m,lambda k:RIGHT(58+T+.4+k,0,zs),'c',22,1)
    m.part('tb','Needle-plate',soft(box(-20,70,-28,40,0,2.6),.4)-box(4,60,-6,6,-1,9),'frame',note='glued on the back wall; the teeth rise through its slot'); m.put('tb',UP(0,0,zb+9.05))
    m.hw=['One compression spring, about 9 mm across, 45 mm long, wire 0.6 to 0.8 mm.','A strip of cloth.']; m.steps=['Press the back wall and the bearings into the base while the shaft with its cam is passed through them; add cap and crank.','Pin the feeder between the two arms of the bar. Set the spring on its two pegs and lay the bar in the guide, its nose against the end cam and the feeder on the radial cam.','Glue the needle-plate on the back wall and lay a strip of cloth on it, a light weight on top.','Turn the crank: the cloth goes forward a stitch at each turn.']; m.phis=[0,.4,.7,1.2,1.8,2.4,3,3.5,4,4.8,5.6]; return m
MODELS[400]=m400
