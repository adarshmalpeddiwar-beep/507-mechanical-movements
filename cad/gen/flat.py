"""Builds a printable model straight from the flat description (FM) that also drives the drawing: see src/sims_dz06.js"""
from models_011 import *
from models_041 import rotz,ptr_s,slide
Y0=10 # front face of the back plate
def outl(q):
    k=q['k']
    if k=='c': return Pos(q['x'],q['y'])*Circle(q['r'])
    if k=='r': a,b,c,d=q['b']; r=min(q.get('r') or 0,(b-a)/2-.01,(d-c)/2-.01); return Pos((a+b)/2,(c+d)/2)*(RectangleRounded(b-a,d-c,r) if r>0 else Rectangle(b-a,d-c))
    if k=='h': return hull2([tuple(c) for c in q['p']])
    pts=[tuple(p) for p in q['p']]; o=[pts[0]]
    for p in pts[1:]:
        if hypot(p[0]-o[-1][0],p[1]-o[-1][1])>.004: o.append(p)
    if hypot(o[0][0]-o[-1][0],o[0][1]-o[-1][1])<.004: o.pop()
    return make_face(Polyline(*o,close=True))
def solid(pr):
    s=None
    for q in pr:
        a,b=q['z']; e=Pos(0,0,a)*extrude(outl(q),b-a)
        if q.get('neg'): s-=e
        elif not q.get('neg'): s=e if s is None else s+e
    return s
def order(pr): # raise first, then cut, keeping the order in which things were listed when a cut is followed by more material
    return pr
def flip(p,h): return Pos(0,0,h)*(Rot(180,0,0)*p)
def feet(s,q):
    f=sorted(q[k] for k in('f','f2') if q.get(k)); x=-400
    for a,b in f+[[400,401]]: s-=box(x,a,-1,18.6,-1,99); x=b
    return s
def flatmodel(n,extra=None,make={},post=None,xs=()):
    k=kin(n); F=k['FM']; G=k['G']; m=Model(n,F['title']); T=8; axs=[a for a in F.get('axles',[])]; pl=F.get('plate'); Fq=FRONT
    socks=[]
    if pl:
        s=extrude(hull2([tuple(c) for c in pl['h']]),T); s=soft(s,.8)
        for q in pl.get('cut',[]): s-=Pos(0,0,-1)*extrude(outl(q),T+2)
        for f in ('f','f2'):
            if pl.get(f): a,b=pl[f]; s+=box(a,b,2,20,0,T); socks.append(('y',a,b,Y0,T))
        s&=box(-400,400,2,400,-1,99); s=feet(s,pl)
        for a in axs:
            if a.get('b') and not a.get('nob'): s+=cyl(a.get('br',8),a['b']+T-.0,0,a['x'],a['z'])
        for q in pl.get('add',[]): a,b=q['z']; s+=Pos(0,0,a)*extrude(outl(q),b-a)
        for q in pl.get('cut2',[]): a,b=q['z']; s-=Pos(0,0,a)*extrude(outl(q),b-a)
        for g in F.get('guides',[]):
            for w in rails(g): s+=Pos(0,0,T-.1)*w
            for x,z in pegs(g): s-=cyl(2.15,g['t']+9,T+max(-3.5,g['t']-7),x,z)
        for a in axs:
            if a.get('run') or a.get('rev'): s-=cyl(HOLE/2,90,-1,a['x'],a['z'])
            elif not a.get('noax'): s-=cyl(8.3/2,90,-1,a['x'],a['z']); s-=Pos(a['x'],a['z'],0)*hexa(13.15,4.3)
        m.part('frame','Upright frame',s,note='print on its back; hexagon pockets hold the axle heads'); m.put('frame',Fq(0,Y0+T,0))
    for i,q in enumerate(F.get('front',[])): # front plates at depth d
        s=soft(extrude(hull2([tuple(c) for c in q['h']]),T),.8)
        for c in q.get('cut',[]): s-=Pos(0,0,-1)*extrude(outl(c),T+2)
        for f in ('f','f2'):
            if q.get(f): a,b=q[f]; s+=box(a,b,2,20,0,T); socks.append(('y',a,b,Y0-q['d']-T,T))
        s&=box(-400,400,2,400,-1,99); s=feet(s,q)
        for c in q.get('add',[]): a,b=c['z']; s+=Pos(0,0,a)*extrude(outl(c),b-a)
        for c in q.get('cut2',[]): a,b=c['z']; s-=Pos(0,0,a)*extrude(outl(c),b-a)
        for a in q.get('holes',[]): s-=cyl(a[2],90,-1,a[0],a[1])
        m.part(f'front{i}' if i else 'front',q.get('name','Front plate'),s,note='print on its back'); m.put(f'front{i}' if i else 'front',Fq(0,Y0-q['d'],0))
    x0,x1=F['base']; yb=F.get('yb',[-40,40]); m.part('base','Base',base(x0,x1,yb[0],yb[1],socks+list(xs),f'507 · No. {n}',peds=F.get('peds',[]),holes=[tuple(q) for q in F.get('bholes',[])],hexes=[tuple(q) for q in F.get('bhex',[])]),note='the frame presses into the slot'); m.put('base',I)
    for i,g in enumerate(F.get('guides',[])): # keeper bridges the rails, two or four pegs hold it
        w=g['w']/2+5; L=g['L']; kp=box(-w,w,-L/2,L/2,0,3) if g.get('v') else box(-L/2,L/2,-w,w,0,3); kp=soft(kp,.5); 
        for x,z in pegs(dict(g,x=0,z=0)): kp+=cham(cyl(2,3+min(6.4,g['t']+2.6),0,x,z),[],.1)
        id=f'kp{i}' if i else 'kp'; ky=(bool(g.get('v')),round(w,2),round(L,2),round(g['t'],2)); kk=m.__dict__.setdefault('_kp',{}); same=kk.get(ky)
        if not same: m.part(id,'Guide keeper'+(f' {len(kk)+1}' if kk else ''),kp,note='print pegs up; it holds the slide on the frame'); same=id; kk[ky]=id
        m.put(same,fr((-1,0,0),FZ,FY,(g['x'],Y0-g['t']-.3-3,g['z'])))
    std_small(m)
    if F.get('crank'): m.part('crank','Crank arm',crank_hex(F['crank']['L']) if F['crank']['L']!=34 else crank_hex(),'driver',note='socket fits over the hexagon'); m.part('grip','Crank grip',grip(),'small',note='spins on the crank peg')
    for q in F['parts']:
        s=make[q['mk']](F,q) if q.get('mk') in make else solid(q['pr']); h=max(p['z'][1] for p in q['pr'] if not p.get('neg')); cr=F.get('crank') and F['crank']['id']==q['id']
        if cr and not q.get('flip'): s=(s+hexa(15,6,h-.01))-cyl(HOLE/2,99,-1)
        if cr and q.get('flip'): s-=hexa(15.3,99,-1)
        for c in q.get('chamf',[]): pass
        M=Fq(q['at'][0],Y0-q['d'],q['at'][1]) if q.get('at') else Fq(0,Y0-q['d'],0); P=None
        if q.get('flip'): s=flip(s,h); P=np.array([[1,0,0,0],[0,-1,0,0],[0,0,-1,h],[0,0,0,1.]])
        if q.get('dbo'): s-=dbore(99,-1)
        if extra: s=extra(q['id'],s) or s
        id=q.get('same') or q['id']
        if not q.get('same'): m.part(q['id'],q['name'],s,q['role'],note=q.get('note',''),**({'tol':tuple(q['tol'])} if q.get('tol') else {}))
        kw=dict(part=id,M=np.array(M,float),j=q.get('j'),sg=q.get('sg',1),P=P,parent=None,name=None,tx=None,show=None)
        if q.get('sl'): kw['sl']=[(v if isinstance(v,str) else (v if i%4 else v)) for i,v in enumerate(slw(q['sl']))]
        m.inst.append(dict(kw))
        if cr and q.get('flip'): hz=q.get('hz',.2); m.part('hub','Hexagon hub',soft(hexa(15,h+6-hz),.4)-cyl(HOLE/2,99,-1),'driver',note='press it through the driver; the crank fits on its end'); m.inst.append(dict(kw,part='hub',P=fr(FX,FY,FZ,(0,0,hz))))
        if cr:
            for p,z,x in (('crank',h,0),('grip',h+6.3,F['crank']['L']),('cap',h+21.2,F['crank']['L'])): m.inst.append(dict(kw,part=p,P=rotz(F['crank'].get('turn') or 0)@fr(FX,FY,FZ,(x,0,z))))
        if q.get('grip'):
            gx,gy,gz=q['grip']; 'grip' in m.parts or m.part('grip','Crank grip',grip(),'small',note='spins on the pin'); m.inst.append(dict(kw,part='grip',P=fr(FX,FY,FZ,(gx,gy,gz)))); m.inst.append(dict(kw,part='cap',P=fr(FX,FY,FZ,(gx,gy,gz+14.9))))
        for c in q.get('caps',[]): m.inst.append(dict(kw,part='cap',P=fr(FX,FY,FZ,(c[0],c[1],c[2]))))
    by={}
    for a in axs:
        if a.get('noax'): continue
        if a.get('rev'): # bolt from the front: head at depth rev, collar behind the frame
            L=round(a['rev']+T+.3+7.7,1); k='ar%d'%round(L*10); k in m.parts or m.part(k,f'Bolt axle, {L:g} mm',axle(L),'steel',note=BOLT); m.put(k,fr(FX,-FZ,FY,(a['x'],Y0-a['rev'],a['z']))); m.put('cap',fr(FX,-FZ,FY,(a['x'],Y0+T+.2,a['z']))); continue
        cr=F.get('crank') and F['crank']['x']==a['x'] and F['crank']['z']==a['z']; L=round(T+a['top']+(6.3 if cr else .1)+7.7,1)
        if L not in by: by[L]=f'ax{len(by)}' if by else 'ax'; m.part(by[L],f'Axle, {L:g} mm',axle(L),'steel',note=BOLT)
        m.put(by[L],Fq(a['x'],Y0+T,a['z']))
        if not a.get('nocap'): m.put('cap',Fq(a['x'],Y0-a['top']-(6.3 if cr else .1),a['z']))
    m.pins=getattr(m,'pins',set())|{'sh'}|{q['id'] for q in F['parts'] if q.get('caps') or q.get('grip')}
    if post: post(m,F)
    if F.get('lay'): # an instrument that lies on a table: turn everything down by a quarter
        R=np.array([[1,0,0,0],[0,0,1,-F['lay']['z']],[0,-1,0,Y0+4.6],[0,0,0,1.]]); m.inst=[i for i in m.inst if i['part']!='base']; m.parts.pop('base',None)
        for i in m.inst:
            if i.get('parent'): continue
            i['M']=R@i['M']; s=i.get('sl')
            if s: i['sl']=[x for k in range(0,len(s),4) for x in (s[k],s[k+1],s[k+3],-s[k+2] if s[k+2] else 0)]
    m.steps=F['steps']; m.hw=F.get('hw',[]); m.phis=F.get('phis') or [0,.4,.9,1.4,1.9,2.4,2.9,3.4,3.9,4.4,4.9,5.4,5.9,6.4]; return m
def slw(s): return [x for i in range(0,len(s),4) for x in (s[i],s[i+1],-s[i+2] if s[i+2] else 0,s[i+3])]
def rails(g):
    w=g['w']/2+.3; L=g['L']/2; t=g['t']+.4
    fl=[(-w-.1,w+.1)] if g.get('z0') else []
    b=[(-w-4.7,-w),(w,w+4.7)]; return [Pos(g['x'],g['z'],0)*(box(a,c,-L,L,0,h) if g.get('v') else box(-L,L,a,c,0,h)) for q,h in((b,t),(fl,g.get('z0',0))) for a,c in q]
def pegs(g):
    w=g['w']/2+2.65; L=g['L']/2-4; q=[(s*w,t*L) for s in (1,-1) for t in ((1,-1))]; return [(g['x']+(a if g.get('v') else b),g['z']+(b if g.get('v') else a)) for a,b in q]
