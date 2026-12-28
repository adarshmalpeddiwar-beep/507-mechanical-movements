from models_301 import *
fl(311,312,314,316)
vee=lambda r,z0,h: [(r+3,z0),(r+3,z0+.3),(r-1,z0+h/2-.9),(r-1,z0+h/2+.9),(r+3,z0+h-.3),(r+3,z0+h)]
def pulley(r): return lambda F,q: rev([(0,0)]+vee(r,0,6)+[(0,6)])-cyl(HOLE/2,30,-2)
def geared(r,outline): return lambda F,q: extrude(poly(outline()),5.8)+rev([(0,5.6)]+vee(r,5.6,6.8)+[(0,12.4)])-cyl(HOLE/2,30,-2)
MODELS[320]=lambda: flatmodel(320,make={'pW':pulley(15),'pv':pulley(9),'gw':geared(16,lambda:next(q['p'] for q in [c for c in kin(320)['FM']['parts'] if c['id']=='gw'][0]['pr'] if q['k']=='p')),'rp':geared(16,lambda:next(q['p'] for q in [c for c in kin(320)['FM']['parts'] if c['id']=='rp'][0]['pr'] if q['k']=='p'))})
MODELS[313]=lambda: flatmodel(313,post=lambda m,F: (strip(m,'l1','Foot spring D',42,4.6,.6,1,'print it in PETG, or use 0.3 mm spring steel'),strip(m,'l2','Passing-spring',48,4,.4,1,'a strip of 0.1 to 0.15 mm steel is better')))
def pend317(m,F): strip(m,'cb','Compound bar C',90,8,2,1,'print the lower half of its thickness in another colour, if you like')
MODELS[317]=lambda: flatmodel(317,post=pend317)
def rib(path,t):
    from shapely.geometry import LineString
    g=LineString(path).buffer(t/2,cap_style=2); return extrude(poly(list(g.exterior.coords)[:-1]),1)
def never(m,id,name,solid,note,qty=1):
    m.part(id,name,solid,'steel',note=note)
    for _ in range(qty): m.inst.append(dict(part=id,M=np.array(UP(0,0,30),float),j=None,sg=1,P=None,parent=None,name=None,tx=None,show={'never':1}))
def spiral(m,F):
    G=kin(318)['G']; tot=G['tot']; path=[]
    for i in range(241):
        q=tot*i/240; r=G['ro']-(G['ro']-G['ri'])*q/tot; path.append((r*cos(pi+q),r*sin(pi+q)))
    from shapely.geometry import LineString
    g=LineString(path).buffer(.42,cap_style=2); never(m,'hs','Hair-spring',extrude(poly(list(g.exterior.coords)[:-1]),3.6),'print it flat in PETG, one line thick')
MODELS[318]=lambda: flatmodel(318,post=spiral)
def rims(m,F):
    from shapely.geometry import LineString
    R=48; g=LineString([(R*sin(a),R*cos(a)) for a in [2.2*i/60 for i in range(61)]]).buffer(1.5,cap_style=2); never(m,'rm','Compound rim',extrude(poly(list(g.exterior.coords)[:-1]),5.6),'brass outside, steel inside; the printed one shows the shape only',2)
MODELS[319]=lambda: flatmodel(319,post=rims)
def m315():
    G=kin(315)['G']; zt,zw,R,za,zg,mo,Zb,Zp=[G[q] for q in('zt','zw','R','za','zg','mo','Zb','Zp')]; m=Model(315,'Conical pendulum'); std_small(m); rb,rp=Zb*mo/2,Zp*mo/2
    ztop=zg-13; b=base(-54,78,-46,68,[('x',-13,13,46,T),('y',-30,30,46,T)],'507 · No. 315')+rev([(0,3),(12,3),(12,8),(9.5,11),(9.5,ztop),(0,ztop)])-cyl(HOLE/2,199,4); m.part('base','Base with step bearing',b); m.put('base',I)
    st=plate(hull2([(0,zt,15),(-24,8,6),(24,8,6)]),T,[],tongue=(-30,30))+Plane(origin=(-8,0,0),x_dir=(0,1,0),z_dir=(1,0,0))*extrude(poly([(zt-26,T-.1),(zt-10,T-.1+0),(zt+6,T-.1),(zt+6,63),(zt-6,63),(zt-10,58)]),16)-Plane(origin=(0,zt-60,54),x_dir=(1,0,0),z_dir=(0,1,0))*extrude(Circle(1.1),99)
    m.part('st','Stand with arm',st,'frame',note='printed on its back; the wire is glued into the small hole of the arm'); m.put('st',FRONT(0,54,0))
    m.part('sr','Bearing plate',plate(hull2([(0,zg+14,12),(-8,8,5),(8,8,5)]),T,[(0,zg+14,HOLE)],tongue=(-13,13))); m.put('sr',RIGHT(46,0,0))
    # crank shaft axis: level with the apex of the bevel gears
    zx=zg+rp; hb=12.6
    m.part('gb','Bevel gear, 20 teeth',bevelg(rb,Zb,mo,6,hb,'d',atan2(rb,rp)),'link',note='glued on the spindle'); m.put('gb',UP(0,0,zg-hb),'a'); hp=45.6-rb; m.part('gp','Bevel gear, 14 teeth',bevelg(rp,Zp,mo,6,hp,'d',atan2(rp,rb)),'driver',note='glued on the shaft of the crank'); m.put('gp',LEFT(45.6,0,zx),'c',-1)
    m.part('s1','Shaft of the crank',shaft(45.6-15+T+16.4),'steel',note=ROD); m.put('s1',RIGHT(15,0,zx),'c',P=SHAFT_P); crk(m,lambda q:RIGHT(54.4+q,0,zx),'c',18,1)
    m.part('sp','Spindle',shaft(za-4-4.5),'steel',note=ROD); m.put('sp',UP(0,0,4.5),'a',P=SHAFT_P)
    ar=extrude(hull2([(0,0,9),(R+9,0,6)]),6)-extrude(hull2([(R-5,0,3.7),(R+5,0,3.7)]),20)-bore('d',30); m.part('ar','Arm with slot',ar,'link',note='glued on the spindle; leads the pendulum round'); m.put('ar',UP(0,0,za-10),'a')
    be=atan2(R,zw-za); l=hypot(R,zw-za); ro=cyl(3,l*.9+9)-cyl(.9,16,-1); m.part('ro','Pendulum-rod',ro,'driven',note='the wire is glued into its upper end'); bo=soft(cyl(11,26),1.5)-cyl(3.15,60,-9); m.part('bo','Bob',bo,'driven',note='print it solid; glued on the rod')
    # the rod leans outwards and goes round with the arm (its own turning cannot be seen)
    d=(sin(be),0,-cos(be)); X=(cos(be),0,sin(be)); Yv=tuple(np.cross(d,X)); o=lambda s:(s*d[0],0,zw+s*d[2]); car(m,'ar','a'); addp(m,'ro',fr(X,Yv,d,o(.1*l)),None,1,None,None,'car'); addp(m,'bo',fr(X,Yv,d,o(.62*l+.1*l)),None,1,None,None,'car')
    m.hw=['Thin steel or brass wire, 0.5 mm, about 45 mm long.']; m.steps=['Press the stand and the bearing plate into the base.','Glue the large bevel gear and the arm on the spindle and stand it in the post of the base. Glue the small gear on the shaft of the crank, pass it through the plate and add the crank.','Glue the bob on the rod and the wire into the top of the rod. Put the lower end of the rod through the slot of the arm.','Lead the wire through the hole of the stand, straight above the spindle, and glue it there.','Turn the crank: the pendulum goes round without turning about itself.']; return m
MODELS[315]=m315
