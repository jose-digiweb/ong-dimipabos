import re,subprocess,glob,os
from concurrent.futures import ThreadPoolExecutor
S='/Users/josefurtado/Projects/client/ong-dimipabos/.impeccable/'
J=[]; P=[os.path.basename(f)[:-5] for f in glob.glob(S+'mocks/site/*.html') if not os.path.basename(f).startswith('en')]
P=[p for p in P if os.path.getsize(S+f'mocks/site/{p}.html')>20000]
for p in P:
    s=open(S+f'mocks/site/{p}.html',encoding='utf8').read()
    s=''.join(x if x.startswith('data:') else re.sub(r'#0f2a36',lambda m:'#423235',x,flags=re.I).replace('#1c1505','#423235') for x in re.split(r'(data:[^")\s]+)',s))
    open(f'b-{p}.html','w',encoding='utf8').write(s); J.append(['bash',S+'tools/shot.sh',f'b-{p}.html','1440','7000',f'b-{p}.png','1'])
with ThreadPoolExecutor(4) as e: list(e.map(lambda c:subprocess.run(c,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL),J))
print(P)
