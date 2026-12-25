"""Lays out the review canvas from the pictures. Usage: python3 canvas-boards.py <pictures folder> <heights file> <canvas folder>
One canvas page per language, one column per website page: desktop on top, tablet and phone below it.
Notes (the coloured cards) are written here only for a new canvas: on an existing one, keep what is there."""
import sys,json,os,shutil,datetime
pics,hf,root=sys.argv[1:4]; P=root+'/project'; os.makedirs(P+'/pictures',exist_ok=True)
N=[('index','Home'),('sobre','Sobre'),('centro','O centro'),('ajudar','Ajudar'),('dar','Dar um dia'),('parceiros','Parceiros'),('contacto','Contacto'),('404','404'),('privacidade','Privacidade'),('termos','Termos'),('cookies','Cookies')]
D={1440:'desktop',834:'tablet',390:'phone'}; H={}
for l in open(hf):
    _,p,w,h,*_r=l.split(); H[p,int(w)]=int(h)
T='''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0;background:#0b1220}}
a{{color:#0f2a36}}a:hover{{color:#0f2a36}}
</style>
</helmet>
<div style="width: 100%; max-width: {mw}px; margin: 0 auto">
<img src="pictures/{pic}" alt="{alt}" style="display: block; width: 100%; height: auto">
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
boards={};order=[];notes={};PITCH=1640
for lang,pre,pg in (('pt','','pt'),('en','en/','en')):
    top=max(H[pre+p,1440] for p,_ in N)+160
    for i,(p,name) in enumerate(N):
        x=i*PITCH
        for w,(bx,by) in {1440:(x,0),834:(x,top),390:(x+834+100,top)}.items():
            f='Main.dc.html' if (pre+p,w)==('index',1440) else f"{pg}-{'home' if p=='index' else p}-{D[w]}.dc.html"
            pic=(pre+p).replace('/','-')+f'-{w}.jpg'; h=H[pre+p,w]
            shutil.copy(f'{pics}/{pic}',f'{P}/pictures/{pic}')
            open(f'{P}/{f}','w').write(T.format(lang=lang,title=f'{name}, {D[w]}',alt=f'The {name} page on {D[w]}',mw=2880 if w==1440 else w,pic=pic,w=w,h=h))
            boards[f]={'x':bx,'y':by,'w':w,'h':h,'title':f'{name} · {D[w]}','page':pg,'expand':'fill'}; order.append(f)
        notes[f'{pg}-t-{p}']={'x':x,'y':-470,'text':name,'kind':'title1','size':260,'maxW':1440,'page':pg}
def card(i,p,text,fill):
    w=1100 if len(text)>20 else 460; lines=-(-len(text)*33//(w-90)); y=-600-(lines*84+80)
    notes[f'card-{p}']={'x':[n for n,_ in N].index(p)*PITCH,'y':y,'w':w,'text':text,'fill':fill,'size':64,'page':'pt'}
for p in ('index','centro','dar','ajudar','parceiros','contacto'): card(0,p,'Accepted','green')
card(0,'sobre','Question: give Cesaltina the same sunset frame as on Contacto? On desktop the photo ends in a straight line at the shoulder.','orange')
card(0,'404','Question: leave this page as it is? I would.','orange')
card(0,'privacidade','Question: leave this page as it is? I would only fix two links that run together in the list on tablet.','orange')
for p in ('termos','cookies'): card(0,p,'Question: leave this page as it is? I would.','orange')
notes['how']={'x':-1160,'y':0,'w':960,'size':64,'fill':'blue','page':'pt','text':'One column per page: desktop on top, tablet and phone below. Only the latest version is on this canvas. Orange cards are questions for you.'}
json.dump({'v':3,'createdOnFiles':{'v':1,'at':datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')},'title':'DI MI PA BÔS website','launch':{'view':'canvas','page':'pt'},'pages':[{'id':'pt','name':'Português'},{'id':'en','name':'English'}],'boards':boards,'order':order,'notes':notes,'designSystems':[]},open(P+'/canvas.json','w'),ensure_ascii=False,indent=1)
print(len(boards),'boards',len(notes),'notes')
