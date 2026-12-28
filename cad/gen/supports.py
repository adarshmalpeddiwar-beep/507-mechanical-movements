"""python3 supports.py overhang-output.txt : marks parts with free-hanging areas 8 mm or wider in README and viewer; build.py reads supports.json for later builds"""
import re,json,sys,os,zipfile,shutil
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'); J=R+'/cad/gen/supports.json'; S=json.load(open(J)) if os.path.exists(J) else {}
SUP='print with supports'
for l in open(sys.argv[1]):
    m=re.match(r'(\d+) ([\w-]+) (\[.*\])',l)
    if m and any(float(w)>=8 for w in re.findall(r'\([\d.]+, [\d.]+, ([\d.]+), \d',m[3])): S.setdefault(m[1],[]); m[2] in S[m[1]] or S[m[1]].append(m[2])
json.dump(S,open(J,'w'),indent=0,sort_keys=True)
for n,ps in S.items():
    n=int(n); f=f'{R}/cad/{n:03d}.zip'; z=zipfile.ZipFile(f); d={i:z.read(i) for i in z.namelist()}; z.close(); t=d['README.txt'].decode().split('\r\n'); hit=0
    for i,l in enumerate(t):
        for p in ps:
            if re.match(rf'  {n:03d}-{re.escape(p)}  x',l) and 'support' not in l: t[i]=l+('; ' if '  - ' in l else '  - ')+SUP; hit+=1
    t=[l.replace('25 % infill, no supports.','25 % infill. Supports only where a note in the list asks for them.') for l in t]; d['README.txt']='\r\n'.join(t).encode()
    with zipfile.ZipFile(f+'.t','w',zipfile.ZIP_DEFLATED,compresslevel=9) as o:
        for k,v in d.items(): o.writestr(k,v)
    shutil.move(f+'.t',f); g=f'{R}/js/cad3/{n:03d}.js'; s=open(g).read(); a=s.index('{"n"') if '{"n"' in s else s.index('{',s.index('=')); o,e=json.JSONDecoder().raw_decode(s[a:]); slug=lambda q:''.join(c if c.isalnum() else '-' for c in q.lower()).strip('-').replace('---','-').replace('--','-'); q=0
    for p in o['parts']:
        if slug(p['name']) in ps and 'support' not in (p['note'] or ''): p['note']=(p['note']+'; ' if p['note'] else '')+SUP; q+=1
    open(g,'w').write(s[:a]+json.dumps(o,separators=(',',':'),ensure_ascii=False)+s[a+e:]); print(n,ps,hit,q)
