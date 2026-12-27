import re
from models_171 import *
from flat import feet
from models_011 import poly,teeth
from models_061 import wormparts,wormwheel
from models_041 import bevelg,shapely_face
from shapely.geometry import LinearRing
fl(191,196,197,198,199)
SH2=lambda n:json.loads(re.search(r'Object\.assign\(SHAPES,(\{.*\})\);',open(HERE+'/../../src/sims_dy_shapes2.js').read(),re.S).group(1))[str(n)]
def mangle(n,title,kind,steps):
    k=kin(n); G=k['G']; O,R,rp=[G[q] for q in('O','R','rp')]; m=Model(n,title); yr=12; Yr=yr+T; fl_=9; rib=8; yw=yr-3.4; ff=yw-fl_; yfr=ff-rib-1.4; hw=min(66,R+4)
    m.part('base','Base',base(-66,66,yfr-T-28,yr+T+24,[('y',-30,30,yr,T),('y',-15,15,yfr-T,T)],f'507 · No. {n}')); m.part('frame','Back plate',plate(hull2([(*O,18),(-24,8,6),(24,8,6)]),T,[(*O,8.3)],[(*O,8,3)],[Pos(0,52)*RectangleRounded(22,50,6)],[O],(-30,30)),note='print on its back')
    zlo,zhi=G['zlo'],G['zhi']; m.part('post','Slotted post',plate(hull2([(0,zhi,11),(-10,8,5),(10,8,5)]),T,[],[],[hull2([(0,zlo-1,4.3),(0,zhi+1,4.3)])],[],(-15,15)),note='the pinion shaft rises and falls in the slot')
    g=LinearRing([tuple(p) for p in G['thin']]).buffer(4.4,quad_segs=10).simplify(.03); w=soft(cyl(R,fl_),.8); S=SH2(n)
    if kind=='channel': w=cyl(R,fl_+rib)-Pos(0,0,fl_)*extrude(poly(S['a']),rib+1)
    w=w-Pos(0,0,fl_-5)*extrude(shapely_face(g),6 if kind!='channel' else 5.01)
    if kind=='rib': w=w+extrude(poly(S['a']),rib+4,)@I if False else w+Pos(0,0,fl_-4.9)*extrude(poly(S['a']),rib+4.9)
    if kind=='pins':
        for x,y in G['pins']: w=w+cyl(G['pr'],rib+4,fl_-4,x,y)
    if kind!='channel': w=w+cyl(9,fl_+.5)-cyl(7.5,20,fl_+.5)
    m.part('wh','Mangle-wheel',w-cyl(HOLE/2,60,-1),'driven',note=('pins' if kind=='pins' else 'teeth')+' and groove up',tol=(.05,.3)); top=fl_+.5
    if kind=='channel': m.parts['wh']['solid']-=cyl(8.4,20,fl_+.5)
    ps=extrude(poly(S['p']) if 'p' in S else poly(teeth(G['Zp'],G['m'],.2)),rib-.6); m.part('pn',f"Pinion, {G['Zp']} teeth",ps-bore('d',30),'driver'); std_small(m); m.part('ax','Axle, wheel',axle(T+3.4+top+7.7),'steel',note=BOLT); Ls=4.4+rib+1.4+T+8.6+8.4; m.part('shd','Pinion shaft',shaft(Ls),'steel',note='its end runs in the groove of the wheel; or 8 mm rod'); m.part('crank','Crank arm',crank_d(22),'driver'); m.part('grip','Crank grip',grip(),'small')
    m.put('base',I); m.put('frame',FRONT(0,Yr,0)); m.put('post',FRONT(0,yfr,0)); m.put('ax',FRONT(O[0],Yr,O[1])); m.put('wh',FRONT(O[0],yw,O[1]),'w'); m.put('cap',FRONT(O[0],yw-top-.1,O[1]))
    pj=lambda part,y,P=None:addp(m,part,FRONT(O[0],y,0),'p',1,P,['z',0,0,1]); pj('pn',ff-.3); pj('shd',ff+4.4,np.array(SHAFT_P,float)); yc=yfr-T-.4; pj('crank',yc); pj('grip',yc,fr(FX,FY,FZ,(22,0,8.4))); pj('cap',yc,fr(FX,FY,FZ,(22,0,23.3))); pj('cap',yc-8.3)
    m.phis=[i*1.31 for i in range(26)]; m.steps=['Push the axle through the back plate, press the plate into the base and fit the wheel, groove towards you, with a collar.','Press the pinion onto its shaft so that 4 to 5 mm of shaft shows behind it. Pass the shaft through the slot of the post.','Set the end of the shaft in the groove with the teeth in mesh, and press the post into the base. Add the crank and collar.',steps]; return m
MODELS[192]=lambda:mangle(192,'Eccentric mangle-wheel','rib','Turn the crank one way only: the wheel swings to and fro, and its speed changes all the time.')
MODELS[193]=lambda:mangle(193,'Mangle-wheel with two circles of teeth','channel','Turn the crank one way only: the wheel goes quickly one way and slowly the other.')
MODELS[194]=lambda:mangle(194,'Mangle-wheel with one circle of pins','pins','Turn the crank one way only: the wheel swings to and fro at the same speed both ways.')
def m195():
    def wheel(off):
        def f(F,q):
            W=F['worm']; a=wormwheel(W,off)
            for p in q['pr'][1:-1]: a+=solid([p])
            return a-bore('round',60)
        return f
    W=kin(195)['FM']['worm']; return flatmodel(195,make={'wheel':wheel(degrees(-pi/2+pi/W['Z'])),'wheel2':wheel(90)},post=lambda m,F:wormparts(m,F['worm']),xs=[('x',-9.3,9.3,36,T),('x',-9.3,9.3,-36-T,T)])
MODELS[195]=m195
def m200():
    G=kin(200)['G']; zl,Y,sh=G['zl'],G['Y'],G['sh']; m=Model(200,'Two speeds from one bevel wheel'); std_small(m); xs=(-40,27.5,53)
    m.part('base','Base',base(-78,98,-58,84,[('y',-52,74,Y,T)],'507 · No. 200',peds=[(0,0,11,zl-30.3)],holes=[(0,0,8.3)])); m.put('base',I)
    m.part('frame','Back plate',feet(plate(hull2([(-52,zl+18,8),(74,zl+18,8),(-52,8,6),(74,8,6)]),T,[],[],[Pos(8,48)*RectangleRounded(84,34,8)],[],(-52,74),[box(x-.15,x+8.15,zl-9.15,zl+9.15,-1,20) for x in xs]),{'f':(-52,74)}),note='print on its back'); m.put('frame',FRONT(0,Y+T,0))
    def br(h): s=extrude(hull2([(0,0,13.5 if h>5 else 10.5),(Y-14,0,10.5)]),8)&box(-20,Y,-10.5,14,0,8); return s+box(Y-20,Y-.05,-10.5,10.5,0,8)+box(Y-1,Y+T,-9,9,0,8)-cyl(h,20,-1)
    m.part('b1','Bearing arm',br(HOLE/2),note='two alike; tab into the back plate'); m.part('b2','Bearing arm with large hole',br(9.35)); B=lambda x:fr(FY,FZ,FX,(x,0,zl)); m.put('b1',B(xs[0])); m.put('b1',B(xs[1])); m.put('b2',B(xs[2]))
    d=atan(44/14); A=bevelg(44,44,2,7,16,'round',d,hr=40)+cyl(12,16); A=A-cyl(27.5,40,5)+cyl(9,.01,4.99); A=(A+cyl(20,5))-dbore(60,-1); m.part('wa','Driving wheel, large ring, 44 teeth',A,'driver',note='turn it by its rim',tol=(.06,.4)); m.put('wa',UP(0,0,zl-30),'v')
    m.part('wb','Small ring, 18 teeth',bevel(18,18,2,7,6.9,'d'),'driver',note='sits in the hollow of the large one',tol=(.06,.4)); m.put('wb',UP(0,0,zl-24.9),'v'); m.part('su','Upright shaft',shaft(zl-17-6.4),'steel',note=ROD); m.put('su',UP(0,0,6.4),'v',P=SHAFT_P)
    ho=lambda g,z0,z1:g-sum([cyl(2.25,z1-z0,z0,6.6*cos(i*pi/2),6.6*sin(i*pi/2)) for i in range(1,4)],cyl(2.25,z1-z0,z0,6.6,0))
    m.part('pb','Gear for the small ring, 18 teeth',ho(bevel(18,18,2,7,9.2,'round'),4,30),'driven',note='loose on the level shaft',tol=(.06,.4)); m.put('pb',LEFT(27.2,0,zl),'b',-1)
    m.part('pa','Gear for the large ring, 14 teeth',ho(bevelg(14,14,2,7,22,'round',pi/2-d,hr=9),-1,6)-cyl(2,1,-5),'driven',note='its long hub turns in the arm with the large hole',tol=(.06,.4)); m.put('pa',LEFT(66,0,zl),'a',-1)
    c=soft(cyl(10,8),.5)+cyl(1.9,13,0,6.6,0)+cyl(1.9,13,0,-6.6,0)-dbore(30,-1); m.part('co','Collar with two pins',c,'link',note='two alike; glued on the shaft'); S=['x',1,0,0]; m.part('sl','Level shaft',shaft(154),'steel',note=ROD); addp(m,'sl',RIGHT(-62,0,zl),'s',1,SHAFT_P,S); addp(m,'co',RIGHT(-.5,0,zl),'s',1,None,S); addp(m,'co',LEFT(79.5,0,zl),'s',-1,None,S)
    kn=soft(cyl(10,9),1)-dbore(30,3); m.part('kn','Knob',kn,'driver',note='push or pull it to change the speed'); addp(m,'kn',RIGHT(-65,0,zl),'s',1,None,S); m.part('ptr','Pointer',ptr_d(),'driven'); addp(m,'ptr',RIGHT(81,0,zl),'s',1,None,S)
    m.phis=[0,1,2.5,4,5.5,6.6,6.9,7.2,7.5,8,9,10,12,14,16,18,20,20.8,21.2,21.6,22]; m.steps=['Press the back plate into the base. Glue the small ring in the hollow of the large one on the upright shaft and stand the shaft in its socket.','Push the three arms into the back plate from the front, threading on the level shaft from left to right: arm, knob side first, collar with pins, gear with 18 teeth, second arm, gear with 14 teeth, arm with the large hole, second collar.','Glue the two collars so that in the middle position neither touches its gear; add knob and pointer.','Turn the large wheel by its rim. Push the shaft to the right for the slow speed, pull it to the left for the fast one.']; return m
MODELS[200]=m200
