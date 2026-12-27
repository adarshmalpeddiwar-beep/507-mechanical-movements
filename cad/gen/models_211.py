from models_201 import *
fl(211,212,213,214,215,216,217,218,220)
def m219():
    G=kin(219)['G']; n,R,e,zt,za=[G[q] for q in('n','R','e','zt','za')]; m=Model(219,'Crown-wheel set off its centre'); std_small(m); zb=zt-6
    B=base(-58,100,-52,52,[('x',-13,13,x,T) for x in(58,82)],'507 · No. 219',peds=[(0,0,9.5,zb-.3)]) if False else base(-58,100,-52,52,[('x',-13,13,x,T) for x in(58,82)],'507 · No. 219')+rev([(0,3),(13,3),(13,8),(9.5,14),(9.5,zb-.3),(0,zb-.3)])
    m.part('base','Base with step bearing',B-cyl(HOLE/2,99,4),note='the crown-wheel turns on the top of the post'); m.put('base',I); o=hull2([(0,za,12),(-8,8,5),(8,8,5)]); m.part('sr','Bearing plate',plate(o,T,[(0,za,HOLE)],tongue=(-13,13)),note='two alike'); m.put('sr',RIGHT(58,0,0)); m.put('sr',RIGHT(82,0,0))
    w=cyl(46,6,0,e,0)+cyl(9,14)
    for k in range(n): t=2*pi*k/n; w=w+rev([(0,5),(2,5),(2,10.2),(1.3,11+6-.0-6+6-0),(0,17)]) .moved(Location((e+R*cos(t),R*sin(t),0)))
    m.part('cw','Crown-wheel, 24 pins',w-bore('d',40),'driver',note='its shaft hole is 8 mm off the centre; glued on the shaft'); m.put('cw',UP(0,0,zb),'w'); zc=zb+46; m.part('su','Upright shaft',shaft(zc+15.4-4.5),'steel',note=ROD); m.put('su',UP(0,0,4.5),'w',P=SHAFT_P); crk(m,lambda q:UP(0,0,zc+q),'w',20,1)
    m.part('pn','Long pinion, 8 slots',Rot(0,0,-90)*(extrude(poly(SH3(208)['p']),28)-Rot(0,0,90)*bore('d',40)),'driven',note='glued on its shaft'); m.put('pn',RIGHT(29.6,0,za),'p',-1); m.put('cap',LEFT(29.2,0,za),'p',1); m.part('sa','Pinion shaft',shaft(105-21),'steel',note=ROD); m.put('sa',RIGHT(21,0,za),'p',-1,P=SHAFT_P); m.part('ptr','Pointer',ptr_d(),'driven'); m.put('ptr',RIGHT(90.4,0,za),'p',-1); m.put('cap',RIGHT(96.8,0,za),'p',-1)
    m.phis=[0,.1,.2,.3,.4,.9,1.6,2.5,3.3,4,5,6,7]; m.steps=['Press the two bearing plates into the base.','Glue the crown-wheel on the upright shaft, stand the shaft in the post and add the crank and a collar on top.','Pass the pinion shaft through both plates, glue the pinion on it over the crown and add collar and pointer.','Turn the crank evenly: the pointer runs fast and slow.']; return m
MODELS.update({219:m219})
