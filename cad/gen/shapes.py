"""Cuts the outlines of the non-circular gears (30, 33, 35, 36, 38) with their mating gears and writes src/sims_dy_shapes.js"""
import json,subprocess,os,sys
import numpy as np
from math import *
from shapely.geometry import Polygon,Point,LineString
from shapely.ops import unary_union
from shapely import affinity as A
H=os.path.dirname(os.path.abspath(__file__))
def G(n,phis=[0]): return json.loads(subprocess.check_output(['node',H+'/kin.js',str(n),'{}',json.dumps(phis)]))
def involute(Z,m,add=1.0,ded=1.25,back=.12,pa=20,half=None):
    R=Z*m/2; al=radians(pa); rb=R*cos(al); ra=R+add*m; rf=R-ded*m; inv=lambda x:tan(x)-x; h0=(pi*m/2-back)/2/R; pts=[]; r0=max(rb,rf); P=[]
    for i in range(9): r=r0+(ra-r0)*i/8; P.append((r,h0+inv(al)-inv(acos(min(1,rb/r)))))
    if rf<r0: P=[(rf,P[0][1]+.01)]+P
    return P
def gearpoly(Z,m,**k):
    P=involute(Z,m,**k); pts=[]
    for i in range(round(Z)):
        c=i*2*pi/Z
        for r,h in P: pts.append((r*cos(c-h),r*sin(c-h)))
        for r,h in reversed(P): pts.append((r*cos(c+h),r*sin(c+h)))
    return Polygon(pts).buffer(0)
def rack_cut(curve,Z,m,back=.14):
    P=np.array(curve['pts']); n=len(P); p=pi*m; blank=Polygon(P).buffer(m,quad_segs=32); L=curve['L']; s=np.array(curve['A'][:-1]); t20=tan(radians(20)); cuts=[]
    nx=np.roll(P,-1,0)-np.roll(P,1,0); nx/=np.linalg.norm(nx,axis=1)[:,None]
    K=Z*14
    for k in range(K):
        s0=k/K*L; i=int(np.searchsorted(s,s0))%n; o=P[i]; T=nx[i]; N=np.array([T[1],-T[0]])
        for q in range(int(floor(s0/p))-1,int(ceil(s0/p))+2):
            t=(q+.5)*p-s0; w=p/4+back/2; pts=[(t-w+1.25*m*t20,-1.25*m),(t+w-1.25*m*t20,-1.25*m),(t+w+1.4*m*t20,1.4*m),(t-w-1.4*m*t20,1.4*m)]
            cuts.append(Polygon([tuple(o+T*a+N*b) for a,b in pts]))
    return blank.difference(unary_union(cuts))
def biggest(g): return max(g.geoms,key=lambda x:x.area) if g.geom_type!='Polygon' else g
def place(g,a,o): return A.translate(A.rotate(g,degrees(a),origin=(0,0)),o[0],o[1])
def unplace(g,a,o): return A.rotate(A.translate(g,-o[0],-o[1]),-degrees(a),origin=(0,0))
def overlap(a,b,fr,oa,ob): return max(place(a,f['j']['a'],oa).intersection(place(b,f['j']['b'],ob)).area for f in fr)
def relieve(a,b,fr,oa,ob,gap=.06):
    """shave b wherever a (grown by gap) ever touches it"""
    g=a.buffer(gap); cut=unary_union([unplace(place(g,f['j']['a'],oa),f['j']['b'],ob) for f in fr]); return biggest(b.difference(cut).buffer(0))
def main():
    out={}; rd=lambda g:[[round(x,3),round(y,3)] for x,y in biggest(g).simplify(.012).exterior.coords[:-1]]
    fr_=[2*pi*i/720 for i in range(720)]
    for n in (30,33):
        d=G(n,fr_); g=d['G']; a=biggest(rack_cut(g['curve'],g['Z'],g['m'])); print(n,'pair overlap',round(overlap(a,a,d['frames'][::2],g['A'],g['B']),3)); out[n]=dict(a=rd(a))
    # 38: sectors of ordinary involute gears
    d=G(38,[2*pi*i/1440 for i in range(1440)]); g=d['G']; m=g['m']
    def sectors(seg,ph,back):
        parts=[]
        for a0,a1,R,k in seg:
            P=involute(2*R/m,m,back=back,ded=1.2); st=(a1-a0)/k; w=[(0,0)]+[(80*cos(a0+(a1-a0)*i/24),80*sin(a0+(a1-a0)*i/24)) for i in range(25)]; wedge=Polygon(w); rf=P[0][0]; T=[Point(0,0).buffer(rf,quad_segs=48)]
            for i in range(-1,k+2):
                c=a0+(i+ph)*st; T.append(Polygon([(0,0)]+[(r*cos(c-h),r*sin(c-h)) for r,h in P]+[(r*cos(c+h),r*sin(c+h)) for r,h in reversed(P)]).buffer(0))
            parts.append(unary_union(T).intersection(wedge).buffer(.004))
        return biggest(unary_union(parts).buffer(-.004))
    a=sectors(g['seg'],.5,.16); b=sectors(g['segB'],0,.16); print(38,'overlap before',round(overlap(a,b,d['frames'][::3],g['A'],g['B']),2))
    b2=relieve(a,b,d['frames'],g['A'],g['B']); print('  shaved',round(b.area-b2.area,2),'of',round(b.area),'overlap after',round(overlap(a,b2,d['frames'][::3],g['A'],g['B']),3)); out[38]=dict(a=rd(a),b=rd(b2))
    # 35, 36: the pinion itself is the cutter
    for n in (35,36):
        d=G(n); g=d['G']; per=json.loads(subprocess.check_output(['node','-e',f"const fs=require('fs');global.window={{}};global.document={{documentElement:{{}}}};global.Path2D=class{{}};eval(fs.readFileSync('{H}/../../js/mechanisms.js','utf8'));const m=window.MB.SIMS[{n}],P={{}},o=[];const F=m.kin(0,P,{{}});const T=m.F(0).PT,N={n==36 and 2600 or 1100};for(let i=0;i<N;i++){{const f=m.F(T*i/N);o.push([f.th,f.rho,f.psi]);}}console.log(JSON.stringify(o))"]))
        pin=gearpoly(g['Zp'],g['m'],add=1.22,ded=1.3,back=-.16); b0=g['b0']; cuts=[]
        for th,rho,psi in per: c=(rho*cos(b0),rho*sin(b0)); cuts.append(A.rotate(place(pin,psi,c),-degrees(th),origin=(0,0)))
        blank=Polygon(g['curve']['pts']).buffer(g['m'],quad_segs=32); w=biggest(blank.difference(unary_union(cuts))); real=gearpoly(g['Zp'],g['m']); ov=max(A.rotate(place(real,psi,(rho*cos(b0),rho*sin(b0))),-degrees(th),origin=(0,0)).intersection(w).area for th,rho,psi in per[::7]); print(n,'pinion/wheel overlap',round(ov,3),'area',round(w.area)); out[n]=dict(a=rd(w))
    open(H+'/../../src/sims_dy_shapes.js','w').write('/* generated by cad/gen/shapes.py */\nconst SHAPES='+json.dumps(out,separators=(',',':'))+';\n'); print({k:{q:len(v) for q,v in s.items()} for k,s in out.items()})
if __name__=='__main__': main()
