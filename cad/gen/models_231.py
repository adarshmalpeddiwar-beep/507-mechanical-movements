from models_221 import *
fl(231,232,233,235,236,238,239,240)
def crowns(N,R,w,ht,b,lean): # saw teeth on the edge of a ring, standing on z=0; b and lean in radians along the rim
    p=2*pi/N; P=make_face(Polyline((0,-.6),(R*p*b,-.6),(R*p*b,0),(R*lean,ht),(0,0) if lean==0 else (0,-.1),close=True)) if False else make_face(Polyline(*([(0,-.6),(R*p*b,-.6),(R*p*b,0),(R*lean,ht),(0,0)] if lean else [(0,-.6),(R*p*b,-.6),(R*p*b,0),(0,ht)]),close=True)); t=extrude(Plane(origin=(R-w-3,0,0),x_dir=(0,1,0),z_dir=(1,0,0))*P,2*w+6); r=None
    ring=cyl(R+w,ht+2,-1)-cyl(R-w,ht+4,-2)
    for k in range(N): q=Rot(0,0,360*k/N)*t; r=q if r is None else r+q
    return r&ring
def post_base(x0,x1,y0,y1,ztop,socks,label): return base(x0,x1,y0,y1,socks,label)+rev([(0,3),(13,3),(13,8),(9.5,14),(9.5,ztop),(0,ztop)])-cyl(HOLE/2,199,4)
def m234():
    G=kin(234)['G']; N,R,ht,d,lp,al,zw=[G[q] for q in('N','R','ht','d','lp','al','zw')]; zv=G['zt']+d; m=Model(234,'Verge escapement'); std_small(m)
    m.part('base','Base with step bearing',post_base(-78,96,-48,48,zw-.3,[('x',-13,13,58,T),('x',-13,13,-66,T)],'507 · No. 234')); m.put('base',I); m.part('sr','Bearing plate',plate(hull2([(0,zv,12),(-8,8,5),(8,8,5)]),T,[(0,zv,HOLE)],tongue=(-13,13)),note='two alike'); m.put('sr',RIGHT(58,0,0)); m.put('sr',RIGHT(-66,0,0))
    w=cyl(R+4,10)+cyl(9,14)+Pos(0,0,10)*crowns(N,R,3.4,ht,-.8,.02)-bore('d',30); m.part('cw','Crown-wheel, 11 teeth',w,'driver',note='glued on its shaft, which turns in the post'); m.put('cw',UP(0,0,zw),'w'); m.part('su','Short shaft',shaft(zw+14-4.5),'steel',note=ROD); m.put('su',UP(0,0,4.5),'w',P=SHAFT_P)
    for id,s,nm in(('pr',1,'Right pallet'),('pl',-1,'Left pallet')):
        bl=box(*((0,3.2) if s>0 else (-3.2,0)),-lp,0,0,10); m.part(id,nm,cyl(6,10)+Rot(0,0,degrees(s*al))*bl-bore('d',10),'driven',note='glued on the verge, middle over the teeth'); m.put(id,RIGHT(s*R-5,0,zv),'t')
    m.part('sv','Verge',shaft(170),'steel',note=ROD); m.put('sv',RIGHT(-78,0,zv),'t',P=SHAFT_P); m.put('cap',RIGHT(66.4,0,zv),'t'); m.put('cap',LEFT(-66.4,0,zv),'t',-1); br=extrude(hull2([(-46,0,7),(0,0,8)])+hull2([(46,0,7),(0,0,8)]),7)+cyl(7,16,0,-46,0)+cyl(7,16,0,46,0)-bore('d',7); m.part('br','Balance bar',br,'driven',note='glued on the end of the verge'); m.put('br',RIGHT(74,0,zv),'t')
    m.phis=[.1,.5,1,1.3,1.6,2,2.6,3.2,3.8,4.3,4.8,5.4,6]; m.steps=['Glue the crown-wheel on its short shaft and stand it in the post of the base.','Press the left plate into the base. Pass the verge through it, glue on the two pallets over the edge of the wheel, both keyed by the flat, and press in the right plate.','Add the collars and glue the balance bar on the end of the verge.','Turn the wheel gently with a finger, to the left seen from above: the pallets catch it by turns and the bar swings to and fro.']; return m
def m237():
    G=kin(237)['G']; N,R,ht,zb,wl,Lp=[G[q] for q in('N','R','ht','zb','wl','Lp')]; zh=zb+6+wl+14; m=Model(237,'Crown ratchet with a pawl on a swinging arm'); std_small(m)
    m.part('base','Base with step bearing',post_base(-54,56,-52,52,zb-.3,[],'507 · No. 237')); m.put('base',I)
    w=cyl(R+3.5,6)+(cyl(R+3.5,wl+6)-cyl(R-3.5,wl+9,3))+cyl(9,14)+Pos(0,0,wl+6)*crowns(N,R,3.5,ht,1,0)-bore('d',30); m.part('cw','Crown ratchet, 16 teeth',w,'driven',note='glued on the shaft'); m.put('cw',UP(0,0,zb),'w'); m.part('su','Shaft',shaft(zh+15-4.5),'steel',note=ROD); m.put('su',UP(0,0,4.5),'w',P=SHAFT_P); m.put('cap',UP(0,0,zh-13.4),'w'); m.put('cap',UP(0,0,zh+6.4),'w')
    m.inst.append(dict(part='cap',M=np.array(UP(0,0,zh),float),j='th',sg=1,P=None,parent=None,name='car',tx=None,show={'never':1}))
    g=soft(box(-9,9,-8,8,-6,6),.6)+Rot(0,90,0)*cyl(3.9,68,8)-Pos(0,0,-20)*bore('round',40); m.part('ar','Arm',Pos(0,0,9)*Rot(0,-90,0)*g,'driver',note='printed on end; turns freely on the shaft'); addp(m,'ar',I,parent='car',P=fr((0,0,-1),(0,1,0),(1,0,0),(-9,0,0)))
    pw=extrude(poly([[-4,6.6],[-7.5,0],[-4,-6.6],[1,-6],[8,-1.4],[Lp,-.9],[Lp,.9],[6,5]]),8)-bore('round',20); m.part('pw','Pawl',pw,'link',note='swings freely on the arm between two collars'); addp(m,'pw',RIGHT(R-4,0,0),'d',-1,parent='car'); addp(m,'cap',RIGHT(R+4.4,0,0),parent='car'); addp(m,'cap',LEFT(R-4.4,0,0),parent='car')
    m.part('kn','Knob',soft(cyl(7.5,14),1)-cyl(4,30,3),'driver',note='glued on the end of the arm'); addp(m,'kn',LEFT(79,0,0),parent='car')
    m.phis=[.1,.6,1.2,1.9,2.5,3.1,3.8,4.4,5,5.6,6.2,6.8,7.4]; m.steps=['Glue the crown ratchet on the shaft and stand the shaft in the post.','Put a collar on the shaft, then the arm, then the second collar: the arm must stay level and turn freely.','Slide collar, pawl and collar on the arm over the edge of the drum and glue on the knob. The pawl falls on the teeth by its own weight.','Swing the arm to and fro: the drum goes on by a tooth at each swing.']; return m
MODELS.update({234:m234,237:m237})
