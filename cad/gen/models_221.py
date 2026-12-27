from models_211 import *
fl(221,222,223,224,225,227,228,229,230)
def m226():
    G=kin(226)['G']; R,Z,mo,z,x1,x2,h=[G[q] for q in('R','Z','m','z','x1','x2','h')]; m=Model(226,'Six equal bevel gears'); std_small(m); F=8.5; T=8; o=hull2([(0,z,12),(-8,8,5),(8,8,5)])
    m.part('base','Base',base(-94,86,-62,42,[('x',-13,13,62,T),('x',-13,13,-80,T),('y',x1-13,x1+13,-46,T)],'507 · No. 226')); m.put('base',I); m.part('sr','Bearing plate',plate(o,T,[(0,z,HOLE)],tongue=(-13,13)),note='three alike'); m.put('sr',RIGHT(62,0,0)); m.put('sr',RIGHT(-80,0,0)); m.put('sr',FRONT(x1,-38,0))
    gd=bevel(R,Z,mo,F,h,'d'); gr=bevel(R,Z,mo,F,h,'round')
    m.part('gf','Gear on shaft F',gd,'driven',note='glued on the shaft'); m.put('gf',LEFT(x1+28,0,z),'f',-1); m.part('gb','Gear on shaft B',bvl(R,Z,mo,F,h,'d'),'driver',note='glued on the shaft; a gap over the flat'); m.put('gb',fr((-1,0,0),(0,0,1),(0,1,0),(x1,-28,z)),'b',-1)
    m.part('gc','Loose gear',gr,'link',note='four alike: two glued back to back make the hollow shaft C, one is D, one is E'); m.put('gc',RIGHT(x1-28,0,z),'c'); m.put('gc',LEFT(x2+28,0,z),'c',-1); m.put('gc',RIGHT(x2-28,0,z),'e')
    m.part('ptr','Pointer',soft(extrude(hull2([(0,0,8),(22,0,4)]),6),.8)-bore('round',30),'driven',note='glued on the back of gear E'); m.put('ptr',RIGHT(x2-34,0,z),'e')
    m.inst.append(dict(part='cap',M=np.array(RIGHT(x2,0,z),float),j='f',sg=1,P=None,parent=None,name='car',tx=None,show={'never':1}))
    ar=soft(box(-8,8,-9,10.5,-6,6),.6)+Rot(-90,0,0)*cyl(3.9,37,10)-Pos(0,0,-15)*bore('d',30); m.part('ar','Arm A with stud',Pos(0,0,9)*Rot(90,0,0)*ar,'driver',note='printed stud up; glued on the shaft'); addp(m,'ar',I,parent='car',P=fr((1,0,0),(0,0,-1),(0,1,0),(0,-9,0)))
    addp(m,'gc',fr((0,0,1),(-1,0,0),(0,-1,0),(0,28,0)),'d',-1,parent='car'); addp(m,'cap',fr((0,0,1),(1,0,0),(0,1,0),(0,28.3,0)),parent='car')
    m.part('sf','Shaft F',shaft(80+78),'steel',note=ROD); m.put('sf',RIGHT(-88,0,z),'f',P=SHAFT_P); m.put('cap',LEFT(62-.3,0,z),'f',-1); m.put('cap',LEFT(-80-.3,0,z),'f',-1) if False else None; m.put('cap',RIGHT(-71.7,0,z),'f')
    m.part('sb','Shaft B',shaft(46+15.4-13),'steel',note=ROD); m.put('sb',FRONT(x1,-13,z),'b',P=SHAFT_P); crk(m,lambda q:FRONT(x1,-46.4-q,z),'b',22,1); m.phis=[.05,.3,.6,1,1.4,2,2.7,3.4,4.2,5]
    m.steps=['Press the three bearing plates into the base; leave the one on the right loose until the shaft is in.','Glue two loose gears back to back: that is the hollow shaft C. Glue the pointer on the back of a third, which is E, and hang the fourth, D, on the stud of the arm with a collar.','Slide on shaft F, from the left: a collar, E, the arm with D between the two gears, C, the gear with the flat, a collar. Glue only the arm and the last gear to the shaft.','Glue its gear on shaft B, set it in the front plate in gear with both wheels, and add the crank.','Turn the crank once and count the turns of the pointer.']; return m
MODELS.update({226:m226})
