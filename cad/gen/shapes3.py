"""Outlines cut for 205-…; writes src/sims_dy_shapes3.js. Self-contained numbers must match the G of the movement."""
from shapes import *
out={}; rd=lambda g,t=.012:[[round(x,3),round(y,3)] for x,y in biggest(g).simplify(t).exterior.coords[:-1]]
import sys
from shapely.geometry import box,LineString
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
def x_lock211():
    # wheel at (0,0) pitch radius 42, pinion 14 teeth at (D,0), turned -3 per unit while in gear; module 2
    m,Zp,Zw=2,14,42; D=(Zp+Zw)*m/2; Rl=43.6; cut=Point(-D,0).buffer(Rl+.12,quad_segs=200); gp=gearpoly(Zp,m,back=-.02)
    # pinion: locking hollow at angle pi, horns of full radius on both sides of it
    horn=Point(0,0).buffer(16.6,quad_segs=60).intersection(Polygon([(0,0)]+[(60*cos(pi+t),60*sin(pi+t)) for t in np.linspace(-.92,.92,40)])); P=gp.difference(Polygon([(0,0)]+[(60*cos(pi+t),60*sin(pi+t)) for t in np.linspace(-.92,.92,40)])).union(Point(0,0).buffer(11.4,quad_segs=60)).union(horn); P=biggest(P.difference(cut)).buffer(-.25).buffer(.25)
    span=2*pi/3; N=2400; F=[(-span/2+span*i/N) for i in range(N+1)] # wheel angle w counted from the middle of the movement
    pa=lambda w:-3*(w+span/2) # pinion angle, 0 at rest
    W=Point(0,0).buffer(Rl,quad_segs=240); sw=unary_union([R_(A.translate(R_(P.buffer(.07),pa(w)),D,0),-w) for w in F]); W=biggest(W.difference(sw)).buffer(-.12).buffer(.12)
    # guide-piece on the pinion and two fingers on the wheel, in a plane of their own
    fing=[R_(unary_union([Point(36,0).buffer(3.5),Point(46,0).buffer(2.6)]).convex_hull,a) for a in(radians(50),-radians(50))]; g=Point(0,0).buffer(17,quad_segs=60); c=[]
    for i in range(-900,901):
        w=radians(i/9); r=pa(min(max(w,-span/2),span/2)); c+=[R_(A.translate(R_(f.buffer(.12),w),-D,0),-r) for f in fing]
    g=biggest(g.difference(unary_union(c)).buffer(-.6).buffer(.6)); print('  guide',round(g.area)); fw=unary_union(fing)
    def play(w):
        r=pa(min(max(w,-span/2),span/2)); q=[]
        for sg in(1,-1):
            d=0
            while d<.5 and R_(W,w).intersection(A.translate(R_(P,r+sg*d),D,0)).area<.03 and R_(fw,w).intersection(A.translate(R_(g,r+sg*d),D,0)).area<.03: d+=.01
            q.append(round(degrees(d),1))
        return q
    print(211,'area',round(W.area),'play by wheel angle',[(round(degrees(w)),play(w)) for w in np.linspace(-span/2-.2,span/2+.2,25)]); out[211]=dict(w=rd(W),p=rd(P),g=rd(g))
def geneva(n,N,D,pr):
    r=D*sin(pi/N); Rb=D*cos(pi/N)+1; rl=r-pr-1.2; s0=D-r-pr-.8; g=Point(0,0).buffer(Rb,quad_segs=90)
    for k in range(N): g=g.difference(R_(box(s0,-pr-.15,99,pr+.15).union(Point(s0,0).buffer(pr+.15)),2*pi*k/N+pi/N))
    for k in range(1,N): g=g.difference(R_(Point(D,0).buffer(rl+.18,quad_segs=90),2*pi*k/N))
    g=biggest(g).buffer(-.75).buffer(.75)
    # locking hub of the driver: full circle minus the sweep of the star while the pin is in a slot
    h=Point(0,0).buffer(rl,quad_segs=120); sw=[]
    for i in range(-300,301):
        a=i/300*(pi/2-pi/N); b=atan2(r*sin(a),D-r*cos(a)); sw.append(R_(A.translate(R_(g.buffer(.1),pi/N*0+0*b),0,0),0) if False else R_(A.translate(R_(g.buffer(.12),b+pi+pi/N),D,0),-(-a)) )
    # driver at (0,0), star at (D,0); driver angle a (pin at angle a seen from the driver), star turned by -b
    sw=[]
    for i in range(-300,301):
        a=i/300*(pi/2-pi/N); b=atan2(r*sin(a),D-r*cos(a)); sw.append(R_(A.translate(R_(g.buffer(.12),pi-pi/N*(2*2-1)-b),D,0),-a))
    h=biggest(h.difference(unary_union(sw))).buffer(-.2).buffer(.2); print(n,'star',round(g.area),'hub',round(h.area)); out[n]=dict(b=rd(g),h=rd(h),r=round(r,4),Rb=round(Rb,3),rl=round(rl,3))
def x_gen(): geneva(212,5,60,3.4); geneva(215,6,60,3)
def x_mut216():
    # wheel at (0,0) turns clockwise by phi; pinion 14 teeth stands at (0,-34)
    m,Ze,Zi,Zp,n,D=2,20,48,14,12,34; P=gearpoly(Zp,m,back=-.02); E=n*2*pi/Ze; I=n*2*pi/Zi; g=(2*pi-E-I)/2; rE,rI=Ze/Zp,Zi/Zp
    def pin(u): 
        u=u%(2*pi)
        return (u*rE if u<E else E*rE if u<E+g else E*rE-(u-E-g)*rI if u<E+g+I else 0)+pi/2
    def sector(r0,r1,a0,a1): 
        t=np.linspace(a0,a1,90); return Polygon([(r1*cos(x),r1*sin(x)) for x in t]+[(r0*cos(x),r0*sin(x)) for x in t[::-1]])
    N=3600; sw=unary_union([R_(A.translate(R_(P.buffer(.1),pin(2*pi*i/N)),0,-D),2*pi*i/N) for i in range(N)])
    Re,Ri=Ze*m/2,Zi*m/2; a=-pi/2
    ext=Point(0,0).buffer(Re-1.3*m,quad_segs=60).union(sector(5,Re+m*.95,a,a+E)).difference(sw).buffer(-.12).buffer(.12)
    b=a+E+g; ring=sector(Ri-.85*m,Ri+1.3*m+3,b,b+I).difference(sw); hole=Point(0,0).buffer(Ri+1.3*m,quad_segs=120); hole=hole.difference(biggest(ring.union(Point(0,0).buffer(Ri+1.3*m+6).difference(hole))).buffer(-.12).buffer(.12))
    ext=biggest(ext); hole=biggest(hole)
    def play(u):
        q=[]; W=R_(ext,-u); H=R_(hole,-u)
        for sg in(1,-1):
            d=0
            while d<.45:
                p=A.translate(R_(P,pin(u)+sg*d),0,-D)
                if W.intersection(p).area>.03 or p.difference(H).area>.03: break
                d+=.01
            q.append(round(degrees(d),1))
        return q
    print(216,[(round(degrees(u)),play(u)) for u in np.linspace(0,2*pi,49)]); out[216]=dict(e=rd(ext),r=rd(hole),p=rd(P))
out[214]=dict(a=rd(gearpoly(15,8/3,back=.03)),b=rd(gearpoly(12,8/3,back=.03)))
def x_rel218():
    # release cam: H=(0,0), cam shaft at O; everything as in the simulation
    O=(-38,-40); rq,rt=37,41; aq,at_=radians(160),radians(211); km=radians(9.5); sm=lambda u:(1-cos(pi*u))/2
    def law(t):
        t=degrees(t)%360
        if t<80: return -30*sm(t/80),0
        if t<220: return -30+60*sm((t-80)/140),0
        if t<248: return 30,sm((t-220)/28)
        if t<328: return 30-30*sm((t-248)/80),1
        return 0,1-sm((t-328)/32)
    q0=(rq*cos(aq),rq*sin(aq)); ch=[(37+4*i/8-0,160+51*i/8) for i in range(9)]; ch=[(r*cos(radians(a))-q0[0],r*sin(radians(a))-q0[1]) for r,a in ch]; tail=LineString(ch).buffer(4.03,quad_segs=16).union(Point(0,0).buffer(7.25)); path=[]
    N=1440; sw=[]; pose=[]
    for i in range(N):
        t=2*pi*i/N; l,k=law(t); l=radians(l); Q=(rq*cos(aq+l),rq*sin(aq+l)); T=(rt*cos(at_)-rq*cos(aq),rt*sin(at_)-rq*sin(aq)); a=l+k*km; T=(Q[0]+T[0]*cos(a)-T[1]*sin(a),Q[1]+T[0]*sin(a)+T[1]*cos(a))
        sw.append(R_(A.translate(R_(tail,a),Q[0]-O[0],Q[1]-O[1]),t)); pose.append((degrees(t),k,sw[-1])); S_=(42*sin(l)-O[0],-42*cos(l)-O[1]); path.append((S_[0]*cos(t)-S_[1]*sin(t),S_[0]*sin(t)+S_[1]*cos(t)))
    b=Point(0,0).buffer(21,quad_segs=90).difference(unary_union(sw)); b=biggest(b).buffer(-.8).buffer(.8); ds=[hypot(*q) for q in b.exterior.coords]; print(218,'release cam radius',round(min(ds),1),round(max(ds),1)); print('  gap while lifted',[(round(t),round(b.distance(g),2)) for t,k,g in pose[::16] if k>.05]); gr=Polygon(path).exterior.buffer(4.2,quad_segs=16); out[218]=dict(r=rd(b),o=rd(Polygon(gr.exterior)),i=rd(biggest(Polygon(gr.interiors[0]))))
def mkcurve(f,Z,m,n=2400):
    P=np.array([(f(t)*cos(t),f(t)*sin(t)) for t in np.linspace(0,2*pi,n,endpoint=False)]); L=np.linalg.norm(np.roll(P,-1,0)-P,axis=1).sum(); P*=Z*pi*m/L; d=np.linalg.norm(np.roll(P,-1,0)-P,axis=1); return dict(pts=P.tolist(),A=[0]+np.cumsum(d).tolist(),L=float(d.sum()))
def ellr(a,b,e):
    # radius of an ellipse seen from a point e off its middle on the long axis (long end at angle 0)
    def f(t): A_=cos(t)**2/a**2+sin(t)**2/b**2; B_=-e*cos(t)/a**2; C_=e*e/a**2-1; return (-B_+sqrt(B_*B_-A_*C_))/A_
    return f
def x_ell221():
    c=mkcurve(ellr(27.5,20,7),24,2); g=biggest(rack_cut(c,24,2)); o=Polygon(c['pts']); q=o.buffer(12,quad_segs=48).exterior.buffer(4.2,quad_segs=16); rs=[hypot(*p) for p in o.buffer(12).exterior.coords]; print(221,'pinion centre from',round(min(rs),1),'to',round(max(rs),1))
    out[221]=dict(c=rd(g),o=rd(Polygon(q.exterior)),i=rd(biggest(Polygon(q.interiors[0]))),p=rd(o.buffer(12+4.2+3.4,quad_segs=48)))
def x_sec223():
    U=[(16,8,32),(24,6,24),(32,8,16)]; m=2; D=48; u0=v0=0; seg=[]
    for a,n,b in U: seg.append((a,n,b,u0,u0+n*2*pi/a,v0,v0+n*2*pi/b)); u0+=n*2*pi/a; v0+=n*2*pi/b
    print(223,'sums',round(degrees(u0),3),round(degrees(v0),3))
    def low(u):
        for a,n,b,p,q,r,s in seg:
            if p<=u<=q+1e-9: return r+(u-p)*a/b
    wed=lambda a0,a1,R=70: Polygon([(0,0)]+[(R*cos(t),R*sin(t)) for t in np.linspace(a0,a1,60)]); N=2880; up=[];lo=[]
    for a,n,b,p,q,r,s in seg:
        st=2*pi/a; G_=R_(gearpoly(a,m,back=.02),-pi/2+p+st/2); up.append(biggest(G_.intersection(wed(-pi/2+p,-pi/2+q)).union(Point(0,0).buffer(11.6))))
    for (a,n,b,p,q,r,s),g in zip(seg,up):
        e=.55*2*pi/b; bl=Point(0,0).buffer(b*m/2+m*.98,quad_segs=90).intersection(wed(pi/2-s-e,pi/2-r+e)).union(Point(0,0).buffer(11.6)); sw=unary_union([R_(A.translate(R_(g.buffer(.09),-2*pi*i/N),0,D),-low(2*pi*i/N)) for i in range(N)]); lo.append(biggest(biggest(bl.difference(sw)).buffer(-.12).buffer(.12)))
    def play(u):
        q=[]; v=low(u%(2*pi))
        for sg in(1,-1):
            d=0
            while d<.4 and all(R_(l,v+sg*d).intersection(A.translate(R_(g,-u),0,D)).area<.03 for g,l in zip(up,lo)): d+=.01
            q.append(round(degrees(d),1))
        return q
    print('  play',[(round(degrees(u)),*play(u)) for u in np.linspace(0,2*pi,41)[:-1]]); out[223]=dict(u0=rd(up[0]),u1=rd(up[1]),u2=rd(up[2]),l0=rd(lo[0]),l1=rd(lo[1]),l2=rd(lo[2]))
def x_exp224():
    # curved slots: stud radius 20 -> 34 while the wheel turns 75 degrees
    pts=[(20+14*k/40,-radians(75)*k/40) for k in range(41)]; c=LineString([(r*cos(a),r*sin(a)) for r,a in pts]); out[224]=dict(s=rd(c.buffer(3.2,quad_segs=16)))
def chain(z,k,p):
    Rp=p/2/sin(pi/z); C=k*p; st=2*pi/z; N=z+2*k
    def pos(M,f):
        M=M%N; t=-pi/z+st*f
        if M<=z//2: a=t+M*st; return Rp*cos(a),Rp*sin(a)
        if M<z//2+k: return -Rp*cos(t),-Rp*sin(t)-(M-z//2)*p
        if M<=z+k: a=t+(M-k)*st; return Rp*cos(a),Rp*sin(a)-C
        return Rp*cos(t),Rp*sin(t)-C+(M-z-k)*p
    return Rp,C,st,N,pos
def chainwheel(z,k,p,link,par,R):
    # link(x along the link, y inwards) as a polygon; par: which links count (0 even, 1 odd, None all); profile of the wheel round the top centre
    Rp,C,st,N,pos=chain(z,k,p); cut=[]; n=60
    for i in range(2*n):
        t=i/n; T=int(floor(t)); f=t-T
        for l in range(-3,z//2+4):
            if par is not None and (l-T)%2!=par: continue
            a,b=pos(l,f),pos(l+1,f); an=atan2(b[1]-a[1],b[0]-a[0]); cut.append(R_(A.translate(R_(link,an),*a),-st*t))
    cut=unary_union(cut); full=unary_union([R_(cut,2*st*j) for j in range(z//2)]) if par is not None else unary_union([R_(cut,st*j) for j in range(z)])
    return biggest(Point(0,0).buffer(R,quad_segs=90).difference(full))
def x_chains():
    cap_=lambda p,r:LineString([(0,0),(p,0)]).buffer(r,quad_segs=24)
    g=chainwheel(12,6,16,cap_(16,4.6),1,45); g=g.intersection(unary_union([R_(Polygon([(0,-60),(28,-8),(45.2,-1.3),(45.2,1.3),(28,8),(0,60)]),j*pi/3) for j in range(6)]).union(Point(0,0).buffer(28))); out[227]=dict(w=rd(biggest(g).buffer(-.3).buffer(.3)))
    g=chainwheel(12,5,18,unary_union([Point(0,0).buffer(3.75),Point(18,0).buffer(3.75)]),None,43); out[228]=dict(w=rd(biggest(g.intersection(Point(0,0).buffer(30).union(unary_union([R_(Polygon([(20,-7),(43,-1),(43,1),(20,7)]),j*pi/6) for j in range(12)])))).buffer(-.3).buffer(.3)))
    lk=cap_(20,5).union(Polygon([(6,4),(14,4),(10.6,10.6),(9.4,10.6)])).buffer(.2); out[229]=dict(w=rd(chainwheel(12,4,20,lk,None,34.5).buffer(-.2).buffer(.2)))
def x_spr254():
    g=chainwheel(12,5,16,unary_union([Point(0,0).buffer(3.55),Point(16,0).buffer(3.55)]),None,37.4); out[254]=dict(w=rd(biggest(g.intersection(Point(0,0).buffer(27).union(unary_union([R_(Polygon([(20,-6.5),(37.4,-1.7),(37.4,1.7),(20,6.5)]),j*pi/6) for j in range(12)])))).buffer(-.3).buffer(.3)))
def x_rack269():
    m,Z,n=2,20,5; R=m*Z/2; w=n*pi*m; X=2*w; g=gearpoly(Z,m,back=.03); tri=lambda x:(lambda u:u if u<=w else 2*w-u)((x+X)%(2*w))/R
    # frame moves +x; the upper rack turns the gear one way over the first stretch, the lower one back over the next
    N=2600; sw=[]
    for i in range(N+1):
        x=-X+2*X*i/N; sw.append(A.translate(R_(g.buffer(.1),-tri(x)),-x,0))
    sw=unary_union(sw); out_=[]
    for u in(1,-1):
        b=box(-X-14,min(u*(R-m*.96),u*(R+5)),X+14,max(u*(R-m*.96),u*(R+5))).difference(sw).buffer(-.15).buffer(.15); out_.append(biggest(b))
    def play(x):
        q=[]
        for sg in(1,-1):
            d=0
            while d<.4 and all(A.translate(o,x,0).intersection(R_(g,-tri(x)+sg*d)).area<.03 for o in out_): d+=.01
            q.append(round(degrees(d),1))
        return q
    print(269,[(round(x),*play(x)) for x in np.linspace(-X,X,49)]); out[269]=dict(a=rd(out_[0]),b=rd(out_[1]),g=rd(g))
cam205(); pin208(); ell209()
for f in [v for k,v in list(globals().items()) if k.startswith('x_')]: f()
open(H+'/../../src/sims_dy_shapes3.js','w').write('/* generated by cad/gen/shapes3.py */\nObject.assign(SHAPES,'+json.dumps(out,separators=(',',':'))+');\n')
