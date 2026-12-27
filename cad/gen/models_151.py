from models_111 import *
fl(*range(152,161))
def m151():
    G=kin(151)['G']; zs,Z,mo,R,rw,Lw,w,ro,rf,p,x0,xe,hn=[G[q] for q in('zs','Z','m','R','rw','len','w','ro','rf','p','x0','xe','hn')]; zw=zs+R+rw; Yf=28; m=Model(151,'Worm and two-handed screw')
    b=base(-106,106,-52,52,[('x',-16,16,xe,T),('x',-16,16,-xe-T,T),('y',-24,24,Yf,T),('y',-24,24,-Yf-T,T)],'507 · No. 151')
    for s in(-1,1): b+=box(-72,72,min(s*5.4,s*10),max(s*5.4,s*10),5,15)
    m.part('base','Base with groove',b); m.put('base',I); m.part('sd','End plate',plate(hull2([(0,zs,13),(-10,8,6),(10,8,6)]),T,[(0,zs,HOLE)],tongue=(-16,16)),note='two alike'); m.put('sd',RIGHT(xe,0,0)); m.put('sd',RIGHT(-xe-T,0,0))
    m.part('fr','Bearing plate of the worm',plate(hull2([(0,zw,13),(-18,8,6),(18,8,6)]),T,[(0,zw,HOLE)],tongue=(-24,24)),note='two alike'); m.put('fr',FRONT(0,Yf+T,0)); m.put('fr',FRONT(0,-Yf,0))
    a=wormwheel(dict(Z=Z,m=mo,R=R,rw=rw,w=w),90+180/Z)-hexa(10.3,60,-9); m.part('wh','Worm wheel',a,'driven',note='glued between the two screws',tol=(.06,.4)); m.put('wh',RIGHT(-w/2,0,zs),'g')
    for k,s,nm in(('sa',-1,'Right-hand screw'),('sb',1,'Left-hand screw')):
        L=xe-.4; t=threadsolid(ro,rf,p,L-5.4,-s,0,5.4 if s>0 else -L); q=(hexa(10,5.0,0.1) if s>0 else hexa(10,5.0,-5.1))
        t=t+(cyl(rf,.8,5) if s>0 else cyl(rf,.8,-5.8))+q+(cyl(3.95,T+1.4,L-.1) if s>0 else cyl(3.95,T+1.4,-L-T-1.3))
        P=np.array([[1,0,0,0],[0,1,0,0],[0,0,1,.1],[0,0,0,1.]]) if s>0 else FL(-.1); m.part(k,nm,(Pos(0,0,-.1)*t) if s>0 else Rot(180,0,0)*Pos(0,0,.1)*t,'driver',note='print it standing on its six-sided end, with a brim',tol=TOL)
        m.inst.append(dict(part=k,M=np.array(RIGHT(0,0,zs),float),j='g',sg=1,P=P,parent=None,name=None,tx=None,show=None))
        n=box(-16,16,-16,16,0,hn)+box(-5,5,-(zs-7.2),-15,0,hn)-threadsolid(ro,rf,p,hn+6,-s,.33,-hn/2-3+hn/2-hn/2+0) if False else box(-16,16,-16,16,-hn/2,hn/2)+box(-5,5,-(zs-7.2),-15,-hn/2,hn/2)-threadsolid(ro,rf,p,hn+8,-s,.33,-hn/2-4)
        m.part('na' if s<0 else 'nb','Nut for the '+nm.lower(),Pos(0,0,hn/2)*n,'driven',note='its foot slides in the groove of the base',tol=TOL)
        m.inst.append(dict(part='na' if s<0 else 'nb',M=np.array(RIGHT(-hn/2,0,zs),float),j=None,sg=1,P=None,parent=None,name=None,tx=None,show=None,sl=['x' if s>0 else 'y',1,0,0]))
    hel,sec,pp,rf_,ro_=wormhalves(rw,mo,Lw); th=sweep(sec,path=hel,is_frenet=True); th=Rot(0,0,360*((.75-Lw/2/pp)%1))*th; wm=(th+cyl(rf_,Lw+2*pp,-pp))&cyl(ro_+1,Lw); wm=wm-dbore(300,-20)
    m.part('wa','Worm, first half',Rot(90,0,0)*(wm&box(-40,40,0,40,-1,99)),'driver',note='glue the two halves on the shaft'); m.part('wb','Worm, second half',Rot(-90,0,0)*(wm&box(-40,40,-40,0,-1,99)),'driver')
    A=fr(-FX,FZ,FY,(0,-Lw/2,zw)); m.put('wa',A,'w',P=np.linalg.inv(np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,0],[0,0,0,1.]]))); m.put('wb',A,'w',P=np.linalg.inv(np.array([[1,0,0,0],[0,0,1,0],[0,-1,0,0],[0,0,0,1.]])))
    ya=-Yf-T-15.6; Ls=Yf+T+7.8-ya; m.part('ws','Worm shaft',shaft(Ls),'steel',note=ROD); m.put('ws',fr(-FX,FZ,FY,(0,ya,zw)),'w',P=SHAFT_P); std_small(m); m.put('cap',fr(-FX,FZ,FY,(0,Yf+T+.4,zw)),'w'); m.put('cap',fr(-FX,FZ,FY,(0,Yf-7.6,zw)),'w'); m.put('cap',fr(-FX,FZ,FY,(0,-Yf+.4,zw)),'w')
    m.part('crank','Crank',crank_d(18),'driver'); m.put('crank',FRONT(0,-Yf-T-.6,zw),'w',-1); m.part('grip','Grip',grip(),'small'); m.put('grip',FRONT(0,-Yf-T-.6,zw),'w',-1,P=fr(FX,FY,FZ,(18,0,8.4)))
    m.phis=[0,.3,.9,2,5,11,23,40]; m.steps=['Glue the worm wheel between the two screws. Turn a nut on each: right-hand nut on the right-hand screw, left-hand nut on the other, both the same distance from the wheel.','Set the screw in the two end plates and press them into the base, the feet of the nuts in the groove.','Glue the halves of the worm on the shaft, set it in its two bearing plates over the wheel and press them into the base. Add collars and crank.','Turn the crank: the nuts move apart, and back when you turn the other way.']; return m
MODELS[151]=m151
