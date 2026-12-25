from kit import *
import json,subprocess,os
HERE=os.path.dirname(os.path.abspath(__file__))
def kin(n,P={},phis=[0]): return json.loads(subprocess.check_output(['node',HERE+'/kin.js',str(n),json.dumps(P),json.dumps(phis)]))
FX,FY,FZ=np.eye(3)
def fr(x,y,z,o): M=np.eye(4); M[:3,0]=x; M[:3,1]=y; M[:3,2]=z; M[:3,3]=o; return M
FRONT=lambda x,y,z:fr(FX,FZ,-FY,(x,y,z))     # flat side away from the viewer
RIGHT=lambda x,y,z:fr(FY,FZ,FX,(x,y,z))      # local z along +X
LEFT =lambda x,y,z:fr(-FY,FZ,-FX,(x,y,z))
DOWN =lambda x,y,z:fr(FX,-FY,-FZ,(x,y,z)); UP=lambda x,y,z:fr(FX,FY,FZ,(x,y,z))
class Model:
    def __init__(s,n,title): s.n=n; s.title=title; s.parts={}; s.inst=[]; s.variants=None
    def part(s,id,name,solid,role='frame',mat='PLA',note='',**k): s.parts[id]=dict(id=id,name=name,solid=solid,role=role,mat=mat,note=note,**k)
    def put(s,part,M,j=None,sg=1,P=None,parent=None,name=None,tx=None,show=None): s.inst.append(dict(part=part,M=np.array(M,float),j=j,sg=sg,P=None if P is None else np.array(P,float),parent=parent,name=name,tx=tx,show=show))
T=8
KEY=fr((-cos(pi/20),sin(pi/20),0),(-sin(pi/20),-cos(pi/20),0),FZ,(0,0,0)) # turns the upright shaft's flat to suit gear C
def std_small(m,caps=True):
    m.part('cap','Push-on collar',cap(),'small',note='springs onto the axle; no glue')
def front_axle(m,x,z,yf,L,boss,key):
    """axle through the upright plate at (x,z); yf = plate front face"""
    m.put(key,FRONT(x,yf+T,z))
def crank_on(m,x,z,ytop,j,sg=1): # ytop: world y of the top of the pulley hub
    m.put('crank',FRONT(x,ytop-.1,z),j,sg); m.put('grip',FRONT(x,ytop-.1-6.4,z)@fr(FX,FY,FZ,(34,0,0)) if False else FRONT(x,ytop-.1,z),j,sg,P=fr(FX,FY,FZ,(34,0,6.4))); m.put('cap',FRONT(x,ytop-.1,z),j,sg,P=fr(FX,FY,FZ,(34,0,21.3)))
def pair(n):
    k=kin(n); G=k['G']; A,B=G['A'],G['B']; RA=G['RA']; big=[30,20] if n==1 else [30,24]; yf=9; bo=3
    m=Model(n,['','Open belt','Crossed belt'][n]); m.variants=dict(id='rb',label='Driven pulley',options=[[2*b,f'{2*b} mm'] for b in big],value=2*big[1 if n==1 else 0])
    m.part('base','Base',base(-62,62,-38,40,[('y',-34,34,yf,T)],f'507 · No. {n}'),note='the frame plate pushes into the raised slot')
    out=hull2([(0,A[1],17),(0,B[1],22),(-28,8,6),(28,8,6)])
    win=tri([(-9,A[1]-22),(9,A[1]-22),(13,B[1]+22),(-13,B[1]+22)],4)
    m.part('frame','Upright frame',plate(out,T,[(0,A[1],8.3),(0,B[1],8.3)],[(0,A[1],8,bo),(0,B[1],8,bo)],[win],[(0,A[1]),(0,B[1])],(-34,34)),note='print on its back; hexagon pockets hold the axle heads')
    top=T+bo+.4+H+.5
    m.part('pa','Driving pulley',cord_pulley(RA,True),'driver',note='hexagon up, drives the crank')
    for b in big: m.part(f'pb{2*b}',f'Driven pulley {2*b} mm',cord_pulley(b),'driven',note='fit one size at a time',show={'rb':2*b})
    m.part('crank','Crank arm',crank_hex(),'driver',note='socket fits over the hexagon'); m.part('grip','Crank grip',grip(),'small',note='spins on the crank peg')
    m.part('axa','Long axle',axle(top+6.2+7.6),'steel',note=f'or an M8 bolt'); m.part('axb','Short axle',axle(top+7.6),'steel',note='or an M8 bolt'); std_small(m)
    m.put('base',np.eye(4)); m.put('frame',FRONT(0,yf+T,0)); m.put('axa',FRONT(A[0],yf+T,A[1])); m.put('axb',FRONT(B[0],yf+T,B[1]))
    y=yf-bo-.4; m.put('pa',FRONT(A[0],y,A[1]),'a'); m.put('cap',FRONT(A[0],yf+T-top-6.3,A[1])); crank_on(m,A[0],A[1],yf+T-top,'a')
    for b in big: m.put(f'pb{2*b}',FRONT(B[0],y,B[1]),'b',show={'rb':2*b})
    m.put('cap',FRONT(B[0],yf+T-top-.3,B[1]))
    for b in big: L=kin(n,{'rb':2*b})['frames'][0]['L'][0]; m.part(f'belt{2*b}',f'Belt for the {2*b} mm pulley',cord_ring(L),'belt','TPU',f'round cord loop, {L:.0f} mm; or a 3 mm O-ring cord',hidden=True,show={'rb':2*b})
    m.steps=['Push the two axles through the frame from behind until their heads sit in the hexagon pockets.','Press the frame into the slot in the base.','Slide the pulleys on, flat side towards the frame. Fit the crank over the hexagon on the driving pulley, then push on the collars.','Slip the grip onto the crank peg and add its collar.',('Twist the belt once into a figure of eight and roll it over both pulleys.' if n==2 else 'Roll the belt over both pulleys.')+' Turn the crank.']
    m.checkP=[{'rb':2*b} for b in big]; return m
def m3():
    n=3; k=kin(n); G=k['G']; A=G['A']; gx,gz=G['Gd']; Rb=G['Rb']; bz=G['Bz']; xs=gx-G['Rg']; L=k['frames'][0]['L'][0]; m=Model(n,'Right-angle belt with guide pulleys'); yf=Rb+H/2+3.4; ba=yf-H/2-.4; 
    m.part('base','Base',base(-44,160,-36,42,[('y',-20,152,yf,T),('x',-17,17,xs-H/2-3.4-T,T)],'507 · No. 3'))
    out=hull2([(gx,gz,15),(A[0],A[1],19),(-16,8,4),(148,8,4)])
    w1=tri([(-12,28),(-12,92),(22,28)],5); w2=tri([(6,96),(38,30),(72,98)],5); w3=tri([(54,28),(118,28),(86,86)],5); w4=tri([(134,28),(146,28),(146,72),(104,84)],4)
    m.part('frame','Upright frame',plate(out,T,[(gx,gz,8.3),(*A,8.3)],[(gx,gz,8,3),(*A,8,ba)],[w1,w2,w3,w4],[(gx,gz),(*A,)],(-20,152)),note='print on its back')
    p2=hull2([(0,bz,15),(-13,8,4),(13,8,4)]); m.part('brk','Drum bracket',plate(p2,T,[(0,bz,8.3)],[(0,bz,8,3)],[],[(0,bz)],(-17,17)),note='print on its back')
    m.part('pa','Driving pulley',cord_pulley(G['RA'],True),'driver',note='hexagon up'); m.part('pg','Guide pulley',cord_pulley(G['Rg'],hub=7),'link',note='two, turning opposite ways'); m.part('pb','Driven pulley',cord_pulley(Rb,hub=8,crank=True),'driven',note='hexagon up')
    m.part('ptr','Pointer',pointer(),'driven',note='shows the drum turning'); m.part('crank','Crank arm',crank_hex(),'driver'); m.part('grip','Crank grip',grip(),'small'); std_small(m)
    sp=2*Rb-H-.5-.4; m.part('spc','Spacer tube',tube(sp,6.5),'small',note='keeps the guide pulleys the width of the drum apart')
    ta=T+ba+.4+H+.5; m.part('axa','Axle, driver',axle(ta+6.2+7.6),'steel',note='or an M8 bolt'); tg=T+3+.4+2*Rb+H+.5; m.part('axg','Axle, guides',axle(tg+7.6),'steel',note='or an M8 bolt'); tb=T+3+.4+H+.5; m.part('axb','Axle, drum',axle(tb+6.3+7.6),'steel',note='or an M8 bolt')
    m.part('belt','Belt',cord_ring(L),'belt','TPU',f'round cord loop, {L:.0f} mm; or a 3 mm O-ring cord',hidden=True)
    B=FRONT; Y=yf+T; m.put('base',np.eye(4)); m.put('frame',B(0,Y,0)); m.put('brk',RIGHT(xs-H/2-3.4-T,0,0)); m.put('axa',B(A[0],Y,A[1])); m.put('axg',B(gx,Y,gz)); m.put('axb',RIGHT(xs-H/2-3.4-T,0,bz))
    m.put('pa',B(A[0],H/2,A[1]),'a'); crank_on(m,A[0],A[1],Y-ta,'a'); m.put('cap',B(A[0],Y-ta-6.3,A[1]))
    m.put('pg',B(gx,Rb+H/2,gz),'g2'); m.put('spc',B(gx,Rb+H/2-H-.7,gz)); m.put('pg',B(gx,-Rb+H/2,gz),'g1'); m.put('cap',B(gx,Y-tg-.3,gz))
    m.put('pb',RIGHT(xs-H/2,0,bz),'b'); m.put('ptr',RIGHT(xs+H/2+.6,0,bz),'b'); m.put('cap',RIGHT(xs+H/2+.5+6.3,0,bz))
    m.steps=['Push the axles through the frame and the drum bracket from behind, then press both into the base.','On the long axle fit a guide pulley, the spacer tube and the second guide pulley, then a collar.','Fit the driving pulley and crank, and the drum with its pointer, each with a collar.','Lead the belt: under the drum, up both sides, over a guide pulley each, and round the driving pulley.']
    return m
def pointer(): 
    s=extrude(hull2([(0,0,11),(22,0,4)]),6); return soft(s,.8)-hexa(15.35,12,-1)
def m4():
    n=4; k=kin(n); G=k['G']; D=G['D']; l,r=G['GL'],G['GR']; Rw=G['Rw']; m=Model(n,'Right-angle belt, axes in one plane'); yf=9; zc=(l[1]+r[1])/2-G['Rg']; WH=22; zb=zc-WH/2
    m.variants=dict(id='x',label='Belt',options=[[1,'Crossed'],[0,'Open']],value=1)
    m.part('base','Base',base(-94,94,-42,40,[('y',-85,85,yf,T)],'507 · No. 4',peds=[(0,-Rw,9,zb-.4)],holes=[(0,-Rw,8.3)],hexes=[(0,-Rw)]),note='the spindle axle goes in from underneath')
    out=hull2([(*D,17),(-76,8,4),(76,8,4),(l[0]-4,l[1],15),(r[0]+4,r[1],15)])
    m.part('frame','Upright frame',plate(out,T,[(*D,8.3),(*l,8.3),(*r,8.3)],[(*D,8,3),(*l,8,3),(*r,8,3)],[tri([(0,140),(-46,80),(46,80)],6),tri([(-40,28),(40,28),(42,68),(-42,68)],6)],[(*D,),(*l,),(*r,)],(-85,85)),note='print on its back')
    m.part('pa','Driving pulley',cord_pulley(G['RD'],True),'driver',note='hexagon up'); m.part('pg','Guide pulley',cord_pulley(G['Rg'],hub=7),'link')
    rw=Rw-1.5; w=rev([(0,0),(12.4,0),(13,.6),(13,3),(rw+.3,6),(rw,7.5),(rw,14.5),(rw+.3,16),(13,19),(13,21.4),(12.4,22),(0,22)])+hexa(15,6,22)
    m.part('wh','Spindle whorl',w-bore('round',40),'driven',note='waist keeps the turn of cord in the middle'); m.part('ptr','Pointer',pointer(),'driven')
    m.part('crank','Crank arm',crank_hex(),'driver'); m.part('grip','Crank grip',grip(),'small'); std_small(m); t=T+3.4+H+.5
    m.part('axa','Axle, driver',axle(t+6.2+7.6),'steel',note='or an M8 bolt'); m.part('axg','Axle, guide',axle(t+7.6),'steel',note='or an M8 bolt'); m.part('axw','Axle, spindle',axle(zb+22+6.3+7.6),'steel',note='or an M8 bolt')
    m.put('base',np.eye(4)); B=FRONT; Y=yf+T; m.put('frame',B(0,Y,0))
    m.put('axa',B(D[0],Y,D[1])); m.put('pa',B(D[0],H/2,D[1]),'d'); crank_on(m,D[0],D[1],Y-t,'d'); m.put('cap',B(D[0],Y-t-6.3,D[1]))
    for q,j in ((l,'gl'),(r,'gr')): m.put('axg',B(q[0],Y,q[1])); m.put('pg',B(q[0],H/2,q[1]),j); m.put('cap',B(q[0],Y-t-.3,q[1]))
    m.put('axw',UP(0,-Rw,0)); m.put('wh',UP(0,-Rw,zb),'w'); m.put('ptr',UP(0,-Rw,zb+22.1),'w'); m.put('cap',UP(0,-Rw,zb+22+6.4))
    for x,id,nm in ((1,'beltx','Belt, crossed'),(0,'belto','Belt, open')): L=kin(n,{'x':x})['frames'][0]['L'][0]; m.part(id,nm,cord_ring(L),'belt','TPU',f'round cord loop, {L:.0f} mm; or a 3 mm O-ring cord',hidden=True,show={'x':x})
    m.steps=['Push the spindle axle up through the base and the other three axles through the frame, then press the frame into the base.','Fit the driving pulley with its crank, the two guide pulleys and the spindle whorl with its pointer. Push a collar onto each axle.','Loop the belt over the driving pulley, cross it, pass each run round the outside of a guide pulley and take one full turn round the whorl.','The left guide sits 5 mm lower than the right one, so the cord enters and leaves the whorl side by side.']
    m.checkP=[{'x':1}]; return m
def m5():
    n=5; k=kin(n); G=k['G']; A,B,Pv,arm,hd=G['A'],G['B'],G['Pv'],G['arm'],G['hand']; bo=10; yf=H/2+bo+.4; Y=yf+T; m=Model(n,'Belt tightener clutch'); L=k['frames'][0]['L'][0]
    f=.52; pin=lambda q:(Pv[0]+f*(hd[0]*cos(q)-hd[1]*sin(q)),Pv[1]+f*(hd[0]*sin(q)+hd[1]*cos(q))); p1,p0=pin(0),pin(G['rel'])
    m.part('base','Base',base(-90,58,-38,46,[('y',-74,38,yf,T)],'507 · No. 5'))
    out=hull2([(0,A[1],17),(0,B[1],22),(Pv[0],Pv[1],12),(p1[0],p1[1],9),(-60,8,6),(30,8,6)])
    m.part('frame','Upright frame',plate(out,T,[(0,A[1],8.3),(0,B[1],8.3),(*Pv,8.3),(*p1,5.3),(*p0,5.3)],[(0,A[1],8,bo),(0,B[1],8,bo),(*Pv,8,3)],[tri([(-10,A[1]-20),(8,A[1]-22),(13,B[1]+24),(-26,B[1]+24)],4)],[(0,A[1]),(0,B[1]),(*Pv,)],(-74,38)),note='print on its back')
    lev=extrude(hull2([(0,0,9),(*arm,8)])+hull2([(0,0,9),(*hd,7)]),6); lev=soft(lev,.8)
    zi=bo-3.0-.3-6+.4 # gap between lever face and idler
    lev=lev+cyl(6,6+zi-.4,0,*arm)+cyl(AX/2,6+zi+H+.5+7.6,0,*arm)-cyl(HOLE/2,20,-1)-cyl(2.7,20,-1,f*hd[0],f*hd[1])+cyl(5.5,24,0,*hd)
    m.part('lev','Tightening lever',lev,'link',note='peg, handle and arm in one piece'); m.part('pt','Tightening pulley B',cord_pulley(G['RT'],hub=7),'link')
    m.part('lock','Lock pin',cham(cyl(6,4)+cyl(2.45,17),[],.1) if False else cyl(6,4)+cyl(2.45,17),'small',note='holds the lever pressed or released')
    m.part('pa','Driving pulley',cord_pulley(G['RA'],True),'driver',note='hexagon up'); m.part('pb','Driven pulley',cord_pulley(G['RB']),'driven'); m.part('crank','Crank arm',crank_hex(),'driver'); m.part('grip','Crank grip',grip(),'small'); std_small(m)
    t=T+bo+.4+H+.5; m.part('axa','Axle, driver',axle(t+6.2+7.6),'steel',note='or an M8 bolt'); m.part('axb','Axle, driven',axle(t+7.6),'steel',note='or an M8 bolt'); m.part('axl','Axle, lever',axle(T+3+.3+6+7.6),'steel',note='or an M8 bolt')
    F=FRONT; m.put('base',np.eye(4)); m.put('frame',F(0,Y,0)); m.put('axa',F(0,Y,A[1])); m.put('axb',F(0,Y,B[1])); m.put('axl',F(Pv[0],Y,Pv[1]))
    m.put('pa',F(0,H/2,A[1]),'a'); crank_on(m,0,A[1],Y-t,'a'); m.put('cap',F(0,Y-t-6.3,A[1])); m.put('pb',F(0,H/2,B[1]),'b'); m.put('cap',F(0,Y-t-.3,B[1]))
    yl=yf-3.3; LV=F(Pv[0],yl,Pv[1]); m.put('lev',LV,'lev',name='lever'); m.put('cap',F(Pv[0],yl-6.2,Pv[1]))
    m.put('pt',fr(FX,FY,FZ,(arm[0],arm[1],yl-H/2)),'i',parent='lever'); m.put('cap',fr(FX,FY,FZ,(arm[0],arm[1],yl-H/2+H+.8)),parent='lever'); m.put('lock',fr(FX,-FY,-FZ,(f*hd[0],f*hd[1],6+4)),parent='lever',show={'e':1})
    m.part('belt','Belt',cord_ring(L/.98*1.0),'belt','TPU',f'round cord loop, {L:.0f} mm; or a 3 mm O-ring cord. Do not stretch-fit: it must hang slack',hidden=True)
    m.variants=dict(id='e',label='Tightening pulley',options=[[1,'Pressed'],[0,'Released']],value=1)
    m.steps=['Push the three axles through the frame from behind and press the frame into the base.','Fit the lever on the lower left axle, handle outwards, and push on a collar. Slip pulley B onto its peg and add a collar.','Fit the two large pulleys, the crank and their collars, and hang the belt round both. It should be slightly loose.','Swing the lever until B presses the belt and put the lock pin through the lever into the frame. Turn the crank: the lower pulley follows. Move the pin to the other hole and it stops.']
    m.checkP=[{'e':1},{'e':0}]; return m
def m6():
    n=6; k=kin(n); G=k['G']; O,P1,P2=G['O'],G['P1'],G['P2']; RS=G['RS']; yf=9; Y=yf+T; L=k['frames'][0]['L'][0]; m=Model(n,'Lever-driven pulley segment')
    m.part('base','Base',base(-86,86,-38,40,[('y',-70,70,yf,T)],'507 · No. 6'))
    out=hull2([(*O,17),(P1[0],P1[1],16),(P2[0],P2[1],16),(-64,8,6),(64,8,6)])
    m.part('frame','Upright frame',plate(out,T,[(*O,8.3),(*P1,8.3),(*P2,8.3)],[(*O,8,3),(*P1,8,3),(*P2,8,3)],[tri([(0,128),(-32,74),(32,74)],5),tri([(-32,28),(32,28),(30,62),(-30,62)],5)],[(*O,),(*P1,),(*P2,)],(-70,70)),note='print on its back')
    Ro=RS+GR; g=vgroove(RS,H/2); ov=G['over']; ea=pi-ov
    body=rev([(0,0),(Ro-.5,0),(Ro,.5),(Ro,H-.5),(Ro-.5,H),(0,H)])&box(-60,60,-60,0,-1,20); body-=(cyl(RS-6,H+2,-1)&box(-60,60,-60,-1,-1,20)); 
    body=body+(cyl(12,H)); 
    for q in range(1,5): a=-pi*q/5; body+=Rot(0,0,degrees(a))*box(8,RS-5,-2.6,2.6,0,7)
    body-=rev([(Ro+1,g[0][1]),(g[1][0],g[1][1]),(g[1][0],g[2][1]),(Ro+1,g[3][1])])
    lb=soft(extrude(SlotCenterToCenter(2*G['lev']-6,12) if False else Rectangle(2*G['lev'],10),H),.8); body+=lb
    for s in (-1,1): e=cyl(9,H,0,s*G['lev'],0); body+=soft(e,1.5)
    for s in (-1,1): a=-(-ov) if False else 0; x,z=s*RS*cos(-ov),-RS*sin(-ov); body-=cyl(3.1,H,H/2-2.6,x,z)
    body+=cyl(10,H+.5); body-=bore('round',H+2)
    m.part('seg','Lever and segment',body,'driver',note='one piece; pockets hold the beads at the belt ends'); m.part('pp','Pulley',cord_pulley(G['RP']),'driven',note='both turn together'); std_small(m)
    t=T+3.4+H+.5; m.part('ax','Axle',axle(t+7.6),'steel',note='or an M8 bolt')
    m.part('belt','Belt with end beads',cord_open(L),'belt','TPU',f'{L:.0f} mm between beads; or 3 mm cord with a knot at each end',hidden=True)
    m.put('base',np.eye(4)); m.put('frame',FRONT(0,Y,0))
    for q,p,j in ((O,'seg','s'),(P1,'pp','p1'),(P2,'pp','p2')): m.put('ax',FRONT(q[0],Y,q[1])); m.put(p,FRONT(q[0],H/2,q[1]),j); m.put('cap',FRONT(q[0],Y-t-.3,q[1]))
    m.steps=['Push the three axles through the frame and press the frame into the base.','Fit the lever and segment on the top axle and the two pulleys below, each with a collar.','Drop one bead of the belt into the left pocket of the segment, lead the belt along the groove, across to the right-hand pulley, under both pulleys, up across itself and along the groove to the right pocket.','Rock the lever: both pulleys swing back and forth together.']
    return m
def m7():
    n=7; k=kin(n); G=k['G']; zl,zu,xm,pw,R=G['zl'],G['zu'],G['xm'],G['pw'],G['R']; xL,xM,xR=G['xs']; m=Model(n,'Belt-shifted reversing gear'); zr=(zl+zu)/2; zbr=zl+20+21.6
    S=lambda x,z,id,j=None:m.put(id,fr(FY,FZ,FX,(x,0,z)),j,P=SHAFT_P)
    so=[('x',-26,26,x-4,T) for x in (xL,xM,xR)]; m.part('base','Base',base(-62,143,-40,40,so,'507 · No. 7'))
    ten=[box(s*14-5.2,s*14+5.2,zbr-.2,zbr+8.2,-1,20) for s in (-1,1)]; sq=box(-5.15,5.15,zr-5.15,zr+5.15,-1,20)
    lowo=hull2([(0,zl,20),(-20,zbr+10,5),(20,zbr+10,5),(-22,8,4),(22,8,4)]); hio=hull2([(0,zl,20),(-20,zbr+10,5),(20,zbr+10,5),(0,zu,14),(-22,8,4),(22,8,4)])
    m.part('sl','Left bearing plate',plate(lowo,T,[(0,zl,HOLE)],tongue=(-26,26),extra=ten)); m.part('sm','Middle bearing plate',plate(hio,T,[(0,zl,14.5),(0,zu,HOLE)],tongue=(-26,26),extra=ten+[sq],cut=[tri([(-7,112),(7,112),(0,128)],2) if False else Pos(0,118)*Circle(5)])); m.part('sr','Right bearing plate',plate(hio,T,[(0,zl,HOLE),(0,zu,HOLE)],tongue=(-26,26),extra=[sq],cut=[Pos(0,118)*Circle(5)]))
    a,b=xL-4,xM+4; br=box(a+8,b-8,-19,19,0,8)
    for s in (-1,1): br+=box(a,b,s*14-5,s*14+5,0,8)
    br=br+cyl(9,14)-cyl(HOLE/2,30,-1); m.part('br','Bridge bearing',br,note='carries the upright shaft; tabs fit both plates')
    hubA=(-20)-(xL+4)-.5; gA=bevel(20,G['Z'],G['m'],9,hubA,'d'); hubB=(xM-4)-20-.5; gB=bevel(20,G['Z'],G['m'],9,hubB,'tube',11.5)
    m.part('ga','Bevel gear A and C, 20 teeth',gA,'driven',note='two alike, keyed to shaft a and the upright shaft'); m.part('gb','Bevel gear B, 20 teeth',gB,'driven',note='keyed to hollow shaft b')
    xt=xm-pw+pw/2-.2; Lt=xt-24; m.part('tb','Hollow shaft b',tube(Lt,7,4.3,6.25),'steel',note='shaft a runs inside it')
    w=pw-1; m.part('pf1','Left pulley, fast on b',flat_pulley(R,w,'tube'),'driven'); m.part('pl','Middle pulley, loose',flat_pulley(R,w,'round'),'link'); m.part('pf2','Right pulley, fast on a',flat_pulley(R,w,'d'),'driven'); m.part('dr','Driving drum',drum(R,40),'driver')
    m.part('sa','Shaft a',shaft(203),'steel',note='or 8 mm rod with a flat filed on it'); m.part('su','Drum shaft',shaft(130),'steel'); m.part('sc','Upright shaft',shaft(108),'steel')
    m.part('rl','Fork rail',rail(xR-xM+8),'frame'); m.part('fk','Belt fork',fork(24.6),'link',note='slides along the rail; both runs of the belt pass through it'); m.part('crank','Crank arm',crank_d(),'driver'); m.part('grip','Crank grip',grip(),'small'); m.part('ptr','Pointer',ptr_d(),'driven'); std_small(m)
    m.put('base',np.eye(4)); m.put('sl',RIGHT(xL-4,0,0)); m.put('sm',RIGHT(xM-4,0,0)); m.put('sr',RIGHT(xR-4,0,0)); m.put('br',UP(0,0,zbr))
    S(xL-4-9,zl,'sa','a'); S(xM-4-9,zu,'su','d'); m.put('sc',UP(0,0,60.5),'c',P=KEY@SHAFT_P)
    m.put('ga',RIGHT(-20-hubA,0,zl),'ga'); m.put('gb',LEFT(20+hubB,0,zl),'gb'); m.put('ga',DOWN(0,0,zl+20+hubA),'gc',P=fr((cos(pi/20),sin(pi/20),0),(-sin(pi/20),cos(pi/20),0),FZ,(0,0,0)))
    m.put('tb',fr(FY,FZ,FX,(24,0,zl)),'b')
    m.put('pf1',RIGHT(xm-pw-w/2,0,zl),'b'); m.put('pl',RIGHT(xm-w/2,0,zl),'l'); m.put('pf2',RIGHT(xm+pw-w/2,0,zl),'a'); m.put('dr',RIGHT(xm-20,0,zu),'d')
    m.put('cap',RIGHT(xL-4-7.5,0,zl),'a'); m.put('cap',RIGHT(xR+4.4,0,zl),'a'); m.put('cap',RIGHT(xm+pw+w/2+1,0,zl),'a'); m.put('cap',RIGHT(xM-4-7.5,0,zu),'d'); m.put('cap',RIGHT(xm+20.4,0,zu),'d'); m.put('cap',RIGHT(xm-20-7.4,0,zu),'d')
    m.put('cap',UP(0,0,zbr+14.3),'c'); m.put('ptr',UP(0,0,150),'c',P=KEY)
    m.put('rl',fr(FX,FY,FZ,(xM-4,0,zr-SQ/2+.1))); m.put('fk',UP(xm,0,zr-SQ/2-3.35),'fx',tx=[1,0,0])
    xc=xR+4.6; m.put('crank',RIGHT(xc,0,zu),'d'); m.put('grip',RIGHT(xc,0,zu),'d',P=fr(FX,FY,FZ,(34,0,8.4))); m.put('cap',RIGHT(xc,0,zu),'d',P=fr(FX,FY,FZ,(34,0,23.3))); m.put('cap',RIGHT(xc+8.3,0,zu),'d')
    L=k['frames'][0]['L'][0]; m.part('belt','Flat belt',flat_ring(L),'belt','TPU',f'{L:.0f} mm loop, 9 mm wide',hidden=True); m.variants=dict(id='f',label='Belt on',options=[[-1,'Left'],[0,'Middle'],[1,'Right']],value=1)
    m.steps=['Press the left and middle plates into the base with the bridge between them, tabs in the slots.','Key gear B onto the hollow shaft, pass the shaft through the middle plate and key the left pulley onto its other end.','Slide shaft a through everything: gear A on the left, then the hollow shaft, the loose pulley, the right pulley and a collar. Add the right plate with the fork rail, the fork already on it.','Drop the upright shaft through the bridge with gear C below, half a tooth round from A and B, and a collar above.','Fit the drum, its shaft, the crank and the belt, with both runs of the belt in the fork.','Turn the crank and slide the fork: right runs the upright shaft one way, middle stops it, left reverses it.']
    m.checkP=[{'f':1},{'f':0},{'f':-1}]; m.mesh=[('ga','gb'),('ga','ga')]; return m
def ptr_d(): s=extrude(hull2([(0,0,8),(22,0,4)]),6); return soft(s,.8)-dbore(12,-1)
def two(n,title,cu,cd,Lb,withfork,notes,steps):
    G=kin(n)['G']; zl,zu,xs=G['zl'],G['zu'],G['xs']; m=Model(n,title); zr=(zl+zu)/2; sq=box(-5.15,5.15,zr-5.15,zr+5.15,-1,20)
    m.part('base','Base',base(-68,68,-46,46,[('x',-34,34,s*xs-4,T) for s in (-1,1)],f'507 · No. {n}'))
    o=hull2([(0,zu,15),(0,zr,20),(-30,8,4),(30,8,4)]); m.part('sd','Bearing plate',plate(o,T,[(0,zl,HOLE),(0,zu,HOLE)],tongue=(-34,34),extra=[sq],cut=[Pos(s*0,zz)*Circle(6) for s,zz in ((0,122),(0,77))]),note='two alike')
    m.part('cu',notes[0],cu,'driver',note=notes[1]); m.part('cd',notes[2],cd,'driven',note=notes[3]); w=notes[4]
    m.part('sh','Shaft',shaft(2*xs+8+9+18),'steel',note='two alike; or 8 mm rod with a flat filed on it'); m.part('rl','Tie bar',rail(2*xs+8),note='squares the frame'+(' and guides the fork' if withfork else ''))
    m.part('crank','Crank arm',crank_d(),'driver'); m.part('grip','Crank grip',grip(),'small'); m.part('ptr','Pointer',ptr_d(),'driven'); std_small(m)
    m.part('belt','Flat belt',flat_ring(Lb),'belt','TPU',f'{Lb:.0f} mm loop, 9 mm wide',hidden=True)
    m.put('base',np.eye(4)); 
    for s in (-1,1): m.put('sd',RIGHT(s*xs-4,0,0))
    m.put('rl',fr(FX,FY,FZ,(-xs-4,0,zr-SQ/2+.1)))
    Ls=2*xs+8+27; m.put('sh',fr(FY,FZ,FX,(-xs-4-18,0,zu)),'a',P=SHAFT_P); m.put('sh',fr(FY,FZ,FX,(xs+4+18-Ls,0,zl)),'b',P=SHAFT_P)
    m.put('cu',RIGHT(-w/2,0,zu),'a'); m.put('cd',LEFT(w/2,0,zl),'b',-1)
    xc=-xs-4.5; m.put('crank',LEFT(xc,0,zu),'a',-1); m.put('grip',LEFT(xc,0,zu),'a',-1,P=fr(FX,FY,FZ,(34,0,8.4))); m.put('cap',LEFT(xc,0,zu),'a',-1,P=fr(FX,FY,FZ,(34,0,23.3))); m.put('cap',LEFT(xc-8.3,0,zu),'a',-1); m.put('cap',RIGHT(xs+4.4,0,zu),'a')
    m.put('ptr',RIGHT(xs+4.5,0,zl),'b'); m.put('cap',RIGHT(xs+4.5+6.2,0,zl),'b'); m.put('cap',LEFT(-xs-4.4,0,zl),'b',-1)
    gap=(2*(xs-4)-w)/2-.4
    if gap>2: m.part('sp','Spacer ring',tube(gap,7),'small',note='centres the pulleys between the plates'); 
    for z in (zu,zl):
        for s in (-1,1): m.put('sp',RIGHT(w/2+.2 if s>0 else -w/2-.2-gap,0,z))
    if withfork: m.part('fk','Belt fork',fork(22.6),'link',note='slides along the bar; both runs of the belt pass through it'); m.put('fk',UP(0,0,zr-SQ/2-3.35),'fx',tx=[1,0,0])
    m.steps=steps; return m
def turned(prof): return soft(rev([(0,prof[0][0])]+[(r,z) for z,r in prof]+[(0,prof[-1][0])]),.0001) if False else rev([(0,prof[0][0])]+[(r,z) for z,r in prof]+[(0,prof[-1][0])])
def m8():
    k=kin(8,{'s':0}); G=k['G']; w=G['w']; r1=G['r1']; r2=list(reversed(G['r2']))
    def st(rs):
        pr=[]
        for i,r in enumerate(rs): z=i*w; pr+=[(z,r-.4),(z+.4,r-.05),(z+w/2,r+.1),(z+w-.4,r-.05),(z+w,r-.4)]
        return turned(pr)-bore('d',4*w)
    m=two(8,'Stepped speed pulleys',st(r1),st(r2),G['L'],False,['Driving pulley, 4 steps','print with the largest step down','Driven pulley, 4 steps','fitted the other way round; radii matched so one belt fits every step',4*w],
      ['Press one bearing plate into the base. Slide the stepped pulleys onto their shafts, with a spacer ring at each end, the largest step of one opposite the smallest of the other.','Put the belt round both, then fit the tie bar and the second plate.','Add the crank, pointer and collars.','To change speed, stop, and roll the belt to the next pair of steps.'])
    m.variants=dict(id='s',label='Belt on step',options=[[i,str(i+1)] for i in range(4)],value=1); return m
def cones(n):
    k=kin(n); G=k['G']; pf=k['prof']; up=[(x+40,r) for x,r,_ in pf]; dn=[(40-x,r) for x,_,r in reversed(pf)]; ends=[(z,r) for z,r in up]; L=k['frames'][0]['L'][0]; Lm=min(kin(n,{'m':0,'f':f})['frames'][0]['L'][0] for f in (0,50,100))
    def c(p): return rev([(0,0)]+[(r,z) for z,r in p]+[(0,80)])-bore('d',80)
    sh=n==10
    m=two(n,'Cone pulleys' if n==9 else 'Shaped cone pulleys',c(up),c(dn),Lm,True,['Driving cone','print wide end down','Driven cone','print wide end down'+('; not the same curve as the driving cone' if sh else '; same as the driving cone'),80],
      ['Press one bearing plate into the base. Slide the cones onto their shafts, with a spacer ring at each end, wide end of one opposite the narrow end of the other.','Put the belt round both cones and through the two slots of the fork, slide the fork onto the tie bar, then fit the second plate.','Add the crank, pointer and collars.','Turn the crank and slide the fork: the speed changes smoothly'+(', and the belt stays equally tight all the way.' if sh else '. The belt is 3 to 4 mm tighter at the ends than in the middle; TPU takes that up.')])
    m.variants=None; m.checkP=[{'m':0,'f':0},{'m':0,'f':50},{'m':0,'f':100}]; return m
MODELS={1:lambda:pair(1),2:lambda:pair(2),3:m3,4:m4,5:m5,6:m6,7:m7,8:m8,9:lambda:cones(9),10:lambda:cones(10)}
