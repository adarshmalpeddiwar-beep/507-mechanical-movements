from models_231 import *
fl(241,242,244,246,250)
RY=lambda a,o=(0,0,0):fr((cos(a),0,-sin(a)),(0,1,0),(sin(a),0,cos(a)),o)
def fpulley(R,w,kind,fl_=0): return flat_pulley(R,w,kind)+((cyl(R+fl_,1.5)-bore('round',9)) if fl_ else cyl(5,.1,0)-cyl(5.1,1,-.2))
def m243():
    G=kin(243)['G']; r,xv,zb,rg,xg,rc,zc,zg=[G[q] for q in('r','xv','zb','rg','xg','rc','zc','zg')]; m=Model(243,'One band from a level shaft to two upright shafts'); std_small(m); b=base(-98,98,-50,42,[('y',-44,44,-4,T)],'507 · No. 243')
    for s in(1,-1): b=b+rev([(0,3),(13,3),(13,8),(9.5,14),(9.5,zb-6.3),(0,zb-6.3)]).moved(Location((s*xv,0,0)))-cyl(HOLE/2,199,4,s*xv,0)
    m.part('base','Base with two step bearings',b); m.put('base',I); o=hull2([(-xg,zg,12),(xg,zg,12),(-36,8,5),(36,8,5)]); v=hull2([(0,zb+20,26),(0,zb+8,19)])
    m.part('frame','Frame plate',plate(o,T,[(0,zc,HOLE),(-xg,zg,8.3),(xg,zg,8.3)],[(-xg,zg,8,5.2),(xg,zg,8,5.2)],[],[(-xg,zg),(xg,zg)],(-44,44)),note='print on its back'); m.put('frame',FRONT(0,4,0))
    m.part('axle','Axle for a guide pulley',axle(T+5.2+10.8+7.4),'steel',note='or an M8 bolt; two alike'); 
    gp=flat_pulley(rg,10,'round',hub=9.4); m.part('gp','Guide pulley',gp,'link',note='two alike')
    for s in(1,-1): m.put('axle',FRONT(s*xg,4,zg)); m.put('gp',FRONT(s*xg,-9.6,zg),'g'); m.put('cap',FRONT(s*xg,-20.2,zg),'g')
    m.part('dp','Driving pulley',flat_pulley(rc,10,'d',hub=9),'driver',note='glued on its shaft'); m.put('dp',FRONT(0,-9.6,zc),'c'); m.put('cap',FRONT(0,-1.9-0,zc),'c') if False else None; m.part('sl','Level shaft',shaft(12+20+15.4+.8),'steel',note=ROD); m.put('sl',FRONT(0,12,zc),'c',P=SHAFT_P); m.put('cap',fr(-FX,FZ,FY,(0,4.4,zc)),'c',-1); crk(m,lambda q:FRONT(0,-20.5-q,zc),'c',24,1)
    m.part('vp','Upright pulley',cyl(r+2.6,1.5)+Pos(0,0,1.4)*(rev([(0,0),(r-.4,0),(r,2.5),(r+.1,5),(r,7.5),(r-.4,10.2),(0,10.2)]))-bore('d',30),'driven',note='two alike, glued on their shafts'); m.part('su','Upright shaft',shaft(zb+22-4.5),'steel',note=ROD+'; two alike'); m.part('ptr','Pointer',ptr_d(),'driven',note='two alike')
    for s in(1,-1): m.put('vp',UP(s*xv,0,zb-6),'v'); m.put('su',UP(s*xv,0,4.5),'v',P=SHAFT_P); m.put('ptr',UP(s*xv,0,zb+6.2),'v'); m.put('cap',UP(s*xv,0,zb+12.6),'v')
    m.hw=[f"Flat rubber band 9 mm wide, about {G['L']/10*.95:.0f} cm round, or a loop cut from thin rubber sheet."]; m.steps=['Push the two short axles through the frame from behind and press the frame into the base. Fit the guide pulleys with their collars.','Pass the level shaft through the frame, a collar behind; glue the driving pulley on it in front and add the crank.','Glue a pulley on each upright shaft and stand both shafts in their posts.','Lay the band behind round both upright pulleys, over the two guides and under the driving pulley. It twists a quarter turn on the way.']; return m
def m245():
    G=kin(245)['G']; ri,ro,H,zs,pin,L,tw=[G[q] for q in('ri','ro','H','zs','pin','len','tw')]; m=Model(245,'Bayonet joint'); a0=-pi/2-tw/2; w=pin+.4
    s=base(-42,42,-36,36,[],'507 · No. 245')+cyl(ro,H,5.9); s=s-cyl(ri,H+9,10)-Rot(0,0,degrees(a0))*box(ri-4,ro+4,-w,w,zs-w,99)
    n=12; cut=None
    for i in range(n+1): q=Rot(0,0,degrees(a0+tw*i/n))*(box(ri-4,ro+4,-w,w,zs-w,zs+w)); cut=q if cut is None else cut+q
    s=s-cut; m.part('base','Socket B on its foot',s,'frame',note='printed upright; the ceiling of the level slot is bridged'); m.put('base',I)
    a=soft(cyl(ri-.4,L),.8)-cyl(ri-5,L+4,-2)-Rot(0,0,degrees(a0))*Pos(0,0,26)*Rot(0,90,0)*cyl(2.45,12,8); m.part('pa','Part A',a,'driver'); S=['z',0,0,1]; addp(m,'pa',UP(0,0,zs-26),'a',1,None,S); u=(cos(a0),sin(a0),0); m.part('pin','Pin',cyl(pin,ro+3-(ri-4.6)),'driver',note='glued into the hole of part A'); addp(m,'pin',fr((-u[1],u[0],0),(0,0,1),u,(u[0]*(ri-4.6),u[1]*(ri-4.6),zs)),'a0' if False else None,1,None,S)
    # the pin turns with the part: hang it on a turning point on the axis
    m.inst.pop(); m.inst.append(dict(part='pa',M=np.array(UP(0,0,zs),float),j='a',sg=1,P=None,parent=None,name='car',tx=None,show={'never':1},sl=S)); addp(m,'pin',fr((-u[1],u[0],0),(0,0,1),u,(u[0]*(ri-4.6),u[1]*(ri-4.6),0)),parent='car')
    m.phis=[0,1,1.8,2.2,2.6,3,3.5,4.2,5,5.6,6.4,7.2,8,9]; m.steps=['Glue the pin into part A.','Let the pin down the open slot of the socket, push part A home and turn it to the left: it can no longer be drawn out.','Turn it back to set it free.']; return m
def m247():
    G=kin(247)['G']; R,W,bot,top,P0,lev,off=[G[q] for q in('R','w','bot','top','P','lev','off')]; m=Model(247,'Sounding-weight that lets go'); B=lambda *a:box(*a)
    m.part('base','Bottom of the sea',base(-64,64,-40,40,[],'507 · No. 247')); m.put('base',I)
    r=B(-W,W,bot,top,0,12.8)-B(-W-1,W+1,bot-1,28,10.4,20)-B(-5.2,5.2,bot+8,24,2.4,20)-B(-5.2,-.7,bot-1,bot+9,2.4,20)-B(4,W+1,-26,-11,2.4,20)-cyl(2.05,20,-1,*P0)-cyl(4,20,-1,0,top-9); S=['zr',0,0,1]; Y=6.4
    m.part('rod','Rod',r,'driver',note='printed on its back; hang it on a string'); addp(m,'rod',FRONT(0,Y,0),None,1,None,S); m.part('cov','Cover',B(-W,W,bot,27.8,0,2.4)-B(4,W+1,-26,-11,-1,9)-cyl(2.05,20,-1,*P0),'driver',note='glued on last'); addp(m,'cov',FRONT(0,Y-10.4,0),None,1,None,S)
    m.part('pin','Pin',cyl(1.95,12.8),'steel',note='or a piece of 4 mm rod'); addp(m,'pin',FRONT(P0[0],Y,P0[1]),None,1,None,S); m.part('ct','Catch',extrude(poly([[x-P0[0],y-P0[1]] for x,y in lev]),7.6)-cyl(2.2,20,-1),'link'); addp(m,'ct',FRONT(P0[0],Y-2.6,P0[1]),'k',1,None,S)
    m.part('pl','Piece that strikes the bottom',extrude(poly([[-4.9,7],[-1.1,4.4],[-1.1,-48],[7.4,-48],[7.4,-52],[-8,-52],[-8,-48],[-4.9,-48]]),7.6),'driven'); addp(m,'pl',FRONT(0,Y-2.6,0),None,1,None,['zp',0,0,1])
    b=(Sphere(R)&box(-40,40,-40,40,-20,40))-box(-8.4,8.4,-6.8,6.8,-40,40); m.part('ball','Weight',Pos(0,0,20)*b,'steel',note='print it solid'); addp(m,'ball',UP(0,0,0),None,1,UP(0,0,-20),['zb',0,0,1])
    m.phis=[0,1,2,3,3.6,4,4.6,5.2,6,7,8,9,9.6]; m.hw=['Compression spring about 4 mm across and 5 mm long, from a ball-pen, cut short.']; m.steps=['Lay the piece with the foot in the channel of the rod, then the catch on its pin, and the little spring between the catch and the wall.','Glue the cover on the rod, without glue on the moving pieces.','Push the weight on from below until the catch snaps out under it.','Let the rod down on the table: the foot is pushed in, the catch draws back and the weight stays below.']; return m
def m248():
    G=kin(248)['G']; p,ro,rf,ri,z2=[G[q] for q in('p','ro','rf','ri','z2')]; m=Model(248,'Union coupling'); B=base(-46,46,-40,40,[],'507 · No. 248')
    c=rev([(0,5.9),(34*.6,5.9),(12,14),(11,18),(11,40),(rf-.1,46.3),(0,46.3)])+threadsolid(ro,rf,p,z2-46.2,1,0,46.2)-cyl(ri,99,-1); m.part('base','Pipe C with screwed end, on its foot',B+c-cyl(ri,99,-1),'frame',note='printed upright'); m.put('base',I)
    m.part('pa','Pipe A with flange',rev([(ri,0),(17.6,0),(17.6,4),(10,4),(10,46),(ri,46)]),'driven'); addp(m,'pa',UP(0,0,z2),None,1,None,['z',0,0,1])
    nt=cham(hexa(48,24),hexa(48,24).edges()[:0],0) if False else hexa(48,24); nt=nt-Pos(0,0,-52)*threadsolid(ro,rf,p,20,1,.35,48)-cyl(19.6,4.4,13.9)-cyl(10.5,30,-1); m.part('nut','Nut B',Pos(0,0,24)*Rot(180,0,0)*nt,'driver',note='printed with its lip down'); addp(m,'nut',UP(0,0,52),'t',1,fr(FX,-FY,-FZ,(0,0,24)),['z',0,0,1])
    m.phis=[0,1,2,3,4,5,5.8,6.4,7,8,9,10,11]; m.steps=['Pass the nut over pipe A from above, lip upwards, so that it rests on the flange.','Set the flange on the end of pipe C and screw the nut down. A flat rubber ring between flange and pipe makes the joint tight.']; return m
def m249():
    G=kin(249)['G']; R,ri,rt,rb,zc,tl=[G[q] for q in('R','ri','rt','rb','zc','tilt')]; m=Model(249,'Ball-and-socket joint for tubing'); B=base(-50,50,-44,44,[],'507 · No. 249'); C_=R+.3
    ar=lambda r,a,b,n=16:[(r*cos(a+(b-a)*i/n),r*sin(a+(b-a)*i/n)) for i in range(n+1)]; h4=[(31*cos(pi/4+k*pi/2),31*sin(pi/4+k*pi/2)) for k in range(4)]
    lo=rev([(0,5.9),(20,5.9),(11,14),(9,20),(9,30),(24.6,46),(24.6,zc-10),(29,zc-5),(38,zc-5),(38,zc),(0,zc)]); lo=B+lo-Pos(0,0,zc)*Sphere(C_)-cyl(rb,99,-1)
    ring=rev([(C_,0),(38,0),(38,5),(24.6,5),(22,13),(sqrt(C_**2-13**2)+.4,13)]+ar(C_,.69,0)[1:])
    for x,y in h4: lo=lo-cyl(2.35,30,zc-14,x,y); ring=ring-cyl(2.6,30,-9,x,y)
    m.part('base','Lower tube with socket, on its foot',lo,'frame',note='printed upright'); m.put('base',I); m.part('ring','Ring',ring,'link'); m.put('ring',UP(0,0,zc+.2)); m.part('bolt','Bolt',hexa(8,3.4)+cyl(2.2,15.2),'small',note='four alike; glued into the socket, or use M4 bolts'); [m.put('bolt',DOWN(x,y,zc+5.2+3.4+.1)) for x,y in h4]
    a1=acos(rt/R); a2=acos(rb/ri); a0=-.66; ball=rev([(ri*cos(-.88),R*sin(a0))]+ar(R,a0,a1)+[(rt,62),(rb,62)]+ar(ri,a2,-.8,16)); z0=-R*sin(a0); m.part('tb','Upper tube with hollow ball',Pos(0,0,z0)*ball,'driven',note='printed opening down')
    m.inst.append(dict(part='cap',M=np.array(UP(0,0,zc),float),j='a',sg=1,P=None,parent=None,name='car',tx=None,show={'never':1})) if 'cap' in m.parts else m.inst.append(dict(part='bolt',M=np.array(UP(0,0,zc),float),j='a',sg=1,P=None,parent=None,name='car',tx=None,show={'never':1})); addp(m,'tb',RY(tl),'a',-1,UP(0,0,-z0),parent='car')
    m.steps=['Set the ball in the socket.','Slide the ring over the upper tube on to the ball and glue in the four bolts. A little grease makes the ball turn easily.','Move the upper tube: it leans any way and the passage stays open.']; return m
MODELS.update({243:m243,245:m245,247:m247,248:m248,249:m249})
