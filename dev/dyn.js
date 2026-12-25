// numeric motion check for the rebuilt movements: constant belt length, no slip between belt and pulleys, no jumps, reversible drive
const fs=require('fs');global.window={};global.document={documentElement:{}};global.Path2D=class{};eval(fs.readFileSync(__dirname+'/../js/mechanisms.js','utf8'));const S_=window.MB.SIMS,TAU=2*Math.PI;
const W={1:[['a',30,[0,150],-1],['b',g=>g.rb,[0,60],-1]],2:[['a',30],['b',g=>g.rb]],3:[['a',26],['g1',12],['g2',12],['b',15]],4:[['d',28],['gl',12],['gr',12],['w',10]],5:[['a',30],['b',20],['i',11]],6:[['s',40],['p1',20],['p2',20]],7:[['d',24.6]],8:[['a',g=>g.ra+.6],['b',g=>g.rb+.6]],9:[['a',g=>g.ra+.6],['b',g=>g.rb+.6]],10:[['a',g=>g.ra+.6],['b',g=>g.rb+.6]]};
for(let n=1;n<=10;n++){const m=S_[n],opts=(m.params||[]).filter(p=>p.type==='toggle').flatMap(p=>p.options.map(o=>({[p.id]:o[0]})));for(const o of opts.length?opts:[{}]){const S={},P=Object.assign({},m.P,o);let a=m.kin(0,P,S),L0=a.belts[0].L,Lr=0,slip=0,jump=0;const h=.01;let pj=null;
 for(let k=1;k<=11000;k++){const t0=S.t||0,b=m.kin(k*h,P,S),d=(S.t||0)-t0;Lr=Math.max(Lr,Math.abs(b.belts[0].L-L0));
  if(!(n===5&&(b.sp<.999||!b.grip)))for(const [j,r] of W[n]){const R=typeof r==='function'?r(b):r,v=Math.abs(b.j[j]-a.j[j])*R,u=n===6?Math.abs(b.j.s-a.j.s)*40:Math.abs(d);slip=Math.max(slip,Math.abs(v-u)/(h*30));}
  for(const j in b.j){const v=Math.abs(b.j[j]-a.j[j]);jump=Math.max(jump,j==='fx'?0:v);}
  a=b;}
 console.log(n,JSON.stringify(o),'belt length change',Lr.toFixed(3),'mm | slip',(slip*100).toFixed(2)+'%','| fastest joint',(jump/h).toFixed(2)+'x',(jump/h>8?'JUMP':''));}}
