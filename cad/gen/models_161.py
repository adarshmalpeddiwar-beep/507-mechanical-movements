from models_151 import *
fl(164,166,168,169)
HX=lambda x,y,z:Pos(x,y,z)*Rot(0,0,90)
def addp(m,part,M,j=None,sg=1,P=None,sl=None,parent=None,name=None): m.inst.append(dict(part=part,M=np.array(M,float),j=j,sg=sg,P=None if P is None else np.array(P,float),parent=parent,name=name,tx=None,show=None,**({'sl':sl} if sl else {})))
import kit
def bvl(R,Z,mo,F,h,kind='d'): # mitre wheel with a gap where the plain one has a tooth, the flat of the bore staying put
    q=180/Z; old=kit.bore; kit.bore=lambda k,H:Rot(0,0,-q)*old(k,H)
    try: return Rot(0,0,q)*bevel(R,Z,mo,F,h,kind)
    finally: kit.bore=old
def crk(m,F,j,L,sg,end=True): # crank, grip and collars on a shaft; F(offset) = frame along the shaft
    'crank' in m.parts or (m.part('crank','Crank',crank_d(L),'driver'),m.part('grip','Grip',grip(),'small')); m.put('crank',F(0),j,sg); m.put('grip',F(0),j,sg,P=fr(FX,FY,FZ,(L,0,8.4))); m.put('cap',F(0),j,sg,P=fr(FX,FY,FZ,(L,0,23.3))); end and m.put('cap',F(8.3),j,sg)
R9=np.array(rotz(pi/2),float)
def balls(m,G,head_y=7,slv_y=13,cross=False):
    """arms with their balls, links and bolts; everything hangs on the turning frame 'sp' (joint s), world height 0"""
    e,L,l,rb,zt=[G[q] for q in('e','L','l','rb','zt')]; h=5.6; bz=.7*rb
    ar=extrude(hull2([(0,0,8),(L,0,6)]),h)+(Pos(L,0,bz)*Sphere(rb)&box(L-20,L+20,-20,20,0,60)); ar=ar-cyl(HOLE/2,20,-1)+cyl(3.95,2*h+.3+.2+7.2,0,l,0); m.part('ar','Arm with ball',ar,'driven',note='two alike; print it flat side down with 100 % infill, the heavier the better')
    lk=extrude(hull2([(0,0,8),(l,0,8)]),h)-cyl(HOLE/2,20,-1)-cyl(HOLE/2,20,-1,l,0); m.part('lk','Link',lk,'link',note='two alike')
    La=round(2*head_y+.3+h+.2+7.7,1); Lb=round(2*slv_y+.3+h+.2+7.7,1); m.part('ba',f'Bolt, {La:g} mm',axle(La),'steel',note=BOLTN); m.part('bb',f'Bolt, {Lb:g} mm',axle(Lb),'steel',note=BOLTN)
    for t in(0,1):
        K=np.array(rotz(pi*t),float); W=lambda x,y,z:K@FRONT(x,y,z) # local x right, y up, z toward the viewer
        A=lambda x,y,z:K@fr((0,0,-1),(1,0,0),(0,-1,0),(x,y,z)) # local x straight down, turning by +a swings it outwards
        addp(m,'ar',A(e,-head_y-.3,zt),'a',1,parent='sp'); addp(m,'cap',A(e,-head_y-.3,zt),'a',1,P=fr(FX,FY,FZ,(l,0,2*h+.5)),parent='sp')
        addp(m,'ba',W(e,head_y,zt),P=R9,parent='sp'); addp(m,'cap',W(e,-head_y-.3-h-.2,zt),parent='sp'); S=['zs',0,0,1]
        U=K@fr(FZ,(-1,0,0),(0,-1,0),(e,-slv_y-.3,0)); addp(m,'lk',U,'a',-1,sl=S,parent='sp'); addp(m,'bb',W(e,slv_y,0),P=R9,sl=S,parent='sp'); addp(m,'cap',W(e,-slv_y-.3-h-.2,0),sl=S,parent='sp')
    m.pins=getattr(m,'pins',set())|{'ar'}
def head(m,G,y=7):
    m.inst.append(dict(part='cap',M=np.eye(4),j='s',sg=1,P=None,parent=None,name='sp',tx=None,show={'never':1}))
    e,zt=G['e'],G['zt']; s=soft(box(-20,20,-y,y,0,16),.8)-dbore(30,-1); s=drill(s,e,y,8); m.part('hd','Cross-head',s,'driver',note='fixed on the flat of the spindle'); addp(m,'hd',UP(0,0,zt-8),parent='sp'); m.put('cap',DOWN(0,0,zt-8.3),'s',-1)
def drill(s,e,y,z): # two bolt holes along y, each with a pocket for the bolt head on the far side
    for t in(0,1): s-=Rot(0,0,180*t)*(Pos(e,y,z)*(Rot(90,0,0)*(cyl(8.3/2,99,-1)+Rot(0,0,90)*hexa(13.15,4.3)+Rot(0,0,90)*hexa(13.15,2,-1.99))))
    return s
def slv(G,gp=4,nk=26): # block on top, neck between two flanges below; printed upright, the undersides of the flanges are cones
    q=[(0,-nk-gp-4.6),(13,-nk-gp-4.6),(13,-nk-gp-2.6),(10.4,-nk-gp),(8.4,-nk-gp),(8.4,-nk+gp),(13,-nk+gp),(13,-nk+gp+3),(8.4,-nk+gp+7.6),(8.4,-8),(0,-8)]
    return drill(soft(box(-20,20,-13,13,-8,8),.8)+rev(q+[(0,-7)] if False else q),G['e'],13,0)
def sidefr(m,G,ztop,arms,holes,bw,x0,x1,n,socks=(),peds=(),bh=((0,0,8.3),),yb=(-44,44)):
    """side plate on the left with slots for the arms, and the base"""
    xL=G['xL']; m.part('sd','Side plate',plate(hull2([(-10,ztop-8,8),(10,ztop-8,8),(-bw+6,8,6),(bw-6,8,6)]),T,[(0,z,HOLE) for z in holes],tongue=(-bw,bw),extra=[box(-10.15,10.15,z-.15,z+8.15,-1,20) for z in arms]),note='print it on its back'); m.put('sd',RIGHT(xL-T,0,0))
    m.part('base','Base',base(x0,x1,*yb,[('x',-bw,bw,xL-T,T)]+list(socks),f'507 · No. {n}',peds=peds,holes=list(bh))); m.put('base',I); m.put
def arm(m,id,G,z,hole=HOLE,r=14,x1=0,extra=None,name='Arm'):
    xL=G['xL']; s=extrude(hull2([(x1,0,r),(xL+12,0,12)]),8); s=soft(s,.8)+box(xL,xL+20,-12,12,0,8)+box(xL-T,xL+1,-10,10,0,8)-cyl(hole/2,20,-1)
    if extra: s=extra(s)
    m.part(id,name,s,note='its tab fits the side plate'); m.put(id,UP(0,0,z))
def level(m,G,z,j,sg,L,off=0): # level shaft from the left with crank, two bearings and a mitre wheel
    xL,R,Z=G['xL'],G['R'],G['Zb']; F=lambda q:LEFT(xL-T-.4-off-q,0,z); crk(m,F,j,L,-sg); a=xL-T-.4-off-8.3-7.6; off and m.put('cap',F(-off),j,-sg); b=-R+R*.12; m.part('hs' ,'Level shaft',shaft(b-a),'steel',note=ROD); m.put('hs',RIGHT(a,0,z),j,sg,P=SHAFT_P); m.put('cap',RIGHT(G['xb']+T+.3,0,z),j,sg); m.put('cap',LEFT(G['xb']-.3,0,z),j,-sg)
def m161(n=161):
    G=kin(161)['G']; R,Z,mo,zl,zt,xb,F,xL=[G[q] for q in('R','Zb','m','zl','zt','xb','F','xL')]; m=Model(161,'Steam engine governor'); std_small(m)
    sidefr(m,G,zl+14,[138],[zl],22,xL-T-5,111,161,[('y',66,86,-6,T)],[(0,0,9,17.6)]); arm(m,'ta',G,138,name='Top arm',extra=lambda s:s-box(xb-.15,xb+T+.15,-9.15,9.15,-1,20))
    bp=extrude(hull2([(0,zl,12),(-10,152,5),(10,152,5)]),T); bp=soft(bp,.8)&box(-99,99,146.1,300,-1,20); bp=bp+box(-9,9,138.1,147,0,T)-cyl(HOLE/2,20,-1,0,zl); m.part('bp','Bearing plate',Pos(0,-138.1,0)*bp,note='its tab stands in the top arm'); m.put('bp',RIGHT(xb,0,138.1)); level(m,G,zl,'h',1,24)
    h=10; m.part('ga','Mitre wheel on the level shaft',bevel(R,Z,mo,7,h,'d'),'driver',tol=(.06,.4)); m.put('ga',RIGHT(-R-h,0,zl),'h'); hb=zl-R-146.3; m.part('gb','Mitre wheel on the spindle',bvl(R,Z,mo,7,hb),'driven',tol=(.06,.4)); m.put('gb',UP(0,0,146.3),'s')
    m.part('sp','Spindle',shaft(zl-R*.88-R*0-7),'steel',note=ROD); m.put('sp',UP(0,0,7),'s',P=SHAFT_P); m.put('cap',DOWN(0,0,137.7),'s',-1); head(m,G); balls(m,G)
    s=slv(G)-cyl(HOLE/2,99,-60); m.part('sl','Slide',Pos(0,0,8)*(Rot(180,0,0)*s),'driven',note='print it block down; it must slide freely on the spindle'); addp(m,'sl',DOWN(0,0,8),sl=['zs',0,0,1],parent='sp')
    lever_(m,F,G['k'],T); m.phis=[0,3,6,9,12,15,18.5,22,26,30,34]
    m.hw=['One M4 screw, 12 to 16 mm long, with a nut, to join fork and lever (or glue).','Steel shot, coins or modelling clay make the balls heavier and the governor livelier.']
    m.steps=['Press the top arm into the side plate and both into the base. Stand the bearing plate in the slot of the top arm.','Thread the slide on the spindle, neck down, then the cross-head on the flat, with a collar on each side. Bolt an arm to each face of the cross-head and join arm and slide with the links.','Set the spindle in the base and through the top arm, add a collar below the arm and the mitre wheel above it.','Pass the level shaft through the side plate and the bearing plate, add collars, mitre wheel and crank.','Lay the fork round the neck of the slide and bolt the lever to its standard. Turn the crank faster: the balls fly out and the valve rod goes down.']; return m
def lever_(m,F,k,T): # valve lever on its own standard, as in No. 147
    xf=F[0]; ps=plate(hull2([(xf,F[2],9),(xf-4,8,5),(xf+4,8,5)]),T,[(xf,F[2],8.3)],[],[],[(xf,F[2])],(xf-10,xf+10)); m.part('ps','Fulcrum standard',ps); m.put('ps',FRONT(0,-6+T,0)); m.part('ax','Axle',axle(T+.3+6+.2+7.6),'steel',note=BOLTN); m.put('ax',FRONT(xf,-6+T,F[2])); m.put('cap',FRONT(xf,-6-6.6,F[2]))
    lv=extrude(hull2([(0,0,8),(-44,2,6)]),6)+extrude(hull2([(0,0,8),(k,0,7)]),6)-cyl(HOLE/2,20,-1)-cyl(2.1,20,-1,-44,3)+cyl(3.88,18.6,0,k,0); m.part('lv','Valve lever',lv,'link',note='pin up'); fk_(m,xf-44)
    for p,P in(('fk',fr(FX,-FZ,FY,(-xf,-1.7,-6.3))),('lv',None)): m.inst.append(dict(part=p,M=np.array(FRONT(xf,-6.3,F[2]),float),j='b',sg=1,P=P,parent=None,name=None,tx=None,show=None))
    m.part('vr','Valve rod',extrude(hull2([(0,0,8),(0,-6,5)]),5.6)+box(-5,5,-28,-4,0,5.6)-cyl(HOLE/2,20,-1),'driven'); S=['v',0,0,1]; add(m,'vr',FRONT(xf+k,-12.6,0),sl=S); add(m,'cap',FRONT(xf+k,-12.6-5.8,0),sl=S); m.pins=getattr(m,'pins',set())|{'lv'}
def fk_(m,xs,half=14):
    fk=box(-14 if half==14 else -half,xs-8,-14,14,0,3.4)-box(-20,0,-9.2,9.2,-1,9)-cyl(9.2,9,-1)+box(xs-14,xs+6,-6.1,-1,0,10)-Pos(xs,-3,5)*(Rot(90,0,0)*Cylinder(2.1,20)); m.part('fk','Fork',fk,'link',note='screwed behind the end of the lever; it embraces the neck of the slide')
MODELS[161]=m161
def post_(m,id,G,z,name): # low bearing plate standing on the base
    m.part(id,name,plate(hull2([(0,z,12),(-9,8,5),(9,8,5)]),T,[(0,z,HOLE)],tongue=(-14,14))); m.put(id,RIGHT(G['xb'],0,0))
def m162():
    k=kin(162); G=k['G']; R,Z,mo,zt,z2,xb,xL,rs,e,l,a0,a1=[G[q] for q in('R','Zb','m','zt','z2','xb','xL','rs','e','l','a0','a1')]; m=Model(162,'Water-wheel governor with reversing gears'); std_small(m)
    sidefr(m,G,203,[94,186],[z2],22,xL-T-5,60,162,[('x',-14,14,xb,T)],[(0,0,10,18)]); arm(m,'ta',G,186,name='Top arm'); arm(m,'ma',G,94,hole=20.6,r=16,name='Middle arm'); post_(m,'bp',G,z2,'Bearing plate')
    h=z2-R-18.3; st=lambda g,h:g+cyl(2.1,R-5-2.5,h+2.5,rs,0); m.part('gl','Lower gear with its stud',st(bvl(R,Z,mo,10,h,'round'),h),'link',note='turns freely on the spindle',tol=(.06,.4)); m.put('gl',UP(0,0,18.3),'l')
    hu=106.3-z2-R; g=st(bvl(R,Z,mo,10,hu-4,'round'),hu-4)-cyl(7.25,99,-1); g=g+(cyl(8.2,4.01,-4)-cyl(7.25,9,-5)); m.part('gu','Upper gear with its stud',Pos(0,0,4)*g,'link',note='print it as it lies; its long hub turns in the middle arm',tol=(.06,.4)); m.put('gu',DOWN(0,0,106.3),'u',-1)
    m.part('rg','Retaining ring',soft(cyl(14,4),.5)-cyl(8.35,9,-1),'small',note='glued on the hub of the upper gear, above the middle arm'); m.put('rg',UP(0,0,102.3),'u')
    m.part('ga','Gear on the gate shaft',bevel(R,Z,mo,10,13.7,'d'),'driven',tol=(.06,.4)); m.put('ga',RIGHT(-R-13.7,0,z2),'o'); F=lambda q:LEFT(xL-T-.4-q,0,z2); m.part('ptr','Pointer',ptr_d(),'driven',note='stands for the shaft that works the gate'); m.put('ptr',F(0),'o',-1); m.put('cap',F(6.3),'o',-1)
    a=xL-T-.4-6.3-7.6; m.part('hs','Gate shaft',shaft(-R*.86-a),'steel',note=ROD); m.put('hs',RIGHT(a,0,z2),'o',P=SHAFT_P); m.put('cap',RIGHT(xb+T+.3,0,z2),'o'); m.put('cap',LEFT(xb-.3,0,z2),'o',-1)
    m.part('sp','Spindle',shaft(210.5-6.4),'steel',note=ROD+'; join two pieces inside the cross-head if your printer is short' if False else ROD); m.put('sp',UP(0,0,6.4),'s',P=SHAFT_P); head(m,G); m.put('cap',UP(0,0,178.4),'s'); balls(m,G)
    zm=zt-l*(cos(a0)+cos(a1)); q=zm-z2; s=drill(soft(box(-20,20,-13,13,-8,8),.8),e,13,0)+cyl(6.9,q+4-7,-q-4); s=s-cyl(HOLE/2,200,-120)-Pos(0,0,-q)*(Rot(0,90,0)*cyl(2.05,30)); m.part('sl','Slide with tube',Pos(0,0,8)*(Rot(180,0,0)*s),'driven',note='print it block down; it slides on the spindle'); addp(m,'sl',DOWN(0,0,8),sl=['zs',0,0,1],parent='sp')
    m.part('pn','Driving pin',cham(cyl(1.95,10),[],.1),'driver',note='or a 4 mm steel pin; glue it into the tube last'); addp(m,'pn',fr(FY,FZ,FX,(4.5,0,-q)),sl=['zs',0,0,1],parent='sp')
    crk(m,lambda q:UP(0,0,194.4+q),'s',24,1); m.phis=[0,1.5,3,6,9,12,14,16,18.5,20,22,26,30,34]
    m.steps=['Press side plate and bearing plate into the base. Put the lower gear on its seat, stud up.','Pass the hub of the upper gear through the middle arm from below, glue the ring on top, and press the arm into the side plate.','Lower the tube of the slide through the upper gear and glue the driving pin into it, between the two studs.','Bolt the arms to the cross-head and join them to the slide with the links. Pass the spindle down through top arm, cross-head, slide and lower gear into the base. Add collars and crank.','Set the gate shaft in its two bearings with the gear meshing with both loose gears.','Turn at an even speed until the pin runs between the studs. Turn faster or slower and the gate shaft moves one way or the other.']; return m
def m163():
    k=kin(163); G=k['G']; zt,xL,F,kk,R,zb,xd,Rd,gp,nk,l,a0,a1=[G[q] for q in('zt','xL','F','k','R','zb','xd','Rd','gp','nk','l','a0','a1')]; Y=68; m=Model(163,'Water-wheel governor that shifts a belt'); std_small(m); zF=zt-l*(cos(a0)+cos(a1))-nk; xf=F[0]; yp=-34.6; Ld=44
    m.part('base','Base',base(-60,146,-62,84,[('y',-22,22,Y,T),('y',xf-9,xf+9,yp,T)],'507 · No. 163',peds=[(0,0,9,20.9),(xd,0,9,19.8)],holes=[(0,0,8.3),(xd,0,8.3)],hexes=[(xd,0)])); m.put('base',I); wall(m,hull2([(-14,196,8),(14,196,8),(-16,8,6),(16,8,6)]),Y,[(0,188,10,8)],(-22,22),[Pos(0,104)*RectangleRounded(22,130,8)])
    ta=soft(extrude(hull2([(0,0,14),(0,Y-12,12)])),.8) if False else extrude(hull2([(0,0,14),(0,Y-12,12)]),8)+box(-12,12,Y-14,Y,0,8)+box(-10,10,Y-.5,Y+T,0,8)-cyl(HOLE/2,20,-1); m.part('ta','Top arm',ta,note='its tab fits the back plate'); m.put('ta',UP(0,0,188))
    m.part('sp','Spindle',shaft(212.5-6.4-.2),'steel',note=ROD); m.put('sp',UP(0,0,6.4),'s',P=SHAFT_P); crk(m,lambda q:UP(0,0,196.4+q),'s',24,1); head(m,G); m.put('cap',UP(0,0,180.6),'s'); balls(m,G)
    m.part('pf','Fast pulley',fpul(R,13.6,'d'),'driver',note='two alike, fixed on the spindle'); m.part('pl','Loose pulley',fpul(R,13.6,'round'),'link',note='turns freely on the spindle'); m.put('pf',UP(0,0,zb-20.8),'s'); m.put('pf',UP(0,0,zb+7.2),'s'); m.put('pl',UP(0,0,zb-6.8),'lo'); m.put('cap',UP(0,0,zb+21.2),'s')
    m.part('dr','Wide drum of the gate shaft',fpul(Rd,Ld,'round'),'driven'); m.put('dr',UP(xd,0,zb-22),'d'); La=round(zb+22+.2+7.7,1); m.part('ad',f'Axle of the drum, {La:g} mm',axle(La),'steel',note=BOLTN); m.put('ad',UP(xd,0,0)); m.put('cap',UP(xd,0,zb+22.3))
    s=slv(G,gp,nk)-cyl(HOLE/2,99,-60); q=nk+gp+4; m.part('sl','Slide',Pos(0,0,8)*(Rot(180,0,0)*s),'driven',note='print it block down; it must slide freely on the spindle'); addp(m,'sl',DOWN(0,0,8),sl=['zs',0,0,1],parent='sp')
    m.part('ps','Fulcrum standard',plate(hull2([(-xf,zF,9),(-xf-3,8,6),(-xf+3,8,6)]),T,[(-xf,zF,8.3)],[],[],[(-xf,zF)],(-xf-9,-xf+9))); B=lambda x,y,z:fr((-1,0,0),FZ,FY,(x,y,z)); m.put('ps',B(0,yp,0)); m.part('ax','Axle',axle(T+.3+6+.2+7.6),'steel',note=BOLTN); m.put('ax',B(xf,yp,zF)); m.put('cap',B(xf,yp+T+.3+6+.2,zF))
    hz_=zb-zF; lv=extrude(hull2([(0,0,8),(-kk,0,6)]),6)+extrude(hull2([(-kk,0,6),(-kk,hz_,6)]),6)+extrude(hull2([(0,0,8),(xf,0,6)]),6)+extrude(hull2([(-kk,hz_+9,5.5),(-kk,hz_-9,5.5)]),6)-cyl(HOLE/2,20,-1)+cyl(3.5,6+10.5,0,xf,0)
    for t in(9,-9): lv+=cyl(3,6+7,0,-kk,hz_+t)
    m.part('lv','Cranked lever',lv,'link',note='pins up; the two pins at the end steer the belt'); m.put('lv',B(xf,yp+T+.3,zF),'b',-1)
    L=2*xd+2*pi*(R+.5); m.part('bt','Belt',flat_ring(L),'belt','TPU',f'{L:.0f} mm loop, 9 mm wide',hidden=True,show={'never':1}); m.phis=[0,1.5,3,6,9,12,14,16,18.5,20,22,26,30,34]
    m.steps=['Press the back plate and the fulcrum standard into the base, and the top arm into the back plate. Bolt the wide drum to the base from below.','Thread on the spindle, from below: a fast pulley, the loose pulley, a fast pulley, a collar, the slide with its neck down, and the cross-head. Set it in the base and through the top arm.','Bolt the arms to the cross-head and join them to the slide with the links. Add collars and crank.','Lay the belt round the pulleys and the drum. Bolt on the cranked lever with its stud in the neck of the slide and the belt between its two pins.','Turn the crank: slow, the belt climbs to the upper pulley; fast, it drops to the lower one; between the two it lies on the loose pulley and the drum stands still.']; return m
def m170():
    G=kin(170)['G']; R,Z,mo,zl,zt,xb,xL,up,L,rb=[G[q] for q in('R','Zb','m','zl','zt','xb','xL','up','L','rb')]; m=Model(170,'Governor with crossed arms'); std_small(m); h=5.6; y=7; w=13
    sidefr(m,G,202,[184],[zl],22,xL-T-5,60,170,[('x',-14,14,xb,T)],[(0,0,9,13)]); arm(m,'ta',G,184,name='Top arm'); post_(m,'bp',G,zl,'Bearing plate'); level(m,G,zl,'h',1,24,7.2)
    m.part('ga','Mitre wheel on the level shaft',bevel(R,Z,mo,7,10,'d'),'driver',tol=(.06,.4)); m.put('ga',RIGHT(-R-10,0,zl),'h'); m.part('gb','Mitre wheel on the spindle',bvl(R,Z,mo,7,10),'driven',tol=(.06,.4)); m.put('gb',DOWN(0,0,zl+R+10),'s',-1,P=rotz(pi)); m.put('cap',UP(0,0,zl+R+10.3),'s'); m.part('tb','Distance tube',tube(36.6),'small',note='carries the wheel on the spindle'); m.put('tb',UP(0,0,13.2),'s')
    m.part('sp','Spindle',shaft(zt-9.5-6.4),'steel',note=ROD); m.put('sp',UP(0,0,6.4),'s',P=SHAFT_P); m.inst.append(dict(part='cap',M=np.eye(4),j='s',sg=1,P=None,parent=None,name='sp',tx=None,show={'never':1}))
    ga=.98; P=lambda r,t:(r*sin(t),-r*cos(t)); sec=make_face(Wire([ThreePointArc(P(24,-ga),P(24,0),P(24,ga)),Line(P(24,ga),P(32,ga)),ThreePointArc(P(32,ga),P(32,0),P(32,-ga)),Line(P(32,-ga),P(24,-ga))])); hd=soft(extrude(Pos(0,-12)*RectangleRounded(24,40,5)),.6) if False else extrude(Pos(0,-12)*RectangleRounded(24,40,5),14)+extrude(sec,14); hd=hd-cyl(8.3/2,20,-1)-Pos(0,-40,7)*(Rot(-90,0,0)*dbore(31,0)); m.part('hd','Cross-head with guide',hd,'driver',note='fixed on top of the spindle'); addp(m,'hd',FRONT(0,y,zt),parent='sp')
    bz=.7*rb; ar=extrude(hull2([(0,0,8),(L,0,6)]),h)+extrude(hull2([(0,0,8),(-up,0,8)]),h)+(Pos(L,0,bz)*Sphere(rb)&box(L-20,L+20,-20,20,0,60)); ar=ar-cyl(HOLE/2,20,-1)+cyl(3.95,2*h+.5+7.2,0,-up,0); m.part('ar','Arm with ball',ar,'driven',note='two alike; print it flat side down, the heavier the better')
    m.part('lk','Link',extrude(hull2([(0,0,8),(up,0,8)]),h)-cyl(HOLE/2,20,-1)-cyl(HOLE/2,20,-1,up,0),'link',note='two alike'); La=round(4+.2+h+.3+2*y+.3+h+.2+7.7,1); Lb=round(4+.2+h+.3+2*w+.3+h+.2+7.7,1); m.part('ba',f'Bolt, {La:g} mm',axle(La),'steel',note=BOLTN); m.part('bb',f'Bolt, {Lb:g} mm',axle(Lb),'steel',note=BOLTN); S=['zv',0,0,1]
    for t in(0,1):
        K=np.array(rotz(pi*t),float); D=lambda y_,z:K@fr((0,0,-1),(1,0,0),(0,-1,0),(0,y_,z)); addp(m,'ar',D(-y-.3,zt),'a',parent='sp'); addp(m,'cap',D(-y-.3,zt),'a',P=fr(FX,FY,FZ,(-up,0,2*h+.5)),parent='sp'); addp(m,'lk',D(-w-.3,0),'a',-1,sl=S,parent='sp')
    addp(m,'ba',FRONT(0,y+.3+h+.2+4,zt),parent='sp'); addp(m,'cap',FRONT(0,-y-.3-h-.2,zt),parent='sp'); addp(m,'bb',FRONT(0,w+.3+h+.2+4,0),sl=S,parent='sp'); addp(m,'cap',FRONT(0,-w-.3-h-.2,0),sl=S,parent='sp')
    vb=soft(box(-8,8,-w,w,-8,8),.8)+cyl(3.95,49,7.5)-Rot(90,0,0)*cyl(8.3/2,60,-30); m.part('vb','Valve rod with its block',Pos(0,0,8)*vb,'driven',note='print it rod up'); addp(m,'vb',UP(0,0,-8),sl=S,parent='sp'); m.pins={'ar'}; m.phis=[0,3,6,9,12,15,18.5,22,26,30,34]
    m.steps=['Press side plate and bearing plate into the base and the top arm into the side plate.','Set the spindle in the base with the distance tube and the mitre wheel, teeth down, and a collar. Push the cross-head on top.','Bolt the two arms through the cross-head, one in front and one behind, so that they cross. Join their upper ends to the valve rod with the two links; the rod slides in the top arm.','Pass the level shaft through its bearings and add mitre wheel, collars and crank.','Turn faster: the balls fly out and the short links draw the valve rod down.']; return m
MODELS[162]=m162; MODELS[163]=m163; MODELS[170]=m170
from flat import rails,pegs,feet
def m165():
    G=kin(165)['G']; R,ri,ro,N,hh,rr,z0,zv,zp,xp,xb,ys,za=[G[q] for q in('R','ri','ro','N','h','rr','z0','zv','zp','xp','xb','ys','za')]; m=Model(165,'Wheel with a waved edge'); std_small(m); Yb=10; gd=dict(x=xb,z=45,w=12,L=18,t=15.2,z0=9.4,v=1)
    m.part('base','Base',base(-44,132,-40,44,[('y',42,122,Yb,T)],'507 · No. 165',peds=[(0,ys,9,z0-.3)],holes=[(0,ys,8.3)])); m.put('base',I)
    f=plate(hull2([(xp,zp,14),(xb+6,za+4,18),(xb+2,8,6),(122,8,6)]),T,[],[],[make_face(hull2([(80,44,10),(104,44,10),(92,58,10)]).wire())],[],(42,122),[box(39.85,64.15,za-.15,za+8.15,-1,20)])
    f=f+cyl(8,T+2.6,0,xp,zp); 
    for w in rails(gd): f=f+Pos(0,0,T-.1)*w
    for x,z in pegs(gd): f=f-cyl(2.15,40,T+gd['t']-7,x,z)
    f=feet(f-cyl(8.3/2,60,-1,xp,zp)-Pos(xp,zp,0)*hexa(13.15,4.3),{'f':(42,122)}); m.part('frame','Back plate with guide',f,note='print on its back'); m.put('frame',FRONT(0,Yb+T,0))
    kp=soft(box(-11,11,-9,9,0,3),.5)
    for x,z in pegs(dict(gd,x=0,z=0)): kp=kp+cyl(2,9.4,0,x,z)
    m.part('kp','Guide keeper',kp,note='print pegs up'); m.put('kp',fr((-1,0,0),FZ,FY,(xb,Yb-gd['t']-.3-3,gd['z'])))
    ta=extrude(hull2([(0,ys,14),(xb+6,-2,10)]),8)-box(30,80,9.9,40,-1,9)+box(40,64,-4,Yb+T,0,8)-cyl(HOLE/2,20,-1,0,ys); m.part('ta','Top arm',ta,note='its tab fits the back plate'); m.put('ta',UP(0,0,za))
    m.part('sa','Shaft',shaft(za+8.4+8.3+7.6-8),'steel',note=ROD); U=lambda z:UP(0,ys,z); m.put('sa',U(8),'w',P=SHAFT_P); crk(m,lambda q:U(za+8.4+q),'w',22,1); m.put('cap',DOWN(0,ys,za-.3),'w',-1)
    n=N*48; fz=jsf(165,[2*pi*i/n for i in range(n+1)]); P=lambda r,a,z:(r*cos(a),r*sin(a),z); wb=zv-z0
    def ring(i0,i1): return loft([make_face(Polyline(P(ri,2*pi*i/n,wb-.5),P(ro,2*pi*i/n,wb-.5),P(ro,2*pi*i/n,wb+max(fz[i],.02)),P(ri,2*pi*i/n,wb+max(fz[i],.02)),close=True)) for i in range(i0,i1+1)],ruled=True)
    w=cyl(ro,wb)-cyl(ri,wb,7)+cyl(9,wb)
    for t in range(3): w=w+ring(t*n//3,(t+1)*n//3)
    m.part('cw','Wheel with waved edge',w-dbore(99,-1),'driver',note='print it waves up',tol=(.05,.3)); m.put('cw',U(z0),'w')
    L=xp-R; lv=extrude(hull2([(0,0,10),(-(L-14),0,6)]),6)-cyl(HOLE/2,20,-1)+cyl(3.95,19.6,0,-(xp-xb),0); lv=lv-Pos(-L,0,3)*(Rot(0,90,0)*cyl(1.45,24,4)); m.part('lv','Swinging rod',lv,'link',note='pin up'); M=FRONT(xp,Yb-3,zp); m.put('lv',M,'t'); m.put('cap',M,'t',P=fr(FX,FY,FZ,(-(xp-xb),0,12.6)))
    ro_=rev([(1.75,0),(rr-.35,0),(rr,1.6),(rr,6.4),(rr-.35,8),(1.75,8)]); m.part('ro','Roller',ro_,'link'); m.part('sc','Roller screw',cyl(2.7,2)+cyl(1.4,28),'steel',note='or an M3 screw, 25 to 30 mm long'); X=fr(FY,FZ,FX,(-L-4,0,3)); m.put('ro',M,'t',P=X); m.put('sc',M,'t',P=fr(FY,FZ,FX,(-L-6.2,0,3)))
    br=extrude(hull2([(0,0,8),(0,-3,6)]),5.6)+box(-6,6,-56,-3,0,5.6)-extrude(hull2([(-.5,0,4.2),(.5,0,4.2)]),20)@I if False else extrude(hull2([(0,0,8),(0,-3,6)]),5.6)+box(-6,6,-56,-3,0,5.6)-Pos(0,0,-1)*extrude(hull2([(-.5,0,4.2),(.5,0,4.2)]),20); m.part('br','Upright bar',br,'driven'); add(m,'br',FRONT(xb,Yb-9.6,0),sl=['z',0,0,1])
    La=round(T+9.2+.2+7.7,1); m.part('ax','Axle',axle(La),'steel',note=BOLTN); m.put('ax',FRONT(xp,Yb+T,zp)); m.put('cap',FRONT(xp,Yb-9.3,zp)); m.pins={'lv'}; m.phis=[0,.4,.8,1.2,1.6,2,2.6,3.2,3.7,4.2,5,6]
    m.steps=['Press the back plate into the base. Lay the bar in its guide and press on the keeper.','Screw the roller to the end of the swinging rod so that it turns freely. Bolt the rod to the back plate and put its pin through the bar, with collars.','Stand the waved wheel on its seat, pass the shaft through top arm, collar and wheel into the base, and press the arm into the back plate. Add crank and collar.','Turn: the weight of rod and bar keeps the roller on the waves.']; return m
def m167(n=167):
    G=kin(n)['G']; R,rc,W,w,zs,zr,xL,xR,xa,xb_=[G[q] for q in('R','rc','W','w','zs','zr','xL','xR','xa','xb')]; m=Model(n,'Drum with endless spiral groove'); std_small(m); m.part('base','Base',base(xL-24,xR+T+24,-42,42,[('x',-26,26,x,T) for x in(xL,xR)],f'507 · No. {n}')); m.put('base',I); sq=box(-5.2,5.2,zr-5.2,zr+5.2,-1,20)
    m.part('sd','End plate',plate(hull2([(0,zr,14),(-20,8,6),(20,8,6)]),T,[(0,zs,HOLE)],tongue=(-26,26),extra=[sq]),note='two alike'); m.put('sd',RIGHT(xL,0,0)); m.put('sd',RIGHT(xR,0,0))
    L=xR+T-xL+9+9+8.4; m.part('sa','Shaft',shaft(L),'steel',note=ROD); m.put('sa',RIGHT(xL-9,0,zs),'d',P=SHAFT_P); m.put('cap',LEFT(xL-.4,0,zs),'d',-1)
    fw=soft(cyl(30,8),.8)-dbore(20,-1)
    for i in range(5): fw=fw-cyl(5,20,-1,20*cos(i*2*pi/5),20*sin(i*2*pi/5))
    m.part('fw','Balance wheel',fw,'driven',note='print it solid: its weight carries the drum past the ends of the groove'); m.put('fw',RIGHT(xR+T+.4,0,zs),'d'); m.put('cap',RIGHT(xR+T+8.7,0,zs),'d')
    N=180; ts=[(pi/2-2*pi*i/N)%(2*pi) for i in range(N+1)]; v=jsf(n,ts); f=lambda a:v[round(a/(2*pi)*N)%N]; sl=lambda a:(f(a+2*pi/N)-f(a-2*pi/N))/(4*pi/N*rc); wf=lambda a:(w-.2)*sqrt(1+max(sl(a),sl(a-.12),sl(a+.12),-sl(a),-sl(a-.12),-sl(a+.12))**2)
    m.part('dr','Drum with endless groove',grooved(f,R,rc,W,wf,N)-bore('d',99),'driven',note='printed upright, no supports',tol=(.06,.4)); m.put('dr',RIGHT(-W/2,0,zs),'d')
    x0,x1=xL-xa,xR+xb_; r=box(x0,x1,-5,5,0,10); r=cham(r,r.edges().filter_by(Axis.X),.6)+box(-7,7,-7,7,0,14)+cyl(2.9,zr+5-(zs+rc+.7)); m.part('rd','Rod with stud',Rot(0,0,0)*r,'driver',note='print it stud up'); m.inst.append(dict(part='rd',M=np.array(DOWN(0,0,zr+5),float),j=None,sg=1,P=None,parent=None,name=None,tx=None,show=None,sl=['x',1,0,0]))
    kn=soft(cyl(9,14),1.2)-box(-5.15,5.15,-5.15,5.15,5,30); m.part('kn','Knob',kn,'driver',note='glued on the end of the rod'); m.inst.append(dict(part='kn',M=np.array(RIGHT(x0-5.2,0,zr),float),j=None,sg=1,P=None,parent=None,name=None,tx=None,show=None,sl=['x',1,0,0]))
    m.put('cap',RIGHT(W/2+.3,0,zs),'d'); m.put('cap',LEFT(-W/2-.3,0,zs),'d',-1); m.phis=[0,.4,.8,1.2,1.7,2.2,2.7,3.2,3.8,4.4,5,5.6,6]
    m.steps=['Press the left end plate into the base. Slide the drum on its shaft between two collars.','Push the rod through the square hole of the left plate, set the shaft in its bearing with the stud of the rod in the groove, and close with the right plate.','Add the balance wheel and collars and glue the knob on the rod.','Give the wheel a push and move the rod to and fro in time with it: the drum keeps turning the same way.']; return m
MODELS[165]=m165; MODELS[167]=m167
