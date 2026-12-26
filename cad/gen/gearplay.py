"""How much can the driven wheel be turned before it touches the driver? Finds the backlash both ways at several positions: proves the teeth really engage"""
import sys,build as B,numpy as np,json,subprocess,os,manifold3d as mf
SET={61:('ga','pn','p'),62:('ga','pn','p'),64:('wa','wh','g'),66:('wa','wh','g'),74:('gc','ga','a'),87:('pq','we','e'),104:('wa','wh','g'),109:('g1','g2','b'),24:('pa','pb','b'),25:('ga','ga','gc'),26:('p','cw','c'),27:('ro','wh','w'),29:('disk','g','g'),30:('pa','pb','b'),31:('wa','wh','g'),33:('pa','pb','b'),34:('pn','ring','r'),35:('pn','ov','g'),36:('pn','wh','w'),37:('pn','cn','c'),38:('pa','pb','b'),39:('pl','fly','s'),40:('gu','gl','b'),41:('gu','gl','b'),42:('g','g','b'),43:('g','g','b'),44:('gu','gl','b'),48:('gp','gl','g'),49:('gc','g','l'),53:('gc','gs','a'),54:('pn','wh','w'),55:('pn','ring','r'),56:('cone','wh','b'),57:('pl','sun','s'),58:('ta','ba','c'),59:('ta','ba','c')}
RAD={61:12,62:12,64:20,66:20,74:18,87:30,104:24,109:30,24:35,25:24,26:36,27:40,29:20,30:35,31:30,33:31,34:48,35:33,36:53,37:25,38:30,39:18,40:24,41:24,42:21,43:24,44:24,48:32,49:24,53:36,54:60,55:48,56:44,57:24,58:34,59:32}
for n in map(int,sys.argv[1:]):
    m=B.MODELS[n](); a,b,j=SET[n]; M={k:mf.Manifold(mf.Mesh(np.asarray(x.vertices,np.float32),np.asarray(x.faces,np.uint32))) for k,x in ((k,B.mesh(m.parts[k]['solid'],m.parts[k].get('tol',(.04,.14)))) for k in {a,b,*(['wb'] if n in(31,64,66,104) else [])})}
    ph=getattr(m,'phis',None) or [.1,.5,.9,1.3,1.7,2.1,2.6,3.1,3.6,4.2,4.9,5.6]
    F=json.loads(subprocess.check_output(['node','kin.js',str(n),'{}',json.dumps([float(q) for q in ph]),'1']))['frames']; out=[]
    def pos(f,part,jn=None,skip=0): 
        nm={}; r=[]
        for i in m.inst:
            W=B.world(i,f,nm)
            if i['part']==part and (jn is None or i['j']==jn or part in('ro',)): r.append(M[part].transform(W[:3,:4]))
        return r
    for f in F:
        A=pos(f['j'],a,'a' if n in(25,42,43) else None)+(pos(f['j'],'wb') if n in(31,64,66,104) else []); lim=[]
        for s in (1,-1):
            for k in range(1,60):
                g=dict(f['j']); g[j]+=s*k*.03/RAD[n]*1.0; Bs=pos(g,b,j)
                if sum((x^y).volume() for x in A for y in Bs)>.05: break
            lim.append(k*.03)
        out.append(lim)
    o=np.array(out); print(n,'play mm: + %.2f..%.2f  - %.2f..%.2f'%(o[:,0].min(),o[:,0].max(),o[:,1].min(),o[:,1].max()),flush=True)
