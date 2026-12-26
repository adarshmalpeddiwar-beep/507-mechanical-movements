"""Finds places that would print in mid-air: walks up each part in 0.4 mm layers and measures how far new material reaches past the layer below.
Reports free-hanging tongues (>1.6 mm out, one side only) and bridges longer than 14 mm.   python3 overhang.py 1-60"""
import sys,zipfile,io,trimesh,numpy as np
from shapely.ops import unary_union; from shapely.geometry import Polygon
import shapely
def layers(m,h):
    zs=np.arange(.2,m.bounds[1][2],h); S=m.section_multiplane([0,0,0],[0,0,1],zs); out=[]
    for z,s in zip(zs,S):
        if s is None: out.append((z,Polygon())); continue
        t=s.to_2D() if hasattr(s,'to_2D') else s
        out.append((z,unary_union([p.buffer(0) for p in s.polygons_full])))
    return out
def audit(m,h=.4):
    # keep all sections in one frame
    zs=np.arange(.2,m.bounds[1][2],h); bad=[]; prev=None
    segs=trimesh.intersections.mesh_multiplane(m,[0,0,0],[0,0,1],zs)[0]
    for z,sg in zip(zs,segs):
        if len(sg)==0: cur=Polygon()
        else:
            ls=shapely.linestrings(np.round(sg[:,:,:2],4)); ps=list(shapely.get_parts(shapely.polygonize([shapely.unary_union(ls)]))); cur=Polygon()
            keep=[]
            for q in ps:
                r=q.representative_point(); keep.append((q,r))
            if keep:
                pts=np.array([[r.x,r.y,z] for q,r in keep]); ins=m.contains(pts) if False else inside(sg,pts[:,:2]); cur=unary_union([q for (q,r),i in zip(keep,ins) if i])
        if prev is not None:
            over=cur.difference(prev.buffer(h*1.75+.05))
            for g in (over.geoms if hasattr(over,'geoms') else [over]):
                if g.is_empty or g.area<2: continue
                # reach: how far from the layer below
                c=np.array(g.exterior.coords); reach=max(prev.distance(shapely.Point(p)) for p in c[::max(1,len(c)//60)]) if not prev.is_empty else 99
                sup=g.buffer(h*1.75+.3).intersection(prev); n=len(sup.geoms) if hasattr(sup,'geoms') else int(not sup.is_empty)
                ring=len(g.interiors)>0
                w=0; q=g
                while not q.is_empty and w<40: w+=.5; q=g.buffer(-w)
                if (reach>1.6 and n<2 and not (prev.is_empty)) or w*2>14: bad.append((round(float(z),1),round(float(reach),1),round(2*w,1),n,round(g.area),[round(v,1) for v in g.centroid.coords[0]]))
        prev=cur
    return bad
def inside(sg,P):
    a=sg[:,0,:2];b=sg[:,1,:2]; out=[]
    for p in P:
        c=((a[:,1]>p[1])!=(b[:,1]>p[1])); d=b[c]-a[c]; x=a[c][:,0]+(p[1]-a[c][:,1])*d[:,0]/d[:,1]; out.append((x>p[0]).sum()%2==1)
    return out
if __name__=='__main__':
    for a in sys.argv[1:]:
        q=a.split('-')
        for n in range(int(q[0]),int(q[-1])+1):
            z=zipfile.ZipFile(f'/home/claude/repo507/cad/{n:03d}.zip')
            for f in z.namelist():
                if f.endswith('.stl') and 'base' not in f and 'collar' not in f:
                    m=trimesh.load(io.BytesIO(z.read(f)),file_type='stl'); b=audit(m)
                    if b: print(n,f[8:-4],b[:3],'…' if len(b)>3 else '',flush=True)
