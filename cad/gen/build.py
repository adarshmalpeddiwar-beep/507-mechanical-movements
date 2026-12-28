"""python3 cad/gen/build.py 1-10   -> cad/NNN.zip (STL, STEP, ready-to-slice 3MF plates, README), js/cad3/NNN.js for the viewer, and a collision report"""
import sys,os,io,json,zipfile,base64,subprocess,tempfile,warnings
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, trimesh, manifold3d as mf
from build123d import export_step,Compound,Color,Location,Plane as BP,Vector
from models_001 import MODELS,kin
from models_011 import MODELS as M11
from models_041 import MODELS as M41
from models_391 import MODELS as M61
MODELS.update(M11); MODELS.update(M41); MODELS.update(M61)
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')
slug=lambda s:''.join(c if c.isalnum() else '-' for c in s.lower()).strip('-').replace('---','-').replace('--','-')
def mesh(solid,tol=(.04,.14)):
    v,f=solid.tessellate(*tol); m=trimesh.Trimesh(np.array([tuple(p) for p in v]),np.array(f),process=False); m.merge_vertices(digits_vertex=5); m.update_faces(m.nondegenerate_faces()); m.remove_unreferenced_vertices(); return m
def rz(a): c,s=np.cos(a),np.sin(a); return np.array([[c,-s,0,0],[s,c,0,0],[0,0,1,0],[0,0,0,1.]])
def world(i,j,named):
    M=i['M']; Pn=named[i['parent']] if i['parent'] else None
    if Pn is not None and not i.get('sl'): M=Pn@M; Pn=None
    if i['tx'] is not None: M=M.copy(); M[:3,3]+=np.array(i['tx'])*j[i['j']]
    elif i['j']: M=M@rz(i['sg']*j[i['j']])
    if i.get('sl'):
        M=M.copy(); q=i['sl']
        for a in range(0,len(q),4): M[:3,3]+=np.array(q[a+1:a+4],float)*j[q[a]]
    if Pn is not None: M=Pn@M
    if i['name']: named[i['name']]=M
    return M@i['P'] if i['P'] is not None else M
def shown(o,P): return all(P.get(k,None)==v for k,v in (o.get('show') or {}).items())
def check(m,ms):
    out=[]; man={}
    for k,x in ms.items():
        if m.parts[k]['mat']=='TPU': continue
        try: man[k]=mf.Manifold(mf.Mesh(np.asarray(x.vertices,np.float32),np.asarray(x.faces,np.uint32)))
        except Exception as e: out.append(f'{k}: {e}')
    for k,x in man.items():
        if x.status()!=mf.Error.NoError: out.append(f'{k}: {x.status()}')
    phis=getattr(m,'phis',None) or [0,.35,.9,1.6,2.4,3.3,4.1,5.2] ; seen={}
    for P in (getattr(m,'checkP',None) or [{}]):
        P0={}; 
        if m.variants: P0[m.variants['id']]=m.variants['value']
        P0.update(P); fr=json.loads(subprocess.check_output(['node',os.path.join(ROOT,'cad/gen/kin.js'),str(m.n),json.dumps(P0),json.dumps(phis),'1']))['frames']
        for f in fr:
            named={}; W=[]
            for i in m.inst:
                M=world(i,f['j'],named)
                if i['part'] in man and shown(i,P0): W.append((i['part'],man[i['part']].transform(M[:3,:4])))
            for a in range(len(W)):
                A=W[a][1].bounding_box()
                for b in range(a+1,len(W)):
                    B=W[b][1].bounding_box()
                    if any(A[q]>B[q+3] or B[q]>A[q+3] for q in range(3)): continue
                    v=(W[a][1]^W[b][1]).volume()
                    if v<15 and 'cap' in (W[a][0],W[b][0]) and any(x[:2] in('ax','ch') or x in('crank','lev') or m.parts[x]['role']=='steel' for x in (W[a][0],W[b][0])): continue # push fit
                    if v<9 and 'cap' in (W[a][0],W[b][0]) and ({W[a][0],W[b][0]}&getattr(m,'pins',set())): continue
                    if v>(.3 if m.n!=49 else .8): k=(W[a][0],W[b][0]); seen[k]=max(seen.get(k,0),v)
            for bt in f['belts']:
                p=np.array(bt['pts'])
                if bt.get('closed') is False: e=np.minimum(np.linalg.norm(p-p[0],axis=1),np.linalg.norm(p-p[-1],axis=1)); p=p[e>(5 if bt.get('kind') else 9)]
                if not len(p): continue
                kd=bt.get('kind'); s=mf.Manifold.sphere(.4,8) if bt['flat'] or kd=='ribbon' else mf.Manifold.sphere(bt['r'],6) if kd=='spring' else mf.Manifold.sphere(1.3,10); idx=range(0,len(p),max(1,len(p)//170))
                T=mf.Manifold.batch_boolean([s.translate(tuple(p[i])) for i in idx],mf.OpType.Add)
                for n,w in W:
                    v=(T^w).volume()
                    if v>.8: seen[('BELT '+str(bt.get('id','')),n)]=max(seen.get(('BELT '+str(bt.get('id','')),n),0),v)
    return out+[f'{a}/{b} {v:.1f} mm3' for (a,b),v in seen.items()]
def threemf(objs):
    X=['<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><resources>']; B=[]
    ids={}
    for name,x,y,m in objs:
        if name not in ids:
            ids[name]=len(ids)+1; X.append(f'<object id="{ids[name]}" name="{name}" type="model"><mesh><vertices>'+''.join('<vertex x="%.4f" y="%.4f" z="%.4f"/>'%tuple(v) for v in m.vertices)+'</vertices><triangles>'+''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(t) for t in m.faces)+'</triangles></mesh></object>')
        B.append(f'<item objectid="{ids[name]}" transform="1 0 0 0 1 0 0 0 1 {x:.3f} {y:.3f} 0"/>')
    X.append('</resources><build>'+''.join(B)+'</build></model>'); io_=io.BytesIO()
    with zipfile.ZipFile(io_,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml','<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        z.writestr('_rels/.rels','<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="r0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        z.writestr('3D/3dmodel.model',''.join(X))
    return io_.getvalue()
def pack(items,W=214,H=214,g=5):
    """shelf packing on a 220 x 220 bed; parts may turn 90 degrees"""
    q=[]
    for n,m in items:
        lo,hi=m.bounds; w,h=(hi-lo)[:2]
        if h>w: m=m.copy(); m.apply_transform(rz(np.pi/2)); lo,hi=m.bounds; w,h=(hi-lo)[:2]; n=n+'#'
        q.append((h,w,n,m,lo))
    q.sort(key=lambda t:-t[0]); plates=[]
    for h,w,n,m,lo in q:
        for p in plates:
            ok=False
            for s in p['sh']:
                if h<=s['h'] and s['x']+w<=W: p['o'].append((n,s['x']-lo[0]+3,s['y']-lo[1]+3,m)); s['x']+=w+g; ok=True; break
            if not ok and p['y']+h<=H: p['sh'].append(dict(y=p['y'],h=h,x=w+g)); p['o'].append((n,3-lo[0],p['y']-lo[1]+3,m)); p['y']+=h+g; ok=True
            if ok: break
        else: plates.append(dict(y=h+g,sh=[dict(y=0,h=h,x=w+g)],o=[(n,3-lo[0],3-lo[1],m)]))
    return plates
b64=lambda a:base64.b64encode(a.tobytes()).decode()
def run(n):
    m=MODELS[n](); ms={k:mesh(p['solid'],p.get('tol',(.04,.14))) for k,p in m.parts.items()}; rep=[]
    for k,x in ms.items():
        if not m.parts[k]['solid'].is_valid: rep.append(k+' invalid solid')
        if not x.is_watertight: rep.append(k+' NOT watertight')
        if x.volume<=0: rep.append(k+' inside out')
        if abs(x.bounds[0][2])>.02: rep.append(k+' not on the bed')
        if max(x.extents[:2])>214: rep.append(k+' too large for the bed')
    rep+=check(m,ms)
    qty={k:0 for k in m.parts}
    for i in m.inst: qty[i['part']]+=0 if (i.get('show') or {}).get('never') else 1
    for k,p in m.parts.items():
        if p.get('hidden') : qty[k]=1
        p['qty']=max(1,qty[k]); p['file']=f"{n:03d}-{slug(p['name'])}"; k_=2; b_=p['file']
        while any(o is not p and o.get('file')==p['file'] for o in m.parts.values()): p['file']=f'{b_}-{k_}'; k_+=1
    sup=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'supports.json'))).get(str(n),[])
    for p in m.parts.values():
        if slug(p['name']) in sup and 'support' not in (p['note'] or ''): p['note']=(p['note']+'; ' if p['note'] else '')+'print with supports'
    os.makedirs(ROOT+'/cad',exist_ok=True); os.makedirs(ROOT+'/js/cad3',exist_ok=True)
    plates=pack([(p['name'],ms[k]) for k,p in m.parts.items() if p['mat']!='TPU' for _ in range(p['qty'])])
    title=m.title; L=[f'507 MECHANICAL MOVEMENTS - No. {n} - {title}','3D-printable working model','='*60,'','PRINTED PARTS (every file lies flat on the bed, ready to slice)']
    for k,p in m.parts.items(): e=ms[k].extents; L.append(f"  {p['file']}  x{p['qty']}  {p['mat']}  {e[0]:.0f} x {e[1]:.0f} x {e[2]:.0f} mm"+(f"  - {p['note']}" if p['note'] else ''))
    L+=['','READY-MADE PLATES',f'  plates/plate-1.3mf ... {len(plates)} plate(s) for a 220 x 220 mm bed hold every PLA part in the right quantity.',*(['  Print the soft parts separately in TPU (95A).'] if any(p['mat']=='TPU' for p in m.parts.values()) else []),'','SETTINGS','  0.2 mm layers, 4 walls, 25 % infill. Supports only where a note in the list asks for them.','  Axles and shafts: 100 % infill, or use M8 bolts / 8 mm rod.',*(['','YOU WILL ALSO NEED']+['  '+h for h in m.hw]+[''] if getattr(m,'hw',None) else []),'  Running holes are 0.6 mm over the axle. If one binds, clear it with an 8.5 mm drill.','','ASSEMBLY']+[f'  {i+1}. {s}' for i,s in enumerate(m.steps)]+['','step/ holds the same parts as editable CAD solids, and assembly.step the finished machine.','After Henry T. Brown, Five Hundred and Seven Mechanical Movements (1868). Model by @underdogbuilder.']
    with tempfile.TemporaryDirectory() as td, zipfile.ZipFile(f'{ROOT}/cad/{n:03d}.zip','w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        z.writestr('README.txt','\r\n'.join(L)); z.writestr('LICENSE.txt','') if False else None
        for k,p in m.parts.items():
            z.writestr(f"stl/{p['file']}.stl",ms[k].export(file_type='stl')); f=f'{td}/a.step'; p['solid'].label=p['name']; export_step(p['solid'],f); z.write(f,f"step/{p['file']}.step")
        for i,pl in enumerate(plates): z.writestr(f'plates/plate-{i+1}.3mf',threemf(pl['o']))
        P0={m.variants['id']:m.variants['value']} if m.variants else {}; j=kin(n,P0)['frames'][0]['j']; named={}; ch=[]
        for i in m.inst:
            M=world(i,j,named)
            if not shown(i,P0): continue
            loc=Location(BP(origin=tuple(M[:3,3]),x_dir=tuple(M[:3,0]),z_dir=tuple(M[:3,2]))); q=loc*m.parts[i['part']]['solid']; q.label=m.parts[i['part']]['name']; q.color=Color(*{'driver':(1,.55,.1),'driven':(.1,.45,.95),'steel':(.7,.72,.75)}.get(m.parts[i['part']]['role'],(.85,.85,.87))); ch.append(q)
        export_step(Compound(label=f'No. {n} {title}',children=ch),f'{td}/a.step'); z.write(f'{td}/a.step','assembly.step')
    out=dict(n=n,title=title,variants=m.variants,steps=m.steps,plates=len(plates),hw=getattr(m,'hw',[]),parts=[],inst=[])
    for k,p in m.parts.items():
        x=ms[k]; c=(x.bounds[0]+x.bounds[1])/2; q=np.round((x.vertices-c)*250).astype('<i2'); f=x.faces.astype('<u2' if len(x.vertices)<65536 else '<u4')
        out['parts'].append(dict(id=k,name=p['name'],role=p['role'],mat=p['mat'],note=p['note'],qty=p['qty'],hidden=p.get('hidden',False),show=p.get('show'),dims=[round(float(e),1) for e in x.extents],c=[round(float(v),4) for v in c],v=b64(q),f=b64(f),w=f.dtype.itemsize))
    r=lambda M:None if M is None else [round(float(v),5) for v in np.array(M).T.flatten()]
    for i in m.inst: out['inst'].append(dict(part=i['part'],M=r(i['M']),j=i['j'],sg=i['sg'],P=r(i['P']),parent=i['parent'],name=i['name'],tx=i['tx'],show=i['show'],**({'sl':i['sl']} if i.get('sl') else {})))
    open(f'{ROOT}/js/cad3/{n:03d}.js','w').write(f'(window.CAD3=window.CAD3||{{}})[{n}]='+json.dumps(out,separators=(',',':'))+';')
    print(n,title,'|',len(m.parts),'parts',sum(p['qty'] for p in m.parts.values()),'pieces',len(plates),'plates | zip',os.path.getsize(f'{ROOT}/cad/{n:03d}.zip')//1024,'KB js',os.path.getsize(f'{ROOT}/js/cad3/{n:03d}.js')//1024,'KB |','OK' if not rep else 'PROBLEMS: '+'; '.join(rep),flush=True)
if __name__=='__main__':
    ns=[]
    for a in sys.argv[1:]: p=a.split('-'); ns+=range(int(p[0]),int(p[-1])+1)
    for n in ns: run(n)
