from models_241 import *
def pul(F,q): # rim turned from its outline, then hub, holes and bore from the flat description
    G=kin(F['n'] if isinstance(F,dict) and 'n' in F else q['_n'])['G'] if False else CUR['G']; R=q['R']; w=G['w']; s=rev([(0,0)]+[(R+a,z) for a,z in G['prof']]+[(0,w)])
    if G.get('notch'):
        N=round(G['notch']*R/38); lo=min(a for a,z in G['prof'])
        for sd in(1,-1):
            for k in range(N): s=s-Rot(0,0,360*(k+(.5 if sd<0 else 0))/N)*Pos(R+lo+3.4,0,w/2+sd*3.6)*Rot(0,sd*-41,0)*box(-3.4,3.4,-.6,.6,-.9,.9)
    for p in q['pr']:
        if p['k']=='c' and p['x']==0 and p['y']==0 and p['r']>R-2 and not p.get('neg'): continue
        t=solid([dict(p,neg=False)]); s=s-t if p.get('neg') else s+t
    return s
CUR={}
def mpul(n):
    def f(): CUR['G']=kin(n)['G']; return flatmodel(n,make={'pul':pul})
    return f
fl(251,252,253,254)
MODELS.update({n:mpul(n) for n in(255,256,257,258,259)})
def m260():
    G=kin(260)['G']; mo,ZF,ZD,ZB,ZE,p,ro,rf,za,zc,xE=[G[q] for q in('m','F','D','B','E','p','ro','rf','za','zc','xE')]; m=Model(260,'Differential screw with two pinions'); std_small(m); x0=-16; L=72
    m.part('base','Base',base(-80,94,-46,44,[('x',-16,16,-64,T),('x',-16,16,46,T)],'507 · No. 260')); m.put('base',I)
    o=hull2([(0,za,12),(0,zc,13),(-10,8,6),(10,8,6)]); o2=hull2([(0,za,12),(0,zc,18),(-10,8,6),(10,8,6)]); m.part('pl','Left bearing plate',plate(o,T,[(0,za,HOLE),(0,zc,HOLE)],tongue=(-16,16))); m.put('pl',RIGHT(-64,0,0)); m.part('pr','Right bearing plate',plate(o2,T,[(0,za,HOLE),(0,zc,2*13.35)],tongue=(-16,16)),note='the large hole carries the hub of the nut wheel'); m.put('pr',RIGHT(46,0,0))
    g=lambda Z,w,sh=0:Rot(0,0,sh)*extrude(poly(teeth(Z,mo,.24)),w)
    m.part('gf','Long pinion F, 14 teeth',g(ZF,64,180/ZF)-bore('d',80),'driver',note='glued on the driving shaft'); m.put('gf',RIGHT(-52,0,za),'a'); m.part('gb','Pinion B, 20 teeth',g(ZB,9,180/ZB)-bore('d',30),'driver',note='glued on the driving shaft'); m.put('gb',RIGHT(xE-.5,0,za),'a'); m.part('sa','Driving shaft',shaft(64+54+15.8+14.2),'steel',note=ROD); m.put('sa',RIGHT(-71.4,0,za),'a',P=SHAFT_P); m.put('cap',LEFT(-64.2,0,za),'a',-1); m.put('cap',RIGHT(54.3,0,za),'a'); crk(m,lambda q:RIGHT(61.6+q,0,za),'a',22,1)
    S=['x',1,0,0]; m.part('gd','Wheel D, 42 teeth',g(ZD,8)+cyl(11,8.0)-bore('d',30),'driven',note='glued on the screw shaft, close to the screw'); addp(m,'gd',RIGHT(-6,0,zc),'d',1,None,S); m.part('sc','Screw C',sleeve(ro,rf,p,L),'driven',note='printed upright; glued on the shaft',tol=TOL); addp(m,'sc',RIGHT(2,0,zc),'d',1,None,S); m.part('ss','Screw shaft',shaft(64+2+L),'steel',note=ROD); addp(m,'ss',RIGHT(-64,0,zc),'d',1,SHAFT_P,S)
    ph=xE-(x0+2); nt=g(ZE,8)+cyl(16,11.8)+cyl(13,T+4+4+4.6)-Pos(0,0,-ph)*threadsolid(ro,rf,p,40,1,.33,ph-6); m.part('ge','Nut wheel E, 36 teeth',nt,'link',note='its long hub turns in the right-hand plate',tol=TOL); m.put('ge',RIGHT(xE,0,zc),'e'); m.part('rg','Ring for the nut',cyl(17,4)-cyl(13.08,9,-2),'small',note='glued on the hub outside the plate'); m.put('rg',RIGHT(54.3,0,zc),'e')
    m.steps=['Press the right-hand plate into the base with the hub of the nut wheel in its large hole and glue the ring on outside.','Glue screw and wheel D on the screw shaft and turn the screw into the nut from the left until its end stands out on the right.','Slide the left-hand plate on the shaft and press it into the base.','Pass the driving shaft through both plates, glue the two pinions on it in gear with their wheels, and add collar and crank.','Turn the crank: both wheels turn the same way, one a little faster, and the screw creeps along.']; m.phis=[0,1,2,4,8,12,18,24,30,34]; return m
MODELS.update({260:m260})
