from models_061 import *
from flat import outl
import json,subprocess
from models_001 import HERE
BOLTN='or an M8 bolt'; ROD='or 8 mm rod with a flat filed on it'
def tprof(ro,rf,p,c=0): dr=ro-rf; cw=max(.4,(p-2*dr)/2-.5); h1=cw+c*(.8 if p>5 else .5); h0=min(h1+dr+.4,p/2-.07); return [(ro+c-(h0-h1),h0),(ro+c,h1)]
def threadsolid(ro,rf,p,L,hand=1,c=0,z0=0):
    """thread and core from z0 to z0+L; the crest passes angle 0 at z=0"""
    (r0,h0),(r1,h1)=tprof(ro,rf,p,c); a=floor((z0-p)/p)*p; H=ceil((L+3*p)/p)*p
    hel=Helix(pitch=p,height=H,radius=(ro+rf)/2,center=(0,0,a),lefthand=hand<0); sec=Plane(origin=(0,0,a),x_dir=(1,0,0),z_dir=(0,1,0))*Polygon((r0,h0),(r1,h1),(r1,-h1),(r0,-h0),align=None)
    t=sweep(sec,path=hel,is_frenet=True); r=((t+cyl(rf+c,H+2*p,a-p))&cyl(ro+c+1,L,z0)); assert r.volume>pi*rf*rf*L*.99,'thread failed'; return r
def sleeve(ro,rf,p,L,hand=1,turn=0): return Rot(0,0,degrees(turn))*threadsolid(ro,rf,p,L,hand)-bore('d',L+4)
TOL=(.05,.3)
def tabs(xs,y0,h,w): return [box(x-w,x+w,y0-.5,y0+T,0,h) for x in xs]
def wall(m,outline,Y,slots,tong,cut=()): # back plate with rectangular slots for the tabs of the arms: (x, z0, half width, height)
    m.part('frame','Back plate',plate(outline,T,[],[],cut,[],tong,[box(x-w-.15,x+w+.15,z-.15,z+h+.15,-1,T+1) for x,z,w,h in slots]),note='print on its back'); m.put('frame',FRONT(0,Y+T,0))
def cr_up(m,z,x=0,y=0,j='c',L=28,sg=1):
    m.part('crank','Crank arm',crank_d(L),'driver'); m.part('grip','Crank grip',grip(),'small'); std_small(m); U=UP(x,y,z); m.put('crank',U,j,sg); m.put('grip',U,j,sg,P=fr(FX,FY,FZ,(L,0,8.4))); m.put('cap',U,j,sg,P=fr(FX,FY,FZ,(L,0,23.3))); m.put('cap',UP(x,y,z+8.3),j,sg)
def m95():
    G=kin(95)['G']; al,R,xr,zc,t,L=G['al'],G['R'],G['xr'],G['zc'],G['t'],G['rod']; m=Model(95,'Oblique disk and upright rod'); Y=34
    m.part('base','Base',base(-50,50,-46,50,[('y',-21.5,29.5,Y,T)],'507 · No. 95',peds=[(0,0,9,17.6)],holes=[(0,0,8.3)],hexes=[(0,0)])); m.put('base',I); wall(m,hull2([(-14,160,8),(24,160,8),(-14,8,6),(22,8,6)]),Y,[(xr-1,98,5,10),(xr-1,142,5,10)],(-21.5,29.5),[Pos(2,70)*RectangleRounded(24,70,8)])
    arm=box(xr-9,xr+9,-9,Y,0,10)+box(xr-6,xr+4,Y-.5,Y+T,0,10); arm=arm-cyl(HOLE/2,30,-1,xr,0); m.part('arm','Guide arm',arm,note='two alike; the tab fits the back plate')
    for z in(98,142): m.put('arm',UP(0,0,z))
    d=zc-18; cutp=Pos(0,0,d)*Rot(0,degrees(al),0)*box(-60,60,-60,60,0,90); hub=(cyl(27,8)+cyl(12,60))-cutp+(Pos(0,0,d)*Rot(0,degrees(al),0)*cyl(6,t-.6,-2)); hub=hub-cyl(HOLE/2,31,-1)+cyl(5,24,0,0,20); m.part('hub','Handwheel with oblique seat',hub,'driver',note='turn it by the knob'); m.put('hub',UP(0,0,18),'c')
    m.part('dk','Disk',soft(cyl(R,t),.6)-cyl(6.15,20,-1),'driver',note='glue it on the oblique seat'); s,c=sin(al),cos(al); m.put('dk',UP(0,0,0),'c',P=fr((c,0,-s),FY,(s,0,c),(0,0,zc)))
    rod=(Pos(0,0,0)*cyl(3.95,L)+Sphere(4))&box(-9,9,-3.2,9,-9,200); lay=np.array([[1,0,0,0],[0,0,1,0],[0,-1,0,0],[0,0,0,1.]]) # stands along z; printed lying on its flat
    q=Pos(0,0,3.2)*(Rot(90,0,0)*rod); m.part('rod','Rod with round foot',q,'driven',note='print it lying on its flat; it must fall freely'); P=np.linalg.inv(np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,3.2],[0,0,0,1.]])); m.inst.append(dict(part='rod',M=np.array(UP(xr,0,0),float),j=None,sg=1,P=P,parent=None,name=None,tx=None,show=None,sl=['z',0,0,1]))
    m.part('ax','Axle',axle(46),'steel',note=BOLTN); m.put('ax',UP(0,0,0)); m.phis=[0,.5,1,1.6,2.2,3.1,4,4.8,5.6]
    m.steps=['Push the axle up through the base and press the back plate into its slot.','Glue the disk on the oblique seat of the handwheel and set the wheel on the axle; it turns there by its own weight.','Press the two guide arms into the back plate and drop the rod through both, round foot down on the disk.','Turn the handwheel by its knob: the rod rises and falls once a turn.']; return m
def m102():
    G=kin(102)['G']; ro,rf,p,L,zn,hn=[G[q] for q in('ro','rf','p','L','zn','hn')]; m=Model(102,'Bolt and nut'); b=base(-46,46,-38,38,[],'507 · No. 102',T=6); b+=box(-26,26,-26,26,5,zn+8); b=b-box(-15,15,-27,15,6,zn+20)-(Pos(0,0,zn)*hexa(35.4,20))-box(-15,15,-15,15,5.9,40)
    m.part('base','Stand',b,note='one piece, printed upright'); m.put('base',I); nut=hexa(35,hn)-threadsolid(ro,rf,p,hn+6,1,.33,-3); nut=soft(nut,.8); 
    ph=(zn-(G['z0']+34))/p*2*pi # crest angle of the bolt at the level of the nut's foot
    m.part('nut','Nut',hexa(35,hn)-Rot(0,0,degrees(ph))*threadsolid(ro,rf,p,hn+6,1,.33,-3),'link',note='drops into the six-sided pocket of the stand',tol=TOL); m.put('nut',UP(0,0,zn))
    s=threadsolid(ro,rf,p,L,1,0,-L); hd=soft(hexa(36,13),.8)-cyl(4.1,30,-1,13,0); sol=flip(s+hd,13); m.part('bolt','Bolt',sol,'driven',note='print it standing on its head',tol=TOL); m.inst.append(dict(part='bolt',M=np.array(UP(0,0,0),float),j='b',sg=1,P=np.array([[1,0,0,0],[0,-1,0,0],[0,0,-1,13],[0,0,0,1.]]),parent=None,name=None,tx=None,show=None,sl=['z',0,0,1]))
    m.part('peg','Peg',cham(cyl(4,27),[],.1),'driver',note='press it into the head of the bolt'); m.inst.append(dict(part='peg',M=np.array(UP(0,0,0),float),j='b',sg=1,P=fr(FX,FY,FZ,(13,0,1)),parent=None,name=None,tx=None,show=None,sl=['z',0,0,1])); m.phis=[0,1,2.3,3.7,9,17,26,31]
    m.steps=['Drop the nut into the six-sided pocket at the top of the stand.','Press the peg into the head of the bolt and screw the bolt down into the nut.','Turn the bolt by its peg: each turn moves it 8 mm.']; return m
def hz(m,G,zs,xL,xR,j,crank=22,ends=True): # level shaft in two side plates, crank on the right
    L=xR+T-xL+9+19; m.part('sa','Shaft',shaft(L),'steel',note=ROD); m.put('sa',RIGHT(xL-9,0,zs),j,P=SHAFT_P); m.part('crank','Crank arm',crank_d(crank),'driver'); m.part('grip','Crank grip',grip(),'small'); std_small(m); crank_dd2(m,lambda q:RIGHT(xR+T+.4+q,0,zs),j,crank); m.put('cap',LEFT(xL-.4,0,zs),j,-1)
def crank_dd2(m,F,j,L): m.put('crank',F(0),j); m.put('grip',F(0),j,P=fr(FX,FY,FZ,(L,0,8.4))); m.put('cap',F(0),j,P=fr(FX,FY,FZ,(L,0,23.3))); m.put('cap',F(8.3),j)
def m103():
    G=kin(103)['G']; ro,rf,p,L,zs,xL,xR=[G[q] for q in('ro','rf','p','L','zs','xL','xR')]; m=Model(103,'Lead screw and slide'); b=base(-82,80,-38,38,[('x',-18,18,x,T) for x in(xL,xR)],'507 · No. 103')+box(xL+T+4.3,xR-4.3,-7,7,5,16); m.part('base','Base with bed',b); m.put('base',I)
    m.part('sd','End plate',plate(hull2([(0,zs,14),(-12,8,6),(12,8,6)]),T,[(0,zs,HOLE)],tongue=(-18,18)),note='two alike'); m.put('sd',RIGHT(xL,0,0)); m.put('sd',RIGHT(xR,0,0)); hz(m,G,zs,xL,xR,'s'); m.part('sc','Lead screw',sleeve(ro,rf,p,L),'driver',note='printed upright; slides on the shaft',tol=TOL); m.put('sc',RIGHT(-L/2,0,zs),'s')
    for s in(-1,1): m.put('cap',(RIGHT if s>0 else LEFT)(s*(L/2+.2)*1.0,0,zs),'s',s) if False else None
    o=box(-16,16,6.6-zs,16-zs+49,0,18)-box(-7.3,7.3,-99,16.4-zs,-1,19); x0=-27; sl=o-Pos(0,0,-(x0-9+L/2))*threadsolid(ro,rf,p,24,1,.33,x0-9+L/2-3); m.part('sl','Slide with nut',sl,'driven',note='printed on its end; its foot runs on the bed',tol=TOL); m.inst.append(dict(part='sl',M=np.array(RIGHT(-9,0,zs),float),j=None,sg=1,P=None,parent=None,name=None,tx=None,show=None,sl=['x',1,0,0])); m.phis=[0,.4,1.1,2.3,4,9,17,25,30,40]
    m.steps=['Press the left end plate into the base. Slide the lead screw on the shaft and wind the slide on to it.','Set the shaft in both end plates, the slide astride the bed, and press the right plate into the base.','Add crank and collars and turn: the slide moves 6 mm for every turn.']; return m
def m104():
    G=kin(104)['G']; Z,mo,R,rw,Lw,O,w=[G[q] for q in('Z','m','R','rw','len','O','w')]; zw=O[1]+R+rw; W=dict(Z=Z,m=mo,R=R,rw=rw,len=Lw,zw=zw,w=w); m=Model(104,'Screw and wheel on a slide'); xi=52
    b=base(-78,78,-40,44,[('x',-9.3,9.3,xi,T),('x',-9.3,9.3,-xi-T,T)],'507 · No. 104')+box(-50,50,.3,4.4,5,14)+box(-50,50,21.8,26,5,14); m.part('base','Base with slideway',b); m.put('base',I); wormparts(m,W,below=False,crank=24,xi=xi)
    sb=box(-24,24,4.7,21.5,0,16); sb=cham(sb,sb.edges().filter_by(Axis.Z),2)-box(-15.15,15.15,8.85,17.15,2,30); m.part('sb','Slide',sb,'driver',note='runs between the two rails'); m.part('brk','Wheel bracket',plate(hull2([(0,O[1]-6,15),(-9,8,6),(9,8,6)]),T,[(0,O[1]-6.4,8.3)],[(0,O[1]-6.4,8,3)],[],[(0,O[1]-6.4)],(-15,15)),'link',note='press it into the slide')
    a=wormwheel(W,90+180/Z); rf_=R-1.25*mo; a-=cyl(rf_-3.2,w+2,-1); a+=web(4,9,rf_-2.6,10.4,rf_-4,3.6,3,w-3); a+=cyl(9,w+.5); m.part('wh','Worm wheel, 24 teeth',a-bore('round',30),'driven',note='teeth lean to follow the thread',tol=(.06,.4)); tt=T+3.4+w+.5; m.part('ax','Axle, wheel',axle(tt+7.6),'steel',note=BOLTN)
    S=['x',1,0,0]; ad=lambda part,M,j=None: m.inst.append(dict(part=part,M=np.array(M,float),j=j,sg=1,P=None,parent=None,name=None,tx=None,show=None,sl=S)); dz=6.4; ad('sb',UP(0,0,6.2)); ad('brk',FRONT(0,17,dz)); ad('ax',FRONT(0,17,O[1])); ad('wh',FRONT(0,w/2,O[1]),'g'); ad('cap',FRONT(0,17-tt-.3-(9-3.4-w/2),O[1])); m.phis=[0,1,3,6,12,13,14,15.5,18,20,24]
    m.steps=['Push the axle through the wheel bracket, press the bracket into the slide, and fit the wheel with a collar.','Lay the slide between the rails of the base.','Glue the two halves of the screw round its shaft, set it between the end plates with collars, and press the plates into the base so that the thread drops between the teeth.','Hold the slide and turn the crank: the wheel turns. Hold the crank and push the slide: the wheel rolls along the thread.']; return m
def m105():
    G=kin(105)['G']; ro,rf,p,Ls,zn,hn=[G[q] for q in('ro','rf','p','Ls','zn','hn')]; Y=34; m=Model(105,'Screw press'); b=base(-50,50,-42,50,[('y',-26,26,Y,T)],'507 · No. 105')+box(-20,20,-15,18,5,14); m.part('base','Base with anvil',b); m.put('base',I); wall(m,hull2([(-20,134,7),(20,134,7),(-20,8,6),(20,8,6)]),Y,[(0,54,14,12),(0,zn,14,hn)],(-26,26),[Pos(0,90)*RectangleRounded(26,30,6)])
    na=box(-18,18,-15,Y,0,hn)+box(-14,14,Y-.5,Y+T,0,hn); na=na-Pos(0,0,-(zn-96))*threadsolid(ro,rf,p,hn+6,1,.33,zn-96-3); m.part('na','Head with nut',na,note='its tab fits the back plate',tol=TOL); m.put('na',UP(0,0,zn)); ga=box(-22,22,-15,Y,0,12)+box(-14,14,Y-.5,Y+T,0,12)-box(-16.25,16.25,-9.25,9.25,-1,20); m.part('ga','Ram guide',ga); m.put('ga',UP(0,0,54))
    rm=box(-16,16,0,42,0,18); rm=cham(rm,rm.edges().filter_by(Axis.Z),1.2); rm=rm-box(-9,9,16,34,-1,20)-Pos(0,0,9)*(Rot(-90,0,0)*cyl(HOLE/2,20,33)); m.part('rm','Ram',rm,'driven',note='print it lying down; the collar inside it carries it on the screw'); add=lambda part,M,j=None,P=None: m.inst.append(dict(part=part,M=np.array(M,float),j=j,sg=1,P=P,parent=None,name=None,tx=None,show=None,sl=['z',0,0,1])); add('rm',fr(FX,FZ,-FY,(0,9,46)))
    m.part('sc','Press screw',sleeve(ro,rf,p,Ls),'driver',note='printed upright; slides on the shaft',tol=TOL); add('sc',UP(0,0,96),'t'); L=203.4+7.4-71.8; m.part('sa','Screw shaft',shaft(L),'steel',note=ROD); add('sa',UP(0,0,71.8),'t',SHAFT_P); std_small(m); add('cap',UP(0,0,72.4),'t'); add('cap',UP(0,0,88.4),'t')
    br=extrude(hull2([(-56,0,5.5),(56,0,5.5)]),8)+cyl(12,8)+cyl(11,16,0,-58,0)+cyl(11,16,0,58,0)-dbore(40,-1); m.part('br','Bar with weights',br,'driver',note='glue coins under the round ends for a harder blow'); add('br',UP(0,0,195),'t'); add('cap',UP(0,0,203.3),'t'); m.phis=[0,1,2,2.8,3.3,3.6,5,7,8,9.5,11]
    m.steps=['Press the back plate into the base and the ram guide into the back plate.','Slide the screw on its shaft and wind it through the head. Add a collar under the screw, then the ram, and a second collar inside the window of the ram.','Lower the ram through its guide and press the head into the back plate.','Fit the bar with its collar on top and swing it round: the ram comes down hard on the anvil.']; return m
def grooved(f,R,rc,W,w,n=90,top=.9):
    """cylinder with a groove whose middle lies at height W/2+f(angle): two ruled rings on a core; the upper wall leans outwards so that it prints without support"""
    core=cyl(rc,W); P=lambda r,a,z:(r*cos(a),r*sin(a),z)
    def ring(lo,hi):
        s=[]
        for a0,a1 in((0,pi),(pi,2*pi)):
            sec=[]
            for i in range(n//2+1):
                a=a0+(a1-a0)*i/(n//2); sec.append(make_face(Polyline(P(rc-1,a,lo(a,0)),P(R,a,lo(a,1)),P(R,a,hi(a,1)),P(rc-1,a,hi(a,0)),close=True)))
            s.append(loft(sec,ruled=True))
        return s[0]+s[1]
    return core+ring(lambda a,o:0,lambda a,o:W/2+f(a)-w(a)/2)+ring(lambda a,o:W/2+f(a)+w(a)/2+(o*(R-rc+1)-1)*top*(1 if o else 1),lambda a,o:W)
def jsf(n,ts): # the groove law itself, straight from the drawing code
    return json.loads(subprocess.check_output(['node','-e','global.window={};global.document={documentElement:{}};global.Path2D=class{};eval(require("fs").readFileSync("'+HERE+'/../../js/mechanisms.js","utf8"));const m=window.MB.SIMS[+process.argv[1]];console.log(JSON.stringify(JSON.parse(process.argv[2]).map(t=>m.f(t))))',str(n),json.dumps(ts)]))
def m106(n):
    G=kin(n)['G']; R,rc,W,w,zs,zr,xL,xR=[G[q] for q in('R','rc','W','w','zs','zr','xL','xR')]; m=Model(n,['Grooved cylinder','Grooved cylinder with four waves'][n-106]); m.part('base','Base',base(xL-24,xR+T+24,-42,42,[('x',-26,26,x,T) for x in(xL,xR)],f'507 · No. {n}')); m.put('base',I); sq=box(-5.2,5.2,zr-5.2,zr+5.2,-1,20)
    m.part('sd','End plate',plate(hull2([(0,zr,14),(-20,8,6),(20,8,6)]),T,[(0,zs,HOLE)],tongue=(-26,26),extra=[sq]),note='two alike'); m.put('sd',RIGHT(xL,0,0)); m.put('sd',RIGHT(xR,0,0)); hz(m,G,zs,xL,xR,'d'); N=180; ts=[(pi/2-2*pi*i/N)%(2*pi) for i in range(N+1)]; v=jsf(n,ts); f=lambda a:v[round(a/(2*pi)*N)%N]; sl=lambda a:(f(a+2*pi/N)-f(a-2*pi/N))/(4*pi/N*rc); wf=lambda a:(w-.2)*sqrt(1+max(sl(a),sl(a-.12),sl(a+.12),-sl(a),-sl(a-.12),-sl(a+.12))**2)
    m.part('dr','Grooved cylinder',grooved(f,R,rc,W,wf,N)-bore('d',99),'driver',note='printed upright, no supports',tol=(.06,.4)); m.put('dr',RIGHT(-W/2,0,zs),'d'); x0,x1=xL-16,xR+24
    r=box(x0,x1,-5,5,0,10); r=cham(r,r.edges().filter_by(Axis.X),.6)+box(-7,7,-7,7,0,14)+cyl(2.9,zr+5-(zs+rc+.7)); m.part('rd','Rod with pin',r,'driven',note='print it pin up; the pin runs in the groove'); m.inst.append(dict(part='rd',M=np.array(DOWN(0,0,zr+5),float),j=None,sg=1,P=None,parent=None,name=None,tx=None,show=None,sl=['x',1,0,0])); 
    m.put('cap',RIGHT(W/2+.3,0,zs),'d'); m.put('cap',LEFT(-W/2-.3,0,zs),'d',-1); m.phis=[0,.4,.8,1.2,1.7,2.2,2.7,3.2,3.8,4.4,5,5.6,6]
    m.steps=['Press the left end plate into the base. Slide the cylinder on its shaft between two collars.','Push the rod through the square hole of the left plate, set the shaft in its bearing with the pin of the rod in the groove, and close with the right plate.','Add crank and collars and turn.']; return m
def m108():
    G=kin(108)['G']; R,rc,L,N,h,w,zm,xg=[G[q] for q in('R','rc','L','N','h','w','zm','xg')]; Y=30; m=Model(108,'Cylinder with crossing grooves'); zb=zm-L/2
    b=base(-72,44,-38,48,[('y',-62,26,Y,T)],'507 · No. 108',peds=[(0,0,9,zb-.4),(xg,0,10,16)],holes=[(0,0,8.3)])-box(xg-5.15,xg+5.15,-5.15,5.15,2,40); m.part('base','Base',b,note='sockets for the shaft and the square guide'); m.put('base',I); wall(m,hull2([(-54,138,8),(18,138,8),(-56,8,6),(20,8,6)]),Y,[(-40,136,10,8),(2,136,10,8)],(-62,26),[Pos(-20,76)*RectangleRounded(46,70,10)])
    ta=box(-60,16,-12,Y,0,8)+box(-50,-30,Y-.5,Y+T,0,8)+box(-8,12,Y-.5,Y+T,0,8)-cyl(HOLE/2,20,-1)-box(xg-5.15,xg+5.15,-5.15,5.15,-1,20); m.part('ta','Top arm',ta,note='its tabs fit the back plate'); m.put('ta',UP(0,0,136)); gl=134; m.part('gd','Square guide',rail(gl+8-2.2),'steel',note='print it lying down'); m.put('gd',fr(FZ,FY,-FX,(xg+SQ/2-.1,0,2.2)))
    nt=48; Tt=N*2*pi; cyl_=cyl(R,L); P=lambda r,a,z:(r*cos(a),r*sin(a),z)
    for q in range(2):
        pad=.12; ts=[q*Tt+(i/(N*nt)*(1+2*pad)-pad)*Tt for i in range(N*nt+1)]; ts=[t for t in ts if q*Tt-.5<=t<=(q+1)*Tt+.5]; v=jsf(108,[t%(2*Tt) for t in ts]); sec=[]
        for t,z in zip(ts,v): a=pi-t; z+=L/2; sec.append(make_face(Polyline(P(rc,a,z-w/2),P(R+1.5,a,z-w/2),P(R+1.5,a,z+w/2+(R+1.5-rc)*.75),P(rc,a,z+w/2),close=True)))
        for i in range(0,len(sec)-1,24): cyl_-=loft(sec[i:i+25],ruled=True)
    m.part('cy','Grooved cylinder',cyl_-bore('d',200),'driver',note='printed upright, no supports',tol=(.08,.4)); m.put('cy',UP(0,0,zb),'c'); z0=8; m.part('sa','Shaft',shaft(144.4+8.3+7.6-z0),'steel',note=ROD); m.put('sa',UP(0,0,z0),'c',P=SHAFT_P); cr_up(m,144.5,L=21); m.put('cap',UP(0,0,zb+L+.3),'c')
    sl=box(xg-10,xg+10,-10,10,0,16)+box(xg+9,-R-1,-5,5,1.5,14.5)+box(xg+9,-R-1,-5,5,0,14.5)-box(xg-5.25,xg+5.25,-5.25,5.25,-1,20)-Pos(0,0,8)*(Rot(0,-90,0)*cyl(2.7,30,R-1)); m.part('sl','Slide',sl,'driven',note='runs on the square guide'); A=lambda part,M,j=None,P=None,sg=1: m.inst.append(dict(part=part,M=np.array(M,float),j=j,sg=sg,P=P,parent=None,name=None,tx=None,show=None,sl=['z',0,0,1])); A('sl',UP(0,0,zm-8))
    sh=extrude(hull2([(0,0,2.25),(5.2,0,1.1),(-5.2,0,1.1)]),R+.6-rc-.4)+cyl(2.45,R+.6-rc-.4+8.5); m.part('sh','Shoe',sh,'small',note='swivels in the slide and follows either groove'); A('sh',fr(FY,-FZ,-FX,(-rc-.4,0,zm)),'a',None,-1); m.phis=[0,.6,1.3,2,3,4,5.5,7,8.5,11,14,15.5,16.5,17.2,18,22,28,33]
    m.steps=['Stand the shaft with the cylinder and a collar in the pedestal, and the square guide with the slide in its socket. Push the shoe into the slide so that it lies in the groove.','Press the back plate into the base and fit the top arm over the shaft and the guide into the back plate.','Add crank and collar. Keep turning the same way: the slide climbs four turns, turns over by itself, and sinks four turns.']; return m
def m109():
    G=kin(109)['G']; p,ro,rf,Za,Zb,mo,xa,xb,zg,z0,L,zt,pb=[G[q] for q in('p','ro','rf','Za','Zb','m','xa','xb','zg','z0','L','zt','pb')]; Y=34; m=Model(109,'Screw-cutting train'); yg=21; xq=-8; b=base(-70,72,-42,50,[('y',-40,40,Y,T)],'507 · No. 109',peds=[(xa,0,9,zg-.5),(xb,0,9,zg-.5),(xq,yg,7,12)],holes=[(xa,0,8.3),(xb,0,8.3),(xq,yg,8.3)],hexes=[(xq,yg)]); m.part('base','Base',b); m.put('base',I)
    wall(m,hull2([(-26,zt+6,8),(26,zt+6,8),(-34,8,6),(34,8,6)]),Y,[(0,zt,14,8)],(-40,40),[Pos(0,90)*RectangleRounded(30,90,8)]); ta=box(-40,40,-14,Y,0,8)+box(-14,14,Y-.5,Y+T,0,8)
    for x,y in((xa,0),(xb,0),(xq,yg)): ta-=cyl(HOLE/2,20,-1,x,y)
    m.part('ta','Top arm',ta,note='its tab fits the back plate'); m.put('ta',UP(0,0,zt)); gg=lambda Z:spur(Z,mo,10,'d',hub=9,n=4,up=0,back=.24); m.part('g1','Change wheel, 20 teeth',gg(Za),'driver'); m.part('g2','Change wheel, 30 teeth',Rot(0,0,0)*(spur(Zb,mo,10,'round',hub=9,n=4,up=0,back=.24)+cyl(7,10)-Rot(0,0,degrees(-pi/Zb))*dbore(60,-1)),'driven',note='change the pair to cut another pitch'); m.put('g1',UP(xa,0,zg),'a'); m.put('g2',UP(xb,0,zg)@rotz(pi/Zb),'b')
    m.part('ls','Lead screw',sleeve(ro,rf,p,L),'driver',note='6 mm pitch, right-hand; printed upright',tol=TOL); m.put('ls',UP(xa,0,z0),'a'); m.part('wk','Work with cut thread',sleeve(ro,rf,pb,L,-1,16/pb*2*pi),'driven',note='9 mm pitch, left-hand; printed upright',tol=TOL); m.put('wk',UP(xb,0,z0),'b')
    sp=z0-zg-10-.6; m.part('sp','Spacer',tube(sp,6.6),'small',note='two alike'); m.put('sp',UP(xa,0,zg+10.3),'a'); m.put('sp',UP(xb,0,zg+10.3),'b'); zs0=8; ZT=zt+T; m.part('sa','Lead shaft',shaft(ZT+.5+8.3+7.6-zs0),'steel',note=ROD); m.put('sa',UP(xa,0,zs0),'a',P=SHAFT_P); m.part('sb','Work shaft',shaft(ZT+.3+7.6-zs0),'steel',note=ROD); m.put('sb',UP(xb,0,zs0),'b',P=SHAFT_P); cr_up(m,ZT+.4,xa,0,'a',24); m.put('cap',UP(xb,0,ZT+.3),'b'); m.part('gr','Guide rod',axle(ZT-1),'steel',note='or 8 mm rod; it ends inside the top arm'); m.put('gr',UP(xq,yg,0))
    cu=extrude(make_face(Polyline((xa-15,-14),(xa+15,-14),(xa+15,-6),(4,-6),(4,6),(1,yg-6),(1,yg+7),(-17,yg+7),(xa-15,15),close=True)),14)+box(3,xb-14,-5,5,0,14); zc=7; tip=make_face(Polyline((xb-15,-7),(xb-12.6,-4.6),(xb-8.35,-.33),(xb-8.35,.33),(xb-12.6,4.6),(xb-15,7),close=True)); cu+=Pos(0,1.3,zc)*(Rot(90,0,0)*extrude(tip,2.6)); cu-=cyl(HOLE/2,40,-1,xq,yg); cu-=Pos(xa,0,-9)*threadsolid(ro,rf,p,20,1,.33,6)
    m.part('cu','Nut with cutter',cu,'link',note='its point follows the thread of the work',tol=TOL); m.inst.append(dict(part='cu',M=np.array(UP(0,0,-7),float),j=None,sg=1,P=None,parent=None,name=None,tx=None,show=None,sl=['z',0,0,1])); m.phis=[0,.5,1.1,2.3,4,7,11,17,24,30]
    m.steps=['Stand both shafts in the base with a change wheel, a spacer and a screw on each, and push the guide rod up through the base.','Wind the nut with its cutter on the lead screw, its guide hole over the rod and its point in the thread of the work.','Press the back plate into the base and the top arm into the back plate. Add crank and collars.','Turn the crank: the point runs exactly along the thread, which is one and a half times as coarse as the lead screw.']; return m
def m110():
    G=kin(110)['G']; ro,rf,p,Lh,x1,x2,zs,D,xL,xR,ti,tr=[G[q] for q in('ro','rf','p','Lh','x1','x2','zs','D','xL','xR','tilt','tr')]; m=Model(110,'Traverse motion for a spooling frame'); m.part('base','Base',base(xL-22,xR+T+24,-64,34,[('x',-55,15,x,T) for x in(xL,xR)],'507 · No. 110')); m.put('base',I)
    o=hull2([(0,zs,13),(-D,zs,11),(9,8,6),(-49,8,6)]); mk=lambda s:plate(o if s>0 else o,T,[(0,zs,HOLE),(-D,zs,HOLE)],tongue=(-55,15)); m.part('sd','End plate',mk(1),note='two alike'); m.put('sd',RIGHT(xL,0,0)); m.put('sd',RIGHT(xR,0,0)); hz(m,G,zs,xL,xR,'r',24)
    m.part('s1','Right-hand thread',sleeve(ro,rf,p,Lh),'driver',note='printed upright',tol=TOL); m.part('s2','Left-hand thread',sleeve(ro,rf,p,Lh,-1),'driver',note='printed upright',tol=TOL); m.put('s1',RIGHT(x1-Lh/2,0,zs),'r'); m.put('s2',RIGHT(x2-Lh/2,0,zs),'r'); c=np.array([D*cos(ti),D*sin(ti)]); arm=make_face(Polyline(*[tuple(q) for q in G['arm']],close=True))
    def halfnut(s): # s=1: over the roller, right-hand; s=-1: under it, left-hand
        a=extrude(arm,14)-dbore(40,-1); lz=(x1-tr-7)-(x1-Lh/2) if s>0 else (x2+tr-7)-(x2-Lh/2)
        if s<0: a=(extrude(arm.mirror(Plane.XZ),14))-dbore(40,-1)
        return a-Pos(c[0],s*c[1],-lz)*Rot(0,0,s*degrees(ti))*threadsolid(ro,rf,p,20,s,.33,lz-3)
    m.part('n1','Half-nut, over',halfnut(1),'driven',note='for the right-hand thread',tol=TOL); m.part('n2','Half-nut, under',halfnut(-1),'driven',note='for the left-hand thread',tol=TOL); S=['x',1,0,0]; A=lambda part,x,P=None,F0=RIGHT,sg=1: m.inst.append(dict(part=part,M=np.array(F0(x,-D,zs),float),j='a',sg=sg,P=P,parent=None,name=None,tx=None,show=None,sl=S)); A('n1',x1-7); A('n2',x2-7)
    m.part('gr','Guide rod',shaft(183),'steel',note=ROD+'; slides and rocks in both plates'); A('gr',-80,SHAFT_P); lv=extrude(hull2([(0,-28,5),(0,28,5)]),7)+cyl(11,7)-dbore(20,-1); m.part('lv','Lever',lv,'driver',note='throw it over at each end'); A('lv',88); A('cap',95.2)
    for x,sg in((x1+7.2,1),(x2+7.2,1)): A('cap',x)
    m.phis=[0,1,4,9,12.5,13,13.4,13.8,14.4,16,20,26,27,28]; m.steps=['Press the two half-nuts on the flat of the guide rod, one with its thread facing down over the roller and one facing up under it, with a collar beside each.','Slide the two threads on their shaft, set both shafts in the end plates and press the plates into the base.','Add the crank, the lever and the collars.','Keep the crank turning one way and throw the lever over at each end: the rod goes one way on one thread and back on the other.']; return m
MODELS.update({95:m95,102:m102,103:m103,104:m104,105:m105,106:lambda:m106(106),107:lambda:m106(107),108:m108,109:m109,110:m110})
