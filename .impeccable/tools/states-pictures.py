"""Pictures of the form states, the open menu and the thank-you pages, for the canvas page "States".
Usage, from the project root: python3 .impeccable/tools/states-pictures.py <folder>   (writes <name>-<width>.jpg and sizes.json)"""
import subprocess,tempfile,re,os,json,sys
from concurrent.futures import ThreadPoolExecutor
O=os.path.abspath(sys.argv[1]); T=O+'/t'; os.makedirs(T,exist_ok=True)
C='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'; R='.impeccable/mocks/site/'
CH='''<script>addEventListener('load',()=>setTimeout(()=>{const L=document.querySelectorAll('#g input');[4,5,11].forEach(i=>{L[i].checked=true;L[i].dispatchEvent(new Event('change',{bubbles:true}))});document.querySelector('[name=a]').checked=true;document.getElementById('nome').value='Nome Apelido';document.getElementById('email').value='nome@exemplo.pt';document.getElementById('tel').value='+245 955 000 000';document.getElementById('ok').checked=true},80))</script>'''
MN='''<script>addEventListener('load',()=>setTimeout(()=>{document.getElementById('mn').showModal();document.activeElement.blur()},80))</script>'''
# name, page, hash, extra script, widths, crop: form | tail | top | all
J=[('menu','index','',MN,[390],'win'),('dias','dar','',CH,[390,1440],'form'),('erros','dar','#erros','',[390,1440],'form'),('verificacao','dar','#spam','',[390,1440],'form'),('enviar','dar','#enviar','',[390,1440],'form'),('falhou','dar','#falhou','',[390,1440],'form'),('semjs','dar','#semjs','',[390,1440],'form'),
('fim-dar','dar','#fim','',[390,1440],'top'),('fim-contacto','contacto','#fim','',[390,1440],'top'),('fim-parceiros','parceiros','#fim','',[390,1440],'top'),('erros-contacto','contacto','#erros','',[390],'form'),('erros-parceiros','parceiros','#erros','',[390],'form')]
V=[]
for n,p,h,x,ws,c in J:
    open(f'{T}/{n}.html','w',encoding='utf8').write(open(R+p+'.html',encoding='utf8').read()+'<style>*,*::before,*::after{transition:none!important}'+('*{animation-delay:-.75s!important;animation-play-state:paused!important}' if n=='enviar' else '')+'</style>'+x)
    for w in ws: V.append((n,h,w,c))
def chrome(a,t=70): return subprocess.run([C,'--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files','--disable-web-security',*a],capture_output=True,text=True,timeout=t).stdout
m='<!doctype html><body>'+''.join(f"<iframe id='f{i}' src='file://{T}/{n}.html{h}' style='width:{w}px;height:{844 if w<500 else 900}px;border:0'></iframe>" for i,(n,h,w,c) in enumerate(V))
m+="<script>onload=()=>setTimeout(()=>{const o=[];for(let i=0;i<"+str(len(V))+";i++){const W=document.getElementById('f'+i).contentWindow,d=W.document,y=W.scrollY,f=d.forms[0],h=d.querySelector('.hero'),r=e=>{if(!e)return[0,0];const b=e.getBoundingClientRect();return[Math.round(b.top+y),Math.round(b.bottom+y)]};o.push([d.documentElement.scrollHeight,...r(f),...r(h),[...d.fonts].some(x=>x.status=='loaded')?1:0])}const q=document.createElement('pre');q.id='o';q.textContent=JSON.stringify(o);document.body.append(q)},3000)</script>"
open(T+'/m.html','w').write(m); r=chrome([f'--user-data-dir={tempfile.mkdtemp()}','--window-size=1500,900','--virtual-time-budget=9000','--dump-dom','file://'+T+'/m.html']); M=json.loads(re.search(r'<pre id="o">(.*?)</pre>',r,re.S)[1])
def shot(a):
    (n,h,w,c),(H,ft,fb,ht,hb,_)=a; H=max(844,H) if c!='win' else 844; f=f'{O}/{n}-{w}'
    y0,y1={'win':(0,844),'form':(ft-18,fb+44),'top':(0,hb+30 if hb else 900)}[c]; y0=max(0,y0)
    subprocess.run(['bash','.impeccable/tools/shot.sh',f'{T}/{n}.html{h}',str(w),str(H),f+'.png','2'],capture_output=True,timeout=90)
    subprocess.run(['magick',f+'.png','-crop',f'{w*2}x{(y1-y0)*2}+0+{y0*2}','+repage','-sampling-factor','4:4:4','-quality','88',f+'.jpg']); os.remove(f+'.png'); return n,w,y1-y0
assert all(x[-1] for x in M),'the typeface came too late, run again'
with ThreadPoolExecutor(6) as ex: L=list(ex.map(shot,zip(V,M)))
json.dump(L,open(O+'/sizes.json','w')); print(L)
