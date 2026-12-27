from models_191 import *
from models_011 import wormhalves
fl(201,203,205,206,209,210)
SH3=lambda n:json.loads(re.search(r'Object\.assign\(SHAPES,(\{.*\})\);',open(HERE+'/../../src/sims_dy_shapes3.js').read(),re.S).group(1))[str(n)]
def halves(m,ids,wm,names): # worm split through its axis; wm stands on Z from 0
    for id,s,nm in zip(ids,(1,-1),names): m.part(id,nm,Rot(90*s,0,0)*(wm&box(-60,60,*((0,60) if s>0 else (-60,0)),-1,199)),'driver',note='print both halves flat side down and glue them round the shaft')
def wormaxis(m,xi,zw,ids,Lw,xc,crank=22,sg=1,W=None): # shaft along X with bearings, collars, crank; worms with their middles at xc
    o=hull2([(0,zw,9.3),(-4.3,8,5),(4.3,8,5)]); m.part('sr','Worm bearing',plate(o,T,[(0,zw,HOLE)],tongue=(-9.3,9.3)),note='two alike'); m.put('sr',RIGHT(xi,0,0)); m.put('sr',LEFT(-xi,0,0)); a=-xi-T-9; m.part('sa','Worm shaft',shaft(xi+T+19-a),'steel',note='or 8 mm rod with a flat filed on it'); m.put('sa',RIGHT(a,0,zw),'w',sg,P=SHAFT_P)
    lay=lambda s:np.linalg.inv(np.array([[1,0,0,0],[0,0,-s,0],[0,s,0,0],[0,0,0,1.]]))
    for (ia,ib),x in zip(ids,xc):
        Mw=W(x) if W else RIGHT(x-Lw/2,0,zw); m.put(ia,Mw,'w',P=lay(1)); m.put(ib,Mw,'w',P=lay(-1)); m.put('cap',RIGHT(x+Lw/2+.4,0,zw),'w',sg); m.put('cap',LEFT(x-Lw/2-.4,0,zw),'w',-sg)
    crk(m,lambda q:RIGHT(xi+T+.4+q,0,zw),'w',crank,sg); m.put('cap',LEFT(-xi-T-.4,0,zw),'w',-sg)
def wwheel(W,q,mirror=False):
    a=wormwheel(W,degrees(-pi/2+pi/W['Z']))
    if mirror: a=a.mirror(Plane.YZ)
    for p in q['pr'][1:]:
        s=solid([dict(p,neg=False)]); a=a-s if p.get('neg') else a+s
    return a
def m202():
    G=kin(202)['G']; Z,mo,R,rw,L,zw=[G[q] for q in('Z','m','R','rw','len','zw')]; Dc=R+rw
    def post(m,F):
        t20=tan(radians(20)); hw=lambda r:(pi*mo/4-.44+(r-R)*t20)/r; rc,rr=R-mo+.12,R+1.2*mo; n=40; tot=round(n*(L/(pi*mo)+3.2)); fs=[]
        for i in range(tot+1):
            th=2*pi*(i-tot/2)/n; psi=-th/Z; c=[]
            for r,s in((rc,-1),(rc,1),(rr+.7,1),(rr+.7,-1)): a=psi+s*hw(r); c.append((r*sin(a),Dc-r*cos(a)))
            fs.append(make_face(Polyline(*[(-rad*sin(th),rad*cos(th),x) for x,rad in c],close=True)))
        th_=loft(fs,ruled=True); core=rev([(0,-L/2-9)]+[(Dc-sqrt(rr*rr-x*x),x) for x in [(-L/2-9)+(L+18)*k/48 for k in range(49)]]+[(0,L/2+9)]); wm=(core+th_)&box(-40,40,-40,40,-L/2,L/2)
        # frame: axis on local z = +X, local x -> Y, local y -> Z as in RIGHT
        wm=Pos(0,0,L/2)*(wm-Pos(0,0,-50)*bore('d',100)); halves(m,('wa','wb'),wm,('Worm, first half','Worm, second half')); wormaxis(m,36,zw,[('wa','wb')],L,[0])
    return flatmodel(202,make={'wh202':lambda F,q:wwheel(F['worm'],q)},post=post,xs=[('x',-9.3,9.3,36,T),('x',-9.3,9.3,-36-T,T)])
def m207():
    G=kin(207)['G']; mo,rw,L,zw=G['m'],G['rw'],G['len'],G['zw']
    def post(m,F):
        hel,sec,p,rf_,ro=wormhalves(rw,mo,L); th=Rot(0,0,360*((.75-L/2/p)%1))*sweep(sec,path=hel,is_frenet=True); wm=(th+cyl(rf_,L+2*p,-p))&cyl(ro+1,L); w2=Pos(0,0,L)*wm.mirror(Plane.XY); halves(m,('wa','wb'),wm-Rot(0,0,180)*bore('d',300),('Right-handed worm, first half','Right-handed worm, second half')); halves(m,('wc','wd'),w2-Rot(0,0,180)*bore('d',300),('Left-handed worm, first half','Left-handed worm, second half'))
        A4=lambda q:np.vstack([np.array(q,float)[:3],[0,0,0,1]]) if np.array(q).shape[0]==3 else np.array(q,float)
        M=lambda x:UP(x,0,zw)@R180@RIGHT(-L/2,0,0); Fz=np.diag([1.,1,-1,1]); Fz[2,3]=L; Mx=np.diag([-1.,1,1,1]); wormaxis(m,74,zw,[('wc','wd'),('wa','wb')],L,[-G['x'],G['x']],sg=-1,W=lambda x:M(x) if x>0 else Mx@M(-x)@np.linalg.inv(Fz))
    return flatmodel(207,make={'wr':lambda F,q:wwheel(F['worm'],q),'wl':lambda F,q:wwheel(F['worm'],q,True)},post=post,xs=[('x',-9.3,9.3,74,T),('x',-9.3,9.3,-74-T,T)])
def m208():
    G=kin(208)['G']; z=G['O'][1]; y=Y0-G['da']
    def post(m,F):
        o=hull2([(0,z,12),(-8,8,5),(8,8,5)]); m.part('sr','Bearing plate',plate(o,T,[(0,z,HOLE)],tongue=(-13,13)),note='two alike'); m.put('sr',RIGHT(58,y,0)); m.put('sr',RIGHT(-66,y,0)); m.part('sa','Level shaft',shaft(160),'steel',note=ROD); m.put('sa',RIGHT(-76,y,z),'p',P=SHAFT_P); S=['x',1,0,0]
        m.part('pn','Slotted pinion, 8 slots',extrude(poly(SH3(208)['p']),6)-bore('d',30),'driven',note='slides on the shaft between two tight collars'); addp(m,'pn',RIGHT(-3,y,z),'p',1,None,S); addp(m,'cap',RIGHT(3.2,y,z),'p',1,None,S); addp(m,'cap',LEFT(-3.2,y,z),'p',-1,None,S); m.part('ptr','Pointer',ptr_d(),'driven'); m.put('ptr',RIGHT(70,y,z),'p'); m.put('cap',RIGHT(66.4-.2,y,z),'p') if False else None; m.put('cap',LEFT(-66.4,y,z),'p',-1)
    return flatmodel(208,post=post,xs=[('x',y-13,y+13,58,T),('x',y-13,y+13,-66,T)])
def m204():
    G=kin(204)['G']; a,b,H,z0=G['a'],G['b'],G['H'],G['z0']; m=Model(204,'Rolling contact on oblique shafts'); std_small(m); B=base(-66,66,-50,50,[],'507 · No. 204')
    for s in(1,-1):
        for x in(42,-50): B=B+Rot(0,0,degrees(s*b))*(box(x-4.2,x+T+4.2,-18,18,5,16)); 
    for s in(1,-1):
        for x in(42,-50): B=B-Rot(0,0,degrees(s*b))*box(x-.1,x+T+.1,-13.8,13.8,2,40)
    m.part('base','Base',B,note='the bearing plates press into the four slots'); m.put('base',I); r=lambda q:sqrt(a*a+q*q*tan(b)**2)-.05; ro=rev([(0,0)]+[(r(-H+2*H*k/40),2*H*k/40) for k in range(41)]+[(0,2*H)])-bore('d',99); m.part('ra','Driving roller',ro,'driver',note='stretch a piece of rubber glove over it for a better grip'); m.part('rb','Driven roller',ro,'driven')
    for s,z,j,sg,id in((1,z0,'a',1,'ra'),(-1,z0+2*a,'b',1,'rb')):
        K=np.array(rotz(s*b),float); k='pl' if s>0 else 'pu'; m.part(k,'Low bearing plate' if s>0 else 'High bearing plate',plate(hull2([(0,z,12),(-7,8,5),(7,8,5)]),T,[(0,z,HOLE)],tongue=(-13.7,13.7)),note='two alike'); m.put(k,K@RIGHT(42,0,0)); m.put(k,K@RIGHT(-50,0,0)); m.put(id,K@RIGHT(-H,0,z),j,sg); L=136 if s>0 else 118; m.part('s'+id,'Shaft',shaft(L),'steel',note=ROD); m.put('s'+id,K@RIGHT(-59,0,z),j,sg,P=SHAFT_P); m.put('cap',K@LEFT(-50.4,0,z),j,-sg)
        if s>0: crk(m,lambda q:K@RIGHT(50.4+q,0,z),j,18,sg)
        else: m.put('cap',K@RIGHT(50.4,0,z),j,sg)
    m.steps=['Press the four bearing plates into the base, the low pair along one slanting line, the high pair along the other.' ,'Before the second plate of each pair goes in, pass the shaft through its roller and set it in the first plate. Add the collars.','Lay the driven roller on the driving one: they must touch all along one straight line.','Turn the crank: the upper roller is carried round by rolling contact. A wrap of thin rubber on one roller helps.']; m.phis=[0,1,2,3,4,5]; return m
MODELS.update({202:m202,204:m204,207:m207,208:m208})
