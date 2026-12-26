// loads the site's simulation code and prints geometry, belt lengths and sampled joint angles for the CAD generator
const fs=require('fs');global.window={};global.document={documentElement:{}};global.Path2D=class{};
eval(fs.readFileSync(__dirname+'/../../js/mechanisms.js','utf8'));
const [n,ps,phis]=[+process.argv[2],JSON.parse(process.argv[3]||'{}'),JSON.parse(process.argv[4]||'[0]')];
const m=window.MB.SIMS[n],S={},P=Object.assign({},m.P,ps),out={G:{},frames:[]};for(const k in m.G)out.G[k]=m.G[k];
let last=0;for(const f of phis){for(let q=last;q<f;q+=.03)m.kin(q,P,S);last=f;const g=m.kin(f,P,S);out.frames.push({j:g.j,y:g.y,tail:g.tail,L:g.belts.map(b=>b.L),belts:process.argv[5]?g.belts.map(b=>({id:b.id,pts:b.pts,w:b.w,flat:!!b.flat,closed:b.closed,kind:b.kind,r:b.r})):undefined});}
if(m.rad&&Array.isArray(m.rad(0))){out.prof=[];for(let i=0;i<=20;i++){const x=-40+4*i;out.prof.push([x,...m.rad(x)]);}}
if(m.FM)out.FM=m.FM;
console.log(JSON.stringify(out));
