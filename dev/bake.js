// node dev/bake.js : contact tables that are slow to work out in the page (rerun after changing G of these movements)
const fs=require('fs');fs.writeFileSync(__dirname+'/../src/sims_dy_tables.js','const BAKED={};\n');require('child_process').execSync('python3 src/build.py',{cwd:__dirname+'/..'});
global.window={};global.document={documentElement:{}};global.Path2D=class{};eval(fs.readFileSync(__dirname+'/../js/mechanisms.js','utf8'));
const o={};for(const n of [114,123,128])o[n]=Array.from(window.MB.SIMS[n].G.T).filter((_,i)=>i%2===0).map(v=>+v.toFixed(3));
fs.writeFileSync(__dirname+'/../src/sims_dy_tables.js','/* made by dev/bake.js */\nconst BAKED='+JSON.stringify(o)+';\n');
