"""Shared parts for the 507 Movements printable models. Units mm. Solids: build123d / OpenCASCADE.
Every part is modelled in the orientation it prints in: flat face on z = 0, no supports."""
from build123d import *
from math import *
import numpy as np
AX=7.9; HOLE=8.5; GR=2.2; H=11.0; SQ=10.0
def cyl(r,h,z=0,x=0,y=0): return Pos(x,y,z)*Cylinder(r,h,align=(Align.CENTER,Align.CENTER,Align.MIN))
def box(x0,x1,y0,y1,z0,z1): return Pos((x0+x1)/2,(y0+y1)/2,z0)*Box(x1-x0,y1-y0,z1-z0,align=(Align.CENTER,Align.CENTER,Align.MIN))
def hexa(af,h,z=0): return Pos(0,0,z)*extrude(RegularPolygon(af/2,6,major_radius=False),h)
def rev(pts): # profile [(r,z)...] about Z
    f=make_face(Polyline(*[(r,0,z) for r,z in pts],close=True)); return revolve(f,Axis.Z,360)
def cham(p,edges,d):
    for q in (d,d*.6,d*.3):
        try: return chamfer(edges,q)
        except Exception: pass
    return p
def soft(p,d=.6):
    """small chamfer on the outer top and bottom rims so edges look and feel finished"""
    try:
        fs=p.faces().filter_by(Axis.Z); z=[f.center().Z for f in fs]; top=[f for f in fs if f.center().Z>max(z)-1e-4]; bot=[f for f in fs if f.center().Z<min(z)+1e-4]
        return cham(p,[e for f in top+bot for e in f.outer_wire().edges()],d)
    except Exception: return p
def dbore(h,z=0,r=4.1,f=3.35): return cyl(r,h,z)-box(-9,9,-9,-f,z-1,z+h+1)
def tbore(h,z=0,r=7.15,f=6.35): return cyl(r,h,z)&box(-9,9,-f,f,z-1,z+h+1)
def bore(kind,h):
    return {'round':lambda:cyl(HOLE/2,h+2,-1),'d':lambda:dbore(h+2,-1),'tube':lambda:tbore(h+2,-1)}[kind]()
def vgroove(Rp,z):  # 45 degree V: prints without support and tolerates the cord arriving a few degrees off line
    a=Rp-2.12; b=a+.7; o=Rp+GR+1
    return [(o,z-(o-a)),(b,z-.7),(b,z+.7),(o,z+(o-a))]
def windows(n,r0,r1,w0,w1,h):
    """n spoke windows between r0 and r1, spokes 2*w0 wide at the hub and 2*w1 at the rim, corners rounded"""
    out=None
    for k in range(n):
        a0=2*pi*k/n; a1=a0+2*pi/n; q=asin(w0/r0); e=asin(w1/r1); P=lambda r,a:(r*cos(a),r*sin(a))
        w=Wire([Line(P(r0,a0+q),P(r1,a0+e)),ThreePointArc(P(r1,a0+e),P(r1,(a0+a1)/2),P(r1,a1-e)),Line(P(r1,a1-e),P(r0,a1-q)),ThreePointArc(P(r0,a1-q),P(r0,(a0+a1)/2),P(r0,a0+q))])
        f=make_face(w); f=fillet(f.vertices(),1.6) if r1-r0>5 else f; out=(out or [])+[f]
    return out
def web(n,rh,ro,r0,r1,w0,w1,h):
    f=Circle(ro)-windows(n,r0,r1,w0,w1,h); return extrude(f,h)
def cord_pulley(Rp,crank=False,hub=9,bk='round'):
    Ro=Rp+GR; g=vgroove(Rp,H/2); b=g[1][0]
    p=rev([(0,0),(Ro-.5,0),(Ro,.5),(Ro,H/2-(Ro-(Rp-2.12))),(b,H/2-.7),(b,H/2+.7),(Ro,H/2+(Ro-(Rp-2.12))),(Ro,H-.5),(Ro-.5,H),(0,H)])
    if Rp>=16:
        ri=Rp-6.5; big=Rp>=24; p-=cyl(ri,H+2,-1); p+=web(4 if big else 3,hub,ri+1,hub+1.2,ri-.6,3.8 if big else 3,2.8 if big else 2.6,6); p+=cyl(hub,H+.5)
    else:
        p+=cyl(min(hub,Rp-4),H+.5)
        for k in range(3):
            if Rp>=12: p-=cyl(1.5,H+2,-1,(Rp*.5+2.6)*cos(k*2*pi/3),(Rp*.5+2.6)*sin(k*2*pi/3))
    if crank: p+=hexa(15,6,H+.5)
    return p-bore(bk,H+8)
def flat_pulley(R,w,bk,crown=.5,hub=9,lip=.6):
    n=8; pr=[(0,0)]+[(R-crown*(2*i/n-1)**2,w*i/n) for i in range(n+1)]+[(0,w)]
    p=rev(pr); p-=cyl(R-4,w+2,-1); p+=web(4,hub,R-3,hub+3,R-4.6,3.2,2.8,5); p+=cyl(hub+(1.5 if bk=='tube' else 0),w+lip)
    return p-bore(bk,w+2)
def drum(R,w,bk='d'):
    p=soft(cyl(R,w),.5)-cyl(R-3,w+2,-1); p+=web(4,8,R-2,10,R-3.6,3.2,2.8,5); p+=cyl(8,w)
    return p-bore(bk,w)
def crank_hex(L=34): return _crank(L,lambda:hexa(15.35,12,-1),6)
def crank_d(L=34): return _crank(L,lambda:dbore(12,-1),8)
def _crank(L,cut,t):
    s=extrude(hull2([(0,0,12),(L,0,7.5)]),t); s=soft(s,.8)
    return s+cyl(AX/2,t+22.6,0,L,0)-cut()
def grip():
    p=rev([(HOLE/2,0),(6.6,0),(7.2,1),(6.2,7),(7.4,13.5),(6.6,14.6),(HOLE/2,14.6)]); return p
def cap(): # split collar: springs onto an 8 mm axle or shaft
    p=rev([(3.9,.4),(4.2,0),(6.6,0),(7.2,.6),(7.2,6),(6.2,7),(3.9,7)]); return p-box(0,9,-.7,.7,-1,9)
def axle(L): # stand-in for an M8 bolt: hex head keyed in the plate
    p=hexa(12.7,4)+cyl(AX/2,L); return cham(p,p.edges().filter_by(GeomType.CIRCLE).sort_by(Axis.Z)[-1:],.6)
def shaft(L): # printed lying on its flat, axis along X
    c=make_face(Wire([ThreePointArc((-sqrt(AX*AX/4-3.2**2),-3.2),(0,AX/2),(sqrt(AX*AX/4-3.2**2),-3.2)),Line((sqrt(AX*AX/4-3.2**2),-3.2),(-sqrt(AX*AX/4-3.2**2),-3.2))]))
    p=extrude(Plane.YZ*c,L); return Pos(0,0,3.2)*p
SHAFT_P=np.array([[0,1,0,0],[0,0,1,-3.2],[1,0,0,0],[0,0,0,1]],float) # print frame -> frame with the axis on Z
def tube(L,ro=7,ri=4.3,flat=None):
    p=cyl(ro,L)
    if flat: p&=box(-9,9,-flat,flat,-1,L+1)
    return p-cyl(ri,L+2,-1)
def hull2(circs):
    """exact outline of a belt drawn round circles (x,y,r): true arcs joined by tangent lines"""
    N=1440; idx=[max(range(len(circs)),key=lambda i:circs[i][0]*cos(t)+circs[i][1]*sin(t)+circs[i][2]) for t in (2*pi*k/N for k in range(N))]
    sw=[]
    for k in range(N):
        i,j=idx[k-1],idx[k]
        if i!=j:
            f=lambda t:(circs[i][0]-circs[j][0])*cos(t)+(circs[i][1]-circs[j][1])*sin(t)+circs[i][2]-circs[j][2]
            lo,hi=2*pi*(k-1)/N,2*pi*k/N
            for _ in range(60):
                m=(lo+hi)/2
                if f(m)>0: lo=m
                else: hi=m
            sw.append((lo,i,j))
    if not sw: x,y,r=circs[idx[0]]; return Pos(x,y)*Circle(r)
    P=lambda i,t:(circs[i][0]+circs[i][2]*cos(t),circs[i][1]+circs[i][2]*sin(t)); E=[]
    for n,(t,i,j) in enumerate(sw):
        t2=sw[(n+1)%len(sw)][0]; t2+=2*pi if t2<=t else 0
        E+=[Line(P(i,t),P(j,t)),ThreePointArc(P(j,t),P(j,(t+t2)/2),P(j,t2))]
    return make_face(Wire(E))
def plate(outline,T=8,holes=(),bosses=(),cut=(),hexes=(),tongue=None,extra=()):
    """upright plate, printed on its back. local x right, y up (world z), z toward the viewer"""
    p=extrude(outline,T); p=soft(p,.8)
    for w in cut: p-=Pos(0,0,-1)*extrude(w,T+2)
    if tongue: p+=box(tongue[0],tongue[1],2,20,0,T); p&=box(-400,400,2,400,-1,60)
    for x,y,r,h in bosses: p+=cyl(r,h+T,0,x,y)
    for x,y,d in holes: p-=cyl(d/2,60,-1,x,y)
    for x,y in hexes: p-=Pos(x,y,0)*hexa(13.15,4.3)
    for e in extra: p-=e
    return p
def tri(pts,r=5):
    f=make_face(Polyline(*pts,close=True)); return fillet(f.vertices(),r)
def base(x0,x1,y0,y1,sockets,label,peds=(),holes=(),hexes=(),T=6):
    """sockets: ('y',xa,xb,yfront,t) for a plate facing the viewer, ('x',ya,yb,xleft,t) for one facing sideways"""
    p=extrude(Pos((x0+x1)/2,(y0+y1)/2)*RectangleRounded(x1-x0,y1-y0,9),T); p=soft(p,1)
    for k,a,b,c,t in sockets:
        w=4.2; s=(box(a-w,b+w,c-w,c+t+w,T-1,18) if k=='y' else box(c-w,c+t+w,a-w,b+w,T-1,18))
        s=cham(s,s.faces().sort_by(Axis.Z)[-1].edges(),1.4); p+=s
    for x,y,r,h in peds: p+=cyl(r,h,0,x,y)
    for k,a,b,c,t in sockets:
        g=.15; p-=(box(a-g,b+g,c-g,c+t+g,2,40) if k=='y' else box(c-g,c+t+g,a-g,b+g,2,40))
    for x,y,d in holes: p-=cyl(d/2,200,-1,x,y)
    for x,y in hexes: p-=Pos(x,y,0)*hexa(13.15,4.3)
    tx=Text(label,8.5,font_style=FontStyle.BOLD,align=(Align.MIN,Align.MIN)); p-=Pos(x0+9,y0+5,T-.8)*extrude(tx,2)
    return p
def rail(L): # square tie bar and guide
    p=box(0,L,-SQ/2+.1,SQ/2-.1,0,SQ-.2); return cham(p,p.edges().filter_by(Axis.X),.6)
def fork(ys,half=5.3): # slides on the rail; two open slots steer both runs of the belt
    x=half+3.4; p=box(-x,x,-ys-9,ys+9,0,8); p=cham(p,p.edges().filter_by(Axis.Z),2.5); c=box(-x,x,-9.5,9.5,0,17); c=cham(c,c.edges().filter_by(Axis.X).group_by(Axis.Z)[-1],2); p+=c
    p-=box(-x-1,x+1,-SQ/2-.25,SQ/2+.25,3.2,3.2+SQ+.4)
    for s in (-1,1): p-=box(-half,half,min(s*(ys-5),s*(ys+20)),max(s*(ys-5),s*(ys+20)),-1,30)
    return p
def cord_ring(L): # TPU cord, 3 mm, with a narrow flat to print on
    R=L*.98/2/pi; f=Pos(R,0)*Circle(1.5)&Pos(R,.15)*Rectangle(4,2.7); return Pos(0,0,1.2)*revolve(Plane.XZ*f,Axis.Z,360)
def flat_ring(L,w=9): R=L*.985/2/pi; return tube(w,R+.6,R-.6)
def cord_open(L):
    R=(L+14)/2/pi; g=7/R; f=Pos(R,0)*Circle(1.5)&Pos(R,.15)*Rectangle(4,2.7); p=Rot(0,0,degrees(g))*(Pos(0,0,1.2)*revolve(Plane.XZ*f,Axis.Z,360-2*degrees(g)))
    for s in (-1,1): p+=cyl(2.8,3.6,0,R*cos(g),s*R*sin(g))
    return p
def bevel(R,Z,m,F,hub,bk,hr=10):
    """mitre bevel gear: involute teeth of the equivalent spur gear, tapering to the common apex. z=0 is the pitch plane before the hub is added below"""
    d=pi/4; c=cos(d); Rv=R/c; Zv=Z/c; al=radians(20); rb=Rv*cos(al); ra=Rv+m; rf=Rv-1.2*m; inv=lambda a:tan(a)-a
    half=(pi*m/2-.16)/2/Rv; pts=[]
    def fl(r): a=acos(min(1,rb/r)); return half+inv(al)-inv(a)
    def onplane(rho,th): # point on the back cone, projected through the apex (0,0,R) to z=-1.8
        r=rho*c; z=-R+rho*sin(d); k=(R+1.8)/(R-z); a=th/c; return (r*k*cos(a),r*k*sin(a))
    prof=[]; r0=max(rf,rb+1e-6); N=6
    for i in range(N+1): r=r0+(ra-r0)*i/N; prof.append((r,fl(r)))
    root=[(rf,min(fl(r0)+.02,pi/Zv*.93))] if rf<r0 else []
    prof=root+prof
    for k in range(Z):
        b=k*2*pi/Zv
        for r,h in prof: pts.append(onplane(r,b-h))
        for r,h in reversed(prof): pts.append(onplane(r,b+h))
    zt=R-(R+1.8)*.5; big=make_face(Polyline(*pts,close=True)); s=.5
    t=loft([Pos(0,0,-1.8)*big,Pos(0,0,zt)*scale(big,s)],ruled=True)
    Re=R*sqrt(2); k=(Re-F)/Re; aa=(R+m*c,m*c); ff=(R-1.2*m*c,-1.2*m*c); q=lambda p:(p[0]*k,R-(R-p[1])*k)
    a2=(aa[0]+3,aa[1]+3); a2k=q(a2); f2=(ff[0]-6,ff[1]-6); bl=rev([(0,-1.8),(ff[0]-(1.8+ff[1])*1 if -1.8<ff[1] else ff[0],-1.8),a2,a2k,(q(ff)[0]-2,q(ff)[1]-2),(0,q(ff)[1]-2)])
    g=t&bl; g+=rev([(0,-hub),(hr,-hub),(hr,max(-hub+.4,-5-(R-5.5-hr))),(R-5.5,-5),(ff[0]-.2-(1.8+ff[1]),-1.8),(0,-1.8)]) ; g=Pos(0,0,hub)*g
    return g-bore(bk,60)
