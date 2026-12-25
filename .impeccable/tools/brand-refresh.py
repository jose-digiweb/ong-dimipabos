"""Renews the pictures on the brand page and builds the page (tools/brand-page/make.py). The client PDF is not part of it at the moment, see the end.
Usage: python3 .impeccable/tools/brand-refresh.py   (about 30 seconds)
Run it after the logo or the look of the website's home page or the Facebook cover changes, then look at the page and renew its boards on the canvas."""
import re,subprocess as sp,base64,tempfile,os
from concurrent.futures import ThreadPoolExecutor as T
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); B=R+'/brand'; F=B+'/cliente/fonte'; W=tempfile.mkdtemp()
rd=lambda p:open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
def shot(src,w,h,out,r=1): sp.run(['bash',R+'/tools/shot.sh',src,str(w),str(h),out,str(r)],check=True,capture_output=True)
def magick(*a): sp.run(['magick',*map(str,a)],check=True)

# 1. The logo, once per file as a symbol. Its colours can be changed from outside for the "don't" examples.
def symbol(i,name):
    s=rd(f'{B}/logo/{name}.svg'); vb=re.search(r'viewBox="([^"]+)"',s)[1]; s=re.sub(r'^<svg[^>]*>|<title>.*?</title>|</svg>\s*$','',s.strip())
    if i in('lr','ls'):
        for hexa,v in(('#ffffff','w'),('#423235','b'),('#da2e1b','r')): s=re.sub(rf'<path fill="{hexa}"',f'<path style="fill:var(--{v},{hexa})"',s)
        s=s.replace('stroke="#d5cfcd"','style="stroke:var(--rim,#d5cfcd)"')
    return f'<symbol id="{i}" viewBox="{vb}">{s}</symbol>'
SY=dict(lr='logo-redondo',lp='logo-redondo-pequeno',l1='logo-redondo-1cor',ls='simbolo',l2='simbolo-1cor')
def symbols(html,ids): return re.sub(r'<!--logo-->.*?<!--/logo-->',lambda m:'<!--logo--><svg width="0" height="0" style="position:absolute" aria-hidden="true">'+''.join(symbol(i,SY[i]) for i in ids)+'</svg><!--/logo-->',html,count=1,flags=re.S)

# 2. The car: the organisation's own photo, with the logo over the sticker that is on the door today, toned like that sticker.
magick(R+'/../public/images/gallery/27.jpeg','-crop','640x500+250+330','+repage','-filter','Lanczos','-resize','1280x1000',W+'/door.png')
lg=re.sub(r'<circle[^>]*>','',rd(B+'/logo/logo-redondo.svg')).replace('viewBox="0 0 1200 1200"','viewBox="3 3 1194 1194" preserveAspectRatio="none"')
wr(W+'/car.html','<!doctype html><style>body{margin:0;width:1280px;height:1000px;position:relative;overflow:hidden;background:url(door.png)}.d{position:absolute;left:465.5px;top:343px;width:358px;height:353px;border-radius:50%;background:linear-gradient(172deg,#eff0f3,#e6e6e6 55%,#dedbd6);isolation:isolate;overflow:hidden;filter:blur(.7px);box-shadow:0 0 1.5px #0006}.d svg{position:absolute;inset:0;width:100%;height:100%;mix-blend-mode:multiply;opacity:.94}</style><div class=d>'+lg+'</div>')

# 3. The brand page: the car, the website on a phone and the Facebook cover as pictures, then the page itself and the ZIP.
S=R+'/mocks/site/'; I=B+'/imagens/'
with T(2) as x: list(x.map(lambda a:shot(*a),[(W+'/car.html',1280,1000,W+'/car.png'),(S+'index.html',390,844,W+'/fone.png',2)]))
magick(W+'/car.png','-sampling-factor','4:4:4','-quality',88,I+'carro.jpg'); magick(W+'/fone.png','-strip','-quality',88,I+'site-telemovel.jpg'); magick(B+'/social/capa-facebook.png','-resize','1100x','-strip','-quality',88,I+'capa.jpg')
sp.run(['python3',R+'/tools/brand-page/make.py'],check=True)
raise SystemExit('Brand page renewed. The PDF still has the look of 2026-12-24: the lines below were written for the old page and need rewriting first.')

# 5. The PDF.
for n in('car','site','tel'): magick(f'{W}/{n}.png','-sampling-factor','4:4:4','-quality',88,F+'/cli/'+dict(car='carro',site='site',tel='tel')[n]+'.jpg')
magick(F+'/cli/hoje.png','-filter','Lanczos','-resize','2057x2057','-crop','960x560+548+1049','+repage','-quality',90,F+'/cli/hoje-z.jpg')
shot_h=re.sub(r'<body>','<body><style>body{overflow:hidden}body>*:not(svg,script,.dark){display:none!important}body>.dark{display:block;padding:0}.dark>h2,.apl>*:not(.pap){display:none!important}.apl{margin:0;display:block}.pap{width:1296px;border-radius:0!important}</style>',h,count=1).replace('innerWidth/1440','1')
wr(B+'/.pap.html',shot_h); shot(B+'/.pap.html',1296,734,W+'/pap.png',2); os.remove(B+'/.pap.html'); magick(W+'/pap.png','-sampling-factor','4:4:4','-quality',90,F+'/cli/papel.jpg')
wr(F+'/logotipo-dimipabos.html',symbols(rd(F+'/logotipo-dimipabos.html'),('lr','lp')))
sp.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu','--allow-file-access-from-files',f'--user-data-dir={W}/u','--no-pdf-header-footer','--virtual-time-budget=8000',f'--print-to-pdf={B}/cliente/logotipo-dimipabos.pdf','file://'+F+'/logotipo-dimipabos.html'],check=True,capture_output=True)
print('brand page and PDF renewed')
