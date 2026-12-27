"""Outlines cut for 191-199; writes src/sims_dy_shapes2.js. Run after src/build.py, then build again."""
from shapes import *
out={}; rd=lambda g,t=.012:[[round(x,3),round(y,3)] for x,y in biggest(g).simplify(t).exterior.coords[:-1]]
def js(n,code): return json.loads(subprocess.check_output(['node','--stack-size=4000','-e',f"const fs=require('fs');global.window={{}};global.document={{documentElement:{{}}}};global.Path2D=class{{}};eval(fs.readFileSync('{H}/../../js/mechanisms.js','utf8'));const m=window.MB.SIMS[{n}],G=m.G,o=[];{code};console.log(JSON.stringify(o))"],maxbuffer=None) if False else subprocess.run(['node','--stack-size=4000','-e',f"const fs=require('fs');global.window={{}};global.document={{documentElement:{{}}}};global.Path2D=class{{}};eval(fs.readFileSync('{H}/../../js/mechanisms.js','utf8'));const m=window.MB.SIMS[{n}],G=m.G,o=[];{code};console.log(JSON.stringify(o))"],capture_output=True,text=True,check=True).stdout)
def scroll():
    o=js(191,"o.push(G.pts,G.D,G.A,G.B);for(let i=0;i<1440;i++){const g=m.kin(i/1440*Math.PI*2,m.P,{});o.push([g.j.a,g.j.b]);}"); P=np.array(o[0]); m=2; p=pi*m; d=np.linalg.norm(np.diff(P,axis=0),axis=1); s=np.concatenate([[0],np.cumsum(d)]); L=s[-1]; t20=tan(radians(20)); cuts=[]; core=Polygon(P)
    # addendum band only outside the spiral itself, not outside the step
    N_=[]; T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.stack([T[:,1],-T[:,0]],1); band=Polygon(np.concatenate([P,(P+N*m)[::-1]])).buffer(0); blank=core.union(band)
    for k in range(33*16+1):
        s0=min(L,k/(33*16)*L); i=min(len(P)-1,int(np.searchsorted(s,s0))); 
        for q in range(-2,36):
            t=(q+.5)*p+p/4-s0
            if abs(t)>9 : continue
            c=(q+.5)*p+p/4
            if c<0 or c>L: continue
            w=p/4+.14; cuts.append(Polygon([tuple(P[i]+T[i]*a+N[i]*b) for a,b in ((t-w+1.25*m*t20,-1.25*m),(t+w-1.25*m*t20,-1.25*m),(t+w+1.4*m*t20,1.4*m),(t-w-1.4*m*t20,1.4*m))]))
    g=biggest(blank.difference(unary_union(cuts))); F=[dict(j=dict(a=a,b=b)) for a,b in o[4:]]; A0,B0=o[2],o[3]; print(191,'overlap',round(overlap(g,g,F[::4],A0,B0),2))
    for _ in range(3):
        c=[]; 
        for f in F:
            x=place(g,f['j']['a'],A0).intersection(place(g,f['j']['b'],B0))
            if x.area>1e-4: x=x.buffer(.05); c+=[unplace(x,f['j']['a'],A0),unplace(x,f['j']['b'],B0)]
        if not c: break
        g=biggest(g.difference(unary_union(c)).buffer(-.05).buffer(.05))
    print('  after',round(overlap(g,g,F[1::4],A0,B0),3),'area',round(g.area)); out[191]=dict(a=rd(g))
def pinioncut(n,channel=False,N=2600):
    o=js(n,"o.push(G.pts,G.Zp,G.m,G.b0,G.R);const F=m.F?p=>m.F(p):G.F;const T=F(0).PT;for(let i=0;i<%d;i++){const f=F(T*i/%d);o.push([f.th,f.rho,f.psi]);}"%(N,N)) if n!=196 else js(n,"o.push(G.curve.pts,G.Zp,G.m,G.b0,0);const T=G.F(0).PT;for(let i=0;i<%d;i++){const f=G.F(T*i/%d);o.push([f.th,f.rho,f.psi]);}"%(N,N))
    pts,Zp,m,b0,R=o[:5]; pin=gearpoly(Zp,m,add=1.22,ded=1.3,back=-.16); real=gearpoly(Zp,m); at=lambda g,f:A.rotate(place(g,f[2],(f[1]*cos(b0),f[1]*sin(b0))),-degrees(f[0]),origin=(0,0)); C=Polygon(pts).buffer(0); sw=unary_union([at(pin,f) for f in o[5:]])
    if channel: ch=biggest(C.buffer(-m,quad_segs=32).union(sw)); w=Point(0,0).buffer(R,quad_segs=90).difference(ch); out[n]=dict(a=rd(ch))
    else: w=biggest(C.buffer(m,quad_segs=32).difference(sw)); out[n]=dict(a=rd(w))
    print(n,'overlap',round(max(at(real,f).intersection(w).area for f in o[5::9]),3),'area',round(w.area))
def pincut(n): # pinion that works round pins: a disk cut by the pins as it rolls past them
    o=js(n,"o.push(G.pins,G.pr,G.rp,G.b0);const T=m.F(0).PT;for(let i=0;i<5200;i++){const f=m.F(T*i/5200);o.push([f.th,f.rho,f.psi]);}"); pins,pr,rp,b0=o[:4]; g=Point(0,0).buffer(rp+2.7,quad_segs=64); c=[]
    for th,rho,psi in o[4:]:
        for x,y in pins:
            v=(x*cos(th)-y*sin(th)-rho*cos(b0),x*sin(th)+y*cos(th)-rho*sin(b0))
            if hypot(*v)<rp+6: c.append(Point(v[0]*cos(psi)+v[1]*sin(psi),-v[0]*sin(psi)+v[1]*cos(psi)).buffer(pr+.12,quad_segs=8))
    g=biggest(g.difference(unary_union([A.rotate(unary_union(c),36*i,origin=(0,0)) for i in range(10)]))).buffer(-.3).buffer(.3); print(n,'pinion area',round(g.area,1)); out[n]=dict(p=rd(g))
def straight():
    o=js(197,"o.push(G.rowp,G.pr,G.rp);const T=G.T.P;for(let i=0;i<4000;i++){const f=G.F(T*i/4000);o.push([f.s,f.y,T*i/4000]);}"); row,pr,rp=o[:3]; g=Point(0,0).buffer(rp+2.7,quad_segs=64); c=[]
    for s,y,psi in o[3:]:
        for x in row:
            v=(x-s,-y)
            if hypot(*v)<rp+6: c.append(Point(v[0]*cos(psi)+v[1]*sin(psi),-v[0]*sin(psi)+v[1]*cos(psi)).buffer(pr+.12,quad_segs=8))
    g=biggest(g.difference(unary_union([A.rotate(unary_union(c),36*i,origin=(0,0)) for i in range(10)]))).buffer(-.3).buffer(.3); print(197,'pinion area',round(g.area,1)); out[197]=dict(p=rd(g))
straight(); scroll(); pinioncut(192); pinioncut(193,True); pinioncut(196); pincut(194)
open(H+'/../../src/sims_dy_shapes2.js','w').write('/* generated by cad/gen/shapes2.py */\nObject.assign(SHAPES,'+json.dumps(out,separators=(',',':'))+');\n'); print({k:{q:len(v) for q,v in s.items()} for k,s in out.items()})
