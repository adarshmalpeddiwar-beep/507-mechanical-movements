#!/bin/bash
# dev/tr.sh N phi1 step "expr of g"  -> trace
cd /home/claude/repo507; node -e "global.window={};global.document={documentElement:{}};global.Path2D=class{};eval(require('fs').readFileSync('js/mechanisms.js','utf8'));const m=window.MB.SIMS[$1],S={},G=m.G;let o='';let k=0;for(let i=0;i<=$2/.02;i++){const g=m.kin(i*.02,m.P,S),j=g.j;if(i*.02>=k*$3-1e-9){k++;const v=$4;o+=(typeof v==='number'?v.toFixed(3):v)+' ';}}console.log(o)"
