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
