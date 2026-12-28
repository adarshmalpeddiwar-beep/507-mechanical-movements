from models_361 import *
fl(373,374,376,377,378)
def trap(pts): return make_face(Polyline(*[Vector(*p) for p in pts],close=True))
def m371():
    G=kin(371)['G']; Rg,rp,Zp,re_,nS,O,a,xL=[G[q] for q in('Rg','rp','Zp','re','nS','O','a','xL')]; S=2*pi*nS; aS=S/Rg; zc=O[1]; m=Model(371,'Mangle-wheel toothed on both faces'); std_small(m)
    m.part('base','Base',base(-104,96,-46,62,[('x',-32,32,xL,T),('y',O[0]-26,O[0]+26,56-T,T)],'507 · No. 371')); m.put('base',I)
    m.part('st','Stand',plate(hull2([(O[0],zc,13),(O[0]-18,8,6),(O[0]+18,8,6)]),T,[(O[0],zc,HOLE)],[(O[0],zc,8,48-27.6)],[],[(O[0],zc)],(O[0]-26,O[0]+26))); m.put('st',FRONT(0,56,0))
    pl=plate(Pos(0,(zc+16)/2+1)*Rectangle(64,zc+12),T,[],tongue=(-32,32)); pl=pl-box(-a-4.3,a+4.3,zc-4.3,zc+4.3,-1,9); m.part('sl','Plate with level slot',pl); m.put('sl',RIGHT(xL,0,0))
    al=lambda s:degrees(s/Rg); sec=lambda r0,r1,z0,z1,b0,b1:(lambda n:extrude(Pos(0,0,z0)*poly([(r1*cos(b0+(b1-b0)*i/n),r1*sin(b0+(b1-b0)*i/n)) for i in range(n+1)]+[(r0*cos(b1-(b1-b0)*i/n),r0*sin(b1-(b1-b0)*i/n)) for i in range(n+1)]),z1-z0))(48)
    e=6.5/33 # the island reaches a little beyond the middle of the round ends
    co=sec(36,51,-3.5,3.5,0,aS)+cyl(29,16,-8)+sec(27,38,-8,8,-e,aS+e)
    # teeth: radial, straight-sided; the narrow end nearest the shaft
    def tooth(s,y,nx,ny): # centre of the root on the pitch loop at (s,y), outward normal (nx,ny) in the unrolled plane
        fs=[]
        for r in(44.6,51.4):
            k=r/Rg; P=[]
            for w,h in((-2.05,-3.0),(-.55,1.75),(.55,1.75),(2.05,-3.0)): # along the loop, outward
                ss=s+(nx*h-ny*w)*1; yy=y+ny*h+nx*w; b=ss/Rg; P.append((r*cos(b),r*sin(b),yy))
            fs.append(trap([Vector(*p) for p in P]) if False else P)
        # hexahedron through both quads (planar enough): use a loft of planar faces across the tooth centre line
        b=s/Rg; O_=lambda r:Vector(r*cos(b),r*sin(b),0); X=Vector(-sin(b),cos(b),0)
        g=[]
        for r in(44.6,51.4):
            k=r/Rg; q=[((nx*h-ny*w)*k,y+ny*h+nx*w) for w,h in((-2.05,-3.0),(-.55,1.75),(.55,1.75),(2.05,-3.0))]; g.append(Plane(origin=O_(r),x_dir=X,z_dir=Vector(-cos(b),-sin(b),0) if False else Vector(cos(b),sin(b),0))*poly([(u,v) for u,v in q]))
        return loft(g,ruled=True)
    ts=[]
    for k in range(nS+1): ts+=[tooth(2*pi*k,re_,0,1),tooth(2*pi*k,-re_,0,-1)]
    for s0,sg in((0,-1),(S,1)):
        for j in(1,2): be=pi*j/3; ts.append(tooth(s0+sg*re_*sin(be),-re_*cos(be),sg*sin(be),-cos(be)))
        b=s0/Rg; co=co+Plane(origin=(40*cos(b),40*sin(b),0),z_dir=(cos(b),sin(b),0))*extrude(Circle(3.5),11)
    co=co.fuse(*ts) if hasattr(co,'fuse') else co; co=(co if not isinstance(co,list) else co[0])-cyl(HOLE/2,60,-30)
    m.part('co','Wheel with teeth on both faces',Pos(0,0,8)*co,'driven',tol=(.05,.25)); M=lambda z:FRONT(O[0],-z,zc); m.put('co',M(-8),'w')
    isl=sec(27,38,0,5.7,0,aS)+cyl(29,5.7)-cyl(HOLE/2,60,-30); m.part('i1','Island, front',isl,'link',note='glued on the wheel; the shaft of the pinion runs round it'); m.put('i1',M(8),'w'); m.part('i2','Island, back',isl,'link',note='glued on the wheel'); m.put('i2',M(-13.7),'w')
    ck=cyl(38,4.7)+cyl(29,8.6+4.7)-cyl(HOLE/2,60,-30); m.part('ck','Cheek',ck,'link',note='two alike, glued on the islands'); m.put('ck',M(27),'w',P=fr(FX,-FY,-FZ,(0,0,0))); m.put('ck',M(-27),'w')
    g=(2*pi-aS)/2; mid=aS+g; hw=.078; m.part('sp','Divider in the opening',box(29.2,38,-33*hw,33*hw,0,44.4),'link',note='glued between the two cheeks'); m.put('sp',M(-22.2),'w',P=rotz(mid))
    m.part('ax','Axle',axle(T+20.4+.2+54+.2+7.6),'steel',note=BOLTN); L=T+20.4+.2+54+.2+7.6; m.put('ax',FRONT(O[0],56,zc)); m.put('cap',FRONT(O[0],56-L+7.4,zc))
    Y=['y',0,1,0]; m.part('pi','Pinion, 12 teeth',extrude(poly(FXgear(Zp,2)),6.6)-bore('d',30),'driver',note='glued on its shaft'); add(m,'pi',RIGHT(O[0]-51.3,0,zc),'p',sl=Y); x1=O[0]-30; m.part('sa','Shaft',shaft(x1-(xL-16.4)),'steel',note=ROD+'; its end runs between island and cheeks'); add(m,'sa',RIGHT(xL-16.4,0,zc),'p',SHAFT_P,Y)
    'crank' in m.parts or (m.part('crank','Crank',M10.crank_d(20) if hasattr(M10,'crank_d') else crank_d(20),'driver'),m.part('grip','Grip',grip(),'small')); F=LEFT(xL-.4,0,zc); add(m,'crank',F,'p',None,Y,-1); add(m,'grip',F,'p',fr(FX,FY,FZ,(20,0,8.4)),Y,-1); add(m,'cap',F,'p',fr(FX,FY,FZ,(20,0,23.3)),Y,-1); add(m,'cap',LEFT(xL-8.7,0,zc),'p',None,Y,-1); add(m,'cap',RIGHT(xL+T+.4,0,zc),'p',None,Y)
    m.steps=['Glue one island on each side of the wheel, their openings in line, and one cheek on each island; glue the divider between the cheeks in the middle of the opening.','Push the axle through the stand, slide on the wheel, add the collar and press the stand into the base.','Glue the pinion on its shaft. Pass the shaft through the slot of the plate with a collar on each side, set its end in the track of the wheel, press the plate into the base and glue on the crank.','Turn the crank always the same way.']; w=.7; m.phis=[0,4,7.5,8.6,8.9,9.2,9.5,9.9,10.3,14,20,24.5,25.3,25.8,26.3,27,30]; return m
def FXgear(Z,mo):
    import subprocess,json
    return kin(371)['G'].get('pg') or [(0,0)]
MODELS[371]=m371
def m372():
    G=kin(372)['G']; z,R,Z,mo,rh,xp,wh=[G[q] for q in('z','R','Z','m','rh','xp','wh')]; m=Model(372,"White's dynamometer"); std_small(m)
    m.part('base','Base',base(-88,96,-58,44,[('x',-20,20,-xp-T,T),('x',-20,20,xp,T)],'507 · No. 372')); m.put('base',I); m.part('sd','Side plate',plate(hull2([(0,z,13),(-14,8,6),(14,8,6)]),T,[(0,z,HOLE)],tongue=(-20,20)),note='two alike'); m.put('sd',RIGHT(-xp-T,0,0)); m.put('sd',RIGHT(xp,0,0))
    X=lambda x:RIGHT(x,0,z); m.part('g1','First bevel gear',bevelg(R,Z,mo,5.6,14,'d',pi/4),'driver',note='glued on the shaft'); m.put('g1',LEFT(R+14,0,z),'a',-1)
    rv=lambda s,k:Rot(0,0,k)*(s+cyl(4.8,s.bounding_box().max.Z-.6))-cyl(4.3,99,-9)
    g2=rv(bevelg(R,Z,mo,5.6,20,'d',pi/4),0)+(rev([(9,-8),(22,-8),(22,-6),(18,-4.6),(18,-3.4),(22,-2),(22,0),(9,0)]) ); m.part('g2','Second bevel gear with pulley',Pos(0,0,8)*g2,'driven',note='turns freely on the shaft; a cord on its pulley drives the machine'); m.put('g2',X(-R-20-8),'b')
    h=cyl(rh,wh)-cyl(rh-5,wh+2,-1); h=h+rev([(rh-.1,0),(rh+3,0),(rh+3,1.4),(rh,4)])+rev([(rh-.1,wh),(rh+3,wh),(rh+3,wh-1.4),(rh,wh-4)])
    for s in(0,180): h=h-Pos(0,0,wh/2)*Rot(0,0,s)*Rot(-90,0,0)*cyl(4.02,40,rh-10)
    m.part('hp','Hoop',h-Pos(-rh-8,0,wh/2)*Rot(0,90,0)*cyl(1.4,20),'link',note='the band is knotted in the small hole'); m.put('hp',X(-wh/2),'h'); cr=cyl(9,16)-cyl(HOLE/2,40,-9)
    for s in(0,180): cr=cr-Pos(0,0,8)*Rot(0,0,s)*Rot(-90,0,0)*cyl(4.02,20,5.4)
    m.part('cr','Cross-hub',cr,'link',note='turns freely on the shaft'); m.put('cr',X(-8),'h'); m.part('st','Stub axle',cyl(3.95,rh-6),'steel',note='two alike; or 8 mm rod, glued into hoop and cross-hub')
    pn=rv(bevelg(R,Z,mo,5.6,9,'d',pi/4),180/Z); m.part('pn','Bevel gear on the hoop',pn,'link',note='two alike, turn freely on the stub axles')
    for s,j in((1,'t'),(-1,'t')):
        A=np.array(fr(FX,FY,FZ,(0,0,0)),float); hz=np.array(fr((0,0,1),(s,0,0),(0,s,0),(0,0,0)),float) # local z along the stub, in the frame of the hoop
        addp(m,'st',X(0),'h',1,hz@np.array(fr(FX,FY,FZ,(0,0,5.6)),float)); m.inst.append(dict(part=None,M=np.array(X(0),float),j='h',sg=1,P=None,parent=None,name='H%d'%s,tx=None,show=None)) if False else None
        q=np.array(fr((0,0,1),(-s,0,0),(0,-s,0),(0,s*(R+9),0)),float); m.inst.append(dict(part='pn',M=q,j=j,sg=1,P=None,parent='hoop',name=None,tx=None,show=None))
    for i in m.inst:
        if i['part']=='hp': i['name']='hoop'; i['M']=np.array(X(0),float); i['P']=np.array(fr(FX,FY,FZ,(0,0,-wh/2)),float)
    m.part('sa','Shaft',shaft(xp+T+16.4+xp+T+9),'steel',note=ROD); m.put('sa',X(-xp-T-9),'a',P=SHAFT_P); m.put('cap',LEFT(-xp-T-.4,0,z),'a',-1); crk(m,lambda q:X(xp+T+.4+q),'a',24,1)
    m.part('sr','Distance tube',cyl(8,xp-48.6)-cyl(HOLE/2,60,-9),'small'); m.put('sr',X(-xp+.3)); m.part('wt','Weight',soft(box(-9,9,-9,9,0,28),1.5)-cyl(1.4,40,-4),'driven',note='print it solid'); add(m,'wt',UP(0,-(rh+1.4),-28),sl=['w',0,0,1])
    m.hw=['Strong cord, 25 cm, for the band.']; m.steps=['Slip a bevel gear on each stub axle and glue the stub axles through the hoop into the cross-hub, the teeth towards the middle.','On the shaft put, from the left: distance tube, second gear with its pulley, the hoop, and the first gear, which is glued on so that all the teeth are in gear.','Set the shaft in both side plates, press them into the base and add collar and crank.','Knot the cord in the hoop, lead it over the top and hang the weight on it.','Turn the crank and hold back the pulley with a finger: the hoop lifts the weight.']; m.phis=[0,.4,.9,1.6,2.4,3.3,4.1,5.2]; return m
MODELS[372]=m372
def m375():
    G=kin(375)['G']; zs,R,Z,zf,rr,rt,wr,xl,xr,rp=[G[q] for q in('zs','R','Z','zf','rr','rt','wr','xl','xr','rp')]; mo=2; m=Model(375,'Edge runners'); std_small(m)
    b=base(-90,84,-58,58,[('x',-26,26,xl,T),('x',-26,26,xr,T)],'507 · No. 375')&box(-999,999,-999,999,0,99); pan=rev([(0,5),(rp,5),(rp,zf+7),(rp-4,zf+7),(rp-4,zf),(0,zf)]); m.part('base','Base with pan',b+pan-cyl(HOLE/2,60,6.5)); m.put('base',I)
    m.part('lg','Leg',plate(Pos(0,57)*Rectangle(52,110),T,[],tongue=(-26,26)),note='two alike'); m.put('lg',RIGHT(xl,0,0)); m.put('lg',RIGHT(xr,0,0)); tb=box(xl,xr+T,-26,26,0,6)-cyl(HOLE/2,20,-5)
    for x in(44,xr): tb=tb-box(x-.1,x+T+.1,-13.1,13.1,3,9)
    m.part('tb','Table',tb,'frame',note='glued on the two legs'); m.put('tb',UP(0,0,112)); m.part('br','Bearing',plate(hull2([(0,zs-115,11),(-8,5,5),(8,5,5)])+Pos(0,5)*Rectangle(26,10),T,[(0,zs-115,HOLE)]),note='two alike, glued into the table'); m.put('br',RIGHT(44,0,115)); m.put('br',RIGHT(xr,0,115))
    hv=22.6; m.part('gv','Bevel gear on the crank-shaft, 20 teeth',bevelg(R,Z,mo,6,hv,'d',pi/4),'driver',note='glued on the shaft'); m.put('gv',LEFT(R+hv,0,zs),'c',-1); hh=zs-R-118.4; m.part('gh','Bevel gear on the upright shaft, 20 teeth',Rot(0,0,180/Z)*(bevelg(R,Z,mo,6,hh,'d',pi/4)+cyl(4.8,hh+5.6))-bore('d',60),'driven',note='glued on the shaft'); m.put('gh',UP(0,0,118.4),'s'); m.part('s1','Crank-shaft',shaft(xr+T+16.4-(R+2)),'steel',note=ROD); m.put('s1',RIGHT(R+2,0,zs),'c',P=SHAFT_P); crk(m,lambda q:RIGHT(xr+T+.4+q,0,zs),'c',24,1)
    m.part('s2','Upright shaft',shaft(zs-R+3-7),'steel',note=ROD); m.put('s2',UP(0,0,7),'s',P=SHAFT_P); zc=zf+rr; hu=box(-11,11,-9,9,0,18)-bore('d',40)
    for s in(-1,1): hu=hu-hol(s*8.6,0,9,'x',4.02,8.4)
    m.part('hu','Hub of the runners',hu,'driver',note='glued on the upright shaft'); m.put('hu',UP(0,0,zc-9),'s'); ru=soft(cyl(rr,wr),1)+cyl(8,wr+2)-cyl(HOLE/2,60,-9)
    for k in range(3): ru=ru-cyl(3.2,40,-9,13.5*cos(2*pi*k/3),13.5*sin(2*pi*k/3))
    m.part('ru','Runner',ru,'driven',note='two alike; print them solid'); m.part('ra','Runner axle',cyl(3.95,rt+wr/2+7.4+.2-4.8+2),'steel',note='two alike; or 8 mm rod, glued into the hub')
    for s in(1,-1):
        A=np.array(UP(0,0,zc),float); D=np.array(fr((0,s,0),(0,0,1),(s,0,0),(0,0,0)),float); nm='sh%d'%s
        m.inst.append(dict(part='ra',M=A,j='s',sg=1,P=D@np.array(fr(FX,FY,FZ,(0,0,4.8)),float),parent=None,name=nm,tx=None,show=None)); m.inst.append(dict(part='ru',M=D@np.array(fr(FX,FY,FZ,(0,0,rt-wr/2)),float),j='r',sg=1,P=None,parent=nm,name=None,tx=None,show=None)); m.inst.append(dict(part='cap',M=D@np.array(fr(FX,FY,FZ,(0,0,rt+wr/2+2.2)),float),j=None,sg=1,P=None,parent=nm,name=None,tx=None,show=None))
    m.steps=['Glue the two runner axles into the hub, slip on the runners and add the collars.','Stand the upright shaft in the middle of the pan and glue the hub on it so that both runners rest on the pan.','Press in the legs and glue the table on them. Glue the bevel gear on the top of the shaft.','Set the crank-shaft in its two bearings with the second bevel gear, glue the bearings into the table with the teeth in gear and add the crank.']; m.phis=[0,.35,.9,1.6,2.4,3.3,4.1,5.2]; return m
MODELS[375]=m375
def cramp(n):
    G=kin(n)['G']; zt,zb,p,ro,rf,U=[G[q] for q in('zt','zb','p','ro','rf','U')]; m=Model(n,'Cramp drill with the feed-screw '+('opposite' if n==379 else 'round the spindle')); std_small(m); th=9 if n==379 else 13; Z=['u',0,0,1]
    m.part('base','Foot',base(-66,56,-36,36,[],f'507 · No. {n}')+box(-54.3,-25.7,-th-4.3,th+4.3,5,16)-box(-50.1,-29.9,-th-.1,th+.1,2,30)); m.put('base',I); fz=lambda s:s
    if n==379: arms=[(-31,16,zb-10,zb+10),(-31,14,zt-12,zt+14)]; top=zt+14
    else: arms=[(-31,18,zb-10,zb+10),(-31,18,zt-20,zt+2)]; top=zt+14
    o=box(-50,-30,-th,th,2.2,top)
    for a,b,c,d in arms: o=o+box(a,b,-th,th,c,d)
    if n==379: o=o-cyl(HOLE/2,60,zt-20)-Pos(0,0,0)*threadsolid(ro,rf,p,40,1,.33,zb-20)
    else: o=o-threadsolid(ro,rf,p,40,1,.33,zt-30)
    m.part('fr','Frame',Rot(0,90,0)*o if False else fr2(o,th),'frame',note='printed lying on its side',tol=TOL); m.put('fr',fr(FX,FZ,-FY,(0,th,0)))
    if n==379:
        # screw: origin 34 above the ground when u=0; the star is glued on below, the pad above
        z0=34; s=sleeve_solid(ro,rf,p,50,1,-6-z0*0); m.part('sc','Feed-screw',Pos(0,0,20)*(threadsolid(ro,rf,p,50,1,0,-6)+cyl(11,14.5,-20)-Pos(0,0,40.1)*cyl(3.1,20)),'driver',note='print it standing on its star',tol=TOL)
        T0=(zb-10-z0)/p # keep thread and nut in step
        ph=2*pi*((z0/p)%1); add(m,'sc',UP(0,0,z0),'f',fr((cos(ph),sin(ph),0),(-sin(ph),cos(ph),0),FZ,(0,0,-20)),Z); m.part('hd','Handle',soft(cyl(3.2,20),.5),'small',note='three alike, glued into the star')
        sc=m.parts['sc']['solid']
        for k in range(3): sc=sc-Pos(0,0,6)*Rot(0,0,120*k)*Rot(0,90,0)*cyl(3.25,20,6)
        m.parts['sc']['solid']=sc
        for k in range(3): c,s_=cos(ph+2*pi*k/3),sin(ph+2*pi*k/3); add(m,'hd',UP(0,0,z0),'f',fr((-s_,c,0),FZ,(c,s_,0),(6.2*c,6.2*s_,-14)),Z)
        m.part('pd','Pad with work',box(-15,15,-13,13,6,22)+cyl(14,6.2)-cyl(3.4,14,13)+0*cyl(1,1) if False else (box(-15,15,-13,13,6,22)+cyl(14,6.2)-cyl(3.4,14,10)-cyl(3.2,5,-1)),'small',note='the pin of the screw turns in it'); add(m,'pd',UP(0,0,z0+44),sl=Z); m.part('pp','Pin',cyl(2.95,7.6),'steel',note='or 6 mm rod, glued into the screw'); add(m,'pp',UP(0,0,z0+40.2-20+20-0),'f',None,Z)
        zd=112; dr=rev([(0,0),(.5,0),(3,6),(3,10),(7,10),(7,24),(0,24)])-Pos(0,0,10.2)*bore('d',40); m.part('dr','Drill',dr,'driven',note='glued on the spindle'); m.put('dr',UP(0,0,zd-6),'c'); L=zt+14+8.4+8-(zd+4.4); m.part('sp','Spindle',shaft(L),'steel',note=ROD); m.put('sp',UP(0,0,zd+4.4),'c',P=SHAFT_P); m.put('cap',DOWN(0,0,zt-12.4),'c',-1); crk(m,lambda q:UP(0,0,zt+14.4+q),'c',38,1)
        m.steps=['Glue the drill on the spindle, add a collar, push the spindle up through the upper arm and add the crank.','Glue the three handles into the star of the screw. Turn the screw up through the lower arm, glue the pin in its end and set the pad with the work on it.','Glue the frame into the foot (the real tool is held in the hand).','Turn the crank with one hand and the star with the other.']
    else:
        zd=zb+34+U; zS=zd+20; m.part('wk','Work',box(-15,15,-13,13,0,18)-cyl(3.4,30,2),'small',note='laid or glued on the lower arm'); m.put('wk',UP(0,0,zb+10))
        ph=2*pi*((zS/p)%1); s=threadsolid(ro,rf,p,64.5,1,0,0)+cyl(14,10,64)-cyl(HOLE/2,120,-9)-hol(0,0,69,'x',3.5,80); m.part('sc','Hollow feed-screw',fl2(s,74),'driver',note='print it standing on its head',tol=TOL); add(m,'sc',UP(0,0,zS),'f',np.array(fr((cos(ph),sin(ph),0),(-sin(ph),cos(ph),0),FZ,(0,0,0)),float)@np.array(fr(FX,-FY,-FZ,(0,0,74)),float),Z); m.part('hb','Handle-bar',cyl(3.4,24.4),'small',note='two alike, glued into the head of the screw; the spindle passes between them')
        for k in(0,1): c,s_=cos(ph+pi*k),sin(ph+pi*k); add(m,'hb',UP(0,0,zS),'f',fr((-s_,c,0),FZ,(c,s_,0),(9.6*c,9.6*s_,69)),Z)
        dr=rev([(0,0),(.5,0),(3,6),(3,10),(7,10),(7,25.4),(0,25.4)])-Pos(0,0,10.2)*bore('d',40); m.part('dr','Drill',dr,'driven',note='glued on the spindle; its shoulder carries the pressure of the screw'); add(m,'dr',UP(0,0,zd-6),'c',None,Z); L=zS+74+.4+8+8-(zd+4.4); m.part('sp','Spindle',shaft(L),'steel',note=ROD); add(m,'sp',UP(0,0,zd+4.4),'c',SHAFT_P,Z)
        m.part('crank','Crank',crank_d(38),'driver'); m.part('grip','Grip',grip(),'small'); F=UP(0,0,zS+74.4); add(m,'crank',F,'c',None,Z); add(m,'grip',F,'c',fr(FX,FY,FZ,(38,0,8.4)),Z); add(m,'cap',F,'c',fr(FX,FY,FZ,(38,0,23.3)),Z); add(m,'cap',UP(0,0,zS+74.4+8.3),'c',None,Z)
        m.steps=['Turn the hollow screw down through the upper arm and glue the two halves of the handle into its head.','Glue the drill on the spindle, push the spindle up through the hollow screw and add crank and collar.','Glue the frame into the foot (the real tool is held in the hand) and lay the work on the lower arm.','Turn the crank with one hand and the handle with the other.']
    m.phis=[0,1.5,3.1,5,7,9,11,14.3]; return m
def sleeve_solid(*a): return None
def fr2(o,th): # lay the frame on its side: world (x,y,z) -> (x,z,th-y)
    return Pos(0,0,th)*(Rot(-90,0,0)*o)
def fl2(s,h): return Pos(0,0,h)*Rot(180,0,0)*s
MODELS[379]=lambda:cramp(379); MODELS[380]=lambda:cramp(380)
