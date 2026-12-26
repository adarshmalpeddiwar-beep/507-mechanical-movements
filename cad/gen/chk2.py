"""Fast check of the flat machines: every pair of parts that share a depth, at many positions. python3 chk2.py N[-M] [phi0 phi1 count] [paramjson]"""
import json,subprocess,os,sys,numpy as np
from math import *
from shapely.geometry import Polygon,Point,box as sb,MultiPoint
from shapely.ops import unary_union as UU
from shapely import affinity as AF
HERE=os.path.dirname(os.path.abspath(__file__))
def shp(q):
    k=q['k']
    if k=='c': return Point(q['x'],q['y']).buffer(q['r'],48)
    if k=='r': a,b,c,d=q['b']; r=min(q.get('r') or 0,(b-a)/2-.01,(d-c)/2-.01); g=sb(a+r,c+r,b-r,d-r); return g.buffer(r) if r>0 else g
    if k=='h': return UU([Point(x,y).buffer(max(r,.01),48) for x,y,r in q['p']]).convex_hull
    return Polygon(q['p']).buffer(0) if not Polygon(q["p"]).is_valid else Polygon(q["p"])
def layers(pr):
    zs=sorted({z for q in pr for z in q['z'] if -.5<=z<60 or not q.get('neg')}); out=[]
    for a,b in zip(zs,zs[1:]):
        if b-a<.05: continue
        m=(a+b)/2; g=None
        for q in pr:
            if q['z'][0]<=m<=q['z'][1]:
                s=shp(q)
                if q.get('neg'): g=g.difference(s) if g is not None else None
                else: g=s if g is None else g.union(s)
        if g is not None and not g.is_empty: out.append((a,b,g))
    return out
def pl(q):
    g=UU([Point(x,y).buffer(max(r,.01),48) for x,y,r in q['h']]).convex_hull
    for f in('f','f2'):
        if q.get(f): g=g.union(sb(q[f][0],3,q[f][1],20))
    for c in q.get('cut',[]): g=g.difference(shp(c))
    return g
if __name__=='__main__':
    a=sys.argv[1].split('-'); lo,hi,ct=[float(x) for x in sys.argv[2:5]] if len(sys.argv)>4 else (0,13,260); P=sys.argv[5] if len(sys.argv)>5 else '{}'
    for n in range(int(a[0]),int(a[-1])+1):
        ph=[round(float(x),4) for x in np.linspace(lo,hi,int(ct))]; r=subprocess.run(['node','--stack-size=4000',HERE+'/kin.js',str(n),P,json.dumps(ph)],capture_output=True,text=True)
        if r.returncode: print(n,'KIN ERROR',r.stderr.strip().split('\n')[-3:]); continue
        D=json.loads(r.stdout); F=D.get('FM')
        if not F: print(n,'not flat'); continue
        parts=[]; fixed=[]
        if F.get('plate'):
            p=F['plate']; g=pl(p); fixed.append(('frame',-8,0,g)); 
            for x in F.get('axles',[]):
                if x.get('b'): fixed.append(('boss',0,x['b'],Point(x['x'],x['z']).buffer(x.get('br',8)).difference(Point(x['x'],x['z']).buffer(4.25 if x.get('noax') else .01))))
                if x.get('rev'): fixed.append(('axle',0,x['rev'],Point(x['x'],x['z']).buffer(3.95))); fixed.append(('head',x['rev']-4,x['rev'],Point(x['x'],x['z']).buffer(7.2))); continue
                if not x.get('noax'): fixed.append(('axle',0,x['top']+7,Point(x['x'],x['z']).buffer(3.95))); fixed.append(('axcap',x['top'],x['top']+7,Point(x['x'],x['z']).buffer(7.2))) if not x.get('nocap') and not(F.get('crank') and F['crank']['x']==x['x'] and F['crank']['z']==x['z']) else 0
            for q in p.get('add',[]): fixed.append(('add',q['z'][0]-8,q['z'][1]-8,shp(q)))
        for i,q in enumerate(F.get('front',[])):
            fixed.append((f'front{i}',q['d'],q['d']+8,pl(q).difference(UU([Point(h[0],h[1]).buffer(h[2]) for h in q.get('holes',[])]+[Point(-999,0)]))))
            for c in q.get('add',[]): fixed.append((f'fadd{i}',q['d']+c['z'][0],q['d']+c['z'][1],shp(c)))
        for g in F.get('guides',[]):
            w=g['w']/2; L=g['L']/2
            for s in(1,-1): b=(min(s*(w+.3),s*(w+5)),max(s*(w+.3),s*(w+5))); fixed.append(('guide',0,g['t']+.4,sb(g['x']+b[0],g['z']-L,g['x']+b[1],g['z']+L) if g.get('v') else sb(g['x']-L,g['z']+b[0],g['x']+L,g['z']+b[1])))
            if g.get('z0'): fixed.append(('floor',0,g['z0'],sb(g['x']-w,g['z']-L,g['x']+w,g['z']+L) if g.get('v') else sb(g['x']-L,g['z']-w,g['x']+L,g['z']+w)))
            fixed.append(('keeper',g['t']+.35,g['t']+3.4,sb(g['x']-w-5,g['z']-L,g['x']+w+5,g['z']+L) if g.get('v') else sb(g['x']-L,g['z']-w-5,g['x']+L,g['z']+w+5)))
        fixed.append(('BASE',-99,99,sb(-300,-9,300,6)))
        for q in F['parts']:
            L=[(z0+q['d'],z1+q['d'],g) for z0,z1,g in layers(q['pr'])]
            for c in ([q['grip']] if q.get('grip') else []): L.append((q['d']+c[2]+.05,q['d']+c[2]+21,Point(c[0],c[1]).buffer(7.3).difference(Point(c[0],c[1]).buffer(4))))
            for c in q.get('caps',[]): L.append((q['d']+c[2]+.05,q['d']+c[2]+7,Point(c[0],c[1]).buffer(7.1).difference(Point(c[0],c[1]).buffer(4))))
            if F.get('crank') and F['crank']['id']==q['id']: h=max(p['z'][1] for p in q['pr'] if not p.get('neg')); L.append((q['d']+h+.1,q['d']+h+6.3,AF.rotate(UU([Point(0,0).buffer(12),Point(F['crank']['L'],0).buffer(7.5)]).convex_hull.difference(Point(0,0).buffer(5)),degrees(F['crank'].get('turn') or 0),origin=(0,0))))
            parts.append((q,L))
        seen={}
        for f,x in zip(D['frames'],ph):
            j=f['j']; W=[]
            if any(v is None for v in j.values()): seen[('NaN',str([k for k in j if j[k] is None]))]=(1,x); continue
            for q,L in parts:
                px,pz=q.get('at') or(0,0); s=q.get('sl') or []
                dy=0
                for i in range(0,len(s),4): px+=s[i+1]*j[s[i]]; pz+=s[i+3]*j[s[i]]; dy+=(s[i+2] or 0)*j[s[i]]
                an=(q.get('sg') or 1)*j[q['j']] if q.get('j') else 0; W.append((q['id'],[(a_+dy,b_+dy,AF.translate(AF.rotate(g,degrees(an),origin=(0,0)),px,pz)) for a_,b_,g in L]))
            W2=W+[(k,[(a_,b_,g)]) for k,a_,b_,g in fixed]
            for i in range(len(W)):
                for m in range(i+1,len(W2)):
                    v=0
                    for a1,b1,g1 in W[i][1]:
                        for a2,b2,g2 in W2[m][1]:
                            t=min(b1,b2)-max(a1,a2)
                            if t>.02 and g1.bounds[0]<g2.bounds[2] and g2.bounds[0]<g1.bounds[2] and g1.bounds[1]<g2.bounds[3] and g2.bounds[1]<g1.bounds[3]: v+=t*g1.intersection(g2).area
                    k=(W[i][0],W2[m][0])
                    if v>.25 and v>seen.get(k,(0,))[0]: seen[k]=(v,x,seen.get(k,(0,0,0))[2]+1)
        print(n,'clear' if not seen else ' | '.join(f'{a_}/{b_} {v[0]:.1f}@{v[1]:.2f}' for (a_,b_),v in seen.items()),flush=True)
