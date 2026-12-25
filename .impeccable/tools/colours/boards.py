from c import *; from pal import P,shade
P=dict(P,blue_deep='#0f2a36',brown_pale=shade('#423235',.94,.45)); DB=P['brown_deep']; F='font-family: system-ui, sans-serif'
rgb=lambda h:' '.join(str(int(h[i:i+2],16)) for i in(1,3,5))
def board(n,title,w,h,body):
    open(f'out/colours-{n}.dc.html','w',encoding='utf8').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0;background:#ffffff;font-family:system-ui,sans-serif}}
a{{color:#423235}}a:hover{{color:#423235}}
</style>
</helmet>
{body}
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
''')
def need(t,b,m=4.5): assert cr(t,b)>=m,(t,b,cr(t,b)); return t
def sw(h,t,name,role,flex): 
    need(t,h)
    return f'<div style="flex: {flex}; min-width: 0; box-sizing: border-box; padding: 40px 36px; display: flex; flex-direction: column; justify-content: space-between; background: {h}; color: {t}"><div><div style="font-size: 46px; font-weight: 600; line-height: 1.1">{name}</div><div style="margin-top: 16px; font-size: 27px; line-height: 1.35">{role}</div></div><div style="font-size: 25px; line-height: 1.5">{h.upper()}<br>RGB {rgb(h)}</div></div>'
W='#ffffff'
r1=sw(P['brown'],W,'Brown','The people. All text and drawings.','1.5')+sw(P['red'],W,'Red','The heart and the name. Nothing else.','1')+sw(P['green'],DB,'Green','The motto. Good news: sent, done, open.','1')+sw(P['blue'],DB,'Light blue','The side lines. Sky and calm areas.','1')+sw(W,P['brown'],'White','The brain and the light hand.','1')
r2=sw(P['yellow'],P['brown'],'Yellow','The sun. Only for buttons.','1')+sw(P['sand'],P['brown'],'Sand','The page behind the text.','1')+sw(P['blue_deep'],W,'Deep blue','The logo’s light blue at night. Dark areas.','1')
board(1,'1 · The palette: five from the logo, three helpers',2280,1080,f'<div style="width: 2280px; height: 1080px; display: flex; flex-direction: column"><div style="flex: 1.5; display: flex">{r1}</div><div style="flex: 1; display: flex">{r2}</div></div>')
rows=''
for n,a,b,c,ta in (('Brown','brown_pale','brown','brown_deep',W),('Red','red_pale','red','red_deep',W),('Green','green_pale','green','green_deep',DB),('Blue','blue_pale','blue','blue_deep',DB)):
    cell=lambda h,t,l:f'<div style="flex: 1; box-sizing: border-box; padding: 28px 30px; display: flex; flex-direction: column; justify-content: space-between; background: {h}; color: {need(t,h)}"><span style="font-size: 34px; font-weight: 600">{l}</span><span style="font-size: 25px">{h.upper()}</span></div>'
    rows+='<div style="flex: 1; display: flex">'+cell(P[a],DB,'Pale '+n.lower())+cell(P[b],ta,n+', as in the logo')+cell(P[c],W,'Deep '+n.lower())+'</div>'
board(2,'2 · Pale and deep shades, for messages and small text',1080,1080,f'<div style="width: 1080px; height: 1080px; display: flex; flex-direction: column">{rows}</div>')
def tx(b,t,l,ok_=True):
    if ok_: need(t,b)
    lab=t if ok_ else (P['brown'] if cr(P['brown'],b)>=4.5 else DB)
    return f'<div style="box-sizing: border-box; padding: 34px 32px; display: flex; flex-direction: column; justify-content: space-between; background: {b}; color: {t}"><span style="font-size: 38px; line-height: 1.15; font-weight: 500">Um dia de cada vez.</span><span style="font-size: 25px; line-height: 1.3; color: {need(lab,b)}">{l}</span></div>'
g=tx(W,P['brown'],'Brown on white')+tx(P['sand'],P['brown'],'Brown on sand')+tx(P['blue'],P['brown'],'Brown on light blue')
g+=tx(P['yellow'],P['brown'],'Brown on yellow')+tx(P['brown'],W,'White on brown')+tx(P['blue_deep'],W,'White on deep blue')
g+=tx('#c89a73',DB,'Deep brown on clay and sunset')+tx(P['green_pale'],P['green_deep'],'Deep green on pale green: good news')+tx(P['red_pale'],P['red_deep'],'Deep red on pale red: errors')
g+=tx(P['sand'],P['red'],'Never: red text on sand',False)+tx(W,P['green'],'Never: green text on white',False)+tx(P['green'],W,'Never: white text on green',False)
board(3,'3 · Which text on which colour, last row never',1080,1080,f'<div style="width: 1080px; height: 1080px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-template-rows: repeat(4, minmax(0, 1fr))">{g}</div>')
b=''
for h,n,px in (('sand','Sand',400),('white','White',160),('blue','Light blue',140),('blue_deep','Deep blue',140),('brown','Brown',120),('yellow','Yellow',56),('green','Green',36),('red','Red',28)):
    b+=f'<div style="height: {px}px; display: flex"><div style="width: 780px; background: {P[h]}"></div><div style="width: 300px; box-sizing: border-box; padding-left: 32px; display: flex; align-items: center; font-size: 25px; line-height: 1; color: #423235; background: #ffffff; border-left: 2px solid #efe6d6">{n}</div></div>'
board(4,'4 · How much of each',1080,1080,f'<div style="width: 1080px; height: 1080px">{b}</div>')
hd=''.join(f'<div style="flex: 1; box-sizing: border-box; padding: 0 22px; display: flex; flex-direction: column; justify-content: center"><span style="font-size: 27px; font-weight: 600">{a}</span><span style="font-size: 22px">{c}</span></div>' for a,c in (('Yellow','Clear on every scene'),('Green','Fades on the earth'),('Red','Fades, looks like a warning')))
im=''.join(f'<img src="pictures/cor-botao-{i}.jpg" alt="{a}" style="display: block; width: 1080px; height: 330px;">' for i,a in ((1,'The three buttons on the river'),(2,'The three buttons on the earth'),(3,'The three buttons at night')))
board(5,'5 · Why the button is yellow',1080,1080,f'<div style="width: 1080px; height: 1080px; background: #ffffff; color: #423235"><div style="height: 90px; display: flex">{hd}</div>{im}</div>')
col=lambda t,k,a:f'<div style="width: 1125px"><div style="height: 80px; display: flex; align-items: center; padding-left: 28px; font-size: 30px; font-weight: 600">{t}</div><img src="pictures/cor-inicio-{k}.jpg" alt="Home page, {a}" style="display: block; width: 1125px; height: 485px;"><img src="pictures/cor-sobre-{k}.jpg" alt="Page Sobre, {a}" style="display: block; width: 1125px; height: 485px; margin-top: 30px;"></div>'
board(6,'6 · On the website: text in the logo’s brown',2280,1080,f'<div style="width: 2280px; height: 1080px; display: flex; justify-content: space-between; background: #ffffff; color: #423235">{col("Today: navy text","s","navy text")}{col("Proposed: brown text","b","brown text")}</div>')
# 7: the shades that only the website uses, with the same names as DESIGN.md
R=lambda *c:'<div style="flex: 1; display: flex">'+''.join(c)+'</div>'
Q='#655655'; NI='#0b1526'; CR='#f4efe6'
r=R(sw('#fffaf0',P['brown'],'Field','The inside of a form field.','1'),sw(Q,W,'Quiet','Helper text on light ground.','1'),sw('#766865',W,'Field line','The border of a form field.','1'))
r+=R(sw(P['yellow'],P['brown'],'Yellow','The button at rest.','1'),sw('#ffd873',P['brown'],'Yellow hover','The button under the mouse.','1'),sw('#ffe3a1',P['brown'],'Yellow sending','The button while a form is sent.','1'))
r+=R(sw(NI,CR,'Night','The night sections.','1'),sw('#091220',CR,'Night end','The bottom of the night, behind the footer.','1'),sw(CR,P['brown'],'Cream','Text at night.','1'),sw('#c9cdd6',P['brown'],'Night quiet','Supporting text at night.','1'))
need('#c9cdd6',NI); need('#c9cdd6','#091220'); need(Q,P['sand']); need(P['brown'],'#fffaf0'); need('#766865','#fffaf0',3)
board(7,'7 · Only on the website: forms, button and night',2280,1080,f'<div style="width: 2280px; height: 1080px; display: flex; flex-direction: column">{r}</div>')
