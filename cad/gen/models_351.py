from models_341 import *
fl(351,353,354,360)
import models_041 as M4, models_011 as M1b, models_102 as M10
def conegroove(pts,r=1.7):
    sp=Spline(*[Vector(*p) for p in pts]); return sweep(Plane(origin=sp@0,z_dir=sp%0)*Circle(r),path=sp)
def f358(F,q):
    n=[(24,2)]; b=rev([(0,0),(29,0),(29,2),(26,2),(26,4.4),(8.6,16),(0,16)]); pts=[]
    for i in range(47):
        u=-3.4+9.4*i/46; r=14+1.667*u; a=pi/2-u; pts.append((r*cos(a),r*sin(a),12-1.114*u))
    return b-conegroove(pts)-Pos(*pts[3])*Rot(90,0,0)*Cylinder(1.3,16)
MODELS[358]=lambda: flatmodel(358,make={'fu':f358})
def m352():
    G=kin(352)['G']; R1,R2,zs,zp,rp,rl,xL,xR,b1,b2,y1,y2,x1,x2=[G[q] for q in('R1','R2','zs','zp','rp','rl','xL','xR','b1','b2','y1','y2','x1','x2')]; m=Model(352,'Chinese windlass with two pulleys above'); ro=rp+1.5; xp=rl+1.5+ro
    m.part('base','Base',base(xL-18,xR+T+18,-42,42,[('x',-26,26,x,T) for x in(xL,xR)],'507 · No. 352')); m.put('base',I)
    m.part('sd','Side plate',plate(hull2([(-9,202,6),(20,202,8),(-20,8,6),(20,8,6)])+Pos(0,zs)*Circle(14),T,[(0,zs,HOLE)],tongue=(-26,26))-box(15.8,24.2,zp-13.2,zp+13.2,-1,9),note='two alike'); m.put('sd',RIGHT(xL,0,0)); m.put('sd',RIGHT(xR,0,0)); M10.hz(m,G,zs,xL,xR,'w',26)
    a=b1[0]-2.5; L=b2[1]+2.5-a; q=lambda x:x-a; d=rev([(0,0),(R1+5,0),(R1+5,2.5),(R1,2.5),(R1,q(-3.5)-5),(R1+5,q(-3.5)),(R1+5,q(-.5)),(R2,q(-.5)),(R2,q(b2[1])-5),(R2+5,q(b2[1])),(R2+5,L),(0,L)])-bore('d',L)
    for x,r in((b1[0]+4,R1),(b2[1]-9,R2)): d-=Pos(0,0,q(x))*(Rot(0,90,0)*cyl(1.7,40,4.5))
    m.part('dr','Barrel in two sizes',d,'driver',note='print it standing on its large end; the small holes take the ends of the rope'); m.put('dr',RIGHT(a,0,zs),'w'); m.put('cap',RIGHT(b2[1]+2.9,0,zs),'w'); m.put('cap',LEFT(a-.4,0,zs),'w',-1)
    h1,h2=16-(y1+4)-.2,16-(y2+4)-.2; be=plate(Pos((xL+xR+T)/2,zp)*Rectangle(xR+T-xL,26),T,[(-xp,zp,HOLE),(xp,zp,HOLE)],[(-xp,zp,8,h1),(xp,zp,8,h2)],[],[(-xp,zp),(xp,zp)]); m.part('be','Cross-beam',be,'frame',note='its ends are glued into the two side plates'); m.put('be',FRONT(0,24,0))
    for k,x,h in(('a1',-xp,h1),('a2',xp,h2)): L=T+h+.2+8+.2+7.6; m.part(k,'Pulley axle, '+('long' if x<0 else 'short'),axle(L),'steel',note=BOLTN); m.put(k,FRONT(x,24,zp)); m.put('cap',FRONT(x,24-L+7.4,zp))
    m.part('pt','Fixed pulley',M1b.sheave(ro,'round'),'link',note='two alike'); m.put('pt',FRONT(-xp,y1+4,zp),'p1'); m.put('pt',FRONT(xp,y2+4,zp),'p2')
    ca,cb=M1b.cheeks(0,20); S=['z',0,0,1]; m.part('pu','Loose pulley',M1b.sheave(rl+1.5,'pin'),'link'); m.part('ca','Block, back cheek with pins',ca,'small'); m.part('cb','Block, front cheek',cb,'small',note='presses onto the pins; a drop of glue holds it'); m.part('ld','Load',M1b.loadbody(22,14,9),'driven',note='hangs on the lower pin; fit it before the front cheek')
    add(m,'ca',FRONT(0,7,0),sl=S); add(m,'cb',FRONT(0,-4.5,0),sl=S); add(m,'pu',FRONT(0,4,0),'l',sl=S); add(m,'ld',UP(0,0,-20-9-14),sl=S)
    m.hw=['About 90 cm of 3 mm cord.']; m.phis=[0,1.1,2.4,4,6,8,8.7]
    m.steps=['Build the block: loose pulley on the middle pin of the back cheek, load on the lower pin, then press on the front cheek.','Push the two axles through the cross-beam from behind and add the fixed pulleys with their collars.','Slide the barrel on its shaft with a collar at each end. Set the shaft in both side plates, glue the cross-beam into their windows and press the plates into the base. Add crank and collars.','Knot the cord in the hole of the large barrel, wind on a turn and a half, coming off at the front, lead it over the left pulley, under the loose pulley, over the right pulley and to the back of the small barrel; wind on four turns and knot it.','Turn the crank: the load rises 22 mm a turn.']; return m
MODELS[352]=m352
def m355():
    G=kin(355)['G']; zp,xc,R,ri,ro,h,wd=[G[q] for q in('zp','xc','R','ri','ro','h','wd')]; m=Model(355,'Gyroscope on a pillar')
    st=rev([(0,0),(45,0),(46,1),(46,7),(45,8),(14,8),(8,16),(8,zp-9),(5,zp-9),(.6,zp-14),(0,zp-14)]); m.part('st','Pillar G',st,'frame',note='the pintle stands in the small cup'); m.put('st',I)
    rg=cyl(ro,h,-h/2,xc)-cyl(ri,h+2,-h/2-1,xc)+box(0,xc-ri-3,-5,5,-4,4)-cyl(ri,h+2,-h/2-1,xc)+cyl(6,h,-4)+rev([(0,-3.9),(3.4,-3.9),(3.4,-10.6),(.5,-13.7),(0,-13.7)])-Pos(xc-ro+3,0,0)*Rot(0,90,0)*cyl(3.2,120); FLP=np.array(fr(FX,-FY,-FZ,(0,0,4)),float)
    m.part('rg','Ring A with pintle F',Pos(0,0,4)*Rot(180,0,0)*rg,'link',note='printed upside down'); m.inst.append(dict(part='rg',M=np.array(UP(0,0,zp),float),j='p',sg=1,P=FLP,parent=None,name='rg',tx=None,show=None))
    w=cyl(R,wd)-cyl(R-9,wd+2,-1)+cyl(8,wd)
    for k in range(5): w=w+Rot(0,0,72*k)*box(4,R-8,-3.2,3.2,0,7)
    m.part('dk','Disk C',w-cyl(3.05,40,-9),'driven',note='glued on the spindle; print it solid, a steel ring makes it run longer'); addp(m,'dk',RIGHT(xc-wd/2,0,0),'s',parent='rg'); m.part('sp','Spindle',cyl(2.95,80),'steel',note='or 6 mm steel rod'); addp(m,'sp',RIGHT(xc-ro+3.6,0,0),'s',parent='rg'); m.part('pl','Plug',cyl(3.1,2.4),'small',note='closes the hole'); addp(m,'pl',RIGHT(xc+ro-4+1.2,0,0),parent='rg')
    m.steps=['Hold the disk in the middle of the ring, push the spindle through both and glue the disk on it. Close the hole with the plug.','Spin the disk hard with a cord wound on the spindle, and set the pintle in the cup of the pillar.','While it spins fast the ring stays up and goes round the pillar. Hold the foot: the weight hangs on one side.']; m.phis=[0,1,3,6,9]; return m
MODELS[355]=m355
def m356():
    G=kin(356)['G']; zc,ro,r1,r2,rb,w=[G[q] for q in('zc','ro','r1','r2','rb','w')]; m=Model(356,"Bohnenberger's machine"); zt=zc-ro-.1
    st=rev([(0,0),(39,0),(40,1),(40,7),(39,8),(17,8),(10,24),(10,zt),(0,zt)])-box(-5.15,5.15,-4.15,4.15,zt-12.2,zt+9); m.part('st','Stand',st,'driver'); m.inst.append(dict(part='st',M=np.eye(4),j='y',sg=1,P=None,parent=None,name='st',tx=None,show=None))
    def ring(r,tight,free,ten=0):
        p=cyl(r,w)-cyl(r-7,w+2,-1)
        if ten: p=p+box(-5,5,-r-ten,-r+2,0,w)
        for ax,rr in((90,tight),(0,free)):
            if rr: p-=Pos(0,0,w/2)*Rot(0,0,ax)*Rot(0,90,0)*Cylinder(rr,2*r+40 if not ten else 2*r-2)
        return soft(p,.5)
    m.part('ra','Outer ring A',ring(ro,2.05,0,10.6),'driver',note='its foot is glued into the stand'); addp(m,'ra',fr(FX,FZ,-FY,(0,w/2,zc)),parent='st')
    m.part('r1','Middle ring A1',ring(r1,2.3,2.05),'link'); addp(m,'r1',UP(0,0,zc),'a',1,fr(FX,FZ,-FY,(0,w/2,0)),None,'st','f1')
    m.part('r2','Inner ring A2',ring(r2,2.3,2.3),'link'); addp(m,'r2',fr(FY,FZ,FX,(0,0,0)),'b',1,fr((0,0,1),(1,0,0),(0,1,0),(0,-w/2,0)),None,'f1','f2')
    m.part('pn','Pivot pin',cyl(2,13.4),'steel',note='four alike; or 4 mm rod: glued in the outer of the two rings, free in the inner one')
    for s in(1,-1): addp(m,'pn',fr(FX,s*FY,s*FZ,(0,0,s*(zc*0+r1-7.4))),None,1,None,None,'f1x') if False else None
    for s in(1,-1): addp(m,'pn',fr(FX,s*FY,s*FZ,(0,0,zc+s*(r1-6.8))),None,1,None,None,'st'); addp(m,'pn',fr(FY,s*FZ,s*FX,(s*(r2-6.8),0,0)),None,1,None,None,'f1')
    hb=(Sphere(rb)&box(-40,40,-40,40,0,40))-cyl(2.05,60,-1); m.part('hb','Half of the ball B',hb,'driven',note='two alike, glued together on the axis; print them solid'); B=fr((0,1,0),(0,0,1),(1,0,0),(0,0,0)); addp(m,'hb',B,'s',parent='f2'); addp(m,'hb',B,'s',1,fr(FX,-FY,-FZ,(0,0,0)),None,'f2')
    m.part('ax','Axis of the ball',cyl(2,2*r2-3),'steel',note='or 4 mm steel rod'); addp(m,'ax',B,'s',1,fr(FX,FY,FZ,(0,0,-r2+1.5)),None,'f2')
    m.steps=['Glue the two halves of the ball together on the axis while it passes through the two holes of the inner ring.','Hang the inner ring in the middle ring and the middle ring in the outer ring with the four pins; they must swing freely.','Glue the outer ring into the stand.','Spin the ball with a cord and turn the stand: the axis keeps pointing the same way.']; m.phis=[0,.6,1.3,2,2.7,3.5,4.6]; return m
MODELS[356]=m356
def m359():
    G=kin(359)['G']; zt,zb,Lb,rs,Rw,zw,hw=[G[q] for q in('zt','zb','Lb','rs','Rw','zw','hw')]; m=Model(359,'Pump-drill')
    b=base(-46,46,-34,34,[],'507 · No. 359')+box(-22,22,-16,16,5,zb+2)-cyl(4.6,40,zb-9); m.part('base','Base with work-piece',b); m.put('base',I)
    m.part('dt','Drill point',rev([(0,0),(.6,0),(4,8),(4,14),(9,14),(9,26),(5.05,26),(5.05,16),(0,16)]),'small',note='glued on the spindle; print it solid. For wood, glue a steel bit in its place'); m.put('dt',UP(0,0,zb-8),'s')
    L=zt+10-(zb+8.2); m.part('sp','Spindle',cyl(rs-.05,L)-Pos(0,0,zt-zb-8.2)*Rot(0,90,0)*Cylinder(1.6,20),'driven',note='or 10 mm round wood with a cross hole near the top'); m.put('sp',UP(0,0,zb+8.2),'s')
    w=cyl(Rw,hw)-cyl(Rw-14,hw+2,-1)+cyl(11,hw)
    for k in range(4): w=w+Rot(0,0,90*k)*box(6,Rw-13,-5,5,0,8)
    m.part('fw','Fly-wheel',soft(w,.8)-cyl(rs+.05,60,-9),'driven',note='glued on the spindle; print it solid'); m.put('fw',UP(0,0,zw),'s')
    m.part('br','Cross-bar',soft(box(-Lb-8,Lb+8,-8,8,0,10),1)-cyl(6.6,20,-4)-cyl(1.6,20,-4,Lb)-cyl(1.6,20,-4,-Lb),'driver',note='slides freely on the spindle'); add(m,'br',UP(0,0,-5),sl=['z',0,0,1])
    m.hw=['Strong cord, 30 cm.']; m.steps=['Glue the drill point and the fly-wheel on the spindle.','Slip the cross-bar over the spindle. Pass the cord through the hole at the top, its ends through the holes of the bar, and knot them so that the bar hangs level just above the fly-wheel.','Stand the point in the work-piece and twist the spindle until the cords have drawn up the bar.','Press the bar down with two fingers and let it come up again: the drill turns to and fro.']; m.phis=[0,.4,.8,1.2,1.6,2.4,3.1,4,4.7,5.5]; return m
MODELS[359]=m359
def m357():
    G=kin(357)['G']; za,Rg,Zg,rp,Zp,mo,xw,Rw,xe,ze,xh,h0,zg,Zb,Zc,zt=[G[q] for q in('za','Rg','Zg','rp','Zp','m','xw','Rw','xe','ze','xh','h0','zg','Zb','Zc','zt')]; m=Model(357,'Gyroscope governor'); std_small(m)
    m.part('base','Base with step bearing',base(-76,84,-60,60,[('x',-26,26,-62,T),('x',-26,26,46,T)],'507 · No. 357')+rev([(0,3),(12,3),(12,8),(9.5,11),(9.5,zg-13),(0,zg-13)])-cyl(HOLE/2,199,4)); m.put('base',I)
    zx=zg+14; m.part('lg','Side plate',plate(Pos(0,zt/2+1)*Rectangle(52,zt-2),T,[(0,zx,HOLE)],tongue=(-26,26)),note='two alike'); m.put('lg',RIGHT(-62,0,0)); m.put('lg',RIGHT(46,0,0))
    tb=box(-62,54,-26,26,0,6)+cyl(36,80-zt-6,6)-cyl(29.4,60,73-zt)-cyl(HOLE/2,60,-1); m.part('tb','Table with cup',tb,'frame',note='glued on the two side plates'); m.put('tb',UP(0,0,zt))
    g=bevelg(Rg,Zg,mo,6,10,'d',atan2(Rg,rp),hr=36)-cyl(29.4,80,-5); m.part('gg','Fixed gear G, 38 teeth',g,'frame',note='glued on the cup'); m.put('gg',UP(0,0,80))
    rb,rc=20,14; hp=25.6; m.part('gb','Bevel gear, 20 teeth',bevelg(rb,Zb,mo,6,12.6,'d',atan2(rb,rc)),'driver',note='glued on the upright shaft'); m.put('gb',UP(0,0,zg-12.6),'h'); m.part('gp','Bevel gear, 14 teeth',bevelg(rc,Zc,mo,6,hp,'d',atan2(rc,rb)),'driver',note='glued on the shaft of the crank'); m.put('gp',LEFT(45.6,0,zx),'cr',-1)
    m.part('s1','Shaft of the crank',shaft(45.6-15+T+16.4),'steel',note=ROD); m.put('s1',RIGHT(15,0,zx),'cr',P=SHAFT_P); crk(m,lambda q:RIGHT(54.4+q,0,zx),'cr',18,1); m.part('s2','Upright shaft',shaft(za-18-4.5),'steel',note=ROD); m.put('s2',UP(0,0,4.5),'h',P=SHAFT_P)
    # turning frame H, coordinates from the hinge
    ck=lambda y:Plane(origin=(0,y,0),x_dir=(1,0,0),z_dir=(0,-1,0))*extrude(poly([(-9,-24),(9,-24),(9,-10.5),(52,-10.5),(52,10),(-9,10)]),5)
    hf=ck(26)+ck(-21)+box(-9,9,-21.5,21.5,-24,-18)+box(46,52,-21.5,21.5,-10.5,10)+cyl(10,11,-29); hf=hf-Pos(0,0,-29)*bore('d',30)&box(-99,99,-99,99,-60,10); hf=hf-Pos(30,0,0)*Rot(0,90,0)*cyl(HOLE/2,60)-Pos(0,-40,0)*Rot(-90,0,0)*cyl(2.05,80)
    m.part('hf','Frame H',Pos(0,0,10)*Rot(180,0,0)*hf,'driver',note='printed upside down; glued on the upright shaft'); m.inst.append(dict(part='hf',M=np.array(UP(0,0,za),float),j='h',sg=1,P=np.array(fr(FX,-FY,-FZ,(0,0,10)),float),parent=None,name='hf',tx=None,show=None))
    ch=lambda p,M,j=None,sg=1,P=None,sl=None,par='hf',nm=None: addp(m,p,M,j,sg,P,sl,par,nm)
    ar=extrude(poly([(-26,10.1),(-21,10.1),(-21,52),(21,52),(21,10.1),(26,10.1),(26,60),(-26,60)]),14); ar=ar-Pos(0,0,7)*Rot(-90,0,0)*cyl(HOLE/2,99); m.part('ar','Arch of the frame',ar,'driver',note='glued on the two cheeks'); ch('ar',RIGHT(-7,0,0))
    Q=np.eye(4); Q[:3,0]=FX; Q[:3,1]=FZ; Q[:3,2]=-FY; LV=M4.LV; al=M4.along; Qm=lambda M:Q@np.array(M,float); S0=np.array(fr(FZ,FX,FY,(0,0,0)),float); inv=np.linalg.inv(S0)
    # sleeve on the hinge
    sv=box(-43,-30,-20,20,-6,6)
    for s in(1,-1): sv=sv+Plane(origin=(0,s*18.3+1.7,0),x_dir=(1,0,0),z_dir=(0,-1,0))*extrude(poly([(-31,-6),(0,-6),(4.2,-4.2),(6,0),(4.2,4.2),(0,6),(-31,6)]),3.4)
    sv=sv-Pos(-50,0,0)*Rot(0,90,0)*cyl(HOLE/2,40)-Pos(0,-40,0)*Rot(-90,0,0)*cyl(2.3,80); m.part('sv','Rocking sleeve',Pos(0,0,6)*sv,'link',note='hinged to the frame H; the axle B turns in it'); ch('sv',S0,'be',1,inv@np.array(UP(0,0,-6),float),nm='sv')
    m.part('hp','Hinge pin',cyl(2,9.2),'steel',note='or 4 mm rod; glued into the frame'); ch('hp',fr(FX,FZ,-FY,(0,26,0))); ch('hp',fr(FX,-FZ,FY,(0,-26,0)))
    m.part('yk','Fork',M4.yoke()+cyl(5,11.4)-Rot(0,0,90)*dbore(12.5,-1),'link',note='two alike; glued on the shafts'); m.part('cr','Cross block',soft(box(-6.5,6.5,-6.5,6.5,0,12),.8)-Pos(-20,0,6)*Rot(0,90,0)*cyl(2.52,40)-Pos(0,20,6)*Rot(90,0,0)*cyl(2.52,40),'small'); pin=lambda L:cyl(4,2)+cyl(2.45,L); m.part('pa','Long pin',pin(31.9),'steel',note='or 5 mm rod; tight in the block, free in the fork'); m.part('pb','Short pin',pin(13.4),'steel',note='or 5 mm rod')
    ch('yk',Qm(LV(al((0,0,0),pi,-28),pi)),'a',nm='y1'); ch('cr',fr((0,1,0),(0,0,1),(1,0,0),(0,0,28)),'c',1,fr((0,0,1),(1,0,0),(0,1,0),(0,-6,0)),None,'y1','x1'); ch('pa',fr(FX,FY,FZ,(0,0,-16.2)),par='x1'); ch('pb',fr(FY,FZ,FX,(-16.2,0,0)),par='x1'); ch('pb',fr(FZ,FY,-FX,(16.2,0,0)),par='x1'); ch('yk',inv@Qm(LV(al((0,0,0),pi,28),2*pi)),'b',-1,par='sv')
    m.part('pi','Pinion I, 14 teeth',bevelg(rp,Zp,mo,6,7.6,'d',atan2(rp,Rg)),'link',note='glued on its shaft'); ch('pi',LEFT(Rg+7.6,0,0),'a'); m.part('sa','Shaft of the pinion',shaft(43),'steel',note=ROD); ch('sa',RIGHT(18,0,0),'a',-1,SHAFT_P); ch('cap',RIGHT(52.4,0,0),'a',-1)
    m.part('sb','Axle B',shaft(66.5),'steel',note=ROD); ch('sb',inv@np.array(LEFT(-18,0,0),float),'b',1,np.array(rotz(pi),float)@SHAFT_P,par='sv'); m.part('wa','Heavy wheel A',soft(cyl(Rw,12),1)-bore('d',60),'driven',note='glued on the axle; print it solid'); ch('wa',inv@np.array(LEFT(-44,0,0),float),'b',1,np.array(rotz(pi),float),par='sv')
    ec=box(-76,-56.6,-7,7,-7,23)-Pos(-90,0,0)*Rot(0,90,0)*cyl(HOLE/2,60)-Pos(xe,-20,ze)*Rot(-90,0,0)*cyl(2.05,40); m.part('ec','End block of the axle',Rot(0,90,0)*ec if False else Pos(0,0,7)*ec,'link',note='the axle turns in it'); ch('ec',inv@np.array(UP(0,0,-7),float),par='sv'); ch('cap',inv@np.array(LEFT(-76.4,0,0),float),'b',par='sv')
    Lk=hypot(xe-xh,h0-ze); m.part('ck','Rod C',soft(extrude(hull2([(0,0,4.2),(Lk,0,4.2)]),4),.4)-cyl(2.25,20,-5)-cyl(2.25,20,-5,Lk),'link'); ch('ck',FRONT(0,11.4,0),'ca',1,None,['ex',1,0,0,'ez',0,0,1]); m.part('pn','Rod pin',cyl(2,18.4),'steel',note='two alike; or 4 mm rod, glued into the block'); ch('pn',inv@np.array(fr(FX,FZ,-FY,(xe,11.6,ze)),float),par='sv')
    Z=['zd',0,0,1]; m.part('vr','Valve-rod D',cyl(3.95,60),'steel',note='or 8 mm rod'); ch('vr',UP(0,0,-59.5),sl=Z); m.part('vh','Head of the valve-rod',box(-15,6,-6,6,0,14)-cyl(4.05,12.8,-6)-Pos(-10,-20,6)*Rot(-90,0,0)*cyl(2.05,40),'driven',note='glued on the rod'); ch('vh',UP(0,0,-6),sl=Z); ch('pn',fr(FX,FZ,-FY,(xh,11.6,0)),sl=Z); m.part('vc','Collar for the spring',cyl(10,4)-cyl(4.05,9,-2),'small',note='glued on the rod'); ch('vc',UP(0,0,-59.5),sl=Z)
    m.hw=['One compression spring, about 14 mm across, 35 mm long, wire 0.7 to 1 mm.']
    m.steps=['Glue the large bevel gear on the upright shaft. Press the side plates into the base, stand the shaft in its step and glue the table on the plates, the fixed gear G on its cup. Add the crank-shaft with its small gear and the crank.','Put the pinion on its shaft through the end of the frame H and glue a fork on the inner end. Glue the other fork on the axle B, pass it through the rocking sleeve, glue on the heavy wheel and add the end block and a collar.','Join the two forks with the cross block and its pins, and hang the sleeve in the frame with the two hinge pins.','Glue the frame on the upright shaft, the pinion in gear with G.','Pass the valve-rod through the arch with spring and collar below it, glue the arch on the frame and the head on the rod, and join head and end block with the rod C.','Turn the crank: the wheel spins while the frame carries it round. In a plastic model the lift is small; press on the wheel to see how the parts move.']; m.phis=[0,1.1,2.3,3.7,5.2,7,9,11,13.5,15]; return m
MODELS[357]=m357
