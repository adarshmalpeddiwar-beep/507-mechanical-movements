from models_371 import *
fl(383,386,387,388,389,390)
def prism(P0,P1,z0,z1): return loft([Pos(0,0,z0)*poly(P0),Pos(0,0,z1)*poly(P1)],ruled=True)
def mesh_thr(Mn,Ms,p): # turn a right-hand screw so that its thread lies in the groove of the nut
    Mn=np.array(Mn,float); Ms=np.array(Ms,float); u0,a,o=Mn[:3,0],Mn[:3,2],Mn[:3,3]; u1,b,q=Ms[:3,0],Ms[:3,2],Ms[:3,3]; c=float(np.dot(q-o,a)); psi=atan2(float(np.dot(np.cross(u0,u1),a)),float(np.dot(u0,u1))); e=c-p*psi/2/pi; return np.array(rotz((1 if np.dot(a,b)>0 else -1)*2*pi*e/p),float)
TH=lambda z:np.array(fr(FX,FY,FZ,(0,0,z)),float)
def m381():
    G=kin(381)['G']; k,yb,x0,x1,h,tz,sl=[G[q] for q in('k','yb','x0','x1','h','tz','sl')]; m=Model(381,"Joiner's clamp"); yc=lambda x: yb+4+(x-x0)*k; o=sl*h
    b=soft(box(-96,96,-40,40,0,tz),1)
    P=[(-96,yc(-96)),(-10,yc(-10)),(-10,40),(-96,40)]; Q=[(-96,yc(-96)-o),(-10,yc(-10)-o),(-10,40),(-96,40)]; c=prism(P,Q,tz-.01,tz+h); b=b+c+mirror(c,Plane.XZ)
    m.part('bed','Bed with two cheeks',b,'frame',note='the inner sides of the cheeks lean inwards (dovetail)'); m.put('bed',I); c=.14; a,e=x0,x1-4
    W0_=[(a,yb),(e,yb),(e,yc(e)-c),(a,yc(a)-c)]; W1=[(a,yb),(e,yb),(e,yc(e)-o-c),(a,yc(a)-o-c)]; w=prism(W0_,W1,0,h-.2); m.part('w1','Wedge, back',w,'driver'); m.part('w2','Wedge, front',mirror(w,Plane.XZ),'driver'); add(m,'w1',UP(0,0,tz+.1),sl=['s',1,0,0,'sl',0,1,0]); add(m,'w2',UP(0,0,tz+.1),sl=['s',1,0,0,'sl',0,-1,0])
    m.part('bo','Board',box(-88,112,-yb+.1,yb-.1,0,34),'driven',note='any strip of wood 16 mm thick will do'); add(m,'bo',UP(0,0,tz+.05),sl=['b',1,0,0]); m.steps=['Slide the two wedges between the cheeks from the wide end.','Stand the board on edge between them and push the wedges home by hand or with a light blow.','Plane towards the narrow end: the harder you push, the tighter it holds. Knock the wedges back to free the board.']; m.phis=[0,1,3,5.2,7,8.5,10,12.4,13.6,15,17]; return m
MODELS[381]=m381
def m382():
    G=kin(382)['G']; zp,z0,hh,W,H_,dy=[G[q] for q in('zp','z0','hh','W','H','dy')]; m=Model(382,'Adjustable stand'); ro,rf,p=4,2.9,2
    b=rev([(0,0),(45,0),(46,1),(46,6),(40,10),(16,18),(11,30),(15,46),(12,60),(10,66),(10,zp),(0,zp)])-cyl(HOLE/2,99,14); b=b-Pos(0,0,76)*Rot(0,90,0)*threadsolid(ro,rf,p,12,1,.33,2.6); m.part('pi','Pillar with socket',b,'frame',tol=TOL); m.put('pi',I)
    def thumb(L):
        s=cyl(8,5)+Pos(0,0,4.9)*threadsolid(ro,rf,p,L+.1,1,0,0)
        for q in range(8): s=s-cyl(1.3,20,-2,8.4*cos(q*pi/4),8.4*sin(q*pi/4))
        return s
    m.part('ts','Set-screw',thumb(9.4),'small',tol=TOL,note='holds the stem'); MS=np.array(LEFT(4.35+9.4+5,0,76),float); m.put('ts',MS,P=mesh_thr(fr(-FZ,FY,FX,(0,0,76)),MS@TH(4.9),p))
    zh=z0+hh; m.inst.append(dict(part='st',M=np.array(UP(0,0,0),float),j='r',sg=1,P=np.array(fr(FX,FY,FZ,(0,0,z0-40)),float),parent=None,name='stem',tx=None,show=None,sl=['z',0,0,1])); m.part('st','Stem',cyl(3.95,61),'steel',note='or 8 mm rod')
    hd=box(-6,6,-6,6,0,16)-cyl(4.05,8,-1)-hol(0,0,10,'x',4.3,40); m.part('hd','Head of the stem',hd,'link',note='glued on the stem'); addp(m,'hd',UP(0,0,zh-10),parent='stem')
    gl=box(-W/2,W/2,-H_/2,H_/2,0,5)-box(-W/2+6,W/2-6,-H_/2+6,H_/2-6,-1,1.2)
    for s in(-1,1): gl=gl+box(s*9-2.5,s*9+2.5,-6,6,4.9,-dy+5+6)
    gl=gl-hol(9,0,5-dy,'x',4.3,5.4)-Pos(-12,0,5-dy)*Rot(0,90,0)*threadsolid(ro,rf,p,6,1,.33,0); m.part('gl','Frame for the glass',gl,'driven',tol=TOL,note='a small mirror or a card is glued into its front'); addp(m,'gl',fr(FY,FZ,FX,(0,0,zh)),'t',1,np.linalg.inv(np.array(fr(FY,FZ,FX,(0,0,0)),float))@np.array(fr(FX,-FZ,FY,(0,dy-5,0)),float),None,'stem','glass')
    m.part('hs','Hinge screw',thumb(23.4),'small',tol=TOL,note='pinches the hinge'); GP=np.linalg.inv(np.array(fr(FY,FZ,FX,(0,0,0)),float)); MN=np.array(fr(FX,-FZ,FY,(0,dy-5,0)),float)@np.array(fr(-FZ,FY,FX,(-12,0,5-dy)),float); MS=np.array(LEFT(11.8+5,0,0),float); addp(m,'hs',GP@MS,None,1,mesh_thr(MN,MS@TH(4.9),p),None,'glass')
    m.steps=['Glue the head on the stem. Set it between the two lugs of the frame and put in the hinge screw.','Drop the stem into the pillar and turn in the set-screw.','Raise, turn and tilt the glass and pinch both screws.']; m.phis=[0,2,4,6,9,12,16]; return m
MODELS[382]=m382
def m384():
    G=kin(384)['G']; R,p,ro,rf,q0,q1,zb=[G[q] for q in('R','p','ro','rf','q0','q1','zb')]; m=Model(384,'Helicograph'); z=zb+R
    m.part('bd','Drawing-board',soft(cyl(100,zb),1)-cyl(HOLE/2-.1,20,2),'frame',note='lay a sheet of paper with a hole on it, and carbon paper under the wheel'); m.put('bd',I); m.part('pn','Centre pin',cyl(8,6)+cyl(3.95,z+16-2.2,5.9),'steel',note='printed head down'); m.put('pn',DOWN(0,0,z+22)); m.part('rg','Distance ring',cyl(8,R-8.2)-cyl(HOLE/2,40,-9),'small'); m.put('rg',UP(0,0,zb+.1))
    m.part('hd','Head',cyl(9,16)-cyl(HOLE/2,40,-9)-Pos(5.2,0,8)*Rot(0,90,0)*cyl(rf+.05,20),'link',note='turns on the centre pin; the axle is glued into it'); m.put('hd',UP(0,0,z-8),'a')
    A=np.array(UP(0,0,z),float); D=np.array(fr(FY,FZ,FX,(0,0,0)),float); ax=threadsolid(ro,rf,p,84,-1,0,10)+cyl(rf-.05,5,5.4); m.part('ax','Screwed axle',Pos(0,0,-5.4)*ax,'driver',tol=TOL,note='left-hand thread, printed standing'); m.inst.append(dict(part='ax',M=A,j='a',sg=1,P=D@TH(5.4),parent=None,name='ax',tx=None,show=None))
    w=rev([(0,-9),(10,-9),(10,-3),(R-.8,-3),(R,-1.4),(R,1.4),(R-.8,3),(10,3),(10,9),(0,9)])
    for i in range(36): w=w-Pos(0,0,-5)*cyl(.7,12,0,(R+.35)*cos(i*pi/18),(R+.35)*sin(i*pi/18))
    w=w-threadsolid(ro,rf,p,28,-1,.33,-14); m.part('wh','Wheel with nut',Pos(0,0,9)*w,'driven',tol=TOL,note='its notched rim marks the paper'); m.inst.append(dict(part='wh',M=D,j='w',sg=1,P=np.array(fr(FX,FY,FZ,(0,0,-9)),float),parent='axh',name=None,tx=None,show=None,sl=['q',1,0,0])); 
    m.inst[-2:-1]=[dict(part='hd',M=np.array(UP(0,0,z),float),j='a',sg=1,P=np.array(fr(FX,FY,FZ,(0,0,-8)),float),parent=None,name='axh',tx=None,show=None),m.inst[-2]]; m.inst=[i for i in m.inst if not(i['part']=='hd' and i['name'] is None)]
    m.steps=['Glue the plain end of the axle into the head. Screw the wheel on the axle.','Push the centre pin through the head and the distance ring into the board.','Lead the axle round by its outer end: the wheel rolls and screws itself outwards. Lead it back, and it comes in again.']; m.phis=[0,1,2.4,4,7,11,16,22]; return m
MODELS[384]=m384
def m385():
    G=kin(385)['G']; a,b,l,zd,zt=[G[q] for q in('a','b','l','zd','zt')]; m=Model(385,'Door shut by a weight'); 
    m.part('base','Base',base(-92,84,-78,34,[('y',-84,-10,-4,T),('y',72,80,-4,T)],'507 · No. 385')+cyl(5.6,13,5)-cyl(4.02,40,2)); m.put('base',I); pl=lambda s:Pos(0,0,4)*(Rot(-90,0,0)*s)
    w=box(-84,-10.5,-4,4,2.2,zd+4)+(cyl(8,34,zd-30+0,-b)); w=w-cyl(HOLE/2,60,zd-22,-b); m.part('wl','Wall',Pos(0,0,8)*(Rot(-90,0,0)*w),'frame',note='printed lying down'); m.put('wl',fr(FX,FZ,-FY,(0,8,0))); m.part('jb','Door-post',box(72,80,-4,4,2.2,zd+4)if False else Pos(0,0,4)*(Rot(-90,0,0)*box(-4,4,-4,4,2.2,zd+4)),'frame'); m.put('jb',fr(FX,FZ,-FY,(76,4,0))); m.part('hp','Hinge rod',cyl(3.95,zd-2.4),'steel',note='or 8 mm rod, glued into the base'); m.put('hp',UP(0,0,2.2))
    d=box(3,66,-4,4,18.6,zd)+box(6.4,66,-4,4,12,19)+cyl(7,zd-18.6,18.6)+cyl(8,34,zd-34,a); d=d-cyl(HOLE/2,200,-9)-cyl(HOLE/2,60,zd-22,a)-hol(56,0,50,'y',3.05,40); d=d&box(-20,99,-99,99,0,zd+20); m.part('dr','Door',Pos(0,0,8)*(Rot(-90,0,0)*d),'driver',note='printed lying down'); m.inst.append(dict(part='dr',M=np.eye(4),j='d',sg=1,P=np.array(fr(FX,FZ,-FY,(0,8,0)),float),parent=None,name='door',tx=None,show=None)); m.part('kn','Door-knob',cyl(6,5)+cyl(3,13),'small'); addp(m,'kn',fr(FX,-FZ,FY,(56,-9.2,50)),parent='door')
    pv=cyl(3.95,zt-8-(zd-20))+(box(-6,6,-2.2,2.2,zt-8-(zd-20)-.1,zt+5-(zd-20))+cyl(5,2,zt-8-(zd-20)-2)); pv=pv-hol(0,0,zt-(zd-20),'y',2.05,20); m.part('pv','Socket-pin with head',pv,'link',note='two alike; it must turn easily in its socket'); m.inst.append(dict(part='pv',M=np.array(UP(-b,0,zd-20),float),j='t',sg=1,P=None,parent=None,name='pA',tx=None,show=None)); m.inst.append(dict(part='pv',M=np.array(UP(a,0,zd-20),float),j='td',sg=1,P=None,parent='door',name='pD',tx=None,show=None))
    m.part('ar','Toggle arm',soft(extrude(hull2([(0,0,5),(l,0,5)]),4),.4)-cyl(2.2,20,-5)-cyl(2.2,20,-5,l),'link',note='two alike'); zz=zt-(zd-20); addp(m,'ar',fr(FX,FZ,-FY,(0,6.5,zz)),'e',parent='pA'); addp(m,'ar',fr(-FX,FZ,FY,(0,-6.5,zz)),'e',parent='pD'); m.part('pn','Arm pin',cyl(2,13),'steel',note='three alike; or 4 mm rod'); addp(m,'pn',fr(FX,FZ,-FY,(0,6.5,zz)),parent='pA'); addp(m,'pn',fr(FX,FZ,-FY,(0,6.5,zz)),parent='pD')
    S=['mx',1,0,0,'my',0,1,0,'mz',0,0,1]; add(m,'pn',UP(0,0,zt),'t',fr(FX,FZ,-FY,(0,6.5,0)),S); we=cyl(10,23)+box(-5,5,-2.2,2.2,23.9,47)-hol(0,0,42,'y',2.05,20); m.part('wt','Weight',we,'driven',note='print it solid'); add(m,'wt',UP(0,0,zt),'t',fr(FX,FY,FZ,(0,0,-42)),S)
    m.steps=['Press wall and door-post into the base and glue the hinge rod into its hole. Slide the door on the rod and glue in the knob.','Drop one socket-pin into the wall and the other into the door.','Join the two arms and the weight with one pin, and the other ends of the arms with the heads of the socket-pins.','Open the door by its knob and let go.']; m.phis=[0,1,2.5,4,6,8.5,10,12,13.5]; return m
MODELS[385]=m385
