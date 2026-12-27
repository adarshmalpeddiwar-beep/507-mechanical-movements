from models_161 import *
fl(171,172,174,175,176,177,178,179,180,185)
from models_102 import threadsolid
def parent(m,name,M,j,sg=1): m.inst.append(dict(part='cap',M=np.array(M,float),j=j,sg=sg,P=None,parent=None,name=name,tx=None,show={'never':1}))
def m173():
    def dk(F,q):
        s=cyl(42,6)
        for x0,x1,r in((-40,-32,3.9),(32,40,5.35)): s+=box(x0,x1,-8,8,0,22); s-=Pos(0,0,15)*(Rot(0,90,0)*cyl(r,9,x0-.5))
        for y in(-26,26): s-=cyl(7,20,-1,0,y)
        return s-cyl(4.1,6.1,-1)
    def post(m,F):
        G=kin(173)['G']; O=G['O']; parent(m,'dkf',FRONT(O[0],Y0-3,O[1]),'c'); X=lambda x:fr(FY,FZ,FX,(x,0,15))
        sc=cyl(3.5,12)+threadsolid(5,3.6,4,72.2,1,0,11.8)+cyl(3.5,17,84); m.part('sc','Screw',sc,'driven',note='print it standing, with a brim',tol=(.05,.3)); addp(m,'sc',X(-43.6),'a',parent='dkf')
        m.part('sw','Tappet wheel',extrude(make_face(Polyline(*[tuple(p) for p in G['st']],close=True)),8)+cyl(6.4,8)-cyl(3.6,20,-1),'driven',note='glued on the end of the screw'); addp(m,'sw',X(49),'a',parent='dkf'); m.part('sp','Stop',soft(cyl(6.5,3),.4)-cyl(3.6,9,-1),'small',note='glued on the other end of the screw'); addp(m,'sp',X(-43.6),'a',parent='dkf')
        n=box(-7,7,-8,8,6.3,24)+cyl(3.95,15.8,23.9); n-=Pos(-12,0,0)*Location(BP3(X(-43.6)))*Rot(0,0,degrees(.39))*threadsolid(5,3.6,4,72.2,1,.33,11.8); m.part('nt','Nut with wrist',Pos(0,0,-6.3)*n,'driven',tol=(.05,.3)); addp(m,'nt',UP(0,0,6.3),sl=['n',1,0,0],parent='dkf'); addp(m,'cap',UP(0,0,32.5),sl=['n',1,0,0],parent='dkf'); m.pins=getattr(m,'pins',set())|{'nt'}
    return flatmodel(173,make={'dk173':dk},post=post)
def BP3(M): M=np.array(M,float); return Plane(origin=tuple(M[:3,3]),x_dir=tuple(M[:3,0]),z_dir=tuple(M[:3,2]))
MODELS[173]=m173
