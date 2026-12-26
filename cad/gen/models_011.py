"""Movements 11-40"""
from kit import *
from models_001 import Model,kin,FRONT,RIGHT,LEFT,DOWN,UP,FX,FY,FZ,fr,T,std_small,crank_on,ptr_d
import re,json,os
from shapes import involute
SH=json.loads(re.search(r'SHAPES=(\{.*\});',open(os.path.dirname(os.path.abspath(__file__))+'/../../src/sims_dy_shapes.js').read(),re.S).group(1))
I=np.eye(4); HEX='hexagon up, drives the crank'; BOLT='or an M8 bolt'
poly=lambda pts:make_face(Polyline(*[tuple(p) for p in pts],close=True))
def D(cut,h=60,z=-1): return cut
# ---------- gears ----------
def teeth(Z,m,back=.2,add=1.0,ded=1.25,off=0,thin=1):
    P=involute(Z,m,add=add,ded=ded,back=back); P=P[:1]+P[1::thin] if thin>1 else P; pts=[]
    for i in range(Z):
        c=i*2*pi/Z+off
        for r,h in P: pts.append((r*cos(c-h),r*sin(c-h)))
        for r,h in reversed(P): pts.append((r*cos(c+h),r*sin(c+h)))
    return pts
def spur(Z,m,w,bk='round',hub=9,crank=False,n=4,back=.2,up=.5):
    p=extrude(poly(teeth(Z,m,back)),w); rf=m*Z/2-1.25*m
    if rf>19: p-=cyl(rf-3.2,w+2,-1); p+=web(n,hub,rf-2.6,hub+1.4,rf-4,3.6,3,w-3); p+=cyl(hub,w+up)
    elif up: p+=cyl(min(hub,rf-.6),w+up)
    if crank: p+=hexa(15,6,w+up)
    return p-bore(bk,w+20)
def noncirc(pts,w,crank=False,hub=9,holes=(),up=.5):
    p=extrude(poly(pts),w)
    for x,y,r in holes: p-=cyl(r,w+2,-1,x,y)
    p+=cyl(hub,w+up)
    if crank: p+=hexa(15,6,w+up)
    return p-bore('round',w+20)
def legs(x0,x1,z=8,r=6): return [(x0+r,z,r),(x1-r,z,r)]
def twin(n,title,A,B,pa,pb,W,notes,steps,win=True,bo=3,yf=9,extra=lambda m:None,h=None,feet=None):
    """two wheels on fixed axles in one upright plate; a carries the crank"""
    m=Model(n,title); f0,f1=feet or (min(A[0],B[0])-18,max(A[0],B[0])+18)
    m.part('base','Base',base(f0-26,f1+26,-40,40,[('y',f0,f1,yf,T)],f'507 · No. {n}'),note='the frame plate pushes into the raised slot')
    o=hull2([(*A,16),(*B,16)]+legs(f0,f1)); mx=(A[0]+B[0])/2; zt=min(A[1],B[1])
    cut=[Pos(mx,(24+zt-19)/2)*RectangleRounded(abs(B[0]-A[0])+4,zt-19-24,5)] if win else []
    m.part('frame','Upright frame',plate(o,T,[(*A,8.3),(*B,8.3)],[(*A,8,bo),(*B,8,bo)],cut,[A,B],(f0,f1)),note='print on its back; hexagon pockets hold the axle heads')
    top=T+bo+.4+W+.5; m.part('pa',notes[0],pa,'driver',note=HEX); m.part('pb',notes[1],pb,'driven',note=notes[2] if len(notes)>2 else '')
    m.part('crank','Crank arm',crank_hex(),'driver',note='socket fits over the hexagon'); m.part('grip','Crank grip',grip(),'small',note='spins on the crank peg')
    m.part('axa','Long axle',axle(top+6.2+7.6),'steel',note=BOLT); m.part('axb','Short axle',axle(top+7.6),'steel',note=BOLT); std_small(m)
    Y=yf+T; y=yf-bo-.4; m.put('base',I); m.put('frame',FRONT(0,Y,0)); m.put('axa',FRONT(A[0],Y,A[1])); m.put('axb',FRONT(B[0],Y,B[1]))
    m.put('pa',FRONT(A[0],y,A[1]),'a'); m.put('cap',FRONT(A[0],Y-top-6.3,A[1])); crank_on(m,A[0],A[1],Y-top,'a'); m.put('pb',FRONT(B[0],y,B[1]),'b'); m.put('cap',FRONT(B[0],Y-top-.3,B[1]))
    extra(m); m.steps=steps; return m
AXS='Push the two axles through the frame from behind until their heads sit in the hexagon pockets, then press the frame into the base.'
CRK='Fit the crank over the hexagon, push on both collars, and add the grip with its own collar.'
def m24():
    G=kin(24)['G']; return twin(24,'Spur gears',G['A'],G['B'],spur(20,2.5,10,crank=True),spur(28,2.5,10),10,['Driving gear, 20 teeth','Driven gear, 28 teeth','module 2.5, 20° pressure angle'],[AXS,'Slide the gears on, flat side towards the frame, so that the teeth mesh.',CRK,'Turn the crank: five turns of the driver make 3.6 turns of the larger gear.'])
def m30():
    G=kin(30)['G']; p=SH['30']['a']; h=[(17.5*cos(a),17.5*sin(a),5) for a in (0,pi/2,pi,3*pi/2)]; mk=lambda c:noncirc(p,10,c,holes=h)
    return twin(30,'Square gears',G['A'],G['B'],mk(1),mk(0),10,['Driving square gear, 36 teeth','Driven square gear, 36 teeth','same outline as the driver; every tooth is cut to roll exactly'],[AXS,'Slide the driver on. Set the other gear with the middle of a flat side facing a corner of the driver, then mesh them.',CRK,'Turn the crank steadily: the second gear speeds up and slows down four times a turn.'],win=False)
def m33():
    G=kin(33)['G']; p=SH['33']['a']; h=[(0,s*21,6.5) for s in (-1,1)]; mk=lambda c:noncirc(p,10,c,holes=h)
    return twin(33,'Oval gears',G['A'],G['B'],mk(1),mk(0),10,['Driving oval gear, 30 teeth','Driven oval gear, 30 teeth','same outline as the driver'],[AXS,'Slide the driver on with its long axis upright. Fit the other gear with its long axis level, so the point of one meets the flat of the other.',CRK,'Turn the crank steadily: the second gear has two quick and two slow spells in each turn.'],win=False)
def m38():
    G=kin(38)['G']; return twin(38,'Steady and varied motion from sector gears',G['A'],G['B'],noncirc(SH['38']['a'],10,1),noncirc(SH['38']['b'],10),10,['Driving sector gear','Driven sector gear','mirror partner of the driver; not interchangeable'],[AXS,'Slide the driver on. Mesh the other gear so that its large sector will meet the small sector of the driver.',CRK,'Turn the crank: the second gear keeps the same speed for two thirds of the turn, then runs slow, then fast.'],win=False)
def m32():
    G=kin(32)['G']; ra,rb=G['ra'],G['rb']; W=10
    def wheel(R,c,n):
        p=soft(cyl(R,W),.5)-cyl(R-5,W+2,-1); p+=web(n,9,R-4,10.5,R-5.6,3.6,3,6); p+=cyl(9,W+.5)
        if c: p+=hexa(15,6,W+.5)
        return p-bore('round',40)
    d=wheel(ra-2.6,1,3)
    def ex(m): m.part('ty','Rubber tyre',tube(W,ra,ra-2.6),'belt','TPU','stretches over the driving wheel; a wide rubber band works too'); m.put('ty',FRONT(G['A'][0],9-3.4,G['A'][1]),'a')
    m=twin(32,'Friction wheels',G['A'],G['B'],d,wheel(rb,0,4),W,['Driving wheel','Driven wheel','plain rim'],[AXS,'Stretch the tyre over the smaller wheel, then slide both wheels on. The tyre should just press the larger wheel.',CRK,'Turn the crank: grip alone carries the drive, and the wheels turn opposite ways.'],extra=ex); m.hw=['If the wheels slip, wind one turn of tape under the tyre to press them closer.']; return m
# ---------- tackles ----------
HS=8; YP=13.0
def sheave(r,bk):
    Ro=r+1.5; a=r-2.12; b=a+.7; e=Ro-a; prof=[(0,0),(Ro,0),(Ro,4-e),(b,3.3),(b,4.7),(Ro,4+e),(Ro,8),(0,8)]; p=rev(prof)
    if r>=20: ri=r-6; p-=cyl(ri,10,-1); p+=web(4,8.5,ri+1,10,ri-.6,3.2,2.6,8)
    elif r>=13:
        for k in range(3): p-=cyl(1.6,10,-1,(r*.5+3)*cos(k*2*pi/3),(r*.5+3)*sin(k*2*pi/3))
    return p-(bore('round',10) if bk=='round' else cyl(3.25,12,-1))
def cheeks(up,dn,ext=0,axle=True):
    c=[(0,0,6.6)]+([(0,up,4.6)] if up else [])+([(0,-dn,4.6)] if dn else []); o=hull2(c); a=soft(extrude(o,2.6),.4); b=soft(extrude(o,2.6),.4)
    a+=cyl(3,14.6); b-=cyl(3.05,9,-1)
    for y,e in ((up,ext),(-dn,0)):
        if y: a+=cyl(2.5,14.6+e,0,0,y); b-=cyl(2.55,9,-1,0,y)
    return a,b
def loadbody(w,h,lug,t=16): # hangs from a post: hole centre is lug above z=h
    p=soft(box(-w/2,w/2,-t/2,t/2,0,h),1.2); p+=box(-4.4,4.4,-3.8,3.8,h-1,h+lug)+Pos(0,3.8,h+lug)*Rot(90,0,0)*Cylinder(4.4,7.6,align=(Align.CENTER,Align.CENTER,Align.MIN)); return p-Pos(0,20,h+lug)*Rot(90,0,0)*cyl(2.8,40)
def pullring(R=9.5): # the cord is tied through the small eye
    p=cyl(R,4)-cyl(R-3.4,6,-1)+box(-3.5,3.5,R-3,R+4,0,4); return p-cyl(1.7,9,-1,0,R+.9)
def gantry(xs0,xs1,fixed,pegs,n,yp=None,bosstop=4.4,pegend=-5.6,mast=(),ztop=206,ybase=(-40,44)):
    """back frame: portal with a mast to every fixed axle; pegs for the tied ends stand out to the viewer"""
    yf=yp or YP; H0=ztop-2; o=Pos((xs0+xs1)/2,2+H0/2)*RectangleRounded(xs1-xs0,H0,6); o-=Pos((xs0+xs1)/2,(24+ztop-20)/2)*RectangleRounded(xs1-xs0-24,ztop-20-24,8)
    for x,z,b in fixed: o+=Pos(x,z)*Circle(12); o+=Pos(x,(z+ztop-15)/2)*Rectangle(12,abs(ztop-15-z)+.01)
    for x,z in pegs:
        if z<ztop-20: o+=Pos(x,z)*Circle(7); o+=Pos(x,(z+ztop-15)/2)*Rectangle(9,ztop-15-z)
    for m in mast: o+=m
    p=plate(o,T,[(x,z,8.3) for x,z,b in fixed],[(x,z,7,yf-b) for x,z,b in fixed],[],[(x,z) for x,z,b in fixed],(xs0,xs1))
    for x,z in pegs: h=yf+T-pegend; p+=cyl(3,h,0,x,z)+rev([(0,h-3.4),(3,h-3.4),(4.6,h-1.8),(4.6,h),(0,h)]).moved(Location((x,z,0)))
    return p,yf
def tackle(n,title,steps,ext={},bars=None,pegend=-5.6,xpad=0,names={}):
    k=kin(n); G=k['G']['rig']; f=k['frames'][0]; y=f['y']; sh=y['sh']; blk=y.get('blk') or {}; m=Model(n,title); tail=f['tail']
    fx=[(s['c'][0],s['c'][1],4.4) for s in sh.values() if s.get('fix')]; pegs=[tuple(p) for p in G.get('pegs') or []]
    x0,x1=G['roof'][0]-xpad,G['roof'][1]+xpad; pl,yf=gantry(x0,x1,fx,pegs,n,pegend=pegend); Y=yf+T
    m.part('base','Base',base(x0-16,x1+16,-42,yf+T+20,[('y',x0,x1,yf,T)],f'507 · No. {n}')); m.part('frame','Gantry',pl,note='print on its back; pegs stand up'); m.put('base',I); m.put('frame',FRONT(0,Y,0))
    done={}; L=yf-4.4+T+.4+8+7.8
    m.part('ax','Axle',axle(L),'steel',note=BOLT) if fx else None; std_small(m)
    for key,s in sh.items():
        r=s['r']; x,z=s['c']; fix=s.get('fix'); pid=f"pul{r:g}{'f' if fix else 'm'}"
        if pid not in m.parts: m.part(pid,f"Sheave {2*r:g} mm"+(', fixed' if fix and any(q['r']==r and not q.get('fix') for q in sh.values()) else ''),sheave(r,'round' if fix else 'pin'),'link' if fix else 'driven')
        if fix: m.put('ax',FRONT(x,Y,z)); m.put(pid,FRONT(x,4,z),'s'+key); m.put('cap',FRONT(x,-4.4,z))
        elif key in blk:
            up,dn=blk[key]; e=ext.get(key,0); bid=f'b{up:g}_{dn:g}_{e}'
            if bid+'a' not in m.parts: a,b=cheeks(up,dn,e); nb=['','Second block, ','Third block, '][len([q for q in m.parts if q[0]=='b' and q[-1]=='b' and '_' in q])]; nm=(nb or 'Block, '); m.part(bid+'a',nm+'back cheek with pins',a,'frame' if False else 'small'); m.part(bid+'b',nm+'front cheek',b,'small',note='presses onto the pins; a drop of glue holds it')
            j='z'+key; m.put(bid+'a',FRONT(x,7,0),j,name='B'+key,tx=[0,0,1]); m.put(bid+'b',fr(FX,FY,FZ,(0,0,11.5)),parent='B'+key); m.put(pid,fr(FX,FY,FZ,(0,0,3)),'s'+key,parent='B'+key)
    if y.get('bar'): # all three lower sheaves hang in one load bar
        a,b,z=y['bar']; low=[(key,s) for key,s in sh.items() if not s.get('fix') and key not in blk]; o=hull2([(a+7,0,7),(b-7,0,7)]); A=soft(extrude(o,2.6),.4); Bk=soft(extrude(o,2.6),.4); 
        for key,s in low: A+=cyl(3,14.6,0,s['c'][0],0); Bk-=cyl(3.05,9,-1,s['c'][0],0)
        m.part('bara','Load bar, back',A,'driven'); m.part('barb','Load bar, front',Bk,'driven',note='presses onto the pins; a drop of glue holds it'); m.put('bara',FRONT(0,7,z),'d',name='bar',tx=[0,0,1]); m.put('barb',fr(FX,FY,FZ,(0,0,11.5)),parent='bar')
        for key,s in low: m.put(f"pul{s['r']:g}m",fr(FX,FY,FZ,(s['c'][0],0,3)),'s'+key,parent='bar')
    if y.get('load'):
        x,zt,w,h=y['load']; ties=y.get('ties')
        if ties: # cords are knotted inside the load
            b=soft(box(-w/2,w/2,-7,7,0,h),1.2)
            for t in ties: b-=cyl(1.9,30,h-12,t-x,0); b-=box(t-x-4,t-x+4,-9,9,h-15,h-7)
            m.part('load','Load',b,'driven',note='knot the cords inside the windows'); m.put('load',UP(x,0,zt-h),'d',tx=[0,0,1])
        else:
            key=next((k_ for k_ in blk if blk[k_][1] and abs(sh[k_]['c'][0]-x)<1e-6),None)
            if key: zp=sh[key]['c'][1]-blk[key][1]; hh=h-3; m.part('load','Load',loadbody(w,hh,8),'driven',note='hangs on the lower pin of the block; fit it before the front cheek'); m.put('load',UP(x,0,zp-8-hh),'d',tx=[0,0,1])
            else: b=soft(box(-w/2,w/2,-8,8,0,h),1.2)-cyl(1.9,60,-1)-cyl(4,h-6,-1); m.part('load','Load',b,'driven',note='pass the cord through and knot it underneath'); m.put('load',UP(x,0,zt-h),'d',tx=[0,0,1])
    dr=G.get('dir') or [0,-1]; m.part('ring','Pull ring',pullring(),'driver'); m.put('ring',FRONT(tail[0],2,tail[1]-10.4),'te',tx=[dr[0],0,dr[1]])
    ls=sorted(round((l+45)/10)*10 for l in f['L']); m.hw=[('One length' if len(ls)==1 else f'{len(ls)} lengths')+' of 3 mm braided cord: '+', '.join(f'{l} mm' for l in ls)+' (knots included).','A few coins or a nut taped to the load, so its weight keeps the cords tight.']
    m.steps=steps; return m
S1='Push the axle through the gantry from behind and press the gantry into the base. Slip the fixed pulley on and add a collar.'
S2='Build each moving block: sheave on the middle pin of the back cheek, load on the lower pin, then press on the front cheek.'
def m12(): return tackle(12,'Fixed pulley',[S1,'Tie the load to one end of the cord, lead it over the pulley and tie the ring to the other end.','Pull the ring: the load rises exactly as far as your hand moves.'])
def m13(): return tackle(13,'Movable pulley',[S1,S2,'Tie the cord to the peg at the top right, lead it down under the block, up over the fixed pulley, and tie on the ring.','Pull: the load rises half as far as your hand moves, with half the effort.'])
def m16(): return tackle(16,'Spanish barton',[S1,S2,'Short cord: from the top of the upper block, over the fixed pulley, down to the top of the load block.','Long cord: from the peg, down under the load block, up over the upper block, to the ring.','Pull: the hand moves four times as far as the load.'],xpad=2)
def m17(): return tackle(17,'Spanish barton, second form',[S1,S2,'Long cord: from the peg, under the load block, up over the fixed pulley, down to the top of the upper block.','Short cord: from the long upper pin of the load block, in front of the other cord, over the upper block, to the ring.','Pull: the hand moves almost five times as far as the load.'],ext={'P':7},xpad=2)
def m18(): return tackle(18,'Two fixed pulleys and one movable',['Push both axles through the gantry and press it into the base. Fit the two fixed pulleys with collars.',S2,'Tie the cord to the top pin of the block. Lead it over the lower fixed pulley, down under the block, up over the top pulley, and tie on the ring.','Pull: the hand moves three times as far as the load.'])
def m19(): return tackle(19,'Compound tackle, 26 to 1',[S1,'Press the three lower sheaves between the two halves of the load bar. Build the two hanging blocks the same way.','Each cord runs from its tie down under a sheave of the bar and up over the pulley above it, to the next hanging block. The last one ends at the ring.','Pull: the load moves 1 mm for every 26 mm of cord.'],pegend=-4.6)
def m20(): return tackle(20,'Tackle with three cords on the load',[S1,'Build the two hanging blocks.','Knot the three cords in the load. Lead the right one over the fixed pulley to the first block, the middle one over that block to the second, and the left one over the second block to the ring.','Pull: the hand moves seven times as far as the load.'])
def m21(): return tackle(21,'Tackle with two cords on the load',[S1,'Build the hanging block.','Knot both cords in the load. Lead one over the fixed pulley to the top of the block, the other over the block to the ring.','Pull: the hand moves three times as far as the load.'])
def m22(): return tackle(22,'Three movable pulleys, each with its own cord',[S1,S2,'Tie the three cords to the pegs. Lead each one under a block and tie it to the lower pin of the next block up. The last cord goes over the fixed pulley to the ring.','Pull: each block halves the effort, eight to one in all.'])
def m14():
    k=kin(14); G=k['G']; r,zu,zl,p=G['r'],G['zU'],G['zL'],G['p']; f=k['frames'][0]; m=Model(14,'Blocks and tackle'); xi=32
    m.part('base','Base',base(-64,64,-42,42,[('x',-22,22,xi,T),('x',-22,22,-xi-T,T)],'507 · No. 14'))
    o=hull2([(0,zu,17),(-16,8,6),(16,8,6)]); pl=plate(o,T,[(0,zu,8.3)],[(0,zu,8,xi-1.5*p-.3)],[Pos(0,96)*RectangleRounded(14,92,6),],[(0,zu)],(-22,22)); h=T+15; pl+=cyl(3,h,0,r,zu-20)+rev([(0,h-3.4),(3,h-3.4),(4.6,h-1.8),(4.6,h),(0,h)]).moved(Location((r,zu-20,0))); o2=hull2([(r,zu-20,7),(0,zu,12)]); pl+=extrude(o2,T)-cyl(4.15,60,-1,0,zu)-Pos(0,zu)*hexa(13.15,4.3)
    m.part('sd','Standard',pl,note='two alike; the cord is tied to the peg of the left one'); m.part('sh','Sheave 30 mm',cord_pulley(r,hub=8),'link',note='six alike') if False else None
    def sv(bk): 
        q=cord_pulley(r,hub=8); q&=cyl(40,H,0); q=q+cyl(5,H) if bk=='pin' else q; return q-(cyl(3.25,40,-1) if bk=='pin' else cyl(HOLE/2,40,-1))
    m.part('su','Sheave, upper block',sv('round'),'link'); m.part('sl','Sheave, lower block',sv('pin'),'driven'); std_small(m)
    m.part('ax','Axle',axle(2*xi+2*T+7.8),'steel',note=BOLT); m.put('base',I); m.put('sd',RIGHT(-xi-T,0,0)); m.put('sd',LEFT(xi+T,0,0)); m.put('ax',RIGHT(-xi-T,0,zu)); m.put('cap',RIGHT(xi+T+.2,0,zu))
    W=3*p; ci=W/2+.3; dn=25; o=hull2([(0,0,6.6),(0,-dn,5)]); a=soft(extrude(o,2.6),.4)+cyl(3,2*ci+5.2+.6)+cyl(3,2*ci+5.2+.6,0,0,-dn); b=soft(extrude(o,2.6),.4)-cyl(3.05,9,-1)-cyl(3.05,9,-1,0,-dn)
    m.part('ca','Lower block, cheek with pins',a,'small'); m.part('cb','Lower block, second cheek',b,'small',note='presses onto the pins; a drop of glue holds it')
    m.put('ca',RIGHT(-ci-2.6,0,zl),'d',name='blk',tx=[0,0,1]); m.put('cb',fr(FX,FY,FZ,(0,0,2.6+2*ci+.1)),parent='blk')
    for i in range(3): m.put('su',RIGHT((i-1)*p-H/2,0,zu),'u%d'%i,-1); m.put('sl',fr(FX,FY,FZ,(0,0,ci+2.6+(i-1)*p-H/2)),'l%d'%i,-1,parent='blk')
    ld=soft(box(-ci+.6,ci-.6,-9,9,0,24),1.2); ld+=box(-ci+.6,ci-.6,-4.5,4.5,23,31)+Pos(-ci+.6,0,31)*Rot(0,90,0)*cyl(4.5,2*ci-1.2); ld-=Pos(-40,0,31)*Rot(0,90,0)*cyl(3.25,80); m.part('load','Load',ld,'driven',note='hangs on the lower pin'); m.put('load',UP(0,0,zl-dn-31),'d',tx=[0,0,1])
    t=f['belts'][0]['pts'][-1] if f.get('belts') else [2*p,r,120]; m.part('ring','Pull ring',pullring(6),'driver'); m.put('ring',FRONT(2*p,r+2,120-6.9),'te',tx=[0,0,-1])
    m.hw=[f"One length of 3 mm braided cord: {round((f['L'][0]+50)/10)*10} mm (knots included).",'A few coins or a nut taped to the load, so its weight keeps the cord tight.']
    m.steps=['Press one standard into the base. Push the axle through it, slip on the three upper sheaves, add the second standard and a collar.','Build the lower block: three sheaves on the upper pin, the load on the lower pin, then press on the second cheek.','Tie the cord to the back peg of the left standard. Lead it under the first lower sheave, over the first upper sheave, and so on to the right. Tie the ring to the free end.','Pull: six strands share the load, so the hand moves six times as far as the load.']; return m
def m15():
    k=kin(15); G=k['G']; u,zu,zl,w=G['u'],G['zU'],G['zL'],G['w']; m=Model(15,"White's pulleys"); f=k['frames'][0]; yf=28; Y=yf+T
    m.part('base','Base',base(-64,64,-42,58,[('y',-50,50,yf,T)],'507 · No. 15'))
    pl,_=gantry(-50,50,[(0,zu,14.2)],[],15,yp=yf); pk=(-u,G['tie']); pl+=extrude(Pos(pk[0],(pk[1]+zu)/2)*Rectangle(10,zu-pk[1])+Pos(*pk)*Circle(8),T)-cyl(4.15,60,-1,0,zu)-Pos(0,zu)*hexa(13.15,4.3); h=Y-13.75+4.5; pl+=cyl(3,h,0,*pk)+rev([(0,h-3.2),(3,h-3.2),(4.4,h-1.8),(4.4,h),(0,h)]).moved(Location((*pk,0)))
    m.part('frame','Gantry',pl,note='print on its back')
    def block(ks,b): # largest groove on the bed
        pr=[(0,0)]; z=0
        for i,kk in enumerate(sorted(ks,reverse=True)): Rp=kk*u; Ro=Rp+2.2; g=vgroove(Rp,5.5+11*i); pr+=[(Ro,11*i),(Ro,g[0][1]+1),(g[1][0],g[1][1]),(g[2][0],g[2][1]),(Ro,g[3][1]-1),(Ro,11*i+11)]
        pr+=[(0,33)]; p=rev(pr)
        for q in range(4): a=q*pi/2+pi/4; R=ks[-1]*u; p-=cyl(4.6 if ks[-1]==6 else 3.6,8,-1,R*.66*cos(a),R*.66*sin(a))
        return p-cyl(b,50,-1)
    m.part('up','Upper block, grooves 2 : 4 : 6',block([2,4,6],HOLE/2),'link',note='one solid piece'); m.part('lo','Lower block, grooves 1 : 3 : 5',block([1,3,5],3.25),'driven',note='one solid piece'); std_small(m)
    m.part('ax','Axle',axle(T+yf-14.2+.4+33.4+7.6),'steel',note=BOLT)
    m.put('base',I); m.put('frame',FRONT(0,Y,0)); m.put('ax',FRONT(0,Y,zu)); m.put('up',fr(FX,-FZ,FY,(0,-19.25,zu))@I,'up',-1); m.put('cap',FRONT(0,-19.6,zu))
    dn=45; o=hull2([(0,0,6.6),(0,-dn,4.8)]); a=soft(extrude(o,2.6),.4); a+=cyl(3,2.6+33.8+3.2)+cyl(3,2.6+33.8+3.2,0,0,-dn); b=soft(extrude(o,2.6),.4)-cyl(3.05,9,-1)-cyl(3.05,9,-1,0,-dn); m.part('ca','Lower block, back cheek with pins',a,'small'); m.part('cb','Lower block, front cheek',b,'small',note='presses onto the pins; a drop of glue holds it')
    yb=14.2+2.6; m.put('ca',FRONT(0,19.25+.3-0+0 if False else 19.25+.3+2.6,zl),'d',name='blk',tx=[0,0,1]); return m,dict(zl=zl,dn=dn,f=f,Y=Y)
def m15b():
    m,q=m15(); zl,dn,f=q['zl'],q['dn'],q['f']
    # lower grooves 5,3,1 lie at y=-8.25, 2.75, 13.75: the block spans y=-13.75..19.25
    m.put('lo',fr(FX,-FY,-FZ,(0,0,2.6+.3+33)),'lo',-1,parent='blk'); m.put('cb',fr(FX,FY,FZ,(0,0,2.6+.3+33+.4)),parent='blk')
    ld=soft(box(-22,22,-16,16,0,15),1.2); ld-=Pos(0,40,9)*Rot(90,0,0)*cyl(3.2,80); m.part('load','Load',ld,'driven',note='held between the cheeks by the lower pin'); m.put('load',UP(0,2.75,zl-dn-9),'d',tx=[0,0,1])
    t=f['tail'] if f.get('tail') else None; m.part('ring','Pull ring',pullring(),'driver'); m.put('ring',FRONT(-42,-14,120-10.4),'te',tx=[0,0,-1])
    m.hw=[f"One length of 3 mm braided cord: {round((f['L'][0]+50)/10)*10} mm (knots included).",'A few coins or a nut taped to the load, so its weight keeps the cord tight.']
    m.steps=['Push the axle through the gantry and press the gantry into the base. Slip the upper block on, smallest groove to the back, and add a collar.','Build the lower block: solid pulley on the middle pin, load on the lower pin, then press on the front cheek.','Tie the cord to the peg at the back. Lead it round groove 1 below, groove 2 above, 3 below, and so on to groove 6, coming towards you each time. Tie on the ring.','Pull: because the grooves grow as 1 : 2 : 3 : 4 : 5 : 6, each block turns as one piece and no strand slips.']; return m
# ---------- belts ----------
def m11():
    k=kin(11); G=k['G']; RL,RU,zl,zu=G['RL'],G['RU'],G['zL'],G['zU']; xc,yc=RL+.6,RU+.6; m=Model(11,'Quarter-twist belt'); L=k['frames'][0]['L'][0]; yf=10.4; xl,xr=-38,64
    m.part('base','Base',base(-54,92,-42,54,[('y',xc-15,xc+15,yf,T),('x',yc-15,yc+15,xl,T),('x',yc-15,yc+15,xr,T)],'507 · No. 11'))
    m.part('brk','Lower bracket',plate(hull2([(xc,zl,15),(xc-10,8,5),(xc+10,8,5)]),T,[(xc,zl,8.3)],[(xc,zl,8,4)],[],[(xc,zl)],(xc-15,xc+15)),note='print on its back')
    m.part('sd','Upper bearing plate',plate(hull2([(0,zu,14),(-10,8,5),(10,8,5)]),T,[(0,zu,HOLE)],[],[Pos(0,44)*RectangleRounded(13,34,5),Pos(0,96)*RectangleRounded(12,46,5)],tongue=(-15,15)),note='two alike')
    w=11; m.part('pl','Driving pulley',flat_pulley(RL,w,'round',lip=.5)+hexa(15,6,w+.5)-bore('round',40),'driver',note=HEX); W=22; n=8; p=rev([(0,0)]+[(RU-.4*(2*i/n-1)**2,W*i/n) for i in range(n+1)]+[(0,W)])
    for q in range(3): p-=cyl(3,W+2,-1,10.6*cos(q*2*pi/3+pi/2),10.6*sin(q*2*pi/3+pi/2))
    m.part('pu','Driven pulley',p-bore('d',W),'driven',note='wide, so the belt can settle'); std_small(m)
    m.part('crank','Crank arm',crank_hex(),'driver'); m.part('grip','Crank grip',grip(),'small'); m.part('ptr','Pointer',ptr_d(),'driven'); t=T+4.4+w+.5; m.part('ax','Axle',axle(t+6.2+7.6),'steel',note=BOLT); xs=xl-9; Ls=xr+T+7+8-xs; m.part('sa','Upper shaft',shaft(Ls),'steel',note='or 8 mm rod with a flat filed on it')
    Y=yf+T; m.put('base',I); m.put('brk',FRONT(0,Y,0)); m.put('ax',FRONT(xc,Y,zl)); m.put('pl',FRONT(xc,yf-4.4,zl),'a'); m.put('cap',FRONT(xc,Y-t-6.3,zl)); crank_on(m,xc,zl,Y-t,'a')
    for x in (xl,xr): m.put('sd',RIGHT(x,yc,0))
    m.put('sa',fr(FY,FZ,FX,(xs,yc,zu)),'b',P=SHAFT_P); m.put('pu',RIGHT(-W/2,yc,zu),'b'); m.put('cap',RIGHT(W/2+.4,yc,zu),'b'); m.put('cap',RIGHT(-W/2-7.4,yc,zu),'b'); m.put('cap',LEFT(xl-.4,yc,zu),'b',-1); m.put('ptr',RIGHT(xr+T+.4,yc,zu),'b'); m.put('cap',RIGHT(xr+T+6.8,yc,zu),'b')
    m.part('belt','Flat belt',flat_ring(L),'belt','TPU',f'{L:.0f} mm loop, 9 mm wide',hidden=True)
    m.steps=['Push the axle through the lower bracket. Press the bracket and one bearing plate into the base.','Pass the upper shaft through the plate, the pulley and its collars, then add the second plate, the pointer and the outer collars.','Fit the driving pulley, its collar and the crank, and roll the belt on with a quarter twist in each run.','Turn the crank clockwise only. Each run arrives square to the pulley it meets, so the belt stays on; turned the other way it runs off.']; return m
def m23():
    k=kin(23); G=k['G']; Dd,A,Lo,B1,B2=G['D'],G['A'],G['L'],G['B1'],G['B2']; RD,RA,RL,RB,w=G['RD'],G['RA'],G['RL'],G['RB'],G['w']; m=Model(23,'Weighted belt tightener'); L=k['frames'][0]['L']; yf=10.4; Y=yf+T; yr=-w/2
    m.part('base','Base',base(-104,84,-44,44,[('y',-88,68,yf,T)],'507 · No. 23'))
    o=hull2([(*Dd,16),(-82,8,6),(62,8,6),(B1[0]-8,B1[1]+2,12),(B2[0],B2[1],14)]); sl=lambda c:Pos(*c)*Rectangle(10.3,8*2+15.4)
    cut=[tri([(-60,28),(-8,28),(-22,86),(-52,86)],5),tri([(20,100),(56,100),(54,152),(18,152)],6),tri([(-30,132),(-13,132),(-13,158),(-18,160)],3)]
    fx=[(*Dd,yf-5.9),(*B1,yf-(yr+4.4)),(*B2,yf-(yr+4.4))]; pl=plate(o,T,[(a,b,8.3) for a,b,_ in fx],[(a,b,7,h) for a,b,h in fx],cut,[(a,b) for a,b,_ in fx],(-88,68),extra=[Pos(0,0,-1)*extrude(sl(A),T+30),Pos(0,0,-1)*extrude(sl(Lo),T+30)])
    for q in (-8,0,8): pl-=cyl(2.65,30,-1,Lo[0]+25,Lo[1]+q)
    m.part('frame','Upright frame',pl,note='print on its back')
    def car(peg,up):
        s=hull2([(0,-9,8),(0,9,8)]); 
        if peg: s=hull2([(0,-6,8),(0,20,8)])
        p=extrude(s,4); 
        if not peg: p+=extrude(hull2([(0,0,8),(25,0,6)]),4); p-=cyl(2.65,9,-1,25,0)
        p=soft(p,.5); p+=cyl(7,up+4)
        if peg: h=4+5.9-yr+4; p+=cyl(2.6,h,0,0,20)+rev([(0,h-2.4),(2.6,h-2.4),(4,h-1),(4,h),(0,h)]).moved(Location((0,20,0)))
        p-=box(-5.2,5.2,-7.2,7.2,-1,2); return p-cyl(4.15,60,-1)
    yc=yf-.4; m.part('ca','Carriage of pulley A',car(1,.1),'link',note='slides up and down in the slot'); up=5.9-(-w+H/2)-.4; m.part('cl','Carriage of the lower pulley',car(0,up),'link'); m.part('key','Slide key',soft(box(-5,5,-7,7,0,T+2.2),.4)-cyl(4.15,60,-1),'small',note='two; sits in the slot and keeps the carriage upright')
    lp=cyl(2.45,18)+cyl(5,4); m.part('lock','Lock pin',lp,'small',note='holds the lower carriage at one of three heights',hidden=True)
    pr=[]; 
    LA=H+w; g1=vgroove(RA,H/2); g2=vgroove(RA,H/2+w); Ro=RA+2.2; a2=rev([(0,0),(Ro-.4,0),(Ro,.4),(Ro,g1[0][1]),g1[1],g1[2],(Ro,g1[3][1]),(Ro,g2[0][1]),g2[1],g2[2],(Ro,g2[3][1]),(Ro,LA-.4),(Ro-.4,LA),(0,LA)])-bore('round',60); m.part('pa','Pulley A, two grooves',a2,'link')
    m.part('pd','Driving pulley',cord_pulley(RD,True),'driver',note=HEX); m.part('pl','Lower pulley',cord_pulley(RL),'driven'); sb=sheave(RB+.0,'round'); m.part('pb','Guide pulley B',sb,'link',note='two alike'); std_small(m)
    tb=Y-(yr-4)+.4+7.6; tD=T+fx[0][2]+.4+H+.5; m.part('axd','Axle, driver',axle(tD+6.2+7.6),'steel',note=BOLT); m.part('axb','Axle, pulleys B',axle(tb),'steel',note=BOLT); ta=4+T+ (yf-(H/2-LA))+.4+7.6; m.part('axa','Axle, pulleys A and lower',axle(ta+.6),'steel',note=BOLT); m.part('crank','Crank arm',crank_hex(),'driver'); m.part('grip','Crank grip',grip(),'small')
    m.part('wc','Weight C',soft(box(-15,15,-7,7,0,28),1.2)-cyl(1.9,60,-1)-cyl(4,20,-1),'driven',note='pass the cord through and knot it underneath')
    m.put('base',I); m.put('frame',FRONT(0,Y,0)); m.put('axd',FRONT(Dd[0],Y,Dd[1])); m.put('pd',FRONT(Dd[0],H/2,Dd[1]),'d'); crank_on(m,Dd[0],Dd[1],Y-tD,'d'); m.put('cap',FRONT(Dd[0],Y-tD-6.3,Dd[1]))
    for q,j in ((B1,'b1'),(B2,'b2')): m.put('axb',FRONT(q[0],Y,q[1])); m.put('pb',FRONT(q[0],yr+4,q[1]),j); m.put('cap',FRONT(q[0],yr-4.4,q[1]))
    V=[0,0,1]; 
    for q,c,p,j,y0 in ((A,'ca','pa','a',H/2),(Lo,'cl','pl','l',-w+H/2)):
        m.put(c,FRONT(q[0],yf-.3,q[1]),'v',tx=V); m.put('key',FRONT(q[0],Y-.1+0,q[1]),'v',tx=V); m.put('axa',FRONT(q[0],Y+4.3,q[1]),'v',tx=V); m.put('cap',FRONT(q[0],H/2-LA-.9,q[1]),'v',tx=V); n_='c_'+c; m.put(p,fr(FX,FY,FZ,(0,0,yf-.3-y0)),j,parent=n_); m.inst[-5]['name']=n_
    m.put('wc',UP(B2[0]+RB,yr,G['Wz']-28),'v',tx=[0,0,-1]); m.part('b1','Belt, driver to A',cord_ring(L[0]),'belt','TPU',f'round cord loop, {L[0]:.0f} mm; or a 3 mm O-ring cord',hidden=True); m.part('b2','Belt, A to the lower pulley',cord_ring(L[1]),'belt','TPU',f'round cord loop, {L[1]:.0f} mm; or a 3 mm O-ring cord',hidden=True)
    m.hw=[f'One length of 3 mm braided cord: {round((L[2]+45)/10)*10} mm (knots included).','Two or three coins or nuts taped to weight C.']
    m.steps=['Push the three fixed axles through the frame and press the frame into the base.','For each carriage put a slide key in the slot, the carriage in front, and an axle through both from behind. Slip on pulley A and the lower pulley, then collars.','Fit the driving pulley with its crank and the two guide pulleys B.','Put one belt round the driver and the back groove of A, the other round the front groove of A and the lower pulley.','Tie the cord to the peg above A, lead it over both pulleys B and tie on weight C.','Move the lower carriage up or down and lock it with the pin: A follows, and the weight keeps both belts evenly tight.']; m.checkP=[{'m':1},{'m':0,'f':8},{'m':0,'f':-8}]; return m
# ---------- shafts at right angles ----------
def cell(n,title,R,Z,zl,xl,xr,bx,zbr,label,bh=14):
    """two side plates, a level shaft through both and an upright shaft in a bridge between them"""
    m=Model(n,title); m.part('base','Base',base(xl-22,xr+T+22,-40,40,[('x',-26,26,xl,T),('x',-26,26,xr,T)],label)); ten=[box(s*15-5.2,s*15+5.2,zbr-.2,zbr+8.2,-1,20) for s in (-1,1)]
    o=hull2([(0,zl,20),(-20,zbr+11,5),(20,zbr+11,5),(-20,8,6),(20,8,6)]); m.part('sl','Side plate',plate(o,T,[(0,zl,HOLE)],tongue=(-26,26),extra=ten),note='two alike')
    a,b=xl,xr+T; br=box(a+8-bx,b-8-bx,-20,20,0,8)
    for s in (-1,1): br+=box(a-bx,b-bx,s*15-5,s*15+5,0,8)
    m.part('br','Bridge bearing',br+cyl(9,bh)-cyl(HOLE/2,40,-1),note='carries the upright shaft; its tabs fit both plates'); m.put('base',I); m.put('sl',RIGHT(xl,0,0)); m.put('sl',LEFT(xr+T,0,0)); m.put('br',UP(bx,0,zbr))
    m.part('crank','Crank arm',crank_d(),'driver'); m.part('grip','Crank grip',grip(),'small'); m.part('ptr','Pointer',ptr_d(),'driven'); std_small(m); return m
def crank_dd(m,F,xc,j,sg): # F(offset) gives the frame at a distance along the shaft
    m.put('crank',F(0),j,sg); m.put('grip',F(0),j,sg,P=fr(FX,FY,FZ,(34,0,8.4))); m.put('cap',F(0),j,sg,P=fr(FX,FY,FZ,(34,0,23.3))); m.put('cap',F(8.3),j,sg)
def m25():
    G=kin(25)['G']; Z,R,mo,zl=G['Z'],G['Rp'],G['m'],G['zl']; xl,xr=-46,32; hub=-R-(xl+T)-.4; zbr=zl+R+hub+.4; m=cell(25,'Mitre gears',R,Z,zl,xl,xr,0,zbr,'507 · No. 25'); g=bevel(R,Z,mo,10,hub,'d'); m.part('ga','Mitre gear, 24 teeth',g,'driven',note='two alike, 45° pitch cone'); q=pi/Z
    xs=xl-19; Ls=xr+T+8.5-xs; m.part('sa','Level shaft',shaft(Ls),'steel',note='or 8 mm rod with a flat filed on it'); z0=zl+5; m.part('sc','Upright shaft',shaft(zbr+14+7.4+7+7-z0),'steel')
    m.put('sa',fr(FY,FZ,FX,(xs,0,zl)),'a',P=SHAFT_P); m.put('ga',RIGHT(-R-hub,0,zl),'a'); K=fr((-cos(q),sin(q),0),(-sin(q),-cos(q),0),FZ,(0,0,0)); m.put('sc',UP(0,0,z0),'c',P=K@SHAFT_P); m.put('ga',DOWN(0,0,zl+R+hub),'gc',P=fr((cos(q),sin(q),0),(-sin(q),cos(q),0),FZ,(0,0,0)))
    crank_dd(m,lambda d:LEFT(xl-.4-d,0,zl),0,'a',-1); m.put('cap',RIGHT(xr+T+.4,0,zl),'a'); m.put('cap',RIGHT(-R+13.5,0,zl),'a'); m.put('cap',UP(0,0,zbr+14.3),'c'); m.put('ptr',UP(0,0,zbr+14.3+7.2),'c',P=K); m.put('cap',UP(0,0,zbr+14.3+13.6),'c')
    m.steps=['Press the left plate into the base. Slide the level shaft through it, with the crank outside and one gear, teeth inwards, on the inside, held by a collar.','Fit the bridge into the left plate, add the right plate, and press it into the base.','Push the upright shaft up through the bridge with the second gear below it, half a tooth round so the teeth mesh. Add the collars and pointer.','Turn the crank: the upright shaft turns at the same speed.']; m.mesh=1; return m
def crownwheel(G,back=.45):
    from shapely.geometry import Polygon as SP,LineString as LS,box as sb
    from shapely.ops import unary_union as UU; from shapely import affinity as AF
    mo,Zp,Zc,Rc,F=G['m'],G['Zp'],G['Zc'],G['Rc'],G['face']; pin=SP(teeth(Zp,mo,back=-back)); hs=[]; xs=[-1.8,-1.2,-.6,0,.6,1.2,1.7,1.95,2.05,2.75] # x: tip..root, pinion axis at x=-20
    for rr in np.linspace(Rc-F/2,Rc+F/2,9):
        cut=[]
        for th in np.linspace(-.42,.42,241):
            P=AF.translate(AF.rotate(pin,degrees(th*Zc/Zp+pi/Zp),origin=(0,0)),-G['rs'],0) # plane (X,Y)
            cut.append(SP([(x,(y-rr*sin(th))/cos(th)) for x,y in P.exterior.coords]).buffer(.05))
        t=biggest_(sb(-2,-3.4,2.8,3.4).difference(UU(cut))); hs.append([max(.25,min(abs(t.intersection(LS([(x,0),(x,s*5)])).bounds[3 if s>0 else 1]) if not t.intersection(LS([(x,0),(x,s*5)])).is_empty else 0 for s in (1,-1))) for x in xs])
    return xs,hs
def biggest_(g): return max(g.geoms,key=lambda q:q.area) if hasattr(g,'geoms') else g
def m26():
    G=kin(26)['G']; mo,Zp,Zc,rs,Rc,zl,F=[G[q] for q in('m','Zp','Zc','rs','Rc','zl','face')]; xl,xr=-54,34; zp=zl+Rc; hub=6; zbr=zp+F/2+.5+hub+.4; m=cell(26,'Crown wheel and pinion',Rc,Zc,zl,xl,xr,-rs,zbr,'507 · No. 26',18)
    xs,hs=crownwheel(G); print('   crown half thickness',[round(h[4],2) for h in hs]); bk=8.0 # print: back of the wheel on the bed, z = bk-(x-2.6)
    w=soft(cyl(Rc+F/2+.6,bk),.6); secs=[]
    for rr,h in zip(np.linspace(Rc-F/2,Rc+F/2,9),hs):
        zz=[bk+2.6-x for x in xs]; pts=[(-a,z) for a,z in zip(h,zz)]+[(a,z) for a,z in reversed(list(zip(h,zz)))]
        secs.append(Plane(origin=(rr,0,0),x_dir=(0,1,0),z_dir=(1,0,0))*poly(pts))
    t=loft(secs,ruled=True); al=[Rot(0,0,360/Zc*(i+.5)+90)*t for i in range(Zc)]; w=w+al-bore('d',20)
    for q in range(5): w-=cyl(6,20,-1,21*cos(q*2*pi/5),21*sin(q*2*pi/5))
    m.part('cw','Crown wheel, 36 teeth',w,'driven',note='teeth stand on the face; each one is trimmed to clear the pinion'); pin=extrude(poly(teeth(Zp,mo,.15)),F+1)+cyl(9,F+1+hub); m.part('p','Spur pinion, 20 teeth',pin-bore('d',30),'driver',note='module 2')
    xs0=xl-8.5; Ls=xr+T+15.5-xs0; m.part('sa','Level shaft',shaft(Ls),'steel',note='or 8 mm rod with a flat filed on it'); z0=zp-F/2-.5-8; m.part('sc','Upright shaft',shaft(zbr+18+8.5+8.6-z0),'steel')
    # crown print frame -> world: local z points along -X
    m.put('sa',fr(FY,FZ,FX,(xs0,0,zl)),'c',P=SHAFT_P); m.put('cw',LEFT(2.6+bk,0,zl),'c',-1); m.put('cap',RIGHT(2.6+bk+.4,0,zl),'c'); m.put('cap',LEFT(2.2,0,zl),'c',-1); m.put('cap',LEFT(xl-.4,0,zl),'c',-1); m.put('ptr',RIGHT(xr+T+.4,0,zl),'c'); m.put('cap',RIGHT(xr+T+6.8,0,zl),'c')
    m.put('sc',UP(-rs,0,z0),'p',P=SHAFT_P@I if False else fr(FX,FY,FZ,(0,0,0))@SHAFT_P); m.put('p',UP(-rs,0,zp-F/2-.5),'p'); m.put('cap',UP(-rs,0,zp-F/2-.5-7.3),'p'); m.put('cap',UP(-rs,0,zbr+14.3),'p') if False else None
    zc=zbr+18.4; m.put('crank',UP(-rs,0,zc),'p'); m.put('grip',UP(-rs,0,zc),'p',P=fr(FX,FY,FZ,(34,0,8.4))); m.put('cap',UP(-rs,0,zc),'p',P=fr(FX,FY,FZ,(34,0,23.3))); m.put('cap',UP(-rs,0,zc+8.3),'p')
    m.steps=['Press the left plate into the base. Slide the crown wheel with its collars onto the level shaft, teeth to the left, and set it between the plates with the bridge above.','Press in the right plate and add the pointer and end collars.','Push the pinion shaft up through the bridge, slip on the pinion from below with a collar under it, and mesh it with the top teeth of the crown wheel.','Turn the crank on top: the crown wheel turns 20/36 of a turn for each turn of the pinion.']; return m
def m28():
    G=kin(28)['G']; r,R,zd,t=G['r'],G['R'],G['zd'],G['t']; za=zd+t+r; m=Model(28,'Brush wheels'); xi=52
    m.part('base','Base',base(-78,78,-50,50,[('x',-20,20,xi,T),('x',-20,20,-xi-T,T)],'507 · No. 28',peds=[(0,0,10,zd-.4)],holes=[(0,0,8.3)],hexes=[(0,0)]),note='the disk axle goes in from underneath')
    d=soft(cyl(R,t-1),.8); 
    for q in range(1): d-=Pos(0,0,t-1.8)*cyl(2.5,4,0,R-8,0)
    sink=cyl(8,20,t-1-0); d=d-bore('round',30); m.part('disk','Disk',d,'driven',note='the shallow mark shows it turning'); m.part('face','Disk facing',tube(1,R,9),'belt','TPU','glue to the top of the disk; or cut from a rubber sheet'); 
    o=hull2([(0,za,13),(-14,8,6),(14,8,6)]); sl=hull2([(0,za,HOLE/2),(0,za+2.5,HOLE/2)]); m.part('sd','Bearing plate',plate(o,T,[],[],[sl,Pos(0,37)*RectangleRounded(16,24,5)],tongue=(-20,20)),note='two alike; the tall holes let the wheel rest on the disk by its own weight')
    w=soft(cyl(r-2.6,7),.4)+cyl(7.5,16); w-=bore('d',30); m.part('w','Upper wheel',w,'driver',note='slides along the flat of the shaft'); m.part('ty','Tyre',tube(7,r-.05,r-2.6),'belt','TPU','stretches over the wheel; an O-ring works too'); m.part('sa','Shaft',shaft(2*xi+2*T+9+19),'steel',note='or 8 mm rod with a flat filed on it'); m.part('ax','Axle, disk',axle(zd+t-1.6),'steel',note='or an M8 countersunk bolt; it must stay below the facing'); m.part('crank','Crank arm',crank_d(),'driver'); m.part('grip','Crank grip',grip(),'small'); std_small(m)
    m.put('base',I); m.put('ax',UP(0,0,0)); m.put('disk',UP(0,0,zd),'d'); m.put('face',UP(0,0,zd+t-1),'d'); m.put('sd',RIGHT(-xi-T,0,0)); m.put('sd',LEFT(xi+T,0,0)); m.put('sa',fr(FY,FZ,FX,(-xi-T-19,0,za)),'w',P=SHAFT_P)
    m.put('w',RIGHT(-3.5,0,za),'w',P=None,name='wh') ; m.inst[-1].update(j=None); m.inst.pop(); m.put('w',RIGHT(-3.5,0,za),'x',tx=[1,0,0],name='slide'); m.parts['w']['hold']=1; m.inst.pop()
    # sliding and turning: carrier frame slides, wheel turns in it
    m.part('nul','x',cyl(.1,.1),'small') if False else None
    m.slide=[('w',-3.5),('ty',-3.5)]; F=RIGHT(0,0,za)
    for p,dx in m.slide: m.inst.append(dict(part=p,M=np.array(RIGHT(dx,0,za),float),j='w',sg=1,P=None,parent=None,name=None,tx=None,show=None,sl=['x',1,0,0]))
    crank_dd(m,lambda q:LEFT(-xi-T-.4-q,0,za),0,'w',-1); m.put('cap',RIGHT(xi+T+.4,0,za),'w')
    m.steps=['Push the disk axle up through the base, drop the disk on it and glue the facing to its top.','Press one bearing plate into the base. Slide the wheel, tyre fitted, onto the shaft, pass the shaft through both plates and press in the second plate.','Add the crank and collars. The wheel rests on the disk by its own weight.','Turn the crank and slide the wheel: near the centre the disk runs fast, near the rim it runs slowly.']; m.checkP=[{'m':1},{'m':0,'f':36},{'m':0,'f':12}]; return m
def m29():
    G=kin(29)['G']; O,Z,mo,rg,xg,r0,tn,R=[G[q] for q in('O','Z','m','rg','xg','r0','turns','R')]; m=Model(29,'Spiral disk and gear'); yd=3; bk=9; yb=yd+bk+.4; yf=yb+4; Y=yf+T; yg=yd-2.5-rg
    zg=O[1]-4; m.part('base','Base',base(-52,72,-54,Y+46,[('y',-26,26,yf,T)],'507 · No. 29',peds=[(xg,yg,9,zg-.4)],holes=[(xg,yg,8.3)],hexes=[(xg,yg)]),note='the gear axle goes in from underneath')
    m.part('frame','Upright frame',plate(hull2([(*O,19),(-20,8,6),(20,8,6)]),T,[(*O,HOLE)],[(*O,9,4)],[],[],(-26,26)),note='print on its back')
    d=soft(cyl(R,bk),.8); al=tan(radians(20)); ht=4.4; lv=[(-.1,2.5),(ht,2.5-ht)] ; N=round(tn*2*pi/.16)
    dr=.2
    def band(z,yy): # half thickness of the ridge at height yy above/below the pitch line
        L,RR=[],[]
        for i in range(N+1):
            t_=tn*2*pi*i/N; tp=min(1,.25+t_/.6,.25+(tn*2*pi-t_)/.6); h=(pi*mo/4-.22+yy*al)*tp; r=r0+t_+dr; L.append(((r-h)*cos(t_),(r-h)*sin(t_))); RR.append(((r+h)*cos(t_),(r+h)*sin(t_)))
        return Pos(0,0,bk+z)*poly(L+RR[::-1])
    ridge=loft([band(z,yy) for z,yy in lv],ruled=True); d=d+ridge; d-=bore('d',40); 
    for q in range(5): d-=cyl(4,40,-1,14*cos(q*2*pi/5),14*sin(q*2*pi/5))
    m.part('disk','Spiral disk',d,'driver',note='ridge up'); g=extrude(poly(teeth(Z,mo,.25)),8)+cyl(9,8.5)-cyl(2.5,20,-1,13,0); m.part('g','Spur gear, 20 teeth',g-bore('round',40),'driven',note='module 2; the hole shows it turning'); m.part('sa','Disk shaft',shaft(bk+.4+4+T+9+8.4+.0),'steel',note='or 8 mm rod with a flat filed on it'); m.part('ax','Axle, gear',axle(zg+8.5+7.6),'steel',note=BOLT); m.part('crank','Crank arm',crank_d(),'driver'); m.part('grip','Crank grip',grip(),'small'); std_small(m)
    BK=lambda y:fr(-FX,FZ,FY,(O[0],y,O[1])); m.put('base',I); m.put('frame',FRONT(0,Y,0)); m.put('disk',FRONT(O[0],yd+bk,O[1]),'d'); m.put('sa',fr(FX,FZ,-FY,(O[0],yd+bk+.4+4+T+9+8.4,O[1]))@I,'d',P=SHAFT_P)
    F=lambda q:BK(Y+.4+q); crank_dd(m,F,0,'d',-1); m.put('ax',UP(xg,yg,0)); m.put('g',UP(xg,yg,zg),'g'); m.put('cap',UP(xg,yg,zg+8.8))
    m.steps=['Press the disk onto its shaft, pass the shaft through the frame and fit the crank and collar at the back. Press the frame into the base.','Push the gear axle up through the base. Drop the gear on it, one tooth space on the ridge of the disk, then a collar.','Turn the crank: the ridge moves outwards like a screw thread and carries the gear round one tooth per turn.']; return m
def wormhalves(rw,mo,L):
    p=pi*mo; ro=rw+mo-.1; rf=rw-1.2*mo; al=tan(radians(20)); h=lambda r:pi*mo/4-.14-(r-rw)*al; n=round((L+2*p)/p*16); secs=[]
    # one thread as ruled lofts along the helix, then core, ends squared, split through the axis
    pts=lambda k:None; F=[]; 
    prof=[(rf-.6,-h(rf-.6)),(ro,-h(ro)),(ro,h(ro)),(rf-.6,h(rf-.6))]
    hel=Helix(pitch=p,height=L+2*p,radius=rw,center=(0,0,-p)); q0=hel@0; sec=Plane(origin=(0,0,-p),x_dir=(1,0,0),z_dir=(0,1,0))*Polygon(*[(r,-z) for r,z in prof],align=None); return hel,sec,p,rf,ro
def m31():
    G=kin(31)['G']; Z,mo,R,rw,O,Lw=[G[q] for q in('Z','m','R','rw','O','len')]; zw=O[1]+R+rw; m=Model(31,'Worm and wheel'); yf=9; Y=yf+T; xi=36
    m.part('base','Base',base(-66,66,-40,42,[('y',-26,26,yf,T),('x',-20,4.0,xi,T),('x',-20,4.0,-xi-T,T)],'507 · No. 31')); m.part('frame','Wheel bracket',plate(hull2([(*O,17),(-20,8,6),(20,8,6)]),T,[(*O,8.3)],[(*O,8,3)],[],[O],(-26,26)),note='print on its back')
    m.part('sd','Worm bearing',plate(hull2([(0,zw,13),(-14,8,6),(-2,8,6)]),T,[(0,zw,HOLE)],[],[tri([(-13,28),(-3,28),(5,74),(-9,74)],3)],tongue=(-20,4.0)),note='two, mirror images' if False else 'print one as it is and one mirrored') if False else None
    o=hull2([(0,zw,13),(-14,8,6),(-4,8,6)]); mk=lambda s:plate(o if s>0 else o.mirror(Plane.YZ),T,[(0,zw,HOLE)],[],[],tongue=(-20,4.0) if s>0 else (-4.0,20)); m.part('sr','Worm bearing, right',mk(1)); m.part('sl','Worm bearing, left',mk(-1))
    w=10; lam=atan(mo/2/rw); tw=w*tan(lam)/R; pts=teeth(Z,mo,.22); a=loft([poly(pts),Pos(0,0,w)*Rot(0,0,degrees(tw*TW))*poly(pts)],ruled=True); a=Rot(0,0,-degrees(tw*TW/2))*a; rf=R-1.25*mo; a-=cyl(rf-3.2,w+2,-1); a+=web(4,9,rf-2.6,10.4,rf-4,3.6,3,w-3); a+=cyl(9,w+.5)-cyl(1,.1); m.part('wh','Worm wheel, 30 teeth',a-bore('round',30),'driven',note='teeth lean 6.3° to follow the thread',tol=(.06,.4))
    hel,sec,p,rf_,ro=wormhalves(rw,mo,Lw); th=sweep(sec,path=hel,is_frenet=True); th=Rot(0,0,360*((.75-Lw/2/p)%1))*th; wm=(th+cyl(rf_,Lw+2*p,-p))&cyl(ro+1,Lw); wm=wm-bore('d',60); 
    ha=wm&box(-40,40,0,40,-1,99); hb=wm&box(-40,40,-40,0,-1,99); lay=lambda q,s:Pos(0,0,0)*(Rot(90*s,0,0)*q)
    A=Rot(90,0,0)*ha; Bq=Rot(-90,0,0)*hb; m.part('wa','Worm, first half',A,'driver',note='print both halves flat side down and glue them round the shaft'); m.part('wb','Worm, second half',Bq,'driver'); rx=lambda s:fr(FX,(0,0,s),(0,-s,0),(0,0,0)); 
    std_small(m); m.part('crank','Crank arm',crank_d(),'driver'); m.part('grip','Crank grip',grip(),'small'); t=T+3.4+w+.5; m.part('ax','Axle, wheel',axle(t+7.6),'steel',note=BOLT); xs=-xi-T-9; Ls=2*xi+2*T+9+19; m.part('sa','Worm shaft',shaft(Ls),'steel',note='or 8 mm rod with a flat filed on it')
    m.put('base',I); m.put('frame',FRONT(0,Y,0)); m.put('ax',FRONT(O[0],Y,O[1])); m.put('wh',FRONT(O[0],w/2,O[1]),'g',P=fr((cos(PHW),sin(PHW),0),(-sin(PHW),cos(PHW),0),FZ,(0,0,0))); m.put('cap',FRONT(O[0],Y-t-.3-(yf-3.4-w/2),O[1])); m.put('sr',RIGHT(xi,0,0)); m.put('sl',LEFT(-xi,0,0)); m.put('sa',fr(FY,FZ,FX,(xs,0,zw)),'w',P=SHAFT_P)
    for id,s in (('wa',1),('wb',-1)): m.put(id,RIGHT(-Lw/2,0,zw),'w',P=np.linalg.inv(np.array([[1,0,0,0],[0,0,-s,0],[0,s,0,0],[0,0,0,1.]])))
    for s in (-1,1): m.put('cap',RIGHT(Lw/2+.4,0,zw) if s>0 else LEFT(-Lw/2-.4,0,zw),'w',s)
    crank_dd(m,lambda q:RIGHT(xi+T+.4+q,0,zw),0,'w',1); m.put('cap',LEFT(-xi-T-.4,0,zw),'w',-1)
    m.steps=['Push the axle through the wheel bracket, press the bracket into the base and fit the wheel with a collar.','Glue the two halves of the worm round the middle of the shaft, flat to flat, so the thread runs on unbroken.','Set the shaft between the two bearings with collars on each side of the worm, and press the bearings into the base so the thread drops between the teeth.','Turn the crank: 30 turns bring the wheel once round. Try to turn the wheel by hand: the worm holds it.']; return m
TW=1; PHW=pi/2+pi/30
# ---------- a wheel behind and a driver in front ----------
def m27():
    G=kin(27)['G']; c,O,R,rr,sw=[G[q] for q in('c','O','R','rr','sw')]; Dc=(O[0],O[1]-c); m=Model(27,'Roller gearing'); yr=12; Yr=yr+T; W=14; yw=yr-3.4; fw=yw-W; yfr=fw-.6-6-3.4; # front face of the wheel; back of the front post
    m.part('base','Base',base(-64,64,yfr-T-24,yr+T+22,[('y',-24,24,yr,T),('y',-14,14,yfr-T,T)],'507 · No. 27')); m.part('frame','Back plate',plate(hull2([(*O,18),(-18,8,6),(18,8,6)]),T,[(*O,HOLE)],[(*O,8,3)],[],[],(-24,24)),note='print on its back'); m.part('post','Front post',plate(hull2([(*Dc,14),(-9,8,5),(9,8,5)]),T,[(*Dc,HOLE)],[],[],[],(-14,14)))
    w=soft(cyl(R,W),.8); L=2*c+rr+.6-sw/2
    for k in range(3): w-=Pos(0,0,W-6)*extrude(Rot(0,0,60*k-45)*SlotCenterToCenter(2*L,sw),9)
    w-=dbore(W-6-1.2,0) ; m.part('wh','Large wheel, six grooves',w,'driven',note='grooves up'); 
    s=None
    for k in range(3): a=k*2*pi/3+pi; q=hull2([(0,0,8.5),(c*cos(a),c*sin(a),5)]); s=q if s is None else s+q
    s=soft(extrude(s,6),.6); 
    for k in range(3): a=k*2*pi/3+pi; s+=cyl(2.4,6+5.8,0,c*cos(a),c*sin(a))
    m.part('sp','Driver, three arms',s-bore('d',12),'driver'); m.part('ro','Roller',soft(tube(5,rr,2.7),.3),'small',note='three; they turn on the pins of the driver'); std_small(m)
    m.part('shw','Wheel shaft',shaft(W-6-1.6+3.4+T+8.5),'steel',note='glue into the back of the wheel; or 8 mm rod'); m.part('shd','Driver shaft',shaft(5.8+3.4+T+8.6+8.4),'steel',note='or 8 mm rod with a flat filed on it'); m.part('crank','Crank arm',crank_d(),'driver'); m.part('grip','Crank grip',grip(),'small'); m.part('sr','Spacer ring',tube(3,7),'small')
    BK=lambda p,y:fr(-FX,FZ,FY,(p[0],y,p[1])); m.put('base',I); m.put('frame',FRONT(0,Yr,0)); m.put('post',FRONT(0,yfr,0)); m.put('wh',FRONT(O[0],yw,O[1]),'w'); m.put('shw',FRONT(O[0],yw+3.4+T+8.5,O[1]),'w',P=SHAFT_P); m.put('cap',BK(O,Yr+.4),'w',-1)
    ys=fw-.6; m.put('sp',BK(Dc,ys-6),'d',-1,P=fr((-1,0,0),(0,-1,0),FZ,(0,0,0)) if False else None,name='sp'); m.put('sr',BK(Dc,yfr+.2),'d',-1)
    for k in range(3): a=k*2*pi/3+pi; m.put('ro',fr(FX,FY,FZ,(c*cos(a),c*sin(a),6.5)),parent='sp')
    m.put('shd',FRONT(Dc[0],ys-.2,Dc[1]),'d',P=SHAFT_P); crank_dd(m,lambda q:FRONT(Dc[0],yfr-T-.4-q,Dc[1]),0,'d',1)
    m.steps=['Glue the short shaft into the back of the wheel, pass it through the back plate and add a collar. Press the plate into the base.','Press the driver onto its shaft, add the spacer ring, pass the shaft through the front post and fit the crank and collar.','Slip a roller onto each pin, lead the rollers into the grooves of the wheel and press the front post into the base.','Turn the crank: each roller runs right across the wheel in a straight line, and the wheel turns the same way at exactly half speed.']; return m
def m34():
    G=kin(34)['G']; mo,Zp,Zr,c,O,rr,Ro=[G[q] for q in('m','Zp','Zr','c','O','rr','Ro')]; Dc=(O[0]-c,O[1]); m=Model(34,'Internal gear and pinion'); yr=14; Yr=yr+T; w=10; fl=5; yw=yr-3.4; yr0=yw-fl-.6; yp=yr0-w; yfr=yw-fl-w-1.2
    m.part('base','Base',base(-72,72,yfr-T-26,yr+T+22,[('y',-24,24,yr,T),('y',Dc[0]-14,Dc[0]+14,yfr-T,T)],'507 · No. 34')); m.part('frame','Back plate',plate(hull2([(*O,18),(-18,8,6),(18,8,6)]),T,[(*O,8.3)],[(*O,8,3)],[],[O],(-24,24)),note='print on its back'); m.part('post','Front post',plate(hull2([(*Dc,14),(Dc[0]-9,8,5),(Dc[0]+9,8,5)]),T,[(*Dc,HOLE)],[],[],[],(Dc[0]-14,Dc[0]+14)))
    # internal teeth: spaces have the shape of an external tooth of the same pitch circle, a little wider and deeper
    sp=involute(Zr,mo,add=1.25,ded=1.0-.1,back=-.2); pts=[]
    for i in range(Zr):
        q=i*2*pi/Zr
        for r,h in sp: pts.append((r*cos(q-h),r*sin(q-h)))
        for r,h in reversed(sp): pts.append((r*cos(q+h),r*sin(q+h)))
    g=soft(cyl(Ro,fl+w),.8)-Pos(0,0,fl)*extrude(poly(pts),w+5); wd=windows(5,14,rr-6,3.4,3.4,fl); g=g-extrude(Sketch()+wd,fl+2)+cyl(9,fl+1); m.part('ring','Internal gear, 48 teeth',g-bore('round',40),'driven',note='open side up')
    pn=extrude(poly(teeth(Zp,mo,.2)),w); m.part('pn','Pinion, 18 teeth',pn-bore('d',20),'driver'); std_small(m); m.part('ax','Axle, internal gear',axle(T+3.4+fl+1+7.7),'steel',note=BOLT); m.part('shd','Pinion shaft',shaft(w+.9+T+8.6+8.4),'steel',note='or 8 mm rod with a flat filed on it'); m.part('crank','Crank arm',crank_d(),'driver'); m.part('grip','Crank grip',grip(),'small')
    m.put('base',I); m.put('frame',FRONT(0,Yr,0)); m.put('post',FRONT(0,yfr,0)); m.put('ax',FRONT(O[0],Yr,O[1])); m.put('ring',FRONT(O[0],yw,O[1]),'r'); m.put('cap',FRONT(O[0],yw-fl-1.1,O[1])); m.put('pn',FRONT(Dc[0],yr0,Dc[1]),'p'); m.put('shd',FRONT(Dc[0],yr0,Dc[1]),'p',P=SHAFT_P); crank_dd(m,lambda q:FRONT(Dc[0],yfr-T-.4-q,Dc[1]),0,'p',1)
    m.phase=1; m.steps=['Push the axle through the back plate, press the plate into the base and fit the internal gear, open side towards you, with a collar.','Press the pinion onto its shaft, pass the shaft through the front post and fit the crank and collar.','Lead the pinion into the ring so the teeth mesh on the left, and press the front post into the base.','Turn the crank: both gears turn the same way, the ring 18/48 as fast.']; return m
def m35():
    k=kin(35); G=k['G']; O,rp,Zp,mo,b0,a_=[G[q] for q in('O','rp','Zp','m','b0','a')]; u=(cos(b0),sin(b0)); at=lambda r:(O[0]+r*u[0],O[1]+r*u[1]); m=Model(35,'Oval gear with a sliding pinion'); yf=9; Y=yf+T; w=10; yg=yf-3.4; bar_t=6; rq=75; P2=at(rq)
    m.part('base','Base',base(-58,62,-42,42,[('y',-30,36,yf,T)],'507 · No. 35')); m.part('frame','Upright frame',plate(hull2([(*O,17),(*P2,14),(-19,8,5),(30,8,6)]),T,[(*O,8.3),(*P2,8.3)],[(*O,8,3),(*P2,8,yg-(yg-w-.9)+3.4)],[],[O,P2],(-30,36)),note='print on its back')
    m.part('ov','Oval gear, 34 teeth',noncirc(SH['35']['a'],w,holes=[(s*22,0,7) for s in(-1,1)]),'driven'); pn=extrude(poly(teeth(Zp,mo,.2)),w); m.part('pn','Pinion, 12 teeth',pn-bore('d',30),'driver')
    yb=yg-w-.9; b=hull2([(0,0,8),(rq,0,8)]); b=soft(extrude(b,bar_t),.6)-cyl(4.15,30,-1)-cyl(4.15,30,-1,rq,0); b-=Pos(0,0,-1)*extrude(hull2([(37,0,4.3),(56,0,4.3)]),30); b+=cyl(3,bar_t+5.9,0,16,0)+rev([(0,bar_t+3.8),(3,bar_t+3.8),(4.4,bar_t+5.2),(4.4,bar_t+5.9),(0,bar_t+5.9)]).moved(Location((16,0,0))); m.part('bar','Slotted bar',b,'frame',note='the pinion shaft slides in the slot'); std_small(m)
    t0=Y-(yb-bar_t)+.4+7.6; m.part('ax','Axle',axle(t0),'steel',note='two alike; '+BOLT); m.part('sp','Spool',tube(6,5.4),'small',note='the hook of the spring goes round it'); Lsh=w+.9+bar_t+.4+6+.4+8+8.4; m.part('shd','Pinion shaft',shaft(Lsh),'steel',note='or 8 mm rod with a flat filed on it'); m.part('crank','Crank arm',crank_d(22),'driver'); m.part('grip','Crank grip',grip(),'small')
    m.put('base',I); m.put('frame',FRONT(0,Y,0)); m.put('ax',FRONT(O[0],Y,O[1])); m.put('ax',FRONT(P2[0],Y,P2[1])); m.put('ov',FRONT(O[0],yg,O[1]),'g'); BF=fr((u[0],0,u[1]),(-u[1],0,u[0]),(0,-1,0),(O[0],yb,O[1])); m.put('bar',BF); m.put('cap',FRONT(O[0],yb-bar_t-.4,O[1])); m.put('cap',FRONT(P2[0],yb-bar_t-.4,P2[1]))
    X=[u[0],0,u[1]]; pj=lambda part,y,**q:m.inst.append(dict(part=part,M=np.array(FRONT(O[0],y,O[1]),float),j='p',sg=1,P=q.get('P'),parent=None,name=None,tx=None,show=None,sl=['rho']+X))
    pj('pn',yg-.2); pj('shd',yg-.2,P=np.array(SHAFT_P,float)); pj('sp',yb-bar_t-.4); yc=yb-bar_t-.4-6.4; pj('crank',yc); pj('grip',yc,P=fr(FX,FY,FZ,(22,0,8.4))); pj('cap',yc,P=fr(FX,FY,FZ,(22,0,23.3))); pj('cap',yc-8.3)
    m.hw=['One extension spring, 5 to 6 mm across and about 20 mm long hook to hook, that stretches easily to 37 mm.']
    m.steps=['Push both axles through the frame and press the frame into the base. Fit the oval gear on the lower axle.','Press the pinion onto its shaft and pass the shaft through the slot of the bar. Hang the bar on both axles and add the collars.','Slip the spool, crank and collar onto the pinion shaft, and hook the spring over the spool and the peg on the bar.','Turn the crank steadily: the spring keeps the pinion in gear as it slides, and the oval gear runs faster and slower twice a turn.']; return m
def m36():
    k=kin(36); G=k['G']; O,R,Rm,Om,tk,rp,Zp,mo=[G[q] for q in('O','R','Rm','Om','track','rp','Zp','m')]; m=Model(36,'Mangle wheel'); yr=12; Yr=yr+T; fl=9; rib=8; yw=yr-3.4; ff=yw-fl; yfr=ff-rib-1.4
    m.part('base','Base',base(-66,66,yfr-T-28,yr+T+24,[('y',-28,28,yr,T),('y',-15,15,yfr-T,T)],'507 · No. 36')); m.part('frame','Back plate',plate(hull2([(*O,18),(-22,8,6),(22,8,6)]),T,[(*O,8.3)],[(*O,8,3)],[Pos(0,58)*RectangleRounded(20,62,6)],[O],(-28,28)),note='print on its back')
    zlo,zhi=O[1]-Rm-tk,O[1]-Rm+tk; m.part('post','Slotted post',plate(hull2([(0,zhi,11),(-10,8,5),(10,8,5)]),T,[],[],[hull2([(0,zlo-1,4.3),(0,zhi+1,4.3)])],[],(-15,15)),note='the pinion shaft rises and falls in the slot')
    # groove: offset path of the pinion axis
    e=Om/2; E=lambda s:(Rm*cos(s*e),Rm*sin(s*e)); hg=4.4
    def ring_(r): 
        o=Rm+r; i=Rm-r; P=lambda q,a:(q*cos(a),q*sin(a)); c1,c2=E(1),E(-1); w1=(c1[0]-r*sin(e),c1[1]+r*cos(e)); w2=(c2[0]+r*sin(-e),c2[1]-r*cos(-e))
        return make_face(Wire([ThreePointArc(P(o,-e),P(o,0),P(o,e)),ThreePointArc(P(o,e),w1,P(i,e)),ThreePointArc(P(i,e),P(i,0),P(i,-e)),ThreePointArc(P(i,-e),w2,P(o,-e))]))
    w=soft(cyl(R,fl),.8); w-=Pos(0,0,fl-5)*(extrude(ring_(tk+hg),9)-extrude(ring_(tk-hg),9)); w+=extrude(poly(SH['36']['a']),fl+rib); w+=cyl(9,fl+.5); m.part('wh','Mangle wheel',w-bore('round',40),'driven',note='rib and groove up'); 
    pn=extrude(poly(teeth(Zp,mo,.2)),rib-.6); m.part('pn','Pinion, 12 teeth',pn-bore('d',30),'driver'); std_small(m); m.part('ax','Axle, wheel',axle(T+3.4+fl+.5+7.7),'steel',note=BOLT); Ls=4.4+rib+1.4+T+8.6+8.4; m.part('shd','Pinion shaft',shaft(Ls),'steel',note='its end runs in the groove of the wheel; or 8 mm rod'); m.part('crank','Crank arm',crank_d(22),'driver'); m.part('grip','Crank grip',grip(),'small')
    m.put('base',I); m.put('frame',FRONT(0,Yr,0)); m.put('post',FRONT(0,yfr,0)); m.put('ax',FRONT(O[0],Yr,O[1])); m.put('wh',FRONT(O[0],yw,O[1]),'w'); m.put('cap',FRONT(O[0],ff-.6,O[1]))
    pj=lambda part,y,P=None:m.inst.append(dict(part=part,M=np.array(FRONT(O[0],y,0),float),j='p',sg=1,P=P,parent=None,name=None,tx=None,show=None,sl=['z',0,0,1])); pj('pn',ff-.3); pj('shd',ff+4.4,np.array(SHAFT_P,float)); yc=yfr-T-.4; pj('crank',yc); pj('grip',yc,fr(FX,FY,FZ,(22,0,8.4))); pj('cap',yc,fr(FX,FY,FZ,(22,0,23.3))); pj('cap',yc-8.3)
    m.phis=[0,1.7,4,9,20,31,42,43,44,45,46,47,48,60,72,84,85,86,87,88,89]
    m.steps=['Push the axle through the back plate, press the plate into the base and fit the wheel, rib towards you, with a collar.','Press the pinion onto its shaft so that 4 to 5 mm of shaft shows behind it. Pass the shaft through the slot of the post.','Set the end of the shaft in the groove of the wheel with the teeth in mesh, and press the post into the base. Add the crank and collar.','Turn the crank one way only: the wheel swings right round, the pinion climbs round the end of the rib to its other side, and the wheel comes back.']; return m
def m37():
    k=kin(37); G=k['G']; N,Hc,C0,z0,a_,b_,studs=[G[q] for q in('N','H','D','z0','a','b','studs')]; m=Model(37,'Cone wheels with spiral studs'); rl=lambda u:a_+(b_-a_)*u; gap=.5; pt=5
    m.part('base','Base',base(-52,C0+52,-46,46,[],'507 · No. 37',peds=[(0,0,9,z0-.4),(C0,0,11,z0-.4)],holes=[(0,0,8.3),(C0,0,8.3)],hexes=[(0,0),(C0,0)]),note='both axles go in from underneath')
    p=rev([(0,0),(rl(0),0),(rl(1),Hc),(0,Hc)]); sd=4.9
    lv=[-sd,-4.3,-3.6,-3,-2,-1,0,1.2]; q=slotshapes(G,lv); q=[(-.02,q[0][1])]+q+[(1.02,q[-1][1])]; us=[x[0] for x in q]; W=[x[1] for x in q]; print('   slot half widths',[(u,[round(z,2) for z in w]) for u,w in q])
    s=loft([Pos(0,0,u*Hc)*poly([(rl(u)+d,-q) for d,q in zip(lv,w)]+[(rl(u)+d,q) for d,q in reversed(list(zip(lv,w)))]) for u,w in zip(us,W)],ruled=True)
    for i in range(N): p-=Rot(0,0,degrees((i+.5)*2*pi/N))*s
    m.part('pn','Toothed cone, 16 grooves',p+hexa(15,6,Hc)-bore('round',90),'driver',note='grooves flare just enough for the studs to roll in and out')
    c=rev([(0,0),(C0-rl(0)-gap,0),(C0-rl(1)-gap,Hc),(0,Hc)])+cyl(9,Hc+.5)
    for t,u in studs: a=pi+t; r=C0-rl(u); st=rev([(0,-3),(1.7,-3),(1.7,1.6),(.9,4.1),(0,4.1)]); c+=Pos(0,0,u*Hc)*Rot(0,0,degrees(a))*Pos(r,0,0)*Rot(0,90,0)*st
    m.part('cn','Cone with 17 studs',c-bore('round',90),'driven',note='print wide end down')
    m.part('crank','Crank arm',crank_hex(),'driver'); m.part('grip','Crank grip',grip(),'small'); std_small(m); L=z0+Hc; m.part('ax','Axle',axle(L+6.9+7.6),'steel',note='two alike; '+BOLT)
    m.put('base',I); m.put('ax',UP(0,0,0)); m.put('ax',UP(C0,0,0)); m.put('pn',UP(0,0,z0),'p'); m.put('crank',UP(0,0,L+.1),'p'); m.put('grip',UP(0,0,L+.1),'p',P=fr(FX,FY,FZ,(34,0,6.4))); m.put('cap',UP(0,0,L+.1),'p',P=fr(FX,FY,FZ,(34,0,21.3))); m.put('cap',UP(0,0,L+6.5)); m.put('cn',UP(C0,0,z0),'c'); m.put('cap',UP(C0,0,L+.9))
    m.phis=list(np.linspace(0,6.73,30)); m.steps=['Push both axles up through the base.','Drop the grooved cone on the left axle, narrow end down, and the studded cone on the right, wide end down, with a stud in a groove.','Fit the crank over the hexagon and add the collars.','Turn the crank steadily: the studs meet the grooves higher and then lower, so the right-hand cone runs quicker and slower.']; return m
def slotshapes(G,lv,clear=.16):
    """the exact outline each stud sweeps in the grooved cone while the pair turns; returns (height, half width at each depth)"""
    from shapely.geometry import Polygon as SP,LineString as LS; from shapely.ops import unary_union as UU; from shapely import affinity as AF
    a,b,D=G['a'],G['b'],G['D']; uf=lambda t:.08+.84*(1-np.cos(t))/2; rl=lambda t:a+(b-a)*uf(t); n=20000; t=np.linspace(-1.5,2*pi+1.5,n); f=(D-rl(t))/rl(t); F=np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2*np.diff(t))]); out={}
    for ts,us in G['studs']:
        r=a+(b-a)*us; R=D-r; st=SP([(R-3,-1.7),(R+1.6,-1.7),(R+4.1,-.9),(R+4.1,.9),(R+1.6,1.7),(R-3,1.7)]).buffer(clear); q=[]; f0=np.interp(ts,t,F)
        for d in np.linspace(-.75,.75,161):
            g=AF.translate(AF.rotate(st,180-degrees(d),origin=(0,0)),D,0); q.append(AF.rotate(g,-degrees(np.interp(ts+d,t,F)-f0),origin=(0,0)))
        u=UU(q); w=[]
        for d in lv:
            z=[0]
            for s_ in (1,-1):
                c=u.intersection(LS([(r+d,0),(r+d,s_*30)]))
                if not c.is_empty: z.append(max(abs(c.bounds[1]),abs(c.bounds[3])))
            w.append(max(1.15,max(z)))
        k=round(us,3); out[k]=[max(x,y) for x,y in zip(w,out.get(k,w))]
    return sorted(out.items())

def m39():
    G=kin(39)['G']; Z,mo,r,c,O,rod,Rf=[G[q] for q in('Z','m','r','c','O','rod','Rf')]; m=Model(39,'Sun and planet'); yf=9; Y=yf+T; ztop=O[1]+c+rod; y1=yf-3.4; fw=8; gw=10; yg=y1-fw; ya=yg-gw-.7; am=6; bh=14; yrod=ya-bh-.5
    o=hull2([(0,ztop,13),(-28,8,6),(28,8,6),(-24,O[1],6),(24,O[1],6)]); slot=hull2([(0,ztop-2*c-4,5.2),(0,ztop+4,5.2)]); 
    m.part('base','Base',base(-60,60,-48,42,[('y',-34,34,yf,T)],'507 · No. 39')); m.part('frame','Upright frame',plate(o,T,[(*O,8.3)],[(*O,8,3)],[slot,Pos(0,38)*RectangleRounded(30,26,6)],[O],(-34,34)),note='print on its back; the slot guides the crosshead')
    f=soft(cyl(Rf,fw),.6)-cyl(Rf-8,fw+2,-1); f+=web(5,16,Rf-7,17,Rf-8.6,4,3.4,6); f+=cyl(16,fw); f+=extrude(poly(teeth(Z,mo,.2)),fw+gw); m.part('fly','Flywheel with sun gear',f-bore('round',60),'driven',note='one piece; the sun gear stands on the wheel')
    jr=5.5; pl=extrude(poly(teeth(Z,mo,.2,)),gw)+cyl(8,gw+.7)+cyl(jr,gw+.7+bh+.4)+(hexa(9.2,gw+.7+bh+.4+6)&cyl(5.3,99)); m.part('pl','Planet gear with journal',pl,'driver',note='its hexagon keys into the connecting rod')
    a=soft(extrude(hull2([(0,0,9),(c,0,9)]),am),.6)+cyl(9,bh,0,c,0); m.part('arm','Arm',a-bore('round',60)-cyl(jr+.3,60,-1,c,0),'link',note='keeps the two gears in mesh')
    rd=soft(extrude(hull2([(0,0,9),(0,rod,8)]),6),.6)-extrude(RegularPolygon(9.5/2,6,major_radius=False),20,both=True)-cyl(4.25,60,-1,0,rod); m.part('rod','Connecting rod',rd,'driver',note='glue it to the hexagon of the planet; the planet must not turn on the rod')
    ln=yf-yrod-.6; ch=soft(box(-9,9,-10,10,0,3.6),.5)+cyl(6.5,ln)+cyl(AX/2,ln+6.6+7.6); m.part('ch','Crosshead',ch,'link',note='rides on the front of the slotted plate'); key=soft(box(-5,5,-9,9,0,T-.3),.3)
    sk=soft(box(-9,9,-11,11,0,3),.5)+extrude(hull2([(0,-3,5),(0,3,5)]),3+T); sk-=cyl(2.6,99,-1); ch-=cyl(2.1,14,-1); m.parts['ch']['solid']=ch; m.part('sk','Crosshead slide',sk,'link',note='fits the slot from behind; joins the crosshead with a short M5 screw or glue'); std_small(m)
    m.part('ax','Axle',axle(T+3.4+fw+gw+.7+am+.4+7.6),'steel',note=BOLT)
    m.put('base',I); m.put('frame',FRONT(0,Y,0)); m.put('ax',FRONT(O[0],Y,O[1])); m.put('fly',FRONT(O[0],y1,O[1]),'s',P=fr((cos(pi/Z),sin(pi/Z),0),(-sin(pi/Z),cos(pi/Z),0),FZ,(0,0,0))); m.put('arm',FRONT(O[0],ya,O[1]),'a',name='arm'); m.put('cap',FRONT(O[0],ya-am-.4,O[1]))
    m.arm=dict(c=c,O=O); pq=lambda part,y,P=None:m.inst.append(dict(part=part,M=np.array(FRONT(0,y,0),float),j='p',sg=1,P=P,parent=None,name=None,tx=None,show=None,sl=['px',1,0,0,'pz',0,0,1])); pq('pl',yg); pq('rod',yrod)
    Vz=[0,0,1]; m.put('ch',FRONT(0,yf-.3,0),'zh',tx=Vz); m.put('sk',FRONT(0,Y+3.2,0),'zh',tx=Vz); m.put('cap',FRONT(0,yrod-6.4,0),'zh',tx=Vz)
    m.hw=['One M5 × 16 screw to join the two halves of the crosshead (or glue them).']
    m.steps=['Push the axle through the frame and press the frame into the base. Fit the flywheel, sun gear towards you.','Put the arm on the planet’s journal, then glue the connecting rod onto the hexagon.','Mesh the planet with the sun gear and slip the arm onto the axle. Add a collar.','Join the crosshead to its slide through the slot of the frame, hook the rod over its pin and add a collar.','Turn the flywheel by its rim, or push the crosshead up and down: the flywheel turns twice for each journey of the planet.']; return m
def m40():
    G=kin(40)['G']; Z,mo,R,wd,be,zl,zu,xs=[G[q] for q in('Z','m','R','w','be','zl','zu','xs')]; m=Model(40,'Double oblique gears'); hw=wd/2; kt=tan(be)/R; pts=teeth(Z,mo,.24,thin=2)
    def her(s,off):
        q=lambda x:Pos(0,0,x+hw)*Rot(0,0,degrees(s*abs(x)*kt+off))*poly(pts); xsn=[-hw,-hw*2/3,-hw/3,0,hw/3,hw*2/3,hw]; p=None
        for a,b in zip(xsn,xsn[1:]): l=loft([q(a),q(b)],ruled=True); p=l if p is None else p+l
        rf=R-1.25*mo
        for i in range(5): p-=cyl(3.4,99,-1,13.2*cos(i*2*pi/5),13.2*sin(i*2*pi/5))
        return p-bore('d',60)
    m.part('base','Base',base(-xs-34,xs+34,-44,44,[('x',-26,26,s*xs-4,T) for s in(-1,1)],'507 · No. 40')); o=hull2([(0,zu,15),(-20,8,6),(20,8,6)]); m.part('sd','Bearing plate',plate(o,T,[(0,zl,HOLE),(0,zu,HOLE)],[],[],[],(-26,26)),note='two alike')
    m.part('gu','Driving gear, 20 teeth',her(1,0),'driver',note='chevron teeth, 28°',tol=(.08,.5)); m.part('gl','Driven gear, 20 teeth',her(-1,pi/Z),'driven',note='opposite hand; mark it',tol=(.08,.5)); m.part('crank','Crank arm',crank_d(),'driver'); m.part('grip','Crank grip',grip(),'small'); m.part('ptr','Pointer',ptr_d(),'driven'); std_small(m); Ls=2*xs+8+9+18; m.part('sh','Shaft',shaft(Ls),'steel',note='two alike; or 8 mm rod with a flat filed on it'); g=(2*(xs-4)-wd)/2-.4; m.part('sp','Spacer ring',tube(g,7),'small',note='keeps the gears in the middle')
    m.put('base',I)
    for s in(-1,1): m.put('sd',RIGHT(s*xs-4,0,0))
    m.put('sh',fr(FY,FZ,FX,(-xs-4-18,0,zu)),'a',P=SHAFT_P); m.put('sh',fr(FY,FZ,FX,(xs+4+18-Ls,0,zl)),'b',P=SHAFT_P); m.put('gu',RIGHT(-hw,0,zu),'a'); m.put('gl',RIGHT(-hw,0,zl),'b')
    for z,j in((zu,'a'),(zl,'b')):
        for s in(-1,1): m.put('sp',RIGHT(hw+.2 if s>0 else -hw-.2-g,0,z),j)
    crank_dd(m,lambda q:LEFT(-xs-4.4-q,0,zu),0,'a',-1); m.put('cap',RIGHT(xs+4.4,0,zu),'a'); m.put('ptr',RIGHT(xs+4.5,0,zl),'b'); m.put('cap',RIGHT(xs+10.9,0,zl),'b'); m.put('cap',LEFT(-xs-4.4,0,zl),'b',-1)
    m.steps=['Press one bearing plate into the base. Put each gear on its shaft with a spacer ring on both sides.','Mesh the two gears so the points of the chevrons meet, slide both shafts into the plate together, and add the second plate.','Add the crank, pointer and collars.','Turn the crank: several teeth are always in contact, and the two slants cancel each other’s side push.']; return m
MODELS={11:m11,12:m12,13:m13,14:m14,15:m15b,16:m16,17:m17,18:m18,19:m19,20:m20,21:m21,22:m22,23:m23,24:m24,25:m25,26:m26,27:m27,28:m28,29:m29,30:m30,31:m31,32:m32,33:m33,34:m34,35:m35,36:m36,37:m37,38:m38,39:m39,40:m40}
