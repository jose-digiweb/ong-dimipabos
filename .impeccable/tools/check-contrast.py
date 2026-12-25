#!/usr/bin/env python3
"""Measures every piece of text on the drawn pages against the real pixels behind it.
Usage: python3 .impeccable/tools/check-contrast.py [page ...]    page: index, en/index, contacto#erros ... (none = all 22, plus the error and thank-you states)
Prints text under 4.5:1, or under 3:1 when it is large (24 px, or 18.66 px bold). Takes about a minute for everything."""
import subprocess,sys,os,tempfile,json,re,html,glob
from concurrent.futures import ThreadPoolExecutor
T=os.path.dirname(os.path.abspath(__file__)); M=os.path.join(T,'../mocks/site/'); C='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
W=tempfile.mkdtemp(); names='index sobre centro ajudar dar parceiros contacto 404 privacidade termos cookies'.split()
P=sys.argv[1:] or [l+n+h for l in('','en/') for n in names for h in(('','#erros','#fim') if n in('dar','parceiros','contacto') else ('',))]
HIDE='<style>*{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important;text-decoration-color:transparent!important;caret-color:transparent!important}h1{background:none!important}</style>'
PROBE='''<script>addEventListener('load',()=>setTimeout(()=>{const o=[],w=document.createTreeWalker(document.body,4);let n;while(n=w.nextNode()){const t=n.data.trim(),e=n.parentElement;if(!t||!e||e.closest('script,style,svg,[aria-hidden=true],pre'))continue;const c=getComputedStyle(e);if(c.webkitBackgroundClip=='text'||c.visibility=='hidden'||!e.checkVisibility({opacityProperty:true}))continue;let op=1;for(let a=e;a;a=a.parentElement)op*=+getComputedStyle(a).opacity;const r=document.createRange();r.selectNodeContents(n);for(const b of r.getClientRects())if(b.width>3&&b.height>3)o.push([t.slice(0,44),c.color,parseFloat(c.fontSize),+c.fontWeight,op,b.x,b.y,b.width,b.height,(e.closest('section,header,footer,form,nav')||e).className||e.closest('section,header,footer,form,nav')?.tagName||''])}
const p=document.createElement('pre');p.id=[...document.fonts].some(f=>f.status=='loaded')?'probe':'late';p.textContent='PROBE'+JSON.stringify([document.documentElement.scrollHeight,o])+'END';document.body.append(p)},700))</script>'''
def chrome(a,t=60):
    try: return subprocess.run([C,'--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files','--disable-web-security','--force-device-scale-factor=1',*a],capture_output=True,text=True,timeout=t).stdout
    except subprocess.TimeoutExpired: return ''
lin=lambda v:(v/255)/12.92 if v/255<=.04045 else ((v/255+.055)/1.055)**2.4
lum=lambda r,g,b:.2126*lin(r)+.7152*lin(g)+.0722*lin(b)
def view(job):
    p,w=job; f,_,h=p.partition('#'); h='#'+h if h else ''; k=re.sub(r'\W','-',p)+f'-{w}'; s=open(M+f+'.html').read()
    d=os.path.join(W,'en' if f.startswith('en/') else ''); os.makedirs(d,exist_ok=True)
    for x,e in(('t',PROBE),('b',HIDE)): open(f'{d}/{x}-{k}.html','w').write(s+e)
    F=lambda x,H:f"<!doctype html><style>body{{margin:0}}iframe{{border:0;display:block;width:{w}px;height:{H}px}}</style><iframe src='file://{d}/{x}-{k}.html{h}'></iframe>"
    open(f'{W}/m-{k}.html','w').write(F('t',7200)+"<script>setInterval(()=>{const q=frames[0].document.getElementById('probe');if(q&&!document.querySelector('pre'))document.body.append(q.cloneNode(true))},100)</script>")
    for _ in range(4): # again when the typeface came too late
        m=re.search(r'PROBE(.*)END',chrome([f'--user-data-dir={W}/u{k}',f'--window-size=1500,7200','--virtual-time-budget=4000','--dump-dom',f'file://{W}/m-{k}.html']),re.S)
        if m: break
    if not m: return p,w,None
    H,T_=json.loads(html.unescape(m[1])); H=7200; open(f'{W}/s-{k}.html','w').write(F('b',H)); V=max(w,500)
    chrome([f'--user-data-dir={W}/u{k}',f'--window-size={V},{H}','--virtual-time-budget=5000',f'--screenshot={W}/{k}.png',f'file://{W}/s-{k}.html'])
    if not os.path.exists(f'{W}/{k}.png'): return p,w,None
    px=subprocess.run(['magick',f'{W}/{k}.png','-depth','8','rgb:-'],capture_output=True).stdout; os.remove(f'{W}/{k}.png'); bad={}
    for t,c,fs,fw,op,x,y,bw,bh,sec in T_:
        n=[float(v) for v in re.findall(r'[\d.]+',c)]; a=(n[3] if len(n)>3 else 1)*op; worst=99
        if a<.05: continue
        L=[]
        for i in range(12):
            for j in range(5):
                X,Y=int(x+bw*(i+.5)/12),int(y+bh*(.2+.6*j/4))
                if 0<=X<w and 0<=Y<H:
                    o=(Y*V+X)*3; b=px[o:o+3]
                    if len(b)<3: continue
                    q=lum(*b); z=lum(*[n[u]*a+b[u]*(1-a) for u in range(3)]); L.append(((max(q,z)+.05)/(min(q,z)+.05),'#%02x%02x%02x'%tuple(b)))
        if not L: continue
        L.sort(); r,bg=L[len(L)//12]; big=fs>=24 or(fs>=18.66 and fw>=700)
        if r<(3 if big else 4.5):
            key=(sec,c,round(fs,1),t); 
            if key not in bad or r<bad[key][0]: bad[key]=(r,bg)
    return p,w,(len(T_),bad)
if __name__=='__main__':
    J=[(p,w) for p in P for w in(1440,834,390)]; n=t=0
    with ThreadPoolExecutor(8) as e:
        for p,w,r in e.map(view,J):
            if r is None: print('NOT MEASURED',p,w); continue
            n+=1; t+=r[0]
            for (sec,c,fs,tx),(v,bg) in sorted(r[1].items(),key=lambda z:z[1][0]): print(f'{p} {w} | {v:.1f} | {fs}px {c} on {bg} | {sec} | {tx}')
    print(f'{n} of {len(J)} views, {t} pieces of text measured'); subprocess.run(['rm','-rf',W])
