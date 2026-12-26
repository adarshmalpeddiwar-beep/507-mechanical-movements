from models_102 import *
def fl(*ns):
    for n in ns: MODELS[n]=(lambda n=n:flatmodel(n))
fl(*range(113,121))
def add(m,part,M,j=None,P=None,sl=None,sg=1): m.inst.append(dict(part=part,M=np.array(M,float),j=j,sg=sg,P=P,parent=None,name=None,tx=None,show=None,**({'sl':sl} if sl else {})))
def FL(h): return np.array([[1,0,0,0],[0,-1,0,0],[0,0,-1,h],[0,0,0,1.]])
def m111():
    G=kin(111)['G']; ro,rf,p,L1,r2,f2,p2,L2,z0,zn,hn,zd,hd,Y=[G[q] for q in('ro','rf','p','L1','r2','f2','p2','L2','z0','zn','hn','zd','hd','Y')]; m=Model(111,'Differential screw')
    m.part('base','Base',base(-46,46,-38,50,[('y',-26,26,Y,T)],'507 · No. 111')); m.put('base',I); wall(m,hull2([(-18,122,8),(18,122,8),(-20,8,6),(20,8,6)]),Y,[(0,zn,14,hn)],(-26,26),[Pos(0,65)*RectangleRounded(10.6,38,2)])
    na=box(-20,20,-19,Y,0,hn)+box(-14,14,Y-.5,Y+T,0,hn)-threadsolid(ro,rf,p,hn+6,1,.33,-3); m.part('na','Head with fixed nut',na,note='its tab fits the back plate',tol=TOL); m.put('na',UP(0,0,zn))
    d=box(-13,13,-13,13,0,hd)+box(-5,5,12,Y+T-1,0,hd)-threadsolid(r2,f2,p2,hd+6,1,.33,z0-zd-7*p2-3); m.part('di','Small nut',d,'driven',note='its tail runs in the slot of the back plate, so it cannot turn',tol=TOL); add(m,'di',UP(0,0,0),sl=['d',0,0,1])
    s=threadsolid(ro,rf,p,L1+.5,1,0,0)+threadsolid(r2,f2,p2,L2+.5,1,0,-L2)+(soft(hexa(30,12,L1),.8)-cyl(4.1,30,L1+2.5,11,0)); H=L1+12; m.part('sc','Screw with two threads',flip(s,H),'driver',note='print it standing on its head',tol=TOL); add(m,'sc',UP(0,0,0),'b',FL(H),['z',0,0,1]); m.part('peg','Peg',cham(cyl(4,25),[],.1),'driver',note='press it into the head of the screw'); add(m,'peg',UP(0,0,0),'b',fr(FX,FY,FZ,(11,0,L1+2.8)),['z',0,0,1]); m.phis=[0,1,2.3,3.7,9,15,20,25]
    m.steps=['Press the head with the fixed nut into the back plate. Screw the thick thread down through it.','Hold the small nut under the screw, its tail in the slot of the back plate, and turn the screw until it catches; press the plate into the base.','Press the peg into the head of the screw and turn it: four turns move the screw 32 mm, the small nut only 8 mm.']; return m
def m112():
    G=kin(112)['G']; a,Ld,z0,L,zm,hn,Y,zt=[G[q] for q in('a','lead','z0','L','zm','hn','Y','zt')]; m=Model(112,'Persian drill')
    def tw(s,h0,h1): # twisted square bar between two heights; flat sides face front at zm
        n=max(2,ceil((h1-h0)/4)); return loft([Pos(0,0,h0+(h1-h0)*i/n)*Rot(0,0,(h0+(h1-h0)*i/n-zm)/Ld*360)*Rectangle(s,s) for i in range(n+1)],ruled=True)
    m.part('base','Base',base(-42,42,-38,50,[('y',-26,26,Y,T)],'507 · No. 112',peds=[(0,0,12.5,15.6)],holes=[])-cyl(HOLE/2,20,4)-rev([(0,10.4),(4.4,10.4),(10.4,16.4),(0,16.4)]),note='the drill turns in its socket'); m.put('base',I); wall(m,hull2([(-18,152,8),(18,152,8),(-20,8,6),(20,8,6)]),Y,[(0,zt,14,8)],(-26,26),[Pos(0,82)*RectangleRounded(10.6,96,2)])
    ta=box(-16,16,-12,Y,0,8)+box(-14,14,Y-.5,Y+T,0,8)-cyl(HOLE/2,20,-1); m.part('ta','Top arm',ta,note='its tab fits the back plate'); m.put('ta',UP(0,0,zt))
    s=cyl(3.95,z0-4.6,4.5)+rev([(0,10.95),(3.95,10.95),(9,16),(9,22),(0,22)])+tw(a,z0-.1,z0+L)+cyl(3.95,zt+15.4-z0-L+.1,z0+L-.1); m.part('st','Drill stock',Pos(0,0,-4.5)*s,'driven',note='print it upright with a brim, slowly'); m.put('st',UP(0,0,4.5),'b')
    b=cyl(15,4)+cyl(12,hn)+cham(cyl(15,4,hn-4),[],.1); b=rev([(0,0),(15,0),(15,3.4),(12.4,6),(12.4,hn-6),(15,hn-3.4),(15,hn),(0,hn)])+box(-5,5,10,Y+T-1,0,hn); hole=Pos(0,0,-(zm-hn/2))*tw(a+.7,zm-hn/2-1,zm+hn/2+1); m.part('bu','Button',b-hole,'driver',note='hold it by its rim; the tail runs in the slot of the back plate',tol=(.05,.3)); add(m,'bu',UP(0,0,0),sl=['z',0,0,1])
    m.part('hd','Head',rev([(0,0),(9,0),(13,3),(13,6),(10,8.6),(0,8.6)])-cyl(4.05,8.4,-1),'link',note='press it on the top of the stock'); m.put('hd',UP(0,0,zt+8.4),'b'); m.phis=[0,.4,.8,1.2,1.57,2,2.6,3.1,3.6,4.2,4.7,5.3,5.9]
    m.steps=['Stand the stock in the socket of the base and thread the button on it, tail towards the back.','Press the back plate into the base with the tail of the button in its slot. Push the top arm over the stock into the back plate and press on the head.','Hold the button and move it up and down: the stock spins one way and then the other.']; return m
MODELS[111]=m111; MODELS[112]=m112
fl(121,122,123,124,125,126,127,128,130)
def m129():
    G=kin(129)['G']; R1,R2,zs,xL,xR,b1,b2,rs=[G[q] for q in('R1','R2','zs','xL','xR','b1','b2','rs')]; m=Model(129,'Chinese windlass'); m.part('base','Base',base(xL-20,xR+T+20,-42,42,[('x',-26,26,x,T) for x in(xL,xR)],'507 · No. 129')); m.put('base',I)
    m.part('sd','Side plate',plate(hull2([(0,zs,14),(-20,8,6),(20,8,6)]),T,[(0,zs,HOLE)],tongue=(-26,26),cut=[Pos(0,80)*RectangleRounded(18,90,8)]),note='two alike'); m.put('sd',RIGHT(xL,0,0)); m.put('sd',RIGHT(xR,0,0)); hz(m,G,zs,xL,xR,'w',26)
    a=b1[0]-2.5; L=b2[1]+2.5-a; q=lambda x:x-a; d=rev([(0,0),(R1+5,0),(R1+5,2.5),(R1,2.5),(R1,q(-3.5)-5),(R1+5,q(-3.5)),(R1+5,q(-.5)),(R2,q(-.5)),(R2,q(b2[1])-5),(R2+5,q(b2[1])),(R2+5,L),(0,L)])-bore('d',L)
    for x,r in((b1[0]+4,R1),(b2[1]-9,R2)): d-=Pos(0,0,q(x))*(Rot(0,90,0)*cyl(1.7,40,4.5))
    m.part('dr','Barrel in two sizes',d,'driver',note='print it standing on its large end; the small holes take the ends of the rope'); m.put('dr',RIGHT(a,0,zs),'w'); m.put('cap',RIGHT(b2[1]+2.9,0,zs),'w'); m.put('cap',LEFT(a-.4,0,zs),'w',-1)
    ca,cb=cheeks(0,30); S=['x',1,0,0,'z',0,0,1]; m.part('pu','Pulley',sheave(rs,'pin'),'driven'); m.part('ca','Block, back cheek with pins',ca,'small'); m.part('cb','Block, front cheek',cb,'small',note='presses onto the pins; a drop of glue holds it'); m.part('ld','Load',loadbody(26,15,9),'driven',note='hangs on the lower pin; fit it before the front cheek')
    add(m,'ca',FRONT(0,7,0),sl=S); add(m,'cb',FRONT(0,-4.5,0),sl=S); add(m,'pu',FRONT(0,4,0),'s',sl=S); add(m,'ld',UP(0,0,-30-9-15),sl=S)
    m.hw=[f"About 750 mm of 3 mm cord."]; m.phis=[0,1.1,2.4,4,6,8,10,12.5,15,17.5]
    m.steps=['Build the block: pulley on the middle pin of the back cheek, load on the lower pin, then press on the front cheek.','Slide the barrel on its shaft with a collar at each end, set the shaft in both side plates and press the plates into the base. Add crank and collars.','Knot the cord in the hole of the large barrel and wind on a turn and a half, coming off at the front. Lead it under the pulley and up to the small barrel, wind on four turns and a half from the back, and knot it.','Turn the crank: the rope winds on to the large barrel and off the small one, and the load rises 22 mm a turn.']; return m
MODELS[129]=m129
fl(131,133,134,135,137,138,139,140)
def m132():
    G=kin(132)['G']; Lb,r,zt,za,R,Y,tp=[G[q] for q in('Lb','r','zt','za','R','Y','tp')]; m=Model(132,'Press with slanted bars'); zmin=zt-Lb+2-tp # foot of the platen at its lowest
    m.part('base','Base with bed',base(-54,54,-40,54,[('y',-46,46,Y,T)],'507 · No. 132')+soft(cyl(24,zmin-1.5-5,5),.6)); m.put('base',I); wall(m,hull2([(-38,za+12,8),(38,za+12,8),(-40,8,6),(40,8,6)]),Y,[(-30,za,8,8),(30,za,8,8)],(-46,46),[Pos(0,(zmin+zt+4)/2-6)*RectangleRounded(12.6,zt-zmin+4,2)])
    ta=box(-46,46,-14,Y,0,8)+box(-38,-22,Y-.5,Y+T,0,8)+box(22,38,Y-.5,Y+T,0,8)-cyl(HOLE/2,20,-1)
    for s in(-1,1): ta-=box(s*37-2,s*37+2,-5.2,5.2,-1,20); ta+=Pos(s*37,0,5.5)*(Rot(90,0,0)*Cylinder(1.3,11))
    m.part('ta','Top arm',ta,note='its tabs fit the back plate; the springs hook on the two small bars'); m.put('ta',UP(0,0,za)); so=lambda z,s=1:[Pos(t*r,0,z)*Sphere(4.75)+cyl(5.9,5,z+.8,t*r,0) for t in(1,-1)]
    hd=za-.4-(zt-2); td=soft(cyl(R,hd),.6)-hexa(12.3,hd-3,3); td=flip(td,hd); 
    for q in so(hd-2): td-=q
    td=td-Pos(0,0,-1)*hexa(12.3,hd-2); m.part('td','Top disk',td,'driver',note='sockets up when printed; they face down in the press'); add(m,'td',UP(0,0,zt-2),'a',FL(hd))
    s=hexa(12,hd-3.4)+cyl(3.95,.4+8+.5+8+7.5,hd-3.41); s-=box(-9,9,-9,-3.2,hd-3.4+9,99); m.part('sf','Shaft of the top disk',s,'steel',note='glue its six-sided foot in the top disk'); add(m,'sf',UP(0,0,zt-2+3),'a')
    lv=Rot(0,0,degrees(-1.9))*(extrude(hull2([(0,0,9),(60,0,5.5)]),8)+cyl(5,22,0,60,0))-dbore(12,-1); m.part('lv','Lever',lv,'driver'); add(m,'lv',UP(0,0,za+8.5),'a'); std_small(m); add(m,'cap',UP(0,0,za+16.7),'a')
    pl=cyl(R,tp)+box(-43,43,-6,6,0,tp)+box(-6,6,15,Y+T-1,0,tp)
    for q in so(tp-2): pl-=q
    for t in(-1,1): pl-=box(t*37-2.4,t*37+2.4,-9,9,3,20); pl+=Pos(t*37,0,tp-6)*(Rot(0,0,0)*box(-2.4,2.4,-1.6,1.6,-3,1.2)) if False else box(t*37-2.5,t*37+2.5,-1.4,1.4,2.9,7.6)-box(t*37-2.6,t*37+2.6,-3,3,2.9,4.4)
    m.part('pl','Lower disk',pl,'driven',note='its tail runs in the slot of the back plate; the springs hook on the small bars'); add(m,'pl',UP(0,0,2-tp),sl=['p',0,0,1])
    b=(Pos(0,0,0)*(Rot(0,90,0)*Cylinder(3,Lb))+Pos(-Lb/2,0,0)*Sphere(4.4)+Pos(Lb/2,0,0)*Sphere(4.4))&box(-99,99,-9,9,-2.5,9); b=Pos(0,0,2.5)*b; m.part('br','Slanted bar',b,'link',note='two alike, 5 walls; round ends rest in the sockets')
    m.inst.append(dict(part='cap',M=np.array(UP(0,0,0),float),j='h',sg=1,P=None,parent=None,name='H',tx=None,show={'never':1},sl=['zm',0,0,1])); P=fr((0,1,0),(0,0,1),(1,0,0),(-2.5,0,0))
    P=np.array([[0,1,0,0],[1,0,0,0],[0,0,-1,2.5],[0,0,0,1.]]) # bar along x, printed on its flat -> bar along the upright axis of the joint
    for t in(1,-1): m.inst.append(dict(part='br',M=np.array(fr((0,t,0),FZ,(t,0,0),(0,0,0)),float),j='t',sg=-1,P=P,parent='H',name=None,tx=None,show=None,sl=['ro',t,0,0]))
    m.hw=['Two extension springs, 6 mm across, about 40 mm long, not too strong.']; m.phis=[0,.5,1,1.5,2,2.6,3.14,4,5]
    m.steps=['Glue the shaft in the top disk, pass it up through the top arm, and press on the lever and a collar.','Put the lower disk on the bed with its tail in the slot of the back plate, and press the plate into the base.','Press the top arm into the back plate, stand the two slanted bars in the sockets between the disks, and hook in the two springs, which hold everything together.','Swing the lever: the bars stand up and force the lower disk down on the bed.']; return m
def m136():
    k=kin(136); G=k['G']; zs,R,ri,ro,N,h,x0,wb,xR,xM,xL,rt=[G[q] for q in('zs','R','ri','ro','N','h','x0','wb','xR','xM','xL','rt')]; m=Model(136,'Toothed cam-wheel'); zr=zs+R; m.part('base','Base',base(xL-20,xR+T+20,-40,40,[('x',-24,24,x,T) for x in(xL,xM,xR)],'507 · No. 136')); m.put('base',I); o=hull2([(0,zr,13),(-18,8,6),(18,8,6)])
    sd=plate(o,T,[(0,zs,HOLE),(0,zr,HOLE)],tongue=(-24,24)); m.part('sd','Standard',sd,note='three alike'); 
    for x in(xL,xM,xR): m.put('sd',RIGHT(x,0,0))
    hz(m,G,zs,xL,xR,'w',22); n=N*24; f=jsf(136,[2*pi*i/n for i in range(n+1)]); P=lambda r,a,z:(r*cos(a),r*sin(a),z); w=cyl(ro,wb)
    def ring(i0,i1): return loft([make_face(Polyline(P(ri,2*pi*i/n,wb-.5),P(ro,2*pi*i/n,wb-.5),P(ro,2*pi*i/n,wb+max(f[i],.02)),P(ri,2*pi*i/n,wb+max(f[i],.02)),close=True)) for i in range(i0,i1+1)],ruled=True)
    for t in range(3): w+=ring(t*n//3,(t+1)*n//3)
    m.part('cw','Cam-wheel',w-bore('d',99),'driver',note='print it teeth up; cut your own rim to get another motion',tol=(.05,.3)); m.put('cw',LEFT(x0,0,zs),'w',-1); m.put('cap',RIGHT(x0+.3,0,zs),'w'); m.put('cap',LEFT(x0-wb-.3,0,zs),'w',-1)
    L=76; r=rev([(0,0),(3.95,0),(3.95,L-46),(3.95,L-46),(8.6,L-46),(8.6,L-41),(3.95,L-36.3),(3.95,L-4),(rt,L-rt),(rt*.7,L-rt*.3),(0,L)]) if False else (rev([(0,0),(3.95,0),(3.95,L-7),(rt,L-rt),(0,L-rt)])+Pos(0,0,L-rt)*Sphere(rt)+cyl(8.6,5,L-46))
    r=r&box(-9,9,-3.4,9,-1,200); r=Pos(0,0,3.4)*(Rot(90,0,0)*r); m.part('rd','Rod with ledge',r,'driven',note='print it lying on its flat; the ledge carries the spring'); Pm=np.linalg.inv(np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,3.4],[0,0,0,1.]])); add(m,'rd',RIGHT(-76,0,zr),None,Pm,['x',1,0,0])
    m.hw=['One compression spring, 13 mm across, about 30 mm long, wire about 1 mm, solid length under 10 mm.']; m.phis=[0,.2,.5,.8,1,1.2,1.4,1.7,2.2,3,4]
    m.steps=['Press the left and the middle standard into the base. Pass the rod through both, with the spring between the left standard and the ledge of the rod.','Slide the cam-wheel on its shaft, teeth towards the rod, with a collar on each side; set the shaft in the standards and press in the right one.','Add crank and collars and turn: every tooth pushes the rod back, and the spring sends it forward again.']; return m
MODELS[132]=m132; MODELS[136]=m136
fl(141,142,144,145,146,148,149,150)
def m143():
    G=kin(143)['G']; Z,mo,R,rw,Lw,w,zo,zw,xL,xR,rp,L,XA,ZA=[G[q] for q in('Z','m','R','rw','len','w','zo','zw','xL','xR','rp','L','XA','ZA')]; m=Model(143,'Worm that slides on its shaft'); yb=17
    b=base(xL-18,xR+T+16,-52,46,[('x',-16,16,xR,T),('x',-16,16,xL,T),('y',XA-9,XA+9,-36,T)],'507 · No. 143')+box(-58,44,2.3,6.6,5,14)+box(-58,44,24,28.4,5,14); m.part('base','Base with slideway',b); m.put('base',I)
    o=hull2([(0,zw,13),(-10,8,6),(10,8,6)]); m.part('sd','End plate',plate(o,T,[(0,zw,HOLE)],tongue=(-16,16)),note='two alike'); m.put('sd',RIGHT(xL,0,0)); m.put('sd',RIGHT(xR,0,0)); hz(m,G,zw,xL,xR,'w',24)
    hel,sec,p,rf_,ro=wormhalves(rw,mo,Lw); th=sweep(sec,path=hel,is_frenet=True); th=Rot(0,0,360*((.75-Lw/2/p)%1))*th; wm=(th+cyl(rf_,Lw+2*p,-p))&cyl(ro+1,Lw); wm=wm-dbore(300,-20,4.25,3.5)
    m.part('wa','Worm, first half',Rot(90,0,0)*(wm&box(-40,40,0,40,-1,99)),'driver',note='glue the halves together on the shaft with a little oil, so that the worm still slides'); m.part('wb','Worm, second half',Rot(-90,0,0)*(wm&box(-40,40,-40,0,-1,99)),'driver'); S=['x',1,0,0]
    A=RIGHT(-Lw/2,0,zw); add(m,'wa',A,'w',np.linalg.inv(np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,0],[0,0,0,1.]])),S); add(m,'wb',A,'w',np.linalg.inv(np.array([[1,0,0,0],[0,0,1,0],[0,-1,0,0],[0,0,0,1.]])),S)
    sb=box(-27,27,7,23.6,0,16); sb=cham(sb,sb.edges().filter_by(Axis.Z),1.5)-box(-15.15,15.15,8.85,17.15,2,30); m.part('sb','Slide',sb,'link',note='runs between the two rails'); add(m,'sb',UP(0,0,6.3),sl=S); yk=9 # the bracket's front face
    br=plate(hull2([(0,zo-6,14),(-9,8,6),(9,8,6)])+Pos(0,zo+8)*Rectangle(49,24)+Pos(-21,(zo+zw)/2+5)*Rectangle(7,zw-zo+8)+Pos(21,(zo+zw)/2+5)*Rectangle(7,zw-zo+8),T,[(0,zo-6.3,8.3)],[(0,zo-6.3,7,3.4)],[],[],(-15,15))
    for t in(-1,1): br+=box(t*21-3.5,t*21+3.5,zw-6.3-9,zw-6.3+9,T-.5,T+9+8.5); br-=Pos(0,zw-6.3,T+9)*(Rot(0,90,0)*Cylinder(4.5,80))
    m.part('brk','Bracket with two fingers',br,'link',note='press it into the slide; its fingers hold the worm between them'); add(m,'brk',FRONT(0,9+T,6.3),sl=S)
    a=wormwheel(dict(Z=Z,m=mo,R=R,rw=rw,w=w),90+180/Z); rfw=R-1.25*mo; a+=cyl(rfw-1,w); a+=cyl(3.95,w+13.6,0,rp,0); a+=cyl(7.5,w+.4); a-=bore('round',60); a-=cyl(7.8,60,w-4.2); m.part('wh','Worm wheel with crank pin',a,'driven',note='bolted on from the front',tol=(.06,.4)); add(m,'wh',FRONT(0,w/2,zo),'g',sl=S)
    La=round(9+T+w/2-.2+.2+7.7,1); m.part('ax','Bolt axle',axle(La),'steel',note=BOLTN); add(m,'ax',fr(FX,-FZ,FY,(0,-w/2+.2,zo)),sl=S); add(m,'cap',fr(FX,-FZ,FY,(0,9+T+.2,zo)),sl=S)
    rd=extrude(hull2([(0,0,8),(L,0,8)]),5.6)-cyl(HOLE/2,20,-1)-cyl(HOLE/2,20,-1,L,0); m.part('rd','Rod',rd,'link'); Q=['px',1,0,0,'pz',0,0,1]; add(m,'rd',FRONT(0,-w/2-.5,0),'r',sl=Q); add(m,'cap',FRONT(0,-w/2-.5-5.8,0),'r',sl=Q)
    ps=plate(hull2([(0,ZA,8),(-3,8,6),(3,8,6)]),T,tongue=(-9,9))+cyl(6.5,T+16.2,0,0,ZA)+cyl(3.95,T+30,0,0,ZA); m.part('ps','Fixed standard',ps,note='its pin points to the back and holds the end of the rod'); m.put('ps',fr(-FX,FZ,FY,(XA,-36,0))); m.put('cap',fr(-FX,FZ,FY,(XA,-w/2-.3,ZA)))
    m.pins={'wh','ps'}; m.phis=[0,1,3,5,8,11,14,17,20,23]; m.steps=['Glue the two halves of the worm round the shaft so that the worm turns with the shaft but slides along it.','Bolt the worm wheel to the bracket, press the bracket into the slide, and lay the slide between the rails of the base.','Pass the shaft through both fingers of the bracket, the worm between them in gear with the wheel, and through both end plates; press the plates into the base.','Put the rod on the crank pin of the wheel and its other end on the pin of the fixed standard. Add collars and crank, and turn.']; return m
def m147():
    k=kin(147); G=k['G']; h,ri,ro,z1,z0,rr,F=[G[q] for q in('h','ri','ro','z1','z0','rr','F')]; m=Model(147,'Governor with fans'); Y=62
    m.part('base','Base',base(-64,108,-62,78,[('y',-26,26,Y,T),('y',66,86,-6,T)],'507 · No. 147',peds=[(0,0,11,17.6)],holes=[(0,0,8.3)])); m.put('base',I); wall(m,hull2([(-14,162,8),(14,162,8),(-20,8,6),(20,8,6)]),Y,[(0,160,10,8)],(-26,26),[Pos(0,86)*RectangleRounded(22,110,8)])
    ta=box(-12,12,-10,Y,0,8)+box(-10,10,Y-.5,Y+T,0,8)-cyl(HOLE/2,20,-1); m.part('ta','Top arm',ta,note='its tab fits the back plate'); m.put('ta',UP(0,0,160)); n=144; f=[jsf(147,[2*pi*(i+e)/n for i in range(n)]) for e in(1e-4,1-1e-4)]; P=lambda r,a,z:(r*cos(a),r*sin(a),z)
    w=cyl(27,z1-18)+cyl(5,22,0,0,-21.5) if False else cyl(27,z1-18); s=make_face
    def ring(i0,i1,hf): return loft([s(Polyline(P(ri,2*pi*i/n,z1-18.5),P(ro,2*pi*i/n,z1-18.5),P(ro,2*pi*i/n,z1-18+hf(i)),P(ri,2*pi*i/n,z1-18+hf(i)),close=True)) for i in range(i0,i1+1)],ruled=True)
    ia=int(round(G['am']/(2*pi)*n)); iw=ia+4
    for t in(0,n//2): w+=ring(t,t+ia,lambda i:z0+h*(i-t)/ia); w+=ring(t+ia,t+iw,lambda i:z0+h+7); w+=ring(t+iw,t+n//2,lambda i:z0)
    m.part('hw','Handwheel with inclined planes',w-bore('d',60),'driver',note='turn it by its rim',tol=(.05,.3)); m.put('hw',UP(0,0,18),'s'); m.part('sa','Shaft',shaft(160+8.4+8+7.6-6.2),'steel',note=ROD); m.put('sa',UP(0,0,6.4),'s',P=SHAFT_P); std_small(m); m.put('cap',UP(0,0,168.5),'s')
    q=rev([(0,-8),(10,-8),(10,24),(17,31),(18,38),(14,46),(12.9,51),(12.9,52.3),(8.4,52.3),(8.4,59.8),(12.9,64.3),(12.9,66),(0,66)])-cyl(4.5,120,-20)-Pos(0,0,0)*(Rot(0,90,0)*Cylinder(3.1,60)); m.part('ch','Cross-head',Pos(0,0,8)*q,'link',note='heavy: print it solid; it must slide freely on the shaft'); S=['z',0,0,1]; add(m,'ch',UP(0,0,-8),'c',sl=S)
    arm=(Rot(0,90,0)*Cylinder(2.95,34.5+58.0-8.6*0-8.4+8.4))if False else None; La=53; rod=(Pos(La/2,0,0)*(Rot(0,90,0)*Cylinder(2.95,La)))&box(-99,99,-9,9,-2.4,9); m.part('am','Fan arm',Pos(0,0,2.4)*rod,'steel',note='two alike; glue them into the cross-head, 5 mm deep'); 
    m.part('ro','Roller',cyl(rr,8)-cyl(3.2,20,-1),'small',note='two alike'); fan=box(33,59,-22,22,0,3)+box(33,50,-5,5,0,6.2)-Pos(0,0,3.1)*(Rot(0,90,0)*Cylinder(3.05,200)) ; m.part('fn','Fan',Pos(-46,0,0)*fan,'driven',note='two alike; the bigger they are, the sooner the air holds them back')
    for t in(1,-1):
        A=np.array(fr((t,0,0),(0,t,0),FZ,(0,0,0)),float); add(m,'am',A,'c',np.array([[1,0,0,5.0],[0,1,0,0],[0,0,1,-2.4],[0,0,0,1.]]),S); add(m,'ro',A,'c',fr(FY,FZ,FX,(13.6,0,0)),S); add(m,'fn',A,'c',fr(FX,FZ,-FY,(46,3.1,0)),S)
    ps=plate(hull2([(76,F[2],9),(72,8,5),(80,8,5)]),T,[(76,F[2],8.3)],[],[],[(76,F[2])],(66,86)); m.part('ps','Fulcrum standard',ps); m.put('ps',FRONT(0,-6+T,0)); m.part('ax','Axle',axle(T+.3+6+.2+7.6),'steel',note=BOLTN); m.put('ax',FRONT(76,-6+T,F[2])); m.put('cap',FRONT(76,-6-6.6,F[2]))
    lv=extrude(hull2([(0,0,8),(-44,2,6)]),6)+extrude(hull2([(0,0,8),(24,0,7)]),6)-cyl(HOLE/2,20,-1)-cyl(2.1,20,-1,-44,3)+cyl(3.88,18.6,0,24,0); m.part('lv','Valve lever',lv,'link',note='pin up')
    fk=box(-14,24,-14,14,0,3.4)-box(-20,0,-9.2,9.2,-1,9)-cyl(9.2,9,-1)+box(18,38,-6.1,-1,0,10)-Pos(32,-3,5)*(Rot(90,0,0)*Cylinder(2.1,20)); m.part('fk','Fork',fk,'link',note='screwed behind the end of the lever; it embraces the neck of the cross-head')
    m.inst.append(dict(part='fk',M=np.array(FRONT(76,-6-.3,F[2]),float),j='b',sg=1,P=fr(FX,-FZ,FY,(-76,-1.7,-6.3)),parent=None,name=None,tx=None,show=None))
    m.inst.append(dict(part='lv',M=np.array(FRONT(76,-6-.3,F[2]),float),j='b',sg=1,P=None,parent=None,name=None,tx=None,show=None)); m.part('vr','Valve rod',extrude(hull2([(0,0,8),(0,-6,5)]),5.6)+box(-5,5,-46,-4,0,5.6)-cyl(HOLE/2,20,-1),'driven'); add(m,'vr',FRONT(100,-6-.3-6.3,0),sl=['v',0,0,1]); add(m,'cap',FRONT(100,-6-.3-6.3-5.8,0),sl=['v',0,0,1])
    m.pins={'lv'}; m.phis=[0,4,8,12,16,19.6,24,30]; m.hw=['One M4 screw, 12 to 16 mm long, with a nut, to join fork and lever (or glue).','A few coins or lead shot in place of a solid cross-head make it heavier and the governor steadier.']
    m.steps=['Press the back plate and the fulcrum standard into the base. Stand the shaft with the handwheel in the socket of the base.','Glue one fan arm into the cross-head, slip a roller on it, and the same on the other side; glue a fan on each end. Slide the cross-head on the shaft, rollers on the inclined planes.','Pass the shaft through the top arm, press the arm into the back plate, and add a collar on top.','Screw the fork to the lever, lay it round the neck of the cross-head and the lever on its axle, add the valve rod and the collars.','Spin the handwheel by its rim: the air holds the fans back, and the cross-head climbs. Hold a fan lightly to see it climb at low speed.']; return m
MODELS[143]=m143; MODELS[147]=m147
