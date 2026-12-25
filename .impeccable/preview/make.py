#!/usr/bin/env python3
"""The new design as a website to look at: https://novo.ongdimipabos.org
It is made from the drawn pages (mocks/site) with the design system's widths, and it is a Worker of its own.
The real site (Worker ong-dimipabos, src/) is not touched. The forms react but send nothing.
Usage: python3 .impeccable/preview/make.py <empty folder>     writes the pages and wrangler.json there
       then, in that folder: CLOUDFLARE_ACCOUNT_ID=… <project>/node_modules/.bin/wrangler deploy"""
import sys,os,re,json,shutil,subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); IMP=os.path.dirname(HERE)
OUT=os.path.abspath(sys.argv[1]); SITE=OUT+'/site'; HOST='novo.ongdimipabos.org'
os.makedirs(SITE,exist_ok=True)
subprocess.run([sys.executable,IMP+'/design-system/tools/system.py','--trial',SITE,'--fluid'],check=True)
if os.path.exists(SITE+'/gaps.txt'): os.remove(SITE+'/gaps.txt')
for lang,folder in (('pt',''),('en','en/')):
    shutil.copy(f'{IMP}/brand/social/partilha-{lang}.jpg',f'{SITE}/partilha-{lang}.jpg')
    for f in sorted(os.listdir(f'{SITE}/{folder}')):
        if not f.endswith('.html'): continue
        p=f'{SITE}/{folder}{f}'; s=open(p,encoding='utf8').read()
        t=re.search(r'<title>(.*?)</title>',s)[1]; d=re.search(r'<meta name="description" content="([^"]*)"',s)
        # not for search engines; the accepted share picture shows when the link is sent
        s=s.replace('</title>','</title><meta name="robots" content="noindex"><meta property="og:title" content="%s">%s<meta property="og:image" content="https://%s/partilha-%s.jpg"><meta name="twitter:card" content="summary_large_image">'%(t.replace('"','&quot;'),'<meta property="og:description" content="%s">'%d[1] if d else '',HOST,lang),1)
        # the "not found" page can open at any address, so its links start at the root
        if f=='404.html': s=re.sub(r'href="(\.\./)?((?:en/)?[\w-]+\.html)',lambda m:'href="/'+('' if m[1] else folder)+m[2],s)
        open(p,'w',encoding='utf8').write(s)
open(SITE+'/_headers','w').write('/*\n  X-Robots-Tag: noindex\n')
open(SITE+'/robots.txt','w').write('User-agent: *\nAllow: /\n')
json.dump({'name':'ong-dimipabos-novo','compatibility_date':'2026-11-20','workers_dev':False,'preview_urls':False,
 'assets':{'directory':'./site','html_handling':'auto-trailing-slash','not_found_handling':'404-page'},
 'routes':[{'pattern':HOST,'custom_domain':True}]},open(OUT+'/wrangler.json','w'),indent=1)
print('ready in',OUT)
