from models_281 import *
def leaf(m): strip(m,'l1','Detent spring A',52,4.6,.6,1,'print it in PETG, or use 0.3 mm spring steel'); strip(m,'l2','Thin spring',48,4,.4,1,'a strip of 0.1 to 0.15 mm steel is better')
MODELS[291]=lambda: flatmodel(291,post=lambda m,F: leaf(m))
def half(f,Z): # turn the teeth by half a space, not the flat of the bore
    import kit; q=180/Z; old=kit.bore; new=lambda k,H:Rot(0,0,-q)*old(k,H); gs=[g for g in (kit.__dict__,bevelg.__globals__) if 'bore' in g]; sv=[g['bore'] for g in gs]
    for g in gs: g['bore']=new
    try: return Rot(0,0,q)*f()
    finally:
        for g,s in zip(gs,sv): g['bore']=s
def studs(m,F):
    G=kin(292)['G']; m.part('stu','Stud',cham(cyl(2.4,9),[],.1),'steel',note='sixteen alike, or 5 mm rod; glued into the wheel'); M=np.array(FRONT(G['O'][0],Y0-13.6,G['O'][1]),float)
    for i in range(8):
        for o,z in((0,0),(.5,-4.6)):
            a=(i+o)*pi/4; m.inst.append(dict(part='stu',M=M,j='W',sg=1,P=fr(FX,FY,FZ,(34*cos(a),34*sin(a),z)),parent=None,name=None,tx=None,show=None))
def wl(F,q):
    s=soft(cyl(39,4.4),.5)-cyl(4.1,20,-2)
    for k in range(5): s=s-cyl(7.5,20,-2,18*cos(k*2*pi/5),18*sin(k*2*pi/5))
    for k in range(16): s=s-cyl(2.5,20,-2,34*cos(k*pi/8),34*sin(k*pi/8))
    return s
MODELS[292]=lambda: flatmodel(292,make={'wl':wl},post=studs)
fl(293,294,295,296,297)
def m298():
    G=kin(298)['G']; zw,R,N,ht,zs,s,xa,Zb,Zp,mo,xp,rv,thk,span,zb,e=[G[q] for q in('zw','R','N','ht','zs','s','xa','Zb','Zp','m','xp','rv','thk','span','zb','e')]; m=Model(298,'Old watch escapement with screw-like pallets'); std_small(m); zt=zs-36
    b=base(-74,100,-46,46,[('x',-13,13,-60,T),('x',-13,13,43,T),('y',-16,16,14,T)],'507 · No. 298')+rev([(0,3),(13,3),(13,8),(9.5,14),(9.5,zt),(0,zt)]).moved(Location((xp,0,0)))-cyl(HOLE/2,199,4,xp,0); m.part('base','Base with step bearing',b); m.put('base',I)
    m.part('sr','Bearing plate',plate(hull2([(0,zs,12),(-8,8,5),(8,8,5)]),T,[(0,zs,HOLE)],tongue=(-13,13)),note='two alike'); m.put('sr',RIGHT(-60,0,0)); m.put('sr',RIGHT(43,0,0))
    m.part('sw','Stand of the escape-wheel',plate(hull2([(0,zw,12),(-11,8,5),(11,8,5)]),T,[(0,zw,HOLE)],tongue=(-16,16))); m.put('sw',FRONT(0,22,0)); p=2*pi/N; pts=[]
    for k in range(N):
        a=pi/2+k*p; pts+=[(-u*cos(f),u*sin(f)) for u,f in((R-ht,a+.12*p),(R,a),(R,a+.05*p),(R-ht,a+.35*p))]
    w=extrude(poly(pts),3)+cyl(9,15.1)-bore('d',40); 
    for k in range(4): w=w-cyl(7,20,-2,19*cos(k*pi/2),19*sin(k*pi/2))
    m.part('ew','Escape-wheel, 12 teeth',w,'driver',note='glued on its shaft'); m.put('ew',FRONT(0,2,zw),'w',1,P=fr((-1,0,0),(0,1,0),(0,0,-1),(0,0,3.5)))
    m.part('s1','Shaft of the escape-wheel',shaft(47.6),'steel',note=ROD); m.put('s1',FRONT(0,37.8,zw),'w',1,P=SHAFT_P); m.put('cap',FRONT(0,-2.2,zw),'w'); crk(m,lambda q:fr(-FX,FZ,FY,(0,22.4+q,zw)),'w',24,-1)
    def fin(x0,h,a0,a1):
        sec=[]; n=10
        for i in range(n+1):
            a=a0+(a1-a0)*i/n; x=x0+h*s*a; u=(sin(a),-cos(a)); q=[(4.9,x),(rv,x),(rv,x+thk),(4.9,x+thk)]; sec.append(make_face(Polyline(*[(u[0]*r_,u[1]*r_,z_) for r_,z_ in q],close=True)))
        return loft(sec,ruled=True)
    v=cyl(5.7,34,-17)+fin(-xa,1,-span,e-.15)+fin(xa,-1,-e+.15,span); v=v-Pos(0,0,-30)*bore('d',60)-box(-9,9,4.9,20,-30,30)
    m.part('vg','Shaft sleeve with two pallets',Rot(-90,0,0)*(Pos(0,-4.9,0)*v),'driven',note='pieces of a right-hand and a left-hand screw; printed lying down, glued on the shaft'); addp(m,'vg',RIGHT(0,0,zs),'v',1,RX(pi/2,(0,4.9,0)))
    d=atan2(Zb,Zp); hb=xp-Zp*mo/2-51.4; m.part('gb','Contrate wheel, 24 teeth',bevelg(Zb*mo/2,Zb,mo,6,hb,'d',d),'driven',note='glued on the shaft'); m.put('gb',RIGHT(51.4,0,zs),'v'); hp=zs-Zb*mo/2-zt-.4; m.part('gp','Pinion, 10 teeth',half(lambda: bevelg(Zp*mo/2,Zp,mo,6,hp,'d',pi/2-d,hr=7),Zp),'link',note='glued on the staff of the balance'); m.put('gp',UP(xp,0,zt+.4),'b')
    m.part('sa','Shaft of the pallets',shaft(67.6+51.4+hb+3),'steel',note=ROD); m.put('sa',RIGHT(-67.6,0,zs),'v',P=SHAFT_P); m.put('cap',LEFT(-60.3,0,zs),'v',-1); m.part('st','Staff of the balance',shaft(zb+9.6-4.5),'steel',note=ROD); m.put('st',UP(xp,0,4.5),'b',P=SHAFT_P)
    bw=cyl(34,6)-cyl(28.5,20,-2)+cyl(9,9.4)
    for k in range(3): bw=bw+Rot(0,0,120*k)*box(0,30,-3.5,3.5,0,4.4)
    m.part('bw','Balance C',bw-bore('d',30),'driven',note='glued on the staff'); m.put('bw',UP(xp,0,zb),'b')
    m.steps=['Press the three stands into the base. Glue the escape-wheel on its shaft, pass it through its stand and add collar and crank.','Put the shaft of the pallets through its two plates, the sleeve in the middle, and glue the contrate wheel on its right end, a collar on the left.','Glue the pinion on the staff of the balance, stand it in the post and glue the balance on top.','Turn the sleeve on its shaft so that both pallets hang down evenly when the balance is at rest, and glue it.','Press the crank lightly clockwise and set the balance swinging.']; m.phis=[.1+.45*i for i in range(24)]; return m
def m299():
    G=kin(299)['G']; N,R,ht,zt,pz=[G[q] for q in('N','R','ht','zt','pz')]; zv=zt+pz; z0=zt-ht; m=Model(299,'Old clock escapement'); std_small(m)
    b=base(-78,78,-80,80,[('y',a,a+12,y,T) for a in(-70,58) for y in(-70,62)],'507 · No. 299')+rev([(0,3),(13,3),(13,8),(9.5,14),(9.5,z0-10.4),(0,z0-10.4)])-cyl(HOLE/2,199,4); m.part('base','Base with step bearing',b); m.put('base',I)
    ar=box(-70,-58,2,zv,0,T)+box(58,70,2,zv,0,T)+extrude(poly([(-70,zv-8),(70,zv-8),(70,zv+2),(9,zv+12),(-9,zv+12),(-70,zv+2)]),T)-cyl(HOLE/2,20,-2,0,zv); m.part('ar','Arch with bearing',ar,note='two alike'); m.put('ar',FRONT(0,-62,0)); m.put('ar',FRONT(0,70,0))
    w=cyl(R+3.6,10); th=extrude(poly([(x,y+10 if y>0 else 9.4) for x,y in G['th']]),24); ring=cyl(R+3.6,ht+30)-cyl(R-3.6,ht+40,-1); t=None
    for k in range(N): q=Rot(0,0,360*k/N)*(Plane(origin=(0,-R+12,0),x_dir=(1,0,0),z_dir=(0,-1,0))*th); t=q if t is None else t+q
    w=w+(t&ring)-bore('d',60)
    for k in range(6): w=w-cyl(8,40,-2,26*cos(k*pi/3),26*sin(k*pi/3))
    m.part('cw','Crown-wheel, 12 teeth',w,'driver',note='glued on its short shaft; turn it with a finger'); m.put('cw',UP(0,0,z0-10),'w'); m.part('su','Short shaft',shaft(z0-4.5),'steel',note=ROD); m.put('su',UP(0,0,4.5),'w',P=SHAFT_P)
    v=Circle(8.5)
    for q in G['bars']:
        c=((q[0][0]+q[2][0])/2,(q[0][1]+q[2][1])/2); n=hypot(*c); v=v+poly([(c[0]+(k[0]-c[0])*.97,c[1]+(k[1]-c[1])*.97) for k in q])+hull2([(0,0,4),(c[0]*(n-1)/n,c[1]*(n-1)/n,2.2)])
    m.part('vg','Verge with two bent pallets',extrude(v,14)-bore('d',60),'driven',note='glued on its shaft above the teeth'); m.put('vg',FRONT(0,-39,zv),'t')
    bb=hull2([(-46,0,4.5),(46,0,4.5)])+Circle(10); bb=extrude(bb,6)+cyl(9,8,0,-46,0)+cyl(9,8,0,46,0)-bore('d',60); m.part('bb','Balance bar',bb,'driven',note='glue coins or washers on its ends'); m.put('bb',FRONT(0,-70.4,zv),'t'); L=77.6+70.4+7; m.part('sv','Shaft of the verge',shaft(L),'steel',note=ROD); m.put('sv',FRONT(0,77.6,zv),'t',P=SHAFT_P); m.put('cap',fr(-FX,FZ,FY,(0,70.3,zv)),'t',-1)
    m.hw=['Weights for the balance bar.']; m.steps=['Glue the crown-wheel on its short shaft and stand it in the post of the base. Press both arches into the base.','Pass the long shaft through the arches, the verge on it between them and the balance bar in front. Glue the verge straight above the near edge of the wheel. Add the collar behind.','Press the crown-wheel lightly round with a finger, to the right at the front, and set the bar swinging.']; m.phis=[.1+.45*i for i in range(28)]; return m
def m300():
    K=kin(300); G=K['G']; N,R,zw,y,t,q0,ht,rd,tk=[G[q] for q in('N','R','zw','y','t','q0','ht','rd','tk')]; mm=G['m']; zp=zw-R+q0; m=Model(300,'Two escape-wheels with one pallet'); std_small(m)
    m.part('base','Base',base(-68,84,-44,56,[('x',-13,13,-56,T),('x',-13,13,46,T),('y',-34,34,28,T)],'507 · No. 300')); m.put('base',I); m.part('sr','Bearing plate',plate(hull2([(0,zp,12),(-8,8,5),(8,8,5)]),T,[(0,zp,HOLE)],tongue=(-13,13)),note='two alike'); m.put('sr',RIGHT(-56,0,0)); m.put('sr',RIGHT(46,0,0))
    m.part('rp','Rear stand',plate(hull2([(0,zw,14),(-29,8,5),(29,8,5)]),T,[],tongue=(-34,34))+cyl(9.5,22.6,0,0,zw)-cyl(HOLE/2,60,-2,0,zw)); m.put('rp',FRONT(0,36,0))
    tooth=[(-13.5,-R+ht),(-7,-R+4),(-1.4,-R),(0,-R),(mm*4.8,-R+4.8),(1.4,-R+ht)]
    def wheel(a):
        p=[]
        for k in range(N):
            c=2*pi*k/N+a
            for x,z in tooth: p.append((x*cos(c)-z*sin(c),x*sin(c)+z*cos(c)))
        w=extrude(poly(p),t)-bore('d',30)
        for k in range(5): w=w-cyl(6.5,30,-2,18*cos(k*2*pi/5),18*sin(k*2*pi/5))
        return w
    m.part('w1','Back escape-wheel, 12 teeth',wheel(0),'driver',note='glued on the shaft'); m.put('w1',FRONT(0,y+t/2,zw),'w'); m.part('w2','Front escape-wheel, 12 teeth',wheel(pi/N),'driver',note='its teeth stand half a space further on'); m.put('w2',FRONT(0,-y+t/2,zw),'w'); m.part('sp','Spacer',cyl(8.5,2*y-t)-bore('d',30),'small',note='between the two wheels'); m.put('sp',FRONT(0,y-t/2,zw),'w')
    m.part('s1','Shaft of the wheels',shaft(52.2+y+t/2+7.8),'steel',note=ROD); m.put('s1',FRONT(0,52.2,zw),'w',P=SHAFT_P); m.put('cap',FRONT(0,-y-t/2-.2,zw),'w'); crk(m,lambda q:fr(-FX,FZ,FY,(0,36.4+q,zw)),'w',24,-1)
    hd=(Circle(rd)&Pos(0,-25)*Rectangle(60,50))+Circle(6.2); m.part('pl','Half-round pallet',extrude(hd,tk)+cyl(6.2,14)-bore('d',30),'driven',note='glued on its shaft, the flat edge level when the balance bar is level'); m.put('pl',RIGHT(0,0,zp),'t')
    bb=extrude(hull2([(-32,0,4.5),(32,0,4.5)])+Circle(10),6)+cyl(8.5,9,0,-32,0)+cyl(8.5,9,0,32,0)-bore('d',60); m.part('bb','Balance bar',bb,'driven',note='glue coins or washers on its ends'); m.put('bb',RIGHT(54.4,0,zp),'t'); m.part('s2','Shaft of the pallet',shaft(63.6+54.4+7),'steel',note=ROD); m.put('s2',RIGHT(-63.6,0,zp),'t',P=SHAFT_P); m.put('cap',LEFT(-56.3,0,zp),'t',-1)
    m.hw=['Weights for the balance bar.']; m.steps=['Press the three stands into the base.','Pass the lower shaft through its two plates, the pallet on it, and glue pallet and balance bar. Add the collar.','Glue the two wheels and the spacer on the upper shaft, the teeth of one between those of the other, pass it through the rear stand and add collars and crank.','Slide the pallet so that it stands right under the shaft of the wheels, and glue it.','Press the crank lightly to the left and set the bar swinging.']; m.phis=[.1+.45*i for i in range(28)]; return m
MODELS.update({298:m298,299:m299,300:m300})
