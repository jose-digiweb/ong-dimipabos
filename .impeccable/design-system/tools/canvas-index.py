#!/usr/bin/env python3
"""Puts the page "Design system" into a fresh copy of the canvas index. Usage: python3 canvas-index.py <project/canvas.json just read from the canvas> <out file>
Touches only the page `system`, its boards (system-*) and its notes (system-*). Everything else comes out as it went in."""
import json,re,sys,glob,os,copy
A,O=sys.argv[1:3]; raw=open(A,encoding='utf8').read(); d=json.loads(raw); was=copy.deepcopy(d)
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../canvas/project')
XY={n:((i%2)*2400,y) for i,(n,y) in enumerate(((1,0),(2,0),(3,1500),(5,1500),(4,3100),(10,3100),(6,5750),(7,5750),(8,8200),(9,8200)))}
for k in[k for k in d['boards']if k.startswith('system-')]: del d['boards'][k]
for k in[k for k in d['notes']if k.startswith('system-')]: del d['notes'][k]
d['order']=[k for k in d['order']if not k.startswith('system-')]; d['noteOrder']=[k for k in d['noteOrder']if not k.startswith('system-')]
if not any(p['id']=='system' for p in d['pages']): d['pages'].append({'id':'system','name':'Design system'})
for f in sorted(glob.glob(P+'/system-*.dc.html')):
    n=os.path.basename(f); s=open(f,encoding='utf8').read(); w,h=map(int,re.search(r'"width":(\d+),"height":(\d+)',s).groups()); x,y=XY[int(re.search(r'\d+',n)[0])]
    d['boards'][n]={'h':h,'page':'system','title':re.search('<title>(.*?)</title>',s)[1],'w':w,'x':x,'y':y}; d['order'].append(n)
N={'system-t':{'kind':'title1','maxW':5000,'page':'system','size':260,'text':'Design system','x':0,'y':-680},
'system-q':{'fill':'green','page':'system','size':64,'text':'Accepted on 25 December, all ten boards. The 22 pages follow this system. The rules for the build are in DESIGN.md.','w':960,'x':-1160,'y':0},
'system-how':{'fill':'blue','page':'system','size':64,'text':'The palette is on the page “Colours”. Buttons, days and fields in every state are on the page “States”.','w':960,'x':-1160,'y':5750}}
for k,v in N.items(): d['notes'][k]=v; d['noteOrder'].append(k)
mine=lambda k:k.startswith('system')
for g in('boards','notes'): assert {k:v for k,v in d[g].items()if not mine(k)}=={k:v for k,v in was[g].items()if not mine(k)}
assert [p for p in d['pages']if p['id']!='system']==[p for p in was['pages']if p['id']!='system'] and {k:v for k,v in d.items()if k not in('boards','notes','order','noteOrder','pages')}=={k:v for k,v in was.items()if k not in('boards','notes','order','noteOrder','pages')}
ind=2 if '\n  "' in raw else None; open(O,'w',encoding='utf8').write(json.dumps(d,ensure_ascii=False,indent=ind)+('\n' if raw.endswith('\n') else '')); print(len(was['boards']),'→',len(d['boards']),'boards;',len(was['notes']),'→',len(d['notes']),'notes; pages',[p['name'] for p in d['pages']])
