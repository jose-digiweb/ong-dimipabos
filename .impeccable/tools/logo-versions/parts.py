import re
B='/Users/josefurtado/Projects/client/ong-dimipabos/.impeccable/brand/logo/'
def load(n):
    s=open(B+n).read(); P=re.findall(r'<path[^>]*?/>',s); d=lambda p:re.search(r' d="([^"]*)"',p).group(1)
    g=re.search(r'<g transform="([^"]*)"',s).group(1)
    return s,[(d(p),p) for p in P],g
BIG=load('logo-redondo.svg'); SM=load('logo-redondo-pequeno.svg')
def pieces(small=False):
    s,P,g=SM if small else BIG
    o=dict(g=g,name=P[0][0],line=P[2-small][0],brain=P[3-small][0],hand=P[4-small][0],brown=P[5-small][0],lines=P[6-small][0],heart=P[7-small][0])
    if not small: o['motto']=P[1][0]
    o['subs']=re.findall(r'M[^M]*',o['brown']); return o
def svg(small=False,disc=None,rim=None,name='#da2e1b',motto='#11a461',line='#a9d9ef',white='#fff',brown='#423235',heart='#da2e1b',contour=None,cw=16,brainfill=None,hollow=None,extra=''):
    p=pieces(small); sw=16 if small else 15
    t=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200">'
    if disc: t+=f'<circle cx="600" cy="600" r="597" fill="{disc}"'+(f' stroke="{rim}" stroke-width="4"' if rim else '')+'/>'
    t+=f'<path fill="{name}"'+(f' stroke="{name}" stroke-width="3"' if small else '')+f' d="{p["name"]}"/>'
    if not small and motto: t+=f'<path fill="{motto}" d="{p["motto"]}"/>'
    if line: t+=f'<path fill="none" stroke="{line}" stroke-width="{sw}" stroke-linecap="round" d="{p["line"]}"/>'
    t+=f'<g transform="{p["g"]}">'
    if contour: t+=f'<path d="{p["brown"]}" fill="none" stroke="{contour}" stroke-width="{cw*2}" stroke-linejoin="round"/>'
    t+=f'<path fill="{brainfill or white}" d="{p["brain"]}"/><path fill="{white}" d="{p["hand"]}"/><path fill="{brown}" fill-rule="evenodd" d="{p["brown"]}"/><path fill="{brown}" d="{p["lines"]}"/><path fill="{heart}" d="{p["heart"]}"/></g></svg>'
    return t
def white_disc(small=False,ink='#fff',id='m'):
    """one ink: a full disc with the drawing cut out, so the ground shows through as faces and name"""
    k=svg(small,disc='#fff',name='#000',motto='#000',line='#000',brown='#000',heart='#000').replace('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200">','').replace('</svg>','')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200"><mask id="{id}">{k}</mask><circle cx="600" cy="600" r="600" fill="{ink}" mask="url(#{id})"/></svg>'
_n=[0]; HW={False:17,True:26}; EO={False:5,True:7}
def dark(small=False,ink=False,name='#fff',motto='#fff',line=None,cw=None,face='#423235',heart='#da2e1b',heartsolid=True,ground='#0a1223'):
    """for dark grounds: faces stay dark inside a white outline, brain and light hand solid white.
    ink=True is one white ink: everything not white is the ground itself (a real hole)."""
    _n[0]+=1; k='h%d'%_n[0]
    p=pieces(small); sw=16 if small else 15; cw=cw or (13 if small else 10); line=line or ('#fff' if ink else '#a9d9ef')
    s0=p['subs'][0]
    # light hand white right up to its edge: only its inner lines stay
    t=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200"><defs><clipPath id="{k}r"><path d="M-40 770H1040V1010H-40Z"/></clipPath><mask id="{k}e" maskUnits="userSpaceOnUse" x="-50" y="0" width="1100" height="1050"><path d="{p["hand"]}" fill="#fff" stroke="#000" stroke-width="{EO[small]}"/></mask></defs>'
    body=f'<path fill="{name}"'+(f' stroke="{name}" stroke-width="3"' if small else '')+f' d="{p["name"]}"/>'
    if not small and motto: body+=f'<path fill="{motto}" d="{p["motto"]}"/>'
    body+=f'<path fill="none" stroke="{line}" stroke-width="{sw}" stroke-linecap="round" d="{p["line"]}"/>'
    f=ground if ink else face; h='#fff' if ink else heart
    hs=re.findall(r'M[^M]*',p['brain'])
    body+=f'<g transform="{p["g"]}"><path d="{p["brown"]}" fill="none" stroke="#fff" stroke-width="{cw*2}" stroke-linejoin="round"/>'
    body+=f'<path fill="#fff" d="{p["brain"]}"/><path fill="{f}" fill-rule="evenodd" d="{p["brown"]}"/><path fill="{f}" d="{p["lines"]}"/>'
    body+=f'<g clip-path="url(#{k}r)"><path fill="#fff" stroke="#fff" stroke-width="{HW[small]}" stroke-linejoin="round" d="{p["hand"]}"/><g mask="url(#{k}e)"><path fill="{f}" fill-rule="evenodd" d="{p["brown"]}"/></g></g>'
    if ink: # solid heart with a gap of ground around it
        body+=f'<path fill="{h}" stroke="{f}" stroke-width="{36 if small else 32}" paint-order="stroke" d="{p["heart"]}"/>'
    else: body+=f'<path fill="{h}" d="{p["heart"]}"/>'
    return t+body+'</g></svg>'
