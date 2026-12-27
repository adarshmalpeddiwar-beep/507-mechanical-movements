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
fl(181,182,183,184,186,187,188,189)
def m190():
    N=fr((0,0,1),(1,0,0),(0,1,0),(46,0,7))
    mk=lambda F,q:solid(q['pr'])-Location(BP3(N))*threadsolid(5,3.6,4,40,1,.33,-20)
    def post(m,F):
        G=kin(190)['G']; P=G['P']; parent(m,'h',FRONT(P[0],Y0-4,P[1]),'t'); sc=cyl(3.4,4.2,-4)+threadsolid(5,3.6,4,56,1,0,0)
        kn=Pos(0,0,56)*(soft(extrude(hull2([(0,0,11),(24,0,7.5)]),8),.8)+cyl(3.95,31,0,24,0)); m.part('sc','Screw with handle',Pos(0,0,0)*Rot(0,0,0)*(Pos(0,0,4)*(sc+kn)),'driver',note='print it upright with supports under the handle, or upside down with the pin cut off',tol=(.05,.3)) if False else None
        m.part('sc','Clamp screw',Pos(0,0,4)*(sc+cyl(3.5,8.2,55.9)&box(-9,9,-9,9,-5,64)),'driver',note='print it standing, with a brim',tol=(.05,.3)); m.part('ha','Handle',soft(extrude(hull2([(0,0,11),(24,0,7.5)]),8),.8)-cyl(3.62,20,-1)+cyl(3.95,30.4,0,24,0),'driver',note='glued on the screw'); 'grip' in m.parts or m.part('grip','Grip',grip(),'small')
        S=['me',0,1,0]; addp(m,'sc',N,'s',P=fr(FX,FY,FZ,(0,0,-4)),sl=S,parent='h'); addp(m,'ha',N,'s',P=fr(FX,FY,FZ,(0,0,56)),sl=S,parent='h'); addp(m,'grip',N,'s',P=fr(FX,FY,FZ,(24,0,64.4)),sl=S,parent='h'); addp(m,'cap',N,'s',P=fr(FX,FY,FZ,(24,0,79.2)),sl=S,parent='h'); m.pins=getattr(m,'pins',set())|{'ha'}
    return flatmodel(190,make={'hd190':mk},post=post)
MODELS[190]=m190
