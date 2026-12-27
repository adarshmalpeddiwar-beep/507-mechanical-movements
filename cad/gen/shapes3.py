"""Outlines cut for 205-…; writes src/sims_dy_shapes3.js. Self-contained numbers must match the G of the movement."""
from shapes import *
out={}; rd=lambda g,t=.012:[[round(x,3),round(y,3)] for x,y in biggest(g).simplify(t).exterior.coords[:-1]]
import sys
from shapely.geometry import box
R_=lambda g,a,o=(0,0):A.rotate(g,degrees(a),origin=o)
def cam205():
    # wheel at (0,0), cam axis at (0,-D); one cam tooth to a wheel pitch of 30 deg; tooth: radial bar 5 wide from 34 to 52
    D,Rc,N=62,23,1440; tooth=box(34,-2.5,49.5,2.5).union(Point(49.5,0).buffer(2.5)); teeth=unary_union([R_(tooth,k*pi/6) for k in range(12)]); g=Point(0,0).buffer(Rc,quad_segs=60); sw=[]
    for i in range(N):
        c=2*pi*i/N; w=-c/12; t=R_(teeth.buffer(.12),w); t=A.translate(t,0,D); t=t.intersection(Point(0,0).buffer(Rc+2)); sw.append(R_(t,-c))
    g=biggest(g.difference(unary_union(sw)).buffer(-.6).buffer(.6)); 
    # play of the wheel with both cams half a turn apart
    def hit(c,dw): return any(A.translate(R_(teeth,-c/12+dw+(pi/12 if s else 0)),0,D).intersection(R_(g,c+(pi if s else 0))).area>.02 for s in(0,1))
    P=[]
    for i in range(0,24):
        c=2*pi*i/24; q=[]
        for sg in(1,-1):
            d=0
            while not hit(c,sg*d) and d<.3: d+=.004
            q.append(round(degrees(d),2))
        P.append(q)
    print(205,'area',round(g.area),'play',P); out[205]=dict(a=rd(g))
def pin208():
    p,Z,rp=10.5,8,8*10.5/2/pi; g=Point(0,0).buffer(rp+3,quad_segs=60); c=[]
    for n in(12,18,24):
        R=n*p/2/pi
        for i in range(-500,501):
            t=i/500*.9*(20/R)*1.2
            for k in range(-2,3):
                a=t+k*2*pi/n
                if abs(a)>1.2: continue
                z=R*sin(a); peg=box(rp-2.2,z-2.12,rp+30,z+2.12); c.append(R_(peg,-t*n/Z))
    g=g.difference(unary_union(c)); g=biggest(g.intersection(unary_union([R_(g,k*pi/4) for k in range(1)]))); g=biggest(g.difference(unary_union([R_(unary_union(c),k*pi/4) for k in range(8)]))).buffer(-.3).buffer(.3); print(208,'area',round(g.area)); out[208]=dict(p=rd(g))
def ell209():
    a,e,m=38,.6,2; pr=a*(1-e*e); r=lambda t:pr/(1-e*np.cos(t)) # t from the far vertex
    n=7200; t=np.linspace(0,2*pi,n+1); P=np.stack([r(t)*np.cos(t),r(t)*np.sin(t)],1); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); L=s[-1]; Z=round(L/2/(pi*m)); p=L/2/Z; print(209,'half has',Z,'teeth, pitch',round(p,3)); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.stack([T[:,1],-T[:,0]],1); t20=tan(radians(20)); mm=p/pi
    def make(s0,s1,ph): # toothed between arc lengths s0..s1 with gaps at ph+k p
        i0,i1=np.searchsorted(s,[s0,s1]); i1=min(i1,n); core=Polygon(P).buffer(-.04); band=Polygon(np.concatenate([P[i0:i1],(P[i0:i1]+N[i0:i1]*mm)[::-1]])).buffer(0); b=core.union(band.buffer(.01)); cuts=[]
        for i in range(0,n,6):
            for q in range(-3,2*Z+4):
                g=ph+q*p
                if g<s0-.01 or g>s1+.01: continue
                u=g-s[i]
                if abs(u)>8: continue
                w=p/4+.12; cuts.append(Polygon([tuple(P[i]+T[i]*x+N[i]*y) for x,y in((u-w+1.25*mm*t20,-1.25*mm),(u+w-1.25*mm*t20,-1.25*mm),(u+w+1.4*mm*t20,1.4*mm),(u-w-1.4*mm*t20,1.4*mm))]))
        return biggest(b.difference(unary_union(cuts)))
    # contact: A at local angle t (growing), B at local angle pi-u with r summing to 2a; B turns the other way
    A0=make(0,L/2,p/2); B0=make(0,L/2,0) # B contact runs from its near vertex (s=L/2) down to the far one (s=0)
    F=[]
    for i in range(1441):
        ta=2*pi*i/1440; rb=2*a-r(ta); cb=np.clip((1-pr/rb)/e,-1,1); u=acos(cb); tb=u if ta<=pi else 2*pi-u # local angle on B of the contact
        F.append((-ta,pi-tb if ta<=pi else pi-tb))
    ov=lambda x,y,f:R_(x,f[0]).intersection(A.translate(R_(y,f[1]),2*a,0))
    print('  overlap',round(max(ov(A0,B0,f).area for f in F[::6]),2))
    for _ in range(3):
        ca,cb_=[],[]
        for f in F:
            x=ov(A0,B0,f)
            if x.area>1e-4: x=x.buffer(.04); ca.append(R_(x,-f[0])); cb_.append(R_(A.translate(x,-2*a,0),-f[1]))
        if not ca: break
        A0=biggest(A0.difference(unary_union(ca)).buffer(-.04).buffer(.04)); B0=biggest(B0.difference(unary_union(cb_)).buffer(-.04).buffer(.04))
    print('  after',round(max(ov(A0,B0,f).area for f in F[::6]),3))
    # catch: a stud at the far end of A, a fork at the near end of B
    far=a*(1+e); near=a*(1-e); st=Point(far,0).buffer(3.12); sw=unary_union([R_(A.translate(R_(st,f[0]),-2*a,0),-f[1]) for f in F]); fk=Point(-near+1,0).buffer(12).difference(sw); fk=unary_union([q for q in (fk.geoms if fk.geom_type!='Polygon' else [fk])]); parts=[q for q in (fk.geoms if fk.geom_type!='Polygon' else [fk])]; print('  fork pieces',[(round(q.area),[round(v) for v in q.bounds]) for q in parts]); fk=max(parts,key=lambda q:q.area); fk=fk.buffer(-.5).buffer(.5); out[209]=dict(a=rd(A0),b=rd(B0),f=rd(fk),L=round(L,4))
    out[209]['ja']=[round(f[0],5) for f in F[::12]]; out[209]['jb']=[round(f[1],5) for f in F[::12]]
cam205(); pin208(); ell209()
for f in [v for k,v in list(globals().items()) if k.startswith('x_')]: f()
open(H+'/../../src/sims_dy_shapes3.js','w').write('/* generated by cad/gen/shapes3.py */\nObject.assign(SHAPES,'+json.dumps(out,separators=(',',':'))+');\n')
