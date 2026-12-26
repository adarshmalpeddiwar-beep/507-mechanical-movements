"""Movements 41-60"""
from kit import *
from models_001 import Model,kin,FRONT,RIGHT,LEFT,DOWN,UP,FX,FY,FZ,fr,T,std_small,crank_on,ptr_d
from models_011 import poly,teeth,spur,cell,crank_dd,AXS,CRK,BOLT,HEX,I,involute,biggest_
import json
ROD='or 8 mm rod with a flat filed on it'
def rotz(a): return fr((cos(a),sin(a),0),(-sin(a),cos(a),0),FZ,(0,0,0))
def LV(o,th): return fr((-sin(th),cos(th),0),FZ,(cos(th),sin(th),0),o) # local z along a level direction, y up
def along(o,th,s): return (o[0]+cos(th)*s,o[1]+sin(th)*s,o[2])
def shapely_face(g):
    f=poly(list(g.exterior.coords)[:-1])
    for h in g.interiors: f-=poly(list(h.coords)[:-1])
    return f
def base_r(x0,x1,y0,y1,socks,rs,label,**k):
    """base with sockets for plates that stand at an angle: rs = (origin x, y, direction, half width); the plate fills 0..T along the direction"""
    p=base(x0,x1,y0,y1,socks,label,**k); w=4.2; g=.15
    for ox,oy,th,h in rs: s=box(-w,T+w,-h-w,h+w,5,18); p+=Pos(ox,oy,0)*Rot(0,0,degrees(th))*cham(s,s.faces().sort_by(Axis.Z)[-1].edges(),1.4)
    for ox,oy,th,h in rs: p-=Pos(ox,oy,0)*Rot(0,0,degrees(th))*box(-g,T+g,-h-g,h+g,2,40)
    return p
def ptr_s(): s=extrude(hull2([(0,0,8),(14,0,4)]),6); return soft(s,.8)-dbore(12,-1)
def cranks(m,role='driver',ptr=True): m.part('crank','Crank arm',crank_d(),role); m.part('grip','Crank grip',grip(),'small'); std_small(m); ptr and m.part('ptr','Pointer',ptr_d(),'driven')
# ---------- two level shafts, one above the other ----------
def level2(n,title,G,gu,gl,w,names,steps,off=0,slot=False,tol=None):
    zl,zu,xs=G['zl'],G['zu'],G['xs']; m=Model(n,title); m.part('base','Base',base(-xs-34,xs+34,-44,44,[('x',-26,26,s*xs-4,T) for s in(-1,1)],f'507 · No. {n}'))
    o=hull2([(0,zu,15),(-20,8,6),(20,8,6)]); cut=[hull2([(0,zu,HOLE/2),(0,zu+3,HOLE/2)])] if slot else []; m.part('sd','Bearing plate',plate(o,T,[(0,zl,HOLE)]+([] if slot else [(0,zu,HOLE)]),[],cut,[],(-26,26)),note='two alike'+('; the upper hole is tall, so the upper wheel rests on the lower one' if slot else ''))
    k=dict(tol=tol) if tol else {}; m.part('gu',names[0],gu,'driver',note=names[1],**k); m.part('gl',names[2],gl,'driven',note=names[3],**k); cranks(m); Ls=2*xs+8+27; m.part('sh','Shaft',shaft(Ls),'steel',note='two alike; '+ROD); g=(2*(xs-4)-w)/2-.4; m.part('sp','Spacer ring',tube(g,7),'small',note='keeps the wheels in the middle and takes the side push' if n==41 else 'keeps the wheels in the middle')
    R2=rotz(off); m.put('base',I)
    for s in(-1,1): m.put('sd',RIGHT(s*xs-4,0,0))
    m.put('sh',fr(FY,FZ,FX,(-xs-4-18,0,zu)),'a',P=SHAFT_P); m.put('sh',fr(FY,FZ,FX,(xs+4+18-Ls,0,zl))@R2,'b',P=SHAFT_P); m.put('gu',RIGHT(-w/2,0,zu),'a'); m.put('gl',RIGHT(-w/2,0,zl)@R2,'b')
    for z,j in((zu,'a'),(zl,'b')):
        for s in(-1,1): m.put('sp',RIGHT(w/2+.2 if s>0 else -w/2-.2-g,0,z),j)
    crank_dd(m,lambda q:LEFT(-xs-4.4-q,0,zu),0,'a',-1); m.put('cap',RIGHT(xs+4.4,0,zu),'a'); m.put('ptr',RIGHT(xs+4.5,0,zl)@R2,'b'); m.put('cap',RIGHT(xs+10.9,0,zl),'b'); m.put('cap',LEFT(-xs-4.4,0,zl),'b',-1); m.steps=steps; return m
def m41():
    G=kin(41)['G']; Z,mo,R,w,be=[G[q] for q in('Z','m','R','w','be')]; pts=teeth(Z,mo,.24,thin=2); kt=tan(be)/R
    def g(s): 
        q=lambda x:Pos(0,0,x+w/2)*Rot(0,0,degrees(s*x*kt))*poly(pts); X=[-w/2,-w/6,w/6,w/2]; p=None
        for a,b in zip(X,X[1:]): l=loft([q(a),q(b)],ruled=True); p=l if p is None else p+l
        for i in range(5): p-=cyl(3.4,99,-1,13.2*cos(i*2*pi/5),13.2*sin(i*2*pi/5))
        return p-bore('d',60)
    return level2(41,'Oblique-toothed gears',G,g(1),g(-1),w,['Driving gear, 20 teeth','teeth slant 25°','Driven gear, 20 teeth','slants the opposite way; mark it'],['Press one bearing plate into the base. Put each gear on its shaft with a spacer ring on both sides.','Mesh the two gears, slide both shafts into the plate together, and add the second plate.','Add the crank, pointer and collars.','Turn the crank: each pair of teeth comes into contact gradually, from one end to the other.'],off=pi/Z,tol=(.08,.5))
def m44():
    G=kin(44)['G']; Z,mo,w,n=[G[q] for q in('Z','m','w','n')]; pts=teeth(Z,mo,.24,thin=2); b=w/n; q=2*pi/Z/n
    def g(s):
        p=None
        for k in range(n): l=Pos(0,0,k*b)*Rot(0,0,degrees(s*k*q))*extrude(poly(pts),b); p=l if p is None else p+l
        for i in range(5): p-=cyl(3.8,99,-1,14*cos(i*2*pi/5),14*sin(i*2*pi/5))
        return p-bore('d',60)
    return level2(44,'Stepped gears',G,g(1),g(-1),w,['Driving gear, 4 rings of 24 teeth','each ring a quarter of a tooth further round','Driven gear, 4 rings of 24 teeth','steps the opposite way; mark it'],['Press one bearing plate into the base. Put each gear on its shaft with a spacer ring on both sides.','Mesh the gears ring by ring, slide both shafts into the plate together, and add the second plate.','Add the crank, pointer and collars.','Turn the crank: some step is always near its best point of contact, so the drive is smooth and strong.'],off=pi/Z)
def m45():
    G=kin(45)['G']; h,p_,n,w=[G[q] for q in('h','p','n','w')]
    def wh(R,sg):
        pr=[(0,0)]
        for i in range(2*n+1): up=(i%2==1)==(sg>0); pr.append((R+(h if up else -h)-(.12 if up else .0),i*p_/2))
        pr.append((0,w)); p=rev(pr)
        for i in range(5): r=(R-h+8)/2; p-=cyl(min(4.4,(R-h-8)/2-2.4),99,-1,r*cos(i*2*pi/5),r*sin(i*2*pi/5))
        return p-bore('d',60)
    m=level2(45,'Grooved friction gearing',G,wh(G['ru'],1),wh(G['rl'],-1),w,['Driving wheel, 5 ridges','sand the slopes lightly for grip; printed in TPU it grips best','Driven wheel, 5 grooves','ridges and grooves slope 45°, so both print without support'],['Press one bearing plate into the base. Put each wheel on its shaft with a spacer ring on both sides.','Set the ridges of the upper wheel in the grooves of the lower one, slide both shafts into the plate, and add the second plate.','Add the crank, pointer and collars. The upper shaft can rise a little, so its weight presses the wheels together.','Turn the crank and press lightly on the upper shaft: the ridges wedge in and drive without teeth.'],slot=True); return m
# ---------- shafts at an oblique angle ----------
def m42():
    G=kin(42)['G']; Z,R,w,zl,zu,sg,be=[G[q] for q in('Z','R','w','zl','zu','sg','be')]; m=Model(42,'Screw gears on oblique shafts'); mt=2*R/Z; P=involute(Z,mt,back=.26,add=.92,ded=1.2); pts=[]
    for i in range(Z):
        c=i*2*pi/Z
        for r,h in P[::2]+P[-1:]: pts.append((r*cos(c-h),r*sin(c-h)))
        for r,h in reversed(P[::2]+P[-1:]): pts.append((r*cos(c+h),r*sin(c+h)))
    tw=tan(be)/R; q=lambda x:Pos(0,0,x+w/2)*Rot(0,0,degrees(x*tw))*poly(pts); g=loft([q(-w/2),q(0)],ruled=True)+loft([q(0),q(w/2)],ruled=True)+cyl(9,w+.5); g=g-cyl(2,40,-1,13,0)-bore('d',60)
    U,Ls_=34,60; ends=[along((0,0,0),sg,s) for s in(-Ls_-T,Ls_)]; rs=[(e[0],e[1],sg,15) for e in ends]; m.part('base','Base',base_r(-86,86,-66,66,[('x',-15,15,U,T),('x',-15,15,-U-T,T)],rs,'507 · No. 42'))
    st=lambda z:plate(hull2([(0,z,13),(-9,8,6),(9,8,6)]),T,[(0,z,HOLE)],tongue=(-15,15)); m.part('su','Upper bearing plate',st(zu),note='two alike'); m.part('sl','Lower bearing plate',st(zl),note='two alike'); m.part('g','Screw gear, 20 teeth',g,'driven',note='two alike; both slant the same way',tol=(.08,.5)); m.part('crank','Crank arm',crank_d(26),'driver'); m.part('grip','Crank grip',grip(),'small'); std_small(m); m.part('ptr','Pointer',ptr_s(),'driven')
    La=2*U+2*T+8+17; Lb=2*Ls_+2*T+8.4+15; m.part('sa','Upper shaft',shaft(La),'steel',note=ROD); m.part('sb','Lower shaft',shaft(Lb),'steel',note=ROD); gu=U-w/2-.5; m.part('spu','Spacer, upper shaft',tube(gu-.3,7),'small'); gl=Ls_-w/2-.5; m.part('spl','Spacer, lower shaft',tube(gl-.3,7),'small',note='keeps the gear in the middle')
    m.put('base',I); m.put('su',RIGHT(U,0,0)); m.put('su',LEFT(-U,0,0))
    for e in ends: m.put('sl',LV((e[0],e[1],0),sg))
    m.put('sa',LV((-U-T-17,0,zu),0),'a',P=SHAFT_P); m.put('g',LV((-w/2,0,zu),0),'a'); m.put('spu',LV((w/2+.6,0,zu),0),'a'); m.put('spu',LV((-w/2-.2-gu+.3,0,zu),0),'a')
    F=lambda q:LEFT(-U-T-.4-q,0,zu); m.put('crank',F(0),'a',-1); m.put('grip',F(0),'a',-1,P=fr(FX,FY,FZ,(26,0,8.4))); m.put('cap',F(0),'a',-1,P=fr(FX,FY,FZ,(26,0,23.3))); m.put('cap',F(8.3),'a',-1); m.put('cap',RIGHT(U+T+.4,0,zu),'a')
    o=(0,0,zl); K=rotz(pi/Z); at=lambda s:LV(along(o,sg,s),sg)@K; m.put('sb',at(-Ls_-T-8.4),'b',P=SHAFT_P); m.put('g',at(-w/2),'b'); m.put('spl',at(w/2+.6),'b'); m.put('spl',at(-w/2-.2-gl+.3),'b'); m.put('cap',LV(along(o,sg,-Ls_-T-.4),sg+pi),'b',-1); m.put('ptr',at(Ls_+T+.4),'b'); m.put('cap',at(Ls_+T+6.8),'b')
    m.steps=['Press the two lower plates into the angled slots with the lower shaft, its gear and its spacers between them.','Do the same with the upper shaft in the two tall plates, meshing the gears as the plates go down.','Add the crank, pointer and collars.','Turn the crank: the drive passes between two shafts 40° apart that never meet.']; return m
def bevelg(R,Z,mo,F,hub,bk,d,hr=10):
    """bevel gear with any pitch angle d; z=0 is the pitch plane before the hub is added below, the apex lies at z=R/tan d"""
    Ha=R/tan(d); c,s=cos(d),sin(d); Rv=R/c; Zv=Z/c; al=radians(20); rb=Rv*cos(al); ra=Rv+mo; rf=Rv-1.2*mo; inv=lambda a:tan(a)-a; half=(pi*mo/2-.18)/2/Rv; zb=-1.2*mo*s-.35
    fl=lambda r:half+inv(al)-inv(acos(min(1,rb/r)))
    def P(rho,th): r=rho*c; z=-R*tan(d)+rho*s; k=(Ha-zb)/(Ha-z); a=th/c; return (r*k*cos(a),r*k*sin(a))
    r0=max(rf,rb+1e-6); prof=[(r0+(ra-r0)*i/5,fl(r0+(ra-r0)*i/5)) for i in range(6)]; prof=([(rf,min(fl(r0)+.02,pi/Zv*.93))] if rf<r0 else [])+prof; pts=[]
    for k in range(Z):
        b=k*2*pi/Zv
        for r,h in prof: pts.append(P(r,b-h))
        for r,h in reversed(prof): pts.append(P(r,b+h))
    Re=R/s; k=(Re-F)/Re; ks=k*.86; big=make_face(Polyline(*pts,close=True)); t=loft([Pos(0,0,zb)*big,Pos(0,0,Ha-(Ha-zb)*ks)*scale(big,ks)],ruled=True)
    q=lambda p:(p[0]*k,Ha-(Ha-p[1])*k); n=lambda t_:(R+t_*c,t_*s); a2=n(mo+3); f1=n(-1.2*mo); f0=n(zb/s); g=t&rev([(0,zb),f0,a2,q(a2),q(n(-1.2*mo-1.2)),(0,q(n(-1.2*mo-1.2))[1])])
    re=f0[0]-.15; g+=rev([(0,-hub),(hr,-hub),(hr,max(-hub+.4,zb-(re-hr))),(re,zb),(0,zb+.01)]); return Pos(0,0,hub)*g-bore(bk,80)
def m43():
    G=kin(43)['G']; Z,mo,R,sg,F,A,Ha=[G[q] for q in('Z','m','R','sg','F','A','Ha')]; d=sg/2; m=Model(43,'Bevel gears on oblique shafts'); D1,D2=53,86; hub=D1-Ha-.5; g=bevelg(R,Z,mo,F,hub,'d',d)-cyl(2.2,hub+3,-1,12.8,0); dirs={'a':d,'b':-d}; rs=[]
    pl={}; 
    for j,th in dirs.items():
        for q in (D1,D2): e=along((A[0],A[1],0),th,-q-T); rs.append((e[0],e[1],th,15)); pl[(j,q)]=LV(e,th)
    m.part('base','Base',base_r(-62,58,-74,74,[],rs,'507 · No. 43')); m.part('sl','Bearing plate',plate(hull2([(0,A[2],13),(-9,8,6),(9,8,6)]),T,[(0,A[2],HOLE)],tongue=(-15,15)),note='four alike'); m.part('g','Bevel gear, 24 teeth',g,'driven',note='two alike, 30° pitch cone'); cranks(m); L=D2+T+17-(Ha-F*cos(d)-1); m.part('sh','Shaft',shaft(L),'steel',note='two alike; '+ROD); m.put('base',I)
    for M in pl.values(): m.put('sl',M)
    for j,th in dirs.items():
        K=rotz(pi/Z if j=='b' else 0); at=lambda s,th=th,K=K:LV(along(A,th,-s),th)@K; back=lambda s,th=th:LV(along(A,th,-s),th+pi)
        m.put('g',at(Ha+hub),j); m.put('sh',at(D2+T+17),j,P=SHAFT_P); m.put('cap',at(D2-.4),j) if False else None; m.put('cap',LV(along(A,th,-(D1+T+7.4)),th),j)
        if j=='a': m.put('crank',back(D2+T+.4),j,-1); m.put('grip',back(D2+T+.4),j,-1,P=fr(FX,FY,FZ,(34,0,8.4))); m.put('cap',back(D2+T+.4),j,-1,P=fr(FX,FY,FZ,(34,0,23.3))); m.put('cap',back(D2+T+8.7),j,-1)
        else: m.put('ptr',back(D2+T+.4)@rotz(-pi/Z),j,-1); m.put('cap',back(D2+T+6.8),j,-1)
    m.steps=['Press the four bearing plates into the base; the slots set the two shafts 60° apart.','Push each shaft through its pair of plates with a collar between them, and press a gear on the inner end.','Mesh the gears, then add the crank, the pointer and the outer collars.','Turn the crank: the second shaft turns at the same speed, the opposite way.']; return m
# ---------- 46 fusee ----------
def m46():
    import subprocess,os
    from shapely.geometry import LineString
    H=os.path.dirname(os.path.abspath(__file__)); js=f"const fs=require('fs');global.window={{}};global.document={{documentElement:{{}}}};global.Path2D=class{{}};eval(fs.readFileSync('{H}/../../js/mechanisms.js','utf8'));const m=window.MB.SIMS[46],G=m.G,T=m.tab();const o={{f:[],b:[],r:[]}};for(let i=0;i<=150;i++){{const a=G.A*i/150;o.r.push([a,G.rf(a),m.z(a)]);}}const p0=m.path(0,T.at(0),T.inv),p1=m.path(G.A,T.at(G.A),T.inv);o.f=p0;o.b=p1;o.B=T.at(G.A);console.log(JSON.stringify(o))"
    q=json.loads(subprocess.check_output(['node','-e',js])); K=kin(46,phis=[0,.1]); G=K['G']; O=G['O']; Rb,z0,zt=G['Rb'],G['z0'],G['zt']; m=Model(46,'Fusee, chain and spring box'); L=K['frames'][0]['L'][0]
    rm=6.9; slot=1.4; zs0=G['zs']-G['hs']/2; ped=base(-86,86,-46,46,[],'507 · No. 46',peds=[(O[0],0,11,z0-.4),(O[1],0,11,z0-.4)],holes=[(O[1],0,8.3)],hexes=[(O[1],0)]); post=cyl(rm,zt+2,0,O[0],0); a0=.6
    post-=Pos(O[0],0,0)*Rot(0,0,degrees(a0))*box(1,10,-slot/2,slot/2,zs0-.6,90); m.part('base','Base with spring post',ped+post,note='the slot in the post holds the inner end of the spring')
    zt2=zt+4; hb=zt2-z0; bar=None
    def spiral_body(pts,zb,zt_,rbot,rtop,inner=None,N=40):
        """body whose rim carries the exact spiral groove the chain lies in: 9 degree slices, each turned to its own outline"""
        A=[atan2(pts[0][1],pts[0][0])]
        for a,b in zip(pts,pts[1:]): d=atan2(b[1],b[0])-atan2(a[1],a[0]); A.append(A[-1]+(d+pi)%(2*pi)-pi)
        A=np.array(A); R=np.hypot([p[0] for p in pts],[p[1] for p in pts]); Zs=np.array([p[2] for p in pts]); 
        if A[-1]<A[0]: A,R,Zs=A[::-1],R[::-1],Zs[::-1]
        A=np.concatenate([[A[0]-.5],A,[A[-1]+.5]]); R=np.concatenate([R[:1],R,R[-1:]]); Zs=np.concatenate([Zs[:1],Zs,Zs[-1:]])
        S=[]
        for k in range(N):
            c=(k+.5)*2*pi/N; g=[]; t=c+2*pi*ceil((A[0]-c)/2/pi)
            while t<=A[-1]: g.append((float(np.interp(t,A,Zs)),float(np.interp(t,A,R)))); t+=2*pi
            g.sort(); pr=[(0,zb),(rbot,zb)]; last=rbot; q=[]
            for n_,(z,r) in enumerate(g):
                lo=(z+g[n_-1][0])/2 if n_ else z-2.3; hi=(z+g[n_+1][0])/2 if n_<len(g)-1 else z+2.3; h=lambda d:min(rbot,r-1.7+max(0,d-.6))
                if not n_: q.append((rbot,max(zb+.2,lo-max(0,rbot-h(z-lo)))))
                q+=[(h(z-lo),lo),(r-1.7,z-.6),(r-1.7,z+.6),(h(hi-z),hi)]
            q.append((rtop,max(q[-1][1]+.01,q[-1][1]+abs(rtop-q[-1][0])))) if q else q.append((rtop,zb+1)); q=[x for x in q if x[1]<zt_-.05]; pr+=q+[(q[-1][0],zt_),(0,zt_)]
            cl=[pr[0]]
            for x in pr[1:]:
                if hypot(x[0]-cl[-1][0],x[1]-cl[-1][1])>.02: cl.append(x)
            f=make_face(Polyline(*[(r,0,z) for r,z in cl],close=True)); S.append(Rot(0,0,degrees(c)-180/N)*revolve(f,Axis.Z,360/N))
        return S[0].fuse(*S[1:]) if True else None
    # chain on the barrel when run down, and on the fusee when wound: exact grooves in the bodies' own frames
    P1=[(x-O[0],y,z-z0) for x,y,z in q['b']]; ib=next(i for i,p in enumerate(P1) if hypot(p[0],p[1])<Rb+.05); gb=P1[ib:]; b1=q['B']; rot=lambda p,a:(p[0]*cos(a)-p[1]*sin(a),p[0]*sin(a)+p[1]*cos(a),p[2]); gb=[rot(p,b1) for p in gb]; bar=spiral_body(gb,0,hb,Rb+1,Rb+1); bar=bar-cyl(G['ro']+.55,hb,zs0-z0-.7)-cyl(7.3,99,-1)
    h=gb[-1]; ah=atan2(h[1],h[0]); bar-=Pos(0,0,h[2])*Rot(0,0,degrees(ah))*Pos(20,0,0)*Rot(0,90,0)*Cylinder(1.2,14,align=(Align.CENTER,Align.CENTER,Align.MIN))
    aw=a0+16*pi+G['B']; bar-=Rot(0,0,degrees(aw))*box(G['ro']-1,G['ro']+1.5,-.7,.7,zs0-z0-.7,90); m.part('bar','Spring box',bar,'driver',note='open top, so the mainspring can be seen'); 
    F=[(x-O[1],y,z-z0) for x,y,z in q['f']]; nf=next(i for i,p in enumerate(F) if i>5 and abs(hypot(*p[:2])-14)<.08 and p[2]>27.9); gf=F[:nf+1]
    fus=spiral_body(gf,0,hb,33.5,15.6); hk=gf[0]; af=atan2(hk[1],hk[0]); fus-=Pos(0,0,hk[2])*Rot(0,0,degrees(af))*Pos(24,0,0)*Rot(0,90,0)*Cylinder(1.2,16,align=(Align.CENTER,Align.CENTER,Align.MIN)); fus+=hexa(15,6,hb); m.part('fus','Fusee',fus-bore('round',99),'driven',note='spiral groove from 30 mm radius down to 14 mm')
    # mainspring: a flat band, printed loosely coiled
    N=30; Ln=G.get('Ls') or 826; Ln=float(json.loads(subprocess.check_output(['node','-e',js.split('const o=')[0]+"m.spiral(50,0);console.log(G.Ls)"]))); p_=2.5; r=6.6; th=0; pts=[]; s=0
    while s<Ln: pts.append((r*cos(th),r*sin(th))); th+=.12; s+=r*.12; r+=p_*.12/2/pi
    inn=[(pts[0][0]*.45,pts[0][1]*.45)]; e=pts[-1]; k=hypot(*e); out=[(e[0]*(1+1.2/k),e[1]*(1+1.2/k))]; band=LineString(inn+pts+out).buffer(.4,cap_style=2,join_style=1); sp=extrude(shapely_face(band.simplify(.01)),G['hs']); m.part('spr','Mainspring',sp,'steel','PETG','print one line wide at 0.8 mm; PETG springs better than PLA. It winds up as it goes into the box',hidden=True,tol=(.08,.5))
    m.part('ax','Axle, fusee',axle(zt2+6.4+7.6),'steel',note=BOLT); m.part('crank','Winding crank',crank_hex(),'driver'); m.part('grip','Crank grip',grip(),'small'); std_small(m)
    m.put('base',I); m.put('ax',UP(O[1],0,0)); m.put('bar',UP(O[0],0,z0),'b'); m.put('fus',UP(O[1],0,z0),'f'); C=UP(O[1],0,zt2+.1); m.put('crank',C,'f'); m.put('grip',C,'f',P=fr(FX,FY,FZ,(34,0,6.4))); m.put('cap',C,'f',P=fr(FX,FY,FZ,(34,0,21.3))); m.put('cap',UP(O[1],0,zt2+6.5))
    m.hw=[f'About {round((L+20)/10)*10} mm of 3.2 mm ball chain (the kind on roller blinds and key rings).','A short pin or a drop of glue to hold the last ball in the hole at each end.']; m.phis=[0,4,9,14,20,26,29,36,44,52,60,66]
    m.steps=['Push the axle up through the base and drop the fusee on it.','Wind the mainspring by hand, drop it into the spring box with its outer end in the slit of the wall, and lower the box over the post so the inner end enters the slot.','Fix one end of the chain near the top of the spring box and wrap it round the box; fix the other end at the foot of the fusee.','Give the box two turns by hand to set the spring before you hook the chain on.','Turn the crank: the chain climbs on to the fusee and winds the spring. Let go, and the spring drives the fusee back with an even pull.']; return m
# ---------- sliding clutches ----------
def crank12(L=34): return extrude_crank(L)
def extrude_crank(L):
    s=soft(extrude(hull2([(0,0,12),(L,0,7.5)]),6),.8); return s+cyl(AX/2,6+22.6,0,L,0)-hexa(12.35,12,-1)
def quill(La,Lj,Lb):
    """hollow driving journal: hexagon at both ends, round bearing between"""
    p=hexa(12,La+Lj+Lb)+rev([(0,La),(6,La),(6.95,La+1),(6.95,La+Lj),(0,La+Lj)]); return p-cyl(HOLE/2,200,-1)
def spool(rs=15): return soft(cyl(rs,5),.5)+cyl(10.5,12.2)-bore('d',30)
def clframe(m,G,n,tall=None,yb=44,xl=None,xr=None,shorty=15):
    zl,zp,xp=G['zl'],G['zp'],G['xp']; xl=G['xL'] if xl is None else xl; xr=G['xR'] if xr is None else xr; yp=-17.6
    m.part('base','Base',base(xl-26,xr+T+26,-48,yb,[('x',-15,15,xl,T),('x',-15,15,xr,T),('y',xp-12,xp+12,yp,T)],f'507 · No. {n}')); o=hull2([(0,zl,13),(-9,8,6),(9,8,6)]); m.part('sr','Bearing plate, right',plate(o,T,[(0,zl,HOLE)],tongue=(-15,15)))
    m.part('post','Lever post',plate(hull2([(xp,zp,10),(xp-7,8,5),(xp+7,8,5)]),T,[(xp,zp,8.3)],[],[],[(xp,zp)],(xp-12,xp+12)),note='print on its back')
    la,lh=G['la'],G['lh']; lv=soft(extrude(hull2([(0,0,8),(0,-la,5)]),6),.6)+soft(extrude(hull2([(0,0,8),(lh,0,5.5 if lh>30 else 5)]),6),.6)+cyl(3,12.7,0,0,-la)-cyl(HOLE/2,20,-1); m.part('lev','Clutch lever',lv,'driver',note='its pin rides in the groove of the sliding half'); m.part('axl','Lever axle',axle(22.4),'steel',note=BOLT)
    m.put('base',I); m.put('sr',LEFT(xr+T,0,0)); m.put('post',FRONT(0,yp+T,0)); m.put('axl',FRONT(xp,yp+T,zp)); m.put('lev',fr(FX,-FZ,FY,(xp,yp-6.4,zp)),'l',-1); m.put('cap',FRONT(xp,yp-6.8,zp))
def out_end(m,G,x0): # driven shaft with pointer at its right end
    zl,xr=G['zl'],G['xR']; L=xr+T+15-x0; m.part('so','Driven shaft',shaft(L),'steel',note=ROD); m.put('so',RIGHT(x0,0,zl),'o',P=SHAFT_P); m.put('cap',LEFT(xr-.4,0,zl),'o',-1); m.part('ptr','Pointer',ptr_d(),'driven'); m.put('ptr',RIGHT(xr+T+.4,0,zl),'o'); m.put('cap',RIGHT(xr+T+6.8,0,zl),'o')
def in_quill(m,G,xi,La): # crank -> quill -> loose driving disk whose hexagon starts at xi and is La deep
    zl,xl=G['zl'],G['xL']; Lj=xi-(xl-.5); m.part('sl','Bearing plate, left',plate(hull2([(0,zl,13),(-9,8,6),(9,8,6)]),T,[(0,zl,14.5)],tongue=(-15,15)),note='wider hole, for the hollow journal'); m.put('sl',RIGHT(xl,0,0))
    m.part('ql','Hollow journal',quill(6.3,Lj,La),'driver',note='turns the driving disk; the driven shaft runs through it'); m.put('ql',RIGHT(xl-.5-6.3,0,zl),'d'); m.part('crank','Crank arm',extrude_crank(34),'driver'); m.part('grip','Crank grip',grip(),'small'); std_small(m)
    F=LEFT(xl-.5,0,zl); m.put('crank',F,'d',-1); m.put('grip',F,'d',-1,P=fr(FX,FY,FZ,(34,0,6.4))); m.put('cap',F,'d',-1,P=fr(FX,FY,FZ,(34,0,21.3))); m.put('cap',LEFT(xl-7.2,0,zl),'o',-1); return xl-7.2-7.6
def slide(m,part,M,j='o',sg=1,P=None): m.inst.append(dict(part=part,M=np.array(M,float),j=j,sg=sg,P=P,parent=None,name=None,tx=None,show=None,sl=['s',1,0,0]))
def m47():
    G=kin(47)['G']; R,ri,al,xw,tw,xe,pl,xg,zl=[G[q] for q in('R','ri','al','xw','tw','xe','pl','xg','zl')]; m=Model(47,'Friction clutch'); clframe(m,G,47); w=xe-xw; rr=lambda x:ri-(xe-x)*tan(al)
    cup=rev([(0,0),(R-.6,0),(R,.6),(R,w),(ri,w),(rr(xw+tw),tw),(0,tw)])-hexa(12.2,20,-1); 
    for i in range(5): cup-=cyl(5,20,-1,18*cos(i*2*pi/5),18*sin(i*2*pi/5))
    m.part('cup','Clutch box',cup,'driver',note='opening up; runs loose on the driven shaft'); x0=in_quill(m,G,xw,tw-.4); x1=xe-1.5; xa=x1-pl; tf=1.6
    pg=rev([(0,0),(rr(xa)-tf,0),(rr(x1)-tf,pl),(15,pl),(15,xg-3.6-xa),(0,xg-3.6-xa)]); 
    for i in range(5): pg-=cyl(3.6,pl+1,-1,20.5*cos(i*2*pi/5),20.5*sin(i*2*pi/5))
    m.part('plug','Friction cone',pg-bore('d',60),'driven',note='slides along the flat of the shaft, which acts as the key'); fc=rev([(rr(xa)-tf,0),(rr(xa)-.03,0),(rr(x1)-.03,pl),(rr(x1)-tf,pl)]); m.part('fac','Friction facing',fc,'belt','TPU','stretches over the cone'); m.part('spo','Groove collar',spool(),'driven',note='glue it to the back of the cone')
    m.put('cup',RIGHT(xw,0,zl),'d'); slide(m,'plug',RIGHT(xa,0,zl)); slide(m,'fac',RIGHT(xa,0,zl)); slide(m,'spo',LEFT(xg+8.6,0,zl),sg=-1); out_end(m,G,x0); m.phis=[0,1.5,3,33,36,40,50,57,60]
    m.steps=['Press the lever post and the left plate into the base. Fit the lever on its axle with a collar.','Push the hollow journal through the left plate, press the clutch box on its inner end and the crank on its outer end.','Glue the groove collar to the friction cone, stretch the facing over the cone, and slide both on to the shaft from the left with the lever pin in the groove.','Pass the shaft through the journal, add the right plate, collars and pointer.','Keep the crank turning and press the lever handle down: the cone wedges into the box and the shaft takes up the turn.']; return m
def jaws(ro,ri,N,half,z,h):
    j=None
    for i in range(N):
        a=i*2*pi/N; e=half-.012; w=Polygon(*[(0,0)]+[(ro*1.2*cos(a+t),ro*1.2*sin(a+t)) for t in np.linspace(-e,e,5)],align=None); s=Pos(0,0,z)*extrude((Circle(ro)-Circle(ri))&w,h); j=s if j is None else j+s
    return j
def m48():
    G=kin(48)['G']; zl,zu,xg0,gw,jh,ro,ri,N,half,play,xs,xg=[G[q] for q in('zl','zu','xg0','gw','jh','ro','ri','N','half','play','xs','xg')]; xl=G['xL']; m=Model(48,'Clutch box with claws'); clframe(m,G,48)
    m.part('sl','Bearing plate, left',plate(hull2([(0,zu,13),(-10,8,5),(10,8,5)]),T,[(0,zl,HOLE),(0,zu,HOLE)],[(0,zl,9,4),(0,zu,9,4)],tongue=(-15,15)),note='carries both shafts'); m.put('sl',RIGHT(xl,0,0))
    g=Rot(0,0,180/32)*spur(32,2,gw,'round',hub=17,n=4,up=0,back=.24)+cyl(ro,gw)+jaws(ro,ri,N,half,gw-.05,jh-.25+.05)-bore('round',60); m.part('gl','Loose gear with claws, 32 teeth',g,'driver',note='claws up; runs loose on the driven shaft'); m.part('gp','Pinion, 16 teeth',extrude(poly(teeth(16,2,.24)),gw)-bore('d',40),'driver')
    lb=xg-3.6-xs; h=rot0=None; ja=-(play+2*half); jb=cyl(ro,lb)+Rot(0,0,degrees(-ja))*jaws(ro,ri,N,half,lb-.05,jh-.25+.05); m.part('jaw','Sliding claw half',soft(jb,.01)-bore('d',60),'driven',note='claws up; slides along the flat of the shaft'); m.part('spo','Groove collar',spool(),'driven',note='glue it to the back of the claw half'); cranks(m,ptr=False)
    m.put('gl',RIGHT(xg0,0,zl)@rotz(pi/32),'g',P=rotz(-pi/32) if False else None); m.inst[-1]['M']=RIGHT(xg0,0,zl); m.put('gp',RIGHT(xg0,0,zu),'p')
    # sliding half faces left: local x is mirrored, so the claws sit at 180 deg minus their world angle
    slide(m,'jaw',LEFT(xs+lb,0,zl),sg=-1,P=None); m.inst[-1]['P']=None; m.jo=ja; slide(m,'spo',LEFT(xg+8.6,0,zl),sg=-1); x0=xl-.4-7.6; m.put('cap',LEFT(xl-.4,0,zl),'o',-1); out_end(m,G,x0)
    m.part('sp','Pinion shaft',shaft(17+T+4.4+gw+8),'steel',note=ROD); m.put('sp',RIGHT(xl-17,0,zu),'p',P=SHAFT_P); crank_dd(m,lambda q:LEFT(xl-.4-q,0,zu),0,'p',-1); m.put('cap',RIGHT(xg0+gw+.4,0,zu),'p'); m.phis=[0,2,5,30,44,51,53,60,80,96,104,108,112]
    m.steps=['Press the left plate and the lever post into the base. Fit the lever on its axle with a collar.','Slide the loose gear, claws inwards, and the sliding half, claws facing it, on to the driven shaft. Glue the groove collar behind the sliding half and hook the lever pin into the groove.','Pass the shaft through both plates and add the collars and pointer.','Fit the pinion on its short shaft in the upper hole of the left plate, with the crank outside.','Keep the crank turning and press the lever handle down: the claws drop into the gaps and lock the shaft to the gear.']; return m
def m52():
    G=kin(52)['G']; zl,x0_,t1,R1,R2,sl_,sr,rs,hd,x2,t2,xg,play=[G[q] for q in('zl','x0','t1','R1','R2','sl','sr','rs','hd','x2','t2','xg','play')]; m=Model(52,'Disk clutch with two studs'); clframe(m,G,52)
    a=soft(cyl(R1,t1),.6)-hexa(12.2,40,-1); 
    for s in(-1,1): st=cyl(sr,t1+sl_,0,0,s*rs); a+=cham(st,st.faces().sort_by(Axis.Z)[-1].edges(),1); a-=cyl(6,40,-1,s*17,0)
    m.part('da','Disk with two studs',a,'driver',note='studs up; runs loose on the driven shaft'); xe=in_quill(m,G,x0_,t1-.4); Lb=xg-3.6-x2; b=soft(cyl(R2,t2),.6)+cyl(14,Lb)
    for s in(-1,1): b-=cyl(hd,40,-1,0,s*rs)
    m.part('db','Disk with two holes',b-bore('d',60),'driven',note='slides along the flat of the shaft'); m.part('spo','Groove collar',spool(14),'driven',note='glue it to the back of the disk')
    m.put('da',RIGHT(x0_,0,zl),'d'); slide(m,'db',RIGHT(x2,0,zl)@rotz(play/2)); slide(m,'spo',LEFT(xg+8.6,0,zl)@rotz(-play/2),sg=-1); out_end(m,G,xe); K=rotz(play/2)
    for i in m.inst:
        if i['part'] in('so','ptr') : i['M']=i['M']@K
    m.phis=[0,2,5,30,33,36,45,56.6,57,58,59,60,61,64]
    m.steps=['Press the lever post and the left plate into the base. Fit the lever on its axle with a collar.','Push the hollow journal through the left plate, press the stud disk on its inner end and the crank on its outer end.','Glue the groove collar to the disk with holes and slide both on to the shaft with the lever pin in the groove.','Pass the shaft through the journal, add the right plate, collars and pointer.','Turn the crank and press the lever handle down: the studs find the holes and carry the second disk round.']; return m
def m53():
    G=kin(53)['G']; Z,mo,R,F,zl,N,half,play,ro,ri,jx,jh,sb,xs=[G[q] for q in('Z','m','Rp','F','zl','N','half','play','ro','ri','jx','jh','sb','xs')]; xl,xr=-xs-4,xs-4; hub=xr-.4-R; zbr=zl+R+hub+.4; m=cell(53,'Reversing clutch with bevel gears',R,Z,zl,xl,xr,0,zbr,'507 · No. 53',18); q=pi/Z
    # base with the extra slot for the lever post
    B=dict(G); B.update(xL=xl,xR=xr); old=m.parts['base']; yp=-17.6; m.parts['base']['solid']=base(xl-22,xr+T+22,-48,40,[('x',-26,26,xl,T),('x',-26,26,xr,T),('y',-12,12,yp,T)],'507 · No. 53')
    zp,la,lh=G['zp'],G['la'],G['lh']; m.part('post','Lever post',plate(hull2([(0,zp,10),(-7,8,5),(7,8,5)]),T,[(0,zp,8.3)],[],[],[(0,zp)],(-12,12)),note='print on its back'); lv=soft(extrude(hull2([(0,0,8),(0,-la,5)]),6),.6)+soft(extrude(hull2([(0,0,8),(lh,0,5)]),6),.6)+cyl(3,12.7,0,0,-la)-cyl(HOLE/2,20,-1); m.part('lev','Clutch lever',lv,'driver',note='its pin rides in the groove of the double clutch'); m.part('axl','Lever axle',axle(22.4),'steel',note=BOLT)
    m.put('post',FRONT(0,yp+T,0)); m.put('axl',FRONT(0,yp+T,zp)); m.put('lev',fr(FX,-FZ,FY,(0,yp-6.4,zp)),'l',-1); m.put('cap',FRONT(0,yp-6.8,zp))
    g=bevel(R,Z,mo,F,hub,'round',hr=11); top=hub+R-jx; gs=g+(cyl(ro,top-jh-hub-2,hub+2)+jaws(ro,ri,N,half,top-jh-.05,jh-.2))-bore('round',90); m.part('gs','Loose bevel gear with claws, 36 teeth',gs,'driven',note='two alike; claws up'); m.part('gc','Driving bevel gear, 36 teeth',bevel(R,Z,mo,F,hub,'d',hr=11),'driver')
    K=rotz(q); m.put('gs',RIGHT(-R-hub,0,zl),'a'); m.put('gs',LEFT(R+hub,0,zl),'b',-1); m.put('gc',DOWN(0,0,zl+R+hub)@K,'gc')
    lb=sb-3.6; off=play+2*half; jw=cyl(ro,lb)+Rot(0,0,degrees(-off))*jaws(ro,ri,N,half,lb-.05,jh-.2)-bore('d',60)
    m.part('jw','Double clutch, claw end',jw,'link',note='two alike'); m.part('mid','Double clutch, middle',tube(7.1,10.5,4.3)-cyl(1,.1) if False else cyl(10.5,7.1)-bore('d',30),'link',note='glue it between the two claw ends; the lever pin runs round it')
    for s in(-1,1): m.CL=off; slide(m,'jw',(LEFT if s<0 else RIGHT)(s*3.6,0,zl),sg=s)
    slide(m,'mid',RIGHT(-3.55,0,zl)); x0=xl-15; m.part('so','Level shaft',shaft(xr+T+15-x0),'steel',note=ROD); m.put('so',RIGHT(x0,0,zl),'o',P=SHAFT_P); m.put('cap',LEFT(xl-.4,0,zl),'o',-1); m.put('ptr',RIGHT(xr+T+.4,0,zl),'o'); m.put('cap',RIGHT(xr+T+6.8,0,zl),'o')
    z0=zl+R-6; zc=zbr+18.4; m.part('sc','Upright shaft',shaft(zc+8.3+7.6-z0),'steel',note=ROD); Kc=fr((-cos(q),sin(q),0),(-sin(q),-cos(q),0),FZ,(0,0,0)); m.put('sc',UP(0,0,z0)@Kc,'c',P=SHAFT_P)
    for p,P in(('crank',None),('grip',fr(FX,FY,FZ,(34,0,8.4))),('cap',fr(FX,FY,FZ,(34,0,23.3)))): m.put(p,UP(0,0,zc)@Kc,'c',P=P)
    m.put('cap',UP(0,0,zc+8.3),'c'); m.phis=[0,2,8,20,27,30,36,40,41,46,60,64,70]
    m.steps=['Press the lever post into the base and fit the lever on its axle. Press in the left plate.','Glue the middle of the double clutch between its two claw ends, flats in line.','Slide a loose bevel gear, the double clutch and the second loose gear on to the level shaft, claws facing inwards, and hang it between the plates with the lever pin in the groove. Fit the bridge and the right plate together.','Push the upright shaft up through the bridge with its gear below, half a tooth round so all three mesh. Add the crank, pointer and collars.','Keep the crank turning and move the lever: left, middle and right give forward, stop and reverse.']; return m
# ---------- 49 ratchets with springs ----------
def m49():
    G=kin(49)['G']; Z,mo,R,zl,N,rr,ri,rp,lp,hr,c0,xa=[G[q] for q in('Z','m','Rp','zl','N','rr','ri','rp','lp','hr','c0','xa')]; xr=44.6; xl=-xr-T; hub=13.5; zbr=zl+R+hub+.4; m=cell(49,'Ratchets for continuous rotation',R,Z,zl,xl,xr,0,zbr,'507 · No. 49'); pts=[]; p=2*pi/N
    for i in range(N):
        for f,r in((0,ri),(.94,rr),(.999,ri+(rr-ri)*.01)): pts.append((r,pi/2-((i+f)*p-c0)))
    out=poly([(r*cos(a),r*sin(a)) for r,a in reversed(pts)]); g=bevel(R,Z,mo,10,hub,'round',hr=14)+extrude(out,hr); m.part('g','Bevel gear with ratchet, 24 teeth',g-bore('round',60),'driven',note='two alike; ratchet down on the bed'); m.part('gc','Upright bevel gear, 24 teeth',bevel(R,Z,mo,10,hub,'d'),'driven')
    arm=soft(extrude(hull2([(0,0,11),(0,rp,5.5)]),6),.6)+soft(extrude(hull2([(0,0,8),(21.5,12,4)]),6),.6)+cyl(2.5,12.6,0,0,rp)+cyl(1.5,12.4,0,21.5,12); m.part('arm','Pawl arm',arm-bore('d',30),'driver',note='two alike; pins up. The thin pin holds the end of the spring')
    pw=extrude(hull2([(0,0,4.4),(0,-lp+.8,.55)]),6.4)+extrude(hull2([(0,0,4.4),(0,8,2.6)]),2.2)+cyl(1.5,6.4,0,0,8)-cyl(2.75,20,-1); m.part('pw','Pawl',pw,'link',note='two alike; the small pin takes the hook of the spring')
    m.put('g',RIGHT(-R-hub,0,zl),'l'); m.put('g',LEFT(R+hub,0,zl),'r',-1); q=pi/Z; m.put('gc',DOWN(0,0,zl+R+hub)@rotz(q),'gc')
    for s,j in((-1,'pl'),(1,'pr')): M=(RIGHT if s<0 else LEFT)(s*44,0,zl); m.put('arm',M,'a',-s,name='arm%d'%s); m.put('pw',fr(FX,FY,FZ,(0,rp,6.3)),j,-s,parent='arm%d'%s)
    x0=xl-17; m.part('sa','Level shaft',shaft(xr+T+8.4-x0),'steel',note=ROD); m.put('sa',RIGHT(x0,0,zl),'a',P=SHAFT_P); crank_dd(m,lambda d:LEFT(xl-.4-d,0,zl),0,'a',-1); m.put('cap',RIGHT(xr+T+.4,0,zl),'a'); z0=zl+5; m.part('sc','Upright shaft',shaft(zbr+14+7.4+14-z0),'steel',note=ROD); K=fr((-cos(q),sin(q),0),(-sin(q),-cos(q),0),FZ,(0,0,0)); m.put('sc',UP(0,0,z0)@K,'c',P=SHAFT_P); m.put('cap',UP(0,0,zbr+14.3),'c'); m.put('ptr',UP(0,0,zbr+21.5)@K,'c'); m.put('cap',UP(0,0,zbr+27.9),'c')
    m.hw=['Two small extension springs, about 4 mm across and 20 mm long hook to hook (ballpoint-pen size).']; m.phis=[0,.3,.7,1.1,1.5,1.7,2,2.4,2.9,3.3,3.8,4.3,4.6,4.9,5.4,6]
    m.steps=['Press the left plate into the base. Slide a pawl on to the long pin of each arm and hook a spring from the pawl to the thin pin.','On the level shaft put, in order: arm, gear with ratchet, gear with ratchet, arm, with both arms upright and both pawls resting on their ratchets.','Set the shaft in the left plate, fit the bridge and the right plate, and add the crank and collars.','Push the upright shaft up through the bridge with its gear below, half a tooth round so all three mesh. Add the pointer and collars.','Rock the crank to and fro, about 40° each way: one pawl or the other is always driving, and the pointer keeps turning one way.']; return m
# ---------- universal joints ----------
def yoke():
    p=cyl(8.5,11)+box(-14,14,-6,6,0,11.5); 
    for s in(-1,1): a=extrude(Plane.YZ*hull2([(0,8,5.9),(0,28,5.9)]),5); p+=Pos(s*11.5-2.5,0,0)*a
    p&=cyl(16,60)+box(-20,20,-6,6,0,60); return p-Pos(-30,0,28)*Rot(0,90,0)*cyl(2.7,60)-dbore(12.5,-1)
def hooke(n):
    dbl=n==50; k=kin(n); G=k['G']; z=G['z']; t=radians(60 if dbl else 35)/2; m=Model(n,'Double universal joint' if dbl else 'Universal joint'); O=[(-24,0,z),(24,0,z)] if dbl else [(0,0,z)]; S1,S2=33,54; rs=[]; pl=[]
    for o,th,s in((O[0],t,-1),(O[-1],-t,1)):
        for q in(S1,S2): e=along((o[0],o[1],0),th,s*q-(T if s<0 else 0)); rs.append((e[0],e[1],th,15)); pl.append(LV(e,th))
    xe=max(abs(r[0]) for r in rs)+26; m.part('base','Base',base_r(-xe,xe,-(76 if dbl else 56),34,[],rs,f'507 · No. {n}')); m.part('sl','Bearing plate',plate(hull2([(0,z,13),(-9,8,6),(9,8,6)]),T,[(0,z,HOLE)],tongue=(-15,15)),note='four alike'); m.part('yk','Fork',yoke(),'driver',note='two alike; hub down'); 
    cr=soft(box(-6.5,6.5,-6.5,6.5,0,12),.8)-Pos(-20,0,6)*Rot(0,90,0)*cyl(2.52,40)-Pos(0,20,6)*Rot(90,0,0)*cyl(2.52,40); m.part('cr','Cross block',cr,'small'); pin=lambda L:cyl(4,2)+cham(cyl(2.45,L),cyl(2.45,L).faces().sort_by(Axis.Z)[-1:][0].edges() if False else [],.1) if False else cyl(4,2)+cyl(2.45,L); m.part('pa','Long pin',pin(31.9),'steel',note='or 5 mm rod; tight in the block, free in the fork'); m.part('pb','Short pin',pin(13.4),'steel',note='or 5 mm rod')
    if dbl:
        f=Rectangle(20,28); f=RectangleRounded(20,28.4,3)
        for sx in(-1,1):
            for sy in(-1,1): f+=Pos(sx*17,sy*11.5)*Rectangle(26,5); f+=Pos(sx*24,sy*11.5)*RectangleRounded(12.4,5,1.2)
        q=extrude(f,12)
        for sx in(-1,1): q-=Pos(sx*24,30,6)*Rot(90,0,0)*cyl(2.7,60)
        m.part('md','Middle link',soft(q,.6),'link',note='a fork at each end, in line')
    std_small(m); m.part('ptr','Pointer',ptr_d(),'driven'); m.part('crank','Crank arm',crank_d(),'driver'); m.part('grip','Crank grip',grip(),'small'); La=S2+T+17-28+11; m.part('sh','Shaft',shaft(La),'steel',note='two alike; '+ROD); m.put('base',I)
    for M in pl: m.put('sl',M)
    def cross(par,o,j,nm):
        m.put('cr',fr((0,1,0),(0,0,1),(1,0,0),o),j,parent=par,name=nm,P=fr((0,0,1),(1,0,0),(0,1,0),(0,-6,0))); m.put('pa',fr(FX,FY,FZ,(0,0,-16.2)),parent=nm); m.put('pb',fr(FY,FZ,FX,(-16.2,0,0)),parent=nm); m.put('pb',fr(FZ,FY,-FX,(16.2,0,0)),parent=nm)
    A,B=O[0],O[-1]; m.put('yk',LV(along(A,t,-28),t),'a',name='y1'); cross('y1',(0,0,28),'c','x1'); m.put('yk',LV(along(B,-t,28),-t+pi),'b',-1)
    if dbl: m.put('md',LV((0,0,z),0),'m',name='md',P=fr((0,0,1),(1,0,0),(0,1,0),(0,-6,0))); cross('md',(0,0,24),'c2','x2')
    m.put('sh',LV(along(A,t,-S2-T-17),t),'a',P=SHAFT_P); m.put('sh',LV(along(B,-t,S2+T+17),-t+pi),'b',-1,P=SHAFT_P)
    F=lambda q:LV(along(A,t,-S2-T-.4-q),t+pi); m.put('crank',F(0),'a',-1); m.put('grip',F(0),'a',-1,P=fr(FX,FY,FZ,(34,0,8.4))); m.put('cap',F(0),'a',-1,P=fr(FX,FY,FZ,(34,0,23.3))); m.put('cap',F(8.3),'a',-1); m.put('ptr',LV(along(B,-t,S2+T+.4),-t),'b'); m.put('cap',LV(along(B,-t,S2+T+6.8),-t),'b')
    for o,th,s in((A,t,-1),(B,-t,1)): m.put('cap',LV(along(o,th,s*(S1+T+.4)),th+(pi if s<0 else 0)),'a' if s<0 else 'b',s)
    m.phis=list(np.linspace(0,6.1,14)); m.steps=['Press the four bearing plates into the base; the slots set the angle of the shafts.','Pass each shaft through its plates with a collar between them and press a fork on the inner end.',('Join each fork to the middle link: ' if dbl else 'Join the forks: ')+'hold the cross block between the four arms, push the long pin through one fork and the block, and a short pin in from each side through the other.','Add the crank, the pointer and the outer collars.','Turn the crank: '+('the middle link speeds up and slows down, but the second shaft turns as steadily as the first.' if dbl else 'the second shaft keeps up turn for turn, but gains and loses a little twice in each.')]; return m
# ---------- 54 mangle wheel with rungs ----------
def m54():
    from shapely.geometry import Point; from shapely.ops import unary_union as UU; import subprocess,os
    H_=os.path.dirname(os.path.abspath(__file__)); G=kin(54)['G']; Z,rp,Rm,np_,rd,O,rin,rout,Ro,pa=[G[q] for q in('Z','rp','Rm','np','rd','O','rin','rout','Ro','pa')]; m=Model(54,'Mangle or star wheel'); yf=28; Y=yf+T; hw=4
    js=f"const fs=require('fs');global.window={{}};global.document={{documentElement:{{}}}};global.Path2D=class{{}};eval(fs.readFileSync('{H_}/../../js/mechanisms.js','utf8'));const m=window.MB.SIMS[54],o=[],N=1500,P=m.tab().P;for(let i=0;i<N;i++){{const f=m.F(P*i/N);o.push([P*i/N,f.s/m.G.Rm,f.y]);}}console.log(JSON.stringify(o))"
    cut=[]
    for p,w,y in json.loads(subprocess.check_output(['node','-e',js])):
        for zr in(Rm-4,Rm,Rm+4):
            for k in range(np_):
                a=(k-(np_-1)/2)*pa-w
                if abs(a)>.5: continue
                x,yy=zr*tan(a),-y
                if hypot(x,yy)<rp+5: cut.append(Point(x*cos(-p)-yy*sin(-p),x*sin(-p)+yy*cos(-p)).buffer(rd+.16,quad_segs=10))
    sh=biggest_(Point(0,0).buffer(rp+2.2,quad_segs=40).difference(UU(cut))).simplify(.01); m.part('pn','Pinion, 10 teeth',extrude(shapely_face(sh),8)-bore('d',20),'driver',note='tooth spaces shaped by the rungs themselves')
    xg=50; zs=51; ten=[box(s*15-5.2,s*15+5.2,zs-.2,zs+8.2,-1,20) for s in(-1,1)]; m.part('base','Base',base(-xg-22,xg+22,-52,Y+26,[('x',-24,24,xg,T),('x',-24,24,-xg-T,T),('y',-58,-42.6,yf,T),('y',42.6,58,yf,T)],'507 · No. 54')); m.part('sl','Side plate',plate(hull2([(-19,zs+10,5),(19,zs+10,5),(-18,8,6),(18,8,6)]),T,tongue=(-24,24),cut=[Pos(0,36)*RectangleRounded(18,24,5)],extra=ten),note='two alike')
    a,b=xg+T,xg-.4; br=box(-b,b,-21,21,0,8)
    for s in(-1,1): br+=box(-a,a,s*15-5,s*15+5,0,8)
    m.part('br','Slotted bridge',br-Pos(0,0,-1)*extrude(Rot(0,0,90)*SlotCenterToCenter(2*rp,8.6),20),'link',note='the pinion shaft moves across in its slot'); m.part('frame','Upright frame',(plate(hull2([(*O,14),(-46,66,12),(46,66,12),(-52,8,6),(52,8,6)]),T,[(*O,8.3)],[(*O,8,yf-hw-.4)],[Pos(0,14)*RectangleRounded(85,70,6)],[O])+box(-58,-42.6,2,20,0,T)+box(42.6,58,2,20,0,T))&box(-400,400,2,400,-1,99),note='print on its back')
    P=lambda r,t:(r*cos(t),r*sin(t)); W=soft(Pos(0,0,0)*(cyl(rin,8)-cyl(45,10,-1)),.4)+web(4,11,46,13,44,4.5,4.5,8)+cyl(11,8.5); half=(np_-1)/2*pa+.045; f=make_face(Wire([ThreePointArc(P(Ro,-pi/2-half),P(Ro,pi/2),P(Ro,-pi/2+half)),Line(P(Ro,-pi/2+half),P(rout,-pi/2+half)),ThreePointArc(P(rout,-pi/2+half),P(rout,pi/2),P(rout,-pi/2-half)),Line(P(rout,-pi/2-half),P(Ro,-pi/2-half))])) if half>pi else make_face(Wire([ThreePointArc(P(Ro,-pi/2-half),P(Ro,-pi/2),P(Ro,-pi/2+half)),Line(P(Ro,-pi/2+half),P(rout,-pi/2+half)),ThreePointArc(P(rout,-pi/2+half),P(rout,-pi/2),P(rout,-pi/2-half)),Line(P(rout,-pi/2-half),P(Ro,-pi/2-half))])); W+=extrude(f,8)
    kw=pi-(np_-1)/2*pa-G['keep']; W+=extrude(make_face(Wire([ThreePointArc(P(Ro,pi/2-kw),P(Ro,pi/2),P(Ro,pi/2+kw)),Line(P(Ro,pi/2+kw),P(rout,pi/2+kw)),ThreePointArc(P(rout,pi/2+kw),P(rout,pi/2),P(rout,pi/2-kw)),Line(P(rout,pi/2-kw),P(Ro,pi/2-kw))])),8)+box(-3,3,rin-1,rout+1,0,8)
    for k in range(np_): W+=Rot(0,0,degrees(-pi/2+(k-(np_-1)/2)*pa))*Pos(rin-1,0,4)*Rot(0,90,0)*Cylinder(rd,rout-rin+2,align=(Align.CENTER,Align.CENTER,Align.MIN))
    m.part('wh','Mangle wheel, 43 rungs',W-bore('round',30),'driven',note='rungs bridge the 14 mm between the rims; the block in the gap keeps the pinion in mesh as it turns the corner'); m.part('ax','Axle, wheel',axle(T+yf-hw+8.5+.4+7.6+.0),'steel',note=BOLT); std_small(m); m.part('crank','Crank arm',crank_d(28),'driver'); m.part('grip','Crank grip',grip(),'small'); zp=O[1]-Rm-4; Ls=zp+8-27.6; m.part('sp','Pinion shaft',shaft(Ls),'steel',note=ROD)
    m.put('base',I); m.put('frame',FRONT(0,Y,0)); m.put('sl',RIGHT(xg,0,0)); m.put('sl',LEFT(-xg,0,0)); m.put('br',UP(0,0,zs)); m.put('ax',FRONT(O[0],Y,O[1])); m.put('wh',FRONT(O[0],hw,O[1]),'w'); m.put('cap',FRONT(O[0],-hw-.9,O[1]))
    pj=lambda part,M,sg=1,P=None:m.inst.append(dict(part=part,M=np.array(M,float),j='p',sg=sg,P=P,parent=None,name=None,tx=None,show=None,sl=['y',0,1,0])); pj('pn',UP(0,0,zp)); pj('sp',UP(0,0,zp+8-Ls),P=np.array(SHAFT_P,float)); pj('cap',UP(0,0,zs+8.4)); pj('cap',DOWN(0,0,zs-.4),-1); D=DOWN(0,0,zs-7.8); Q=rotz(pi); pj('crank',D,-1,Q); pj('grip',D,-1,Q@fr(FX,FY,FZ,(28,0,8.4))); pj('cap',D,-1,Q@fr(FX,FY,FZ,(28,0,23.3))); pj('cap',DOWN(0,0,zs-16.1),-1)
    m.phis=[0,1.3,4,9,15,21,22,22.5,23,23.5,24,24.5,25,26,30,41,50,51,51.5,52,52.5,53,54]
    m.steps=['Push the axle through the upright frame, press the frame into the base and fit the wheel with a collar.','Fit the slotted bridge between the two side plates and press them into the base in front of the frame.','Drop the pinion shaft through the slot with a collar above and below the bridge, and put the crank and its collar underneath.','Mesh the pinion with the rungs.','Turn the crank one way only: the pinion works along the front of the rungs, passes through the gap round the last rung, and works back along the rear, so the wheel swings to and fro.']; return m
# ---------- 55, 56, 57 ----------
def ringcup(Ro,Zr,mo,fl,w,groove=None):
    pr=[(0,0),(Ro-.6,0),(Ro,.6)]+([(Ro,vgroove(groove[0],groove[1])[0][1]+1),*vgroove(groove[0],groove[1])[1:3],(Ro,vgroove(groove[0],groove[1])[3][1]-1)] if groove else [])+[(Ro,fl+w-.6),(Ro-.6,fl+w),(0,fl+w)]; g=rev(pr); sp=involute(Zr,mo,add=1.25,ded=.9,back=-.2); pts=[]
    for i in range(Zr):
        q=i*2*pi/Zr
        for r,h in sp: pts.append((r*cos(q-h),r*sin(q-h)))
        for r,h in reversed(sp): pts.append((r*cos(q+h),r*sin(q+h)))
    g=g-Pos(0,0,fl)*extrude(poly(pts),w+5); g=g-extrude(Sketch()+windows(5,14,Zr*mo/2-6,3.4,3.4,fl),fl+.01)+cyl(9,fl+.3); return g
def m55():
    G=kin(55)['G']; mo,Zp,Zc,Zr,c,O,Ro=[G[q] for q in('m','Zp','Zc','Zr','c','O','Ro')]; Dc=(O[0]-c,O[1]); m=Model(55,'One pinion, two gears on one shaft'); yr=14; Yr=yr+T; w=10; fl=5; yw=yr-3.4; yt=yw-fl; yfr=yt-w-1.4
    m.part('base','Base',base(-72,72,yfr-T-26,yr+T+22,[('y',-24,24,yr,T),('y',Dc[0]-14,Dc[0]+14,yfr-T,T)],'507 · No. 55')); m.part('frame','Back plate',plate(hull2([(*O,18),(-18,8,6),(18,8,6)]),T,[(*O,8.3)],[(*O,8,3)],[],[O],(-24,24)),note='print on its back'); m.part('post','Front post',plate(hull2([(*Dc,14),(Dc[0]-9,8,5),(Dc[0]+9,8,5)]),T,[(*Dc,HOLE)],[],[],[],(Dc[0]-14,Dc[0]+14)))
    m.part('ring','Ring gear A, 48 teeth',ringcup(Ro,Zr,mo,fl,w)-bore('round',40),'driven',note='open side up'); sg=spur(Zc,mo,w-.6,'round',hub=9,n=4,up=0,back=.24); m.part('sun','Inner gear C, 24 teeth',sg-cyl(1.8,30,-1,17.5,0),'link',note='turns freely on the same axle'); m.part('pn','Pinion D, 12 teeth',extrude(poly(teeth(Zp,mo,.24)),w-.6)-bore('d',20),'driver'); std_small(m); m.part('ax','Axle, both gears',axle(T+3.4+fl+.5+w+.4+7.6),'steel',note=BOLT); m.part('shd','Pinion shaft',shaft(w-.6+1.8+T+.4+8.3+8),'steel',note=ROD); m.part('crank','Crank arm',crank_d(),'driver'); m.part('grip','Crank grip',grip(),'small')
    m.put('base',I); m.put('frame',FRONT(0,Yr,0)); m.put('post',FRONT(0,yfr,0)); m.put('ax',FRONT(O[0],Yr,O[1])); m.put('ring',FRONT(O[0],yw,O[1]),'r'); m.put('sun',FRONT(O[0],yt-.5,O[1])@rotz(pi/Zc),'c'); m.put('cap',FRONT(O[0],yt-w-.3,O[1])); m.put('pn',FRONT(Dc[0],yt-.5,Dc[1]),'p'); m.put('shd',FRONT(Dc[0],yt-.5,Dc[1]),'p',P=SHAFT_P); crank_dd(m,lambda q:FRONT(Dc[0],yfr-T-.4-q,Dc[1]),0,'p',1)
    m.steps=['Push the axle through the back plate, press the plate into the base and fit the ring gear, open side towards you, then the inner gear and a collar.','Press the pinion onto its shaft, pass the shaft through the front post and fit the crank and collar.','Lead the pinion between the two gears so it meshes with both, and press the front post into the base.','Turn the crank: the ring turns a quarter as fast as the pinion, the inner gear half as fast and the other way.']; return m
def m56():
    from shapely.geometry import LineString
    G=kin(56)['G']; mo,Zp,Zw,z,xs,C,xf,tr,lam,lh,st=[G[q] for q in('m','Zp','Zw','z','xs','C','xf','trav','lam','lh','steps')]; m=Model(56,'Back gear thrown out by a lever'); yf=12; Y=yf+T; xw=xs-C
    o=hull2([(xf,z,13),(xs,z,14)])+hull2([(xs,z,14),(xs-26,8,6),(xs+26,8,6)]); sl=Pos((xw-tr/2),z)*Rectangle(tr+14.6,10.3); m.part('base','Base',base(-60,84,-48,44,[('y',xs-32,xs+32,yf,T)],'507 · No. 56')); m.part('frame','Headstock',plate(o,T,[(xf,z,8.3),(xs,z,8.3)],[(xs,z,8,6.5)],[],[(xf,z),(xs,z)],(xs-32,xs+32),extra=[Pos(0,0,-1)*extrude(sl,30)]),note='print on its back')
    pt=[]; 
    for i in range(41): l=-.06+(lam+.12)*i/40; r=xw-xf-tr*min(max(l,0),lam)/lam; pt.append((r*cos(l),r*sin(l)))
    ln=LineString(pt); lv=extrude(hull2([(0,0,9),(0,lh,5.5)]),6)+extrude(shapely_face(ln.buffer(8.4)),6)+extrude(poly([(0,0)]+pt),6); lv-=Pos(0,0,-1)*extrude(shapely_face(ln.buffer(4.35)),10); lv-=cyl(HOLE/2,20,-1); m.part('lev','Lever with eccentric slot',lv,'link',note='the slot runs nearer the fulcrum at one end')
    yl=yf-.4; yw=yl-6.5; w=10; m.part('wh','Large wheel, 44 teeth',spur(Zw,mo,w,'round',n=5,back=.26),'driven',note='module 2'); n0=0; cone=soft(cyl(st[2],9),.6)+cyl(st[1],18)+cyl(st[0],27)+extrude(poly(teeth(Zp,mo,.26)),27+10.5)-bore('round',90); hp=39
    cone-=cyl(4.15,30,-1,hp,0); cone-=Pos(hp,0,4.7)*hexa(13.15,5)
    for i in range(1,6): cone-=cyl(3,12,-1,hp*cos(i*pi/3),hp*sin(i*pi/3))
    m.part('cone','Cone pulley with pinion, 16 teeth',cone,'driver',note='largest step on the bed'); m.part('axh','Handle bolt',axle(9+.4+14.6+.3+7.6-4.6+4.6-0),'steel',note=BOLT); m.part('grip','Crank grip',grip(),'small'); std_small(m); m.part('axf','Fulcrum axle',axle(T+.4+6),'steel',note='ends level with the lever; or an M8 bolt cut to 14 mm'); m.part('axw','Axle, large wheel',axle(4+T+.4+6+.5+w+.5+.4+7.6),'steel',note=BOLT); m.part('axs','Spindle',axle(T+6.9+10.5+27+.4+7.6),'steel',note=BOLT); m.part('key','Slide key',soft(box(-7,7,-5,5,0,T-.2),.4)-cyl(4.15,30,-1),'small',note='rides in the slot of the headstock')
    m.put('base',I); m.put('frame',FRONT(0,Y,0)); m.put('axf',FRONT(xf,Y,z)); m.put('lev',FRONT(xf,yl,z),'l'); m.put('axs',FRONT(xs,Y,z)); V=[1,0,0]; m.put('axw',FRONT(0,Y+4.2,z),'x',tx=V); m.put('key',FRONT(0,Y-.1,z),'x',tx=V); m.put('cap',FRONT(0,yw-w-1,z),'x',tx=V)
    m.inst.append(dict(part='wh',M=np.array(FRONT(0,yw,z)@rotz(pi/Zw),float),j='b',sg=1,P=None,parent=None,name=None,tx=None,show=None,sl=['x',1,0,0])); yc=yw-.05; BKc=lambda y:fr(-FX,FZ,FY,(xs,y,z)); m.put('cone',BKc(yc-37.5),'a',-1,P=None); Fh=FRONT(xs,yc-28.5+0,z); m.put('axh',FRONT(xs,yc-37.5+9,z),'a',P=fr(FX,FY,FZ,(-hp,0,0))); m.put('grip',FRONT(xs,yc-37.5-.4,z),'a',P=fr(FX,FY,FZ,(-hp,0,0))); m.put('cap',FRONT(xs,yc-37.5-15.3,z),'a',P=fr(FX,FY,FZ,(-hp,0,0))); m.put('cap',FRONT(xs,yc-37.9,z)); m.phis=[0,1,3,20,34.6,35,35.3,35.6,36,40,60,62.9,63.2,63.6,64,66]
    m.steps=['Push the fulcrum axle and the spindle through the headstock from behind and press the headstock into the base.','Hang the lever on the fulcrum. Push the wheel axle from behind through the slide key, the slot of the headstock and the slot of the lever.','Fit the large wheel on that axle with a collar; it also keeps the lever in place.','Fit the handle bolt, grip and collar to the cone pulley, slide the pulley on the spindle with the pinion inwards, and add a collar.','Turn the pulley by its handle. Press the lever down and the slot draws the wheel shaft back until the teeth are clear; lift it and they mesh again.']; return m
def m57():
    k=kin(57); G=k['G']; mo,Zr,Zs,Zp,O,Tp,rt,Rr,Rs,c,yr_,ys=[G[q] for q in('m','Zr','Zs','Zp','O','T','rt','Rr','Rs','c','yr','ys')]; L=k['frames'][0]['L']; m=Model(57,'Ring and inner gear driven opposite ways'); fl=4; w=13.6; yw=yr_+9; bo=3; yf=yw+bo+.4; Y=yf+T
    m.part('base','Base',base(-74,74,-56,44,[('y',-34,34,yf,T)],'507 · No. 57')); m.part('frame','Upright frame',plate(hull2([(*Tp,16),(*O,22),(-28,8,6),(28,8,6)]),T,[(*Tp,8.3),(*O,8.3)],[(*O,8,bo),(*Tp,8,yf-(yr_+5.5)-.4)],[Pos(0,124)*RectangleRounded(16,34,5)],[Tp,O],(-34,34)),note='print on its back')
    m.part('ring','Ring gear, 48 teeth',ringcup(Rr+2.2,Zr,mo,fl,w,(Rr,9))-bore('round',40),'driven',note='open side up; the band runs in its rim'); m.part('car','Carrier',soft(extrude(hull2([(0,0,9),(c,0,5.5)]),3),.4)+cyl(2.5,13,0,c,0)-bore('round',9),'link',note='loose on the axle; holds the pinion between the gears'); m.part('pl','Pinion, 12 teeth',extrude(poly(teeth(Zp,mo,.26)),9.4)-cyl(2.8,20,-1)-cyl(1,20,-1,6.2,0),'link')
    g=vgroove(Rs,5.5); Ro=Rs+2.2; sun=rev([(0,0),(Ro,0),(Ro,g[0][1]+1),g[1],g[2],(Ro,g[3][1]-1),(Ro,11),(0,11)]); sun+=extrude(poly(teeth(Zs,mo,.26)),11+10.6)
    for i in range(4): sun-=cyl(3.6,60,-1,14.6*cos(i*pi/2+pi/4),14.6*sin(i*pi/2+pi/4))
    m.part('sun','Inner gear with pulley, 24 teeth',sun-bore('round',40),'driven',note='pulley down on the bed'); LA=abs(ys-yr_)+11; g1,g2=vgroove(rt,5.5),vgroove(rt,5.5+abs(ys-yr_)); R_=rt+2.2; dv=rev([(0,0),(R_,0),(R_,g1[0][1]+1),g1[1],g1[2],(R_,g1[3][1]-1),(R_,g2[0][1]+1),g2[1],g2[2],(R_,g2[3][1]-1),(R_,LA),(0,LA)])+cyl(9,LA+.5)+hexa(15,6,LA+.5); m.part('dv','Driving pulley, two grooves',dv-bore('round',60),'driver',note=HEX)
    std_small(m); m.part('crank','Crank arm',crank_hex(),'driver'); m.part('grip','Crank grip',grip(),'small'); yt=yr_+5.5; tD=Y-(yt-LA-.5); m.part('axt','Axle, driver',axle(tD+6.2+7.6),'steel',note=BOLT); yF=ys-5.5; m.part('axo','Axle, gears',axle(Y-yF+.4+7.6),'steel',note=BOLT); m.put('base',I); m.put('frame',FRONT(0,Y,0)); m.put('axt',FRONT(*[Tp[0],Y,Tp[1]])); m.put('axo',FRONT(O[0],Y,O[1])); m.put('ring',FRONT(O[0],yw,O[1]),'r')
    m.put('car',FRONT(O[0],yw-fl-.4,O[1])@rotz(-pi/2),'c',name='car'); m.inst.append(dict(part='pl',M=np.array(FRONT(O[0],yw-fl-3.9,O[1]),float),j='p',sg=1,P=None,parent=None,name=None,tx=None,show=None,sl=['px',1,0,0,'pz',0,0,1]))
    m.put('sun',fr(-FX,FZ,FY,(O[0],yF,O[1]))@rotz(pi/Zs),'s',-1,P=rotz(-(pi/2+pi/Zs)+pi) if False else None); m.put('cap',FRONT(O[0],yF-.4,O[1])); m.put('dv',FRONT(Tp[0],yt,Tp[1]),'t'); m.put('cap',FRONT(Tp[0],Y-tD-6.3,Tp[1])); crank_on(m,Tp[0],Tp[1],Y-tD,'t')
    m.part('b1','Open band',cord_ring(L[0]),'belt','TPU',f'round cord loop, {L[0]:.0f} mm; or 3 mm O-ring cord',hidden=True); m.part('b2','Crossed band',cord_ring(L[1]),'belt','TPU',f'round cord loop, {L[1]:.0f} mm; or 3 mm O-ring cord',hidden=True)
    m.steps=['Push both axles through the frame and press the frame into the base.','Fit the ring gear, open side towards you, then the carrier with the pinion on its pin, then the inner gear with its pulley in front, and a collar.','Fit the driving pulley with its crank and collar.','Put the open band round the back groove of the driver and the rim of the ring gear, and the crossed band round the front groove and the pulley of the inner gear.','Turn the crank: the two gears turn opposite ways, the pinion spins between them and creeps slowly round the centre.']; return m
# ---------- 58, 59, 60 shifting bands ----------
def fpul(R,w,kind,hub=9): # flat pulley with a slight crown
    n=6; p=rev([(0,0)]+[(R-.35*(2*i/n-1)**2,w*i/n) for i in range(n+1)]+[(0,w)]); p-=cyl(R-3.6,w+2,-1); return p+web(4,hub,R-2.6,hub+2.4,R-4.2,3.2,2.8,4.5)+cyl(hub,w)-(bore(kind,60) if kind else cyl(.01,.01))
def flats(r,f,h,z=0): return cyl(r,h,z)&box(-20,20,-f,f,z-1,z+h+1)
def gbore(p,r,f): return p-flats(r,f,60,-1)
def cgear(Z,w=10,kind='d'): return spur(Z,2,w,kind,hub=min(9,Z-3),n=4,up=0,back=.24)
def belt_parts(m,L,zr,xa,xb,ys=22.6): m.part('rl','Tie bar',rail(xb-xa),note='guides the fork'); m.put('rl',fr(FX,FY,FZ,(xa,0,zr-SQ/2+.1))); m.part('fk','Belt fork',fork(ys),'link',note='slides along the bar; both runs of the belt pass through it'); m.put('fk',UP(0,0,zr-SQ/2-3.35),'fx',tx=[1,0,0]); m.part('belt','Flat belt',flat_ring(L),'belt','TPU',f'{L:.0f} mm loop, 9 mm wide',hidden=True)
def drv(m,G,xa,xb,side,w,n): # upper shaft, wide drum, crank on the given side
    z=G['z1']; xe=G['x0']-G['pw']/2; L=xb-xa+17+8.4; m.part('sd1','Driving shaft',shaft(L),'steel',note=ROD); x0=xa-8.4 if side>0 else xa-17; m.put('sd1',RIGHT(x0,0,z),'d',P=SHAFT_P); m.part('dr','Wide drum',drum(G['R'],w),'driver',note='as wide as all the lower pulleys together'); m.put('dr',RIGHT(xe-(w-n*G['pw'])/2,0,z),'d')
    F=(lambda q:RIGHT(xb+.4+q,0,z)) if side>0 else (lambda q:LEFT(xa-.4-q,0,z)); crank_dd(m,F,0,'d',side); m.put('cap',(LEFT(xa-.4,0,z) if side>0 else RIGHT(xb+.4,0,z)),'d',-side)
def m58():
    k=kin(58); G=k['G']; z1,z2,z3,xL,xM,xR,xg,pw,x0=[G[q] for q in('z1','z2','z3','xL','xM','xR','xg','pw','x0')]; m=Model(58,'Three speeds by gearing and one band'); zr=136; sq=box(-5.15,5.15,zr-5.15,zr+5.15,-1,20); X=[('x',-26,26,x,T) for x in(xL,xM,xR)]; m.part('base','Base',base(xL-24,xR+T+34,-46,46,X,'507 · No. 58')); f=[(-20,8,6),(20,8,6)]
    m.part('sl','Left plate',plate(hull2([(0,z2,13)]+f),T,[(0,z2,HOLE),(0,z3,HOLE)],tongue=(-26,26))); m.part('sm','Middle plate',plate(hull2([(0,z1,14)]+f),T,[(0,z1,HOLE),(0,z2,17.7),(0,z3,HOLE)],tongue=(-26,26),extra=[sq]),note='the large hole carries the hollow shafts'); m.part('sr','Right plate',plate(hull2([(0,z1,14)]+f),T,[(0,z1,HOLE),(0,z2,HOLE)],tongue=(-26,26),extra=[sq])); m.put('base',I); m.put('sl',RIGHT(xL,0,0)); m.put('sm',RIGHT(xM,0,0)); m.put('sr',RIGHT(xR,0,0))
    pr=lambda i:x0+i*pw+pw/2-.25; wp=pw-.5; W=G['gw']
    l0=pr(0)-xg[2]; h0=fpul(G['R'],wp,None,11)+cyl(8.5,l0-W-.3)+flats(8.5,7.7,l0-.2); m.part('p3','Pulley 3 on the outer hollow shaft',h0-cyl(6.3,99,-1),'driven',note='pulley down on the bed'); m.put('p3',LEFT(pr(0),0,z2),'g0',-1)
    l1=pr(1)-xg[1]; h1=fpul(G['R'],wp,None,9)+cyl(6,l1-W-.3)+flats(6,5.5,l1-.2); m.part('p2','Pulley 2 on the inner hollow shaft',h1-cyl(4.25,99,-1),'driven',note='pulley down on the bed; its shaft runs inside the outer one'); m.put('p2',LEFT(pr(1),0,z2),'g1',-1)
    m.part('p1','Pulley 1, fixed',fpul(G['R'],wp,'d'),'driven'); m.put('p1',LEFT(pr(2),0,z2),'g2',-1); m.part('p0','Loose pulley',fpul(G['R'],wp,'round'),'small',note='turns freely on the shaft'); m.put('p0',LEFT(pr(3),0,z2),'l',-1)
    off=[pi/z for z in G['Zb']]; gb=[]
    for i,(nm,r,fl,j) in enumerate((('a',0,0,'g2'),('b',6.1,5.6,'g1'),('c',8.6,7.8,'g0'))):
        Zt,Zb=G['Zt'][i],G['Zb'][i]; g=extrude(poly(teeth(Zt,2,.24)),W); g=g-bore('d',40) if i==0 else gbore(g,r,fl); m.part('t'+nm,f'Upper gear, {Zt} teeth',g,'driven',note='fixed to '+('the main shaft','the inner hollow shaft','the outer hollow shaft')[i]); m.put('t'+nm,LEFT(xg[i]+W,0,z2),j,-1)
        g=cgear(Zb) ; m.part('b'+nm,f'Lower gear, {Zb} teeth',Rot(0,0,0)*(spur(Zb,2,W,'round',hub=min(9,Zb-3),n=4,up=0,back=.24)+cyl(7,W)-(Rot(0,0,degrees(-pi/Zb))*dbore(60,-1))),'link',note='fast on the lower shaft'); m.put('b'+nm,RIGHT(xg[i],0,z3)@rotz(pi/Zb),'c')
    m.part('ss','Main shaft',shaft(xR+T-xL+16),'steel',note=ROD); m.put('ss',RIGHT(xL-8,0,z2),'g2',P=SHAFT_P); m.part('sc','Lower shaft',shaft(xM+T-xL+8+15),'steel',note=ROD); m.put('sc',RIGHT(xL-15,0,z3),'c',P=SHAFT_P); cranks(m); m.put('cap',LEFT(xL-.4,0,z2),'g2',-1); m.put('cap',RIGHT(xR+T+.4,0,z2),'g2'); m.put('cap',RIGHT(xM+T+.4,0,z3),'c'); m.put('ptr',LEFT(xL-.4,0,z3),'c',-1); m.put('cap',LEFT(xL-6.8,0,z3),'c',-1); m.put('cap',RIGHT(pr(3)+.2,0,z2),'g2')
    drv(m,G,xM,xR+T,1,54,4); belt_parts(m,k['frames'][0]['L'][0],zr,xM,xR+T); m.checkP=[{'k':q} for q in(0,1,2,3)]; m.phis=[0,1,2.5]
    m.steps=['Press the left and middle plates into the base. Put the three lower gears on the lower shaft and set it in both plates.','Push the hollow shaft of pulley 3 through the middle plate from the right and slide its gear on; pass the hollow shaft of pulley 2 through it and add its gear.','Pass the main shaft through both, with the smallest gear at the left end and pulley 1 and the loose pulley at the right.','Set the wide drum on the upper shaft, put the belt round both and through the fork, slide the fork on the tie bar, and add the right plate, crank, pointer and collars.','Turn the crank and slide the fork: each pulley gives the lower shaft another speed; on the loose pulley it stops.']; return m
def m59():
    k=kin(59); G=k['G']; z1,z2,z3,xL,xR,xa,xb,pw,x0,W=[G[q] for q in('z1','z2','z3','xL','xR','xa','xb','pw','x0','gw')]; m=Model(59,'Two speeds by gearing and one band'); zr=136; sq=box(-5.15,5.15,zr-5.15,zr+5.15,-1,20); f=[(-20,8,6),(20,8,6)]; m.part('base','Base',base(xL-40,xR+T+40,-46,46,[('x',-26,26,x,T) for x in(xL,xR)],'507 · No. 59')); o=hull2([(0,z1,14)]+f); pl=lambda d:plate(o,T,[(0,z1,HOLE),(0,z2,d),(0,z3,HOLE)],tongue=(-26,26),extra=[sq]); m.part('sl','Left plate',pl(HOLE)); m.part('sr','Right plate',pl(14.7),note='the large hole carries the hollow shaft'); m.put('base',I); m.put('sl',RIGHT(xL,0,0)); m.put('sr',RIGHT(xR,0,0))
    le=lambda i:x0+i*pw-pw/2+.25; wp=pw-.5; m.part('p0','Loose pulley',fpul(G['R'],wp,'round'),'small',note='turns freely on the shaft'); m.put('p0',RIGHT(le(0),0,z2),'l'); m.part('p1','Middle pulley, fixed',fpul(G['R'],wp,'d'),'driven'); m.put('p1',RIGHT(le(1),0,z2),'m'); l=xb+W-le(2); h=fpul(G['R'],wp,None,9.5)+cyl(7,l-W-.3)+flats(7,6.3,l-.2); m.part('p2','Right pulley on the hollow shaft',h-cyl(4.25,99,-1),'driven',note='pulley down on the bed'); m.put('p2',RIGHT(le(2),0,z2),'h')
    m.part('ta','Small gear, 16 teeth',extrude(poly(teeth(16,2,.24)),W)-bore('d',30),'driven',note='fixed to the main shaft'); m.put('ta',LEFT(xa+W,0,z2),'m',-1); m.part('tb','Large gear, 30 teeth',gbore(spur(30,2,W,'round',hub=10,n=4,up=0,back=.24)+cyl(10,W),7.1,6.4),'driven',note='fixed to the hollow shaft'); m.put('tb',RIGHT(xb,0,z2),'h')
    def cg(Z): return spur(Z,2,W,'round',hub=min(9,Z-3),n=4,up=0,back=.24)+cyl(7,W)-(Rot(0,0,degrees(-pi/Z))*dbore(60,-1))
    m.part('ba','Lower gear, 32 teeth',cg(32),'link',note='fast on the lower shaft'); m.put('ba',RIGHT(xa,0,z3)@rotz(pi/32),'c'); m.part('bb','Lower gear, 18 teeth',cg(18),'link',note='fast on the lower shaft'); m.put('bb',RIGHT(xb,0,z3)@rotz(pi/18),'c'); cranks(m)
    m.part('ss','Main shaft',shaft(xb+W+8-(xa-8)),'steel',note=ROD); m.put('ss',RIGHT(xa-8,0,z2),'m',P=SHAFT_P); m.part('sc','Lower shaft',shaft(xb+W+15-(xa-8)),'steel',note=ROD); m.put('sc',RIGHT(xa-8,0,z3),'c',P=SHAFT_P)
    for zz,j in((z2,'m'),(z3,'c')): m.put('cap',LEFT(xa-.4,0,zz),j,-1)
    m.put('cap',RIGHT(xb+W+.4,0,z2),'m'); m.put('ptr',RIGHT(xb+W+.4,0,z3),'c'); m.put('cap',RIGHT(xb+W+6.8,0,z3),'c'); drv(m,G,xL,xR+T,-1,41,3); belt_parts(m,k['frames'][0]['L'][0],zr,xL,xR+T); m.checkP=[{'k':q} for q in(0,1,2)]; m.phis=[0,1,2.5]
    m.steps=['Press the left plate into the base. Pass the main shaft through it with the small gear outside and the loose and middle pulleys inside.','Slide the right pulley, with its hollow shaft, over the main shaft. Set the wide drum on the upper shaft, put the belt round both and through the fork, and slide the fork on the tie bar.','Add the right plate, press the large gear on the hollow shaft, and fit the lower shaft with a gear at each end.','Add the crank, pointer and collars.','Turn the crank and slide the fork: loose, slow, fast.']; return m
def m60():
    k=kin(60); G=k['G']; zl,zu,xs,ra,rb,R,pw,X=[G[q] for q in('zl','zu','xs','ra','rb','R','pw','X')]; m=Model(60,'Two speeds with two bands'); zr=(zl+zu)/2+2; sq=box(-5.15,5.15,zr-5.15,zr+5.15,-1,20); m.part('base','Base',base(-xs-34,xs+34,-46,46,[('x',-34,34,s*xs-4,T) for s in(-1,1)],'507 · No. 60')); m.part('sd','Bearing plate',plate(hull2([(0,zu,15),(-28,8,6),(28,8,6)]),T,[(0,zl,HOLE),(0,zu,HOLE)],tongue=(-34,34),extra=[sq]),note='two alike'); m.put('base',I)
    for s in(-1,1): m.put('sd',RIGHT(s*xs-4,0,0))
    cranks(m); Ls=2*xs+8+27; m.part('sh','Shaft',shaft(Ls),'steel',note='two alike; '+ROD); m.put('sh',RIGHT(-xs-4-18,0,zu),'d',P=SHAFT_P); m.put('sh',RIGHT(xs+4+18-Ls,0,zl),'c',P=SHAFT_P); w=2*pw; m.part('da','Large drum',drum(ra,w),'driver'); m.part('db','Small drum',drum(rb,w) if rb>20 else rev([(0,0),(rb-.3,0),(rb,.3),(rb,w-.3),(rb-.3,w),(0,w)])-bore('d',99),'driver'); m.put('da',RIGHT(-26-w/2,0,zu),'d'); m.put('db',RIGHT(26-w/2,0,zu),'d')
    wp=pw-.5; m.part('pf','Fixed pulley',fpul(R,wp,'d'),'driven',note='two alike'); m.part('pl','Loose pulley',fpul(R,wp,'round'),'small',note='two alike; turns freely')
    for x,p,j in zip(X,('pl','pf','pf','pl'),('l1','c','c','l2')): m.put(p,RIGHT(x-wp/2,0,zl),j)
    g=2*(X[2]-pw/2)-.4; m.part('s1','Middle spacer',tube(g,7),'small',note='two alike'); m.put('s1',RIGHT(-g/2,0,zl),'c'); gu=2*(26-w/2)-.4; m.part('s3','Middle spacer, upper shaft',tube(gu,7),'small'); m.put('s3',RIGHT(-gu/2,0,zu),'d'); g2=xs-4-(X[3]+pw/2)-.4; m.part('s2','End spacer',tube(g2,7),'small',note='four alike')
    for s in(-1,1): m.put('s2',RIGHT(xs-4-.2-g2 if s>0 else -xs+4+.2,0,zl),'c'); m.put('s2',RIGHT(xs-4-.2-g2 if s>0 else -xs+4+.2,0,zu),'d')
    crank_dd(m,lambda q:LEFT(-xs-4.4-q,0,zu),0,'d',-1); m.put('cap',RIGHT(xs+4.4,0,zu),'d'); m.put('ptr',RIGHT(xs+4.4,0,zl),'c'); m.put('cap',RIGHT(xs+10.8,0,zl),'c'); m.put('cap',LEFT(-xs-4.4,0,zl),'c',-1)
    f=fork(22.6); b=X[2]-X[0]; ff=f+Pos(b,0,0)*f+box(0,b,-SQ/2-3.4,-SQ/2-.3,0,14)+box(0,b,SQ/2+.3,SQ/2+3.4,0,14)+box(0,b,-SQ/2-3.4,SQ/2+3.4,0,3.1); m.part('fk','Double belt fork',ff,'link',note='shifts both belts together'); m.part('rl','Tie bar',rail(2*xs+8),note='guides the fork'); m.put('rl',fr(FX,FY,FZ,(-xs-4,0,zr-SQ/2+.1))); m.inst.append(dict(part='fk',M=np.array(UP(X[0],0,zr-SQ/2-3.35),float),j='fx',sg=1,P=None,parent=None,name=None,tx=[1,0,0],show=None))
    for i,nm in enumerate(('Left flat belt','Right flat belt')): L=k['frames'][0]['L'][i]; m.part('be%d'%i,nm,flat_ring(L),'belt','TPU',f'{L:.0f} mm loop, 9 mm wide',hidden=True)
    m.checkP=[{'k':0},{'k':1},{'k':9}]; m.phis=[0,1,2.5,37.8,38,38.3,38.6]
    m.steps=['Press one bearing plate into the base. On the lower shaft put a loose, a fixed, a fixed and a loose pulley with the spacers; on the upper shaft the two drums.','Put a belt round each pair, lead both through the double fork, and slide the fork on the tie bar.','Add the second plate, crank, pointer and collars.','Turn the crank and slide the fork: one belt drives while the other idles on its loose pulley, and the speeds change over.']; return m
MODELS={41:m41,42:m42,43:m43,44:m44,45:m45,46:m46,47:m47,48:m48,49:m49,50:lambda:hooke(50),51:lambda:hooke(51),52:m52,53:m53,54:m54,55:m55,56:m56,57:m57,58:m58,59:m59,60:m60}
