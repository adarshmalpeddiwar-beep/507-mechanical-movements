from models_291 import *
import copy
def clone(n,src,title,label):
    m=MODELS[src](); m.n=n; m.title=title; return m
def m301():
    m=MODELS[300](); m.n=301; m.title='Two escape-wheels with one pallet, side view'; m.parts['base']['solid']=base(-68,84,-44,56,[('x',-13,13,-56,T),('x',-13,13,46,T),('y',-34,34,28,T)],'507 · No. 301'); return m
def m302():
    G=kin(302)['G']; zw=G['zw']; m=MODELS[234](); m.n=302; m.title='Balance-wheel escapement'; m.parts['base']['solid']=post_base(-78,96,-48,48,zw-.3,[('x',-13,13,58,T),('x',-13,13,-66,T)],'507 · No. 302')
    a=degrees(G['bar']); br=Rot(0,0,a)*(extrude(hull2([(-46,0,6),(0,0,8)])+hull2([(46,0,6),(0,0,8)]),7)+cyl(10,16,0,-46,0)+cyl(10,16,0,46,0))-bore('d',7); p=m.parts['br']; p['solid']=br; p['name']='Balance C'; p['note']='two heavy ends on one bar, glued on the end of the verge'
    m.steps=[s.replace('balance bar','balance').replace('the bar swings','the balance swings') for s in m.steps]; return m
fl(303,304,305,306,307,308,309,310)
MODELS.update({301:m301,302:m302})
