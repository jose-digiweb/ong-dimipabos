#!/usr/bin/env python3
"""Makes the boards of the canvas page "Design system" from system.py. Usage: python3 boards.py <out folder>   (writes system-1..10.dc.html)"""
import sys,os; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from system import TYPE,SPACE,at
O=sys.argv[1]; os.makedirs(O,exist_ok=True); INK='#423235'; Q='#655655'; LN='1.5px solid rgba(66,50,53,.25)'; W=2280
def board(n,title,h,body,bg='#ffffff',css=''):
    open(f'{O}/system-{n}.dc.html','w',encoding='utf8').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Rosario:wght@400;500;600&amp;display=swap">
<style>
body{{margin:0;background:{bg};font-family:Rosario,system-ui,sans-serif;font-variant-numeric:lining-nums}}
a{{color:{INK}}}a:hover{{color:{INK}}}
{css}</style>
</helmet>
<div style="width: {W}px; height: {h}px; box-sizing: border-box; padding: 64px 60px; background: {bg}; color: {INK}; font-family: Rosario, system-ui, sans-serif; font-size: 27px; line-height: 1.4">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{W},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''); print(n,title,W,h)
H=lambda t,m=40:f'<h2 style="margin: 0 0 {m}px; font-size: 52px; line-height: 1.1; font-weight: 600; letter-spacing: -.018em">{t}</h2>'
# 2 type
SM={'title':'Entretanto, levamos o que faz falta.','statement':'O centro vai precisar de médicos e psicólogos.','heading':'Acolhimento, reabilitação, reintegração','subheading':'Um coração, seguro por duas mãos.','lead':'É assim que se deixa uma dependência química.','button':'Quero dar um dia','body':'Escolha um dia e diga-nos o que sabe fazer. Depois combinamos o resto consigo.','small':'Dormitórios para 20 pessoas.','tiny':'hoje'}
NM={'title':'Title','statement':'Statement','heading':'Heading','subheading':'Subheading','lead':'Lead','button':'Button','body':'Body','small':'Small','tiny':'Tiny'}
US={'title':'Titles of sections, links in the phone menu','statement':'A sentence that stands alone. Titles in a narrow column','heading':'Headings inside a section, legal texts','subheading':'Lists and cards','lead':'The text under a headline','button':'Buttons and the days of the calendar','body':'All running text. In bold: links and labels','small':'Menu, footer, captions, choices, notes','tiny':'Only inside a calendar day'}
g=f'<div style="display: grid; grid-template-columns: 210px 1200px 230px 1fr; gap: 24px; padding-bottom: 16px; color: {Q}; border-bottom: {LN}"><span>Name</span><span>On a computer</span><span>Phone to computer</span><span>For</span></div>'
for n,(p,d,w,lh,tr,_) in TYPE.items():
    g+=f'<div style="display: grid; grid-template-columns: 210px 1200px 230px 1fr; gap: 24px; align-items: baseline; padding: {14 if d>40 else 15}px 0; border-bottom: {LN}"><span style="font-weight: 600">{NM[n]}</span><span style="font-size: {d}px; font-weight: {w}; line-height: {lh}; letter-spacing: {tr}em; white-space: nowrap">{SM[n]}</span><span>{p} to {d} px</span><span style="color: {Q}">{US[n]}</span></div>'
board(1,'1 · Nine text sizes',1150,H('Rosario, nine sizes, three weights',30)+g+f'<p style="margin: 28px 0 0">The big headline is not one of the nine. It fills the page from margin to margin, so its size depends on the words (board 5). Weights: 400 for text, 500 for calendar days, 600 for titles, links and buttons.</p>')
# 3 space, corners, lines
st=''.join(f'<div style="display: flex; align-items: center; gap: 24px; height: 44px"><span style="width: 60px; text-align: right">{v}</span><span style="width: {v*5}px; height: 16px; background: {INK}"></span></div>' for v in(4,8,12,16,20,24,32,44,56,72,104))
gr=''.join(f'<div style="display: grid; grid-template-columns: 1fr 250px; padding: 14px 0; border-bottom: {LN}"><span>{b}</span><span style="font-weight: 600">{a[0]} to {a[1]} px</span></div>' for a,b in((SPACE['margin'],'Edge of the page'),(SPACE['ruler'],'From the day’s ruler to the title'),(SPACE['section'],'Under a section')))
sq=lambda r,t,w=150,h=150:f'<div><div style="width: {w}px; height: {h}px; box-sizing: border-box; border-radius: {r}; background: #efe6d6; border: 1.5px solid #766865"></div><p style="margin: 16px 0 0; width: {max(w,190)}px">{t}</p></div>'
nt=lambda c,n,t,f,b='':f'<div style="flex: 1; box-sizing: border-box; padding: 22px 24px; border-radius: 12px; background: {c}; color: {f}; {b}"><b style="font-weight: 600">{n}</b><br>{t}</div>'
mid=f'''{H("Two corners")}<div style="display: flex; gap: 34px">{sq("12px","<b style='font-weight: 600'>12 px</b><br>buttons, fields, choices, photos, panels",190)}{sq("6px","<b style='font-weight: 600'>6 px</b><br>small things: thumbnails, checkbox, notes",190,90)}{sq("50%","<b style='font-weight: 600'>Round</b><br>days, the sun",120,120)}</div>
<div style="margin-top: 56px">{H("Two lines, one ring",30)}<div style="display: flex; gap: 24px"><div style="flex: 1; padding: 30px 28px 26px; background: #efe6d6"><div style="border-top: 1.5px solid rgba(66,50,53,.25); padding-top: 14px">Brown, 25%</div></div><div style="flex: 1; padding: 30px 28px 26px; background: #0b1526; color: #f4efe6"><div style="border-top: 1.5px solid rgba(255,255,255,.2); padding-top: 14px">White, 20%</div></div></div>
<div style="display: flex; align-items: center; gap: 34px; margin-top: 36px"><span style="display: inline-flex; align-items: center; min-height: 64px; padding: 0 30px; border-radius: 12px; background: #ffc94d; font-size: 22px; font-weight: 600; outline: 3px solid {INK}; outline-offset: 4px">Quero dar um dia</span><span style="max-width: 330px">Keyboard focus: 3 px in the colour of the text around it, 4 px away</span></div></div>'''
right=f'''{H("Night has two text colours")}<div style="display: flex; gap: 24px">{nt("#0b1526","Cream #f4efe6","titles and text","#f4efe6")}{nt("#0b1526","Grey #c9cdd6","text that supports","#c9cdd6")}</div><p style="margin: 20px 0 0; color: {Q}">The page “Colours” keeps the rest.</p>
<div style="margin-top: 44px">{H("Four speeds",30)}'''+''.join(f'<div style="display: grid; grid-template-columns: 140px 1fr; padding: 14px 0; border-bottom: {LN}"><b style="font-weight: 600">{a}</b><span>{b}</span></div>' for a,b in(('0.16 s','press and hover'),('0.24 s','something moves, like the globe'),('1.5 s','the small sun while a form is sent'),('2.6 s','the sun rises, night falls')))+f'<p style="margin: 20px 0 0; color: {Q}">With “reduce motion” on, nothing moves. The end picture is there at once.</p></div><h3 style="margin: 40px 0 18px; font-size: 36px; line-height: 1.15; font-weight: 600">For forms and night, see “Colours”, board 7</h3><div style="display: flex; gap: 20px">'+''.join(f'<div style="flex: 1"><div style="height: 60px; box-sizing: border-box; border-radius: 6px; background: {c}; border: 1.5px solid #766865"></div><p style="margin: 8px 0 0; font-size: 25px; line-height: 1.25">{n}<br>{c}</p></div>' for n,c in(('Field','#fffaf0'),('Night','#0b1526'),('Footer','#091220'),('Hover','#ffd873'),('Sending','#ffe3a1')))+'</div>'
board(2,'2 · Space, corners, lines, night, speed',1120,f'<div style="display: flex; gap: 70px"><div style="width: 640px">{H("Eleven gaps",30)}{st}<div style="margin-top: 40px"><h3 style="margin: 0 0 10px; font-size: 36px; line-height: 1.15; font-weight: 600">Three more grow with the window</h3>{gr}</div></div><div style="width: 700px">{mid}</div><div style="flex: 1">{right}</div></div>')
# 4 between the widths
X=lambda w:60+(w-320)*1.17; Y=lambda v:620-(v-10)*9.2; v0,v1=320,1920
L=''.join(f'<line x1="{X(v0):.0f}" x2="{X(v1):.0f}" y1="{Y(y)}" y2="{Y(y)}" stroke="#423235" stroke-opacity=".14" stroke-width="1.5"></line><text x="{X(v0)-20:.0f}" y="{Y(y)+9}" text-anchor="end" font-size="25" fill="{Q}">{y}</text>' for y in(20,40,60))
for w in(390,834,1440): L+=f'<line x1="{X(w):.0f}" x2="{X(w):.0f}" y1="{Y(72)}" y2="{Y(10)}" stroke="#423235" stroke-opacity=".45" stroke-width="1.5" stroke-dasharray="3 7"></line><text x="{X(w):.0f}" y="{Y(73.5)}" text-anchor="middle" font-size="25" fill="{INK}">drawn at {w}</text>'
DR={'title':(36,50,68),'statement':(30,40,52),'heading':(27,30,36),'subheading':(25,26,30),'lead':(19,21,24),'small':(17,18,19)}
for n,dr in DR.items():
    p,d=TYPE[n][:2]; L+=f'<polyline points="{X(320):.0f},{Y(p)} {X(390):.0f},{Y(p)} {X(1440):.0f},{Y(d)} {X(1920):.0f},{Y(d)}" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round"></polyline><text x="{X(1920)+18:.0f}" y="{Y(d)+9}" font-size="26" fill="{INK}">{NM[n]} {d}</text>'
    for w,v in zip((390,834,1440),dr): L+=f'<circle cx="{X(w):.0f}" cy="{Y(v)}" r="9" fill="#ffc94d" stroke="{INK}" stroke-width="2.5"><title>{NM[n]}: {v} px drawn at {w}</title></circle>'
bd=(('Phone page','320 to 700',380,'One column. Photos, fields and buttons fill the width. The headline stops growing at 480. Under 390 the text stays 18 px and every tap area at least 44 px.'),('Tablet page','701 to 1100',400,'Two columns, as drawn at 834. The columns get wider or narrower with the window.'),('Computer page','1101 to 1440',340,'As drawn at 1440. Columns and margins narrow with the window. Under 1280 the path on Home is a list, as on the tablet.'),('Wider than 1440','up to any screen',480,'Words and photos stay 1296 px wide, in the middle. Sky, water and ground stretch sideways to both edges.'))
B=''.join(f'<div style="width: {w*1.17:.0f}px; box-sizing: border-box; padding: 24px 26px 0 {0 if i==0 else 26}px; {"border-left: 1.5px solid rgba(66,50,53,.45);" if i else ""}"><b style="font-weight: 600; font-size: 32px">{a}</b><br><span style="color: {Q}">{r}</span><p style="margin: 10px 0 0; font-size: 26px; line-height: 1.35">{t}</p></div>' for i,(a,r,w,t) in enumerate(bd))
board(3,'3 · Between the drawn widths',1250,H('Text grows with the window, in a straight line',14)+f'<p style="margin: 0 0 20px; max-width: 1700px">Yellow dots are the sizes you accepted on phone, tablet and computer. They lie almost on a line, so every width in between follows by itself. The scene at the top grows like a picture. Words, fields and buttons do not.</p><svg width="2160" height="660" viewBox="0 0 2160 660" role="img" aria-label="Text size in pixels for window widths from 320 to 1920. Each size runs in a straight line from its phone size at 390 to its computer size at 1440, then stays the same." style="display: block; font-family: Rosario, system-ui, sans-serif">{L}</svg><div style="display: flex; margin-left: 60px">{B}</div>')
# 5 on purpose
he=(('index','Home','dawn','165, 96, 73'),('sobre','Sobre','9 in the morning','211, 122, 112'),('parceiros','Parceiros','noon','206, 119, 96'),('centro','O centro','4 in the afternoon','198, 115, 95'),('contacto','Contacto','sunset','222, 129, 88'),('ajudar','Ajudar','8 at night','206, 119, 98'),('404','404','night','238, 138, 120'),('dar','Dar um dia','6 in the morning','214, 124, 106'))
c=''.join(f'<div style="width: 513px"><img src="pictures/sistema-hero-{p}.jpg" alt="The top of the page {n}" style="display: block; width: 513px; height: 200px; border-radius: 12px"><p style="margin: 14px 0 0"><b style="font-weight: 600">{n}</b>, {h}<br><span style="color: {Q}">{s} px</span></p></div>' for p,n,h,s in he)
ot=(('Room names on Home','60, 36, 42 px. They stand in the sand and cast a shadow, so they are part of the drawing.'),('Deep brown headline','On Contacto and Dar um dia, where the hills behind the letters are dark.'),('Big logo on Home','On every other page the small logo is the sun or the moon.'),('Legal pages','No scene and no ruler. A light sky and the text.'))
o=''.join(f'<div style="width: 513px; box-sizing: border-box; border-top: {LN}; padding-top: 20px"><b style="font-weight: 600; font-size: 30px">{a}</b><p style="margin: 6px 0 0">{b}</p></div>' for a,b in ot)
board(5,'5 · What differs on purpose, and stays',1130,H('Every page keeps its own hour, light and headline size',14)+f'<p style="margin: 0 0 36px">The headline runs from margin to margin. Its sizes on computer, tablet and phone are under each picture.</p><div style="display: flex; flex-wrap: wrap; gap: 34px 36px">{c}</div><div style="display: flex; gap: 36px; margin-top: 52px">{o}</div>')

# 4 the same page at five widths
WH={320:200,600:330,1024:430,1180:480,1920:580}
def five(p,n): return f'<h3 style="margin: 0 0 20px; font-size: 32px; font-weight: 600">{n}</h3><div style="display: flex; justify-content: space-between">'+''.join(f'<div style="width: {v}px"><img src="pictures/sistema-w-{p}-{w}.jpg" alt="{n} in a window of {w} pixels" style="display: block; width: {v}px; height: 900px; border-radius: 12px"><p style="margin: 12px 0 0">{w} px</p></div>' for w,v in WH.items())+'</div>'
board(4,'4 · Tested at widths nobody drew',2400,H('The pages at five widths nobody drew',14)+f'<p style="margin: 0 0 36px; max-width: 1900px">I made working copies of all 22 pages with these rules and checked them from 320 to 1920 px, with errors and thank you pages. Nothing runs over the edge and nothing is cut off.</p>{five("dar","Dar um dia")}<div style="height: 56px"></div>{five("index","Home")}')
# parts
def card(k,n,sp,one=''):
    im=lambda q,w,a:f'<img src="pictures/sistema-{k}-{q}.jpg" alt="{n}, {a}" style="display: block; width: {w}px; height: 262px; border-radius: 12px">'
    pics=im('c',700,'computer')+im('f',270,'phone') if not one else im('f',270,'phone')
    return f'<div style="width: 1050px"><div style="display: flex; gap: 20px">{pics}</div><h3 style="margin: 18px 0 6px; font-size: 32px; line-height: 1.2; font-weight: 600">{n}</h3>'+''.join(f'<p style="margin: 0 0 4px; max-width: 990px; font-size: 26px; line-height: 1.38">{x}</p>' for x in sp)+'</div>'
def parts(n,t,h,head,cs,note=''): board(n,f'{n} · {t}',h,H(head,14)+f'<p style="margin: 0 0 36px; max-width: 1900px; color: {Q}">{note}</p><div style="display: flex; flex-wrap: wrap; gap: 52px 60px">'+''.join(card(*c) for c in cs)+'</div>')
NB='Left on a computer, right on a phone. Two numbers mean phone to computer.'
parts(6,'Parts: top and bottom of the page',1640,'Top and bottom of the page',[
('header','Header',['The logo is the sun or the moon, 86 px on a phone and 150 px on a computer, with a glow of 240 and 430 px.','Menu in Small, bold. The page you are on is underlined. Every tap area is 44 px high.']),
('homelogo','Header on Home',['The big logo, 144 and 250 px. On a computer it hangs under the menu.','Only Home has it.']),
('lingua','Language switch',['88 by 46 px, with the globe as its sun. It stands on the water, and again in the footer.','The globe slides in 0.24 s. A text link beside it stays 12 px away and wraps.']),
('rodape','Footer',['Logo without disc, 138 and 200 px. Links in Small, 44 px high. Line in white, 20%.','The credit “Website por furtadotech” stands on the last line of every page.']),
('menu','Phone menu',['Links in Title, rows of 68 px, a brown line between them. The button stays at the bottom.','Opens over the whole screen, up to 700 px.'],1)],NB)
parts(7,'Parts: buttons and forms',2110,'Buttons and forms',[
('botao','Button and text link',['Button: 58 and 64 px high, 32 px at the sides, corner 12 px. One yellow button per view.','Text link: Body in bold, underlined, 44 px high. On a phone the button fills the width.']),
('escolha','Choices',['48 and 50 px high, 16 and 20 px at the sides, 8 px apart, corner 12 px. They wrap to the next line.','Label above in Body, bold, with 12 px between.']),
('calendario','Calendar',['Round days from 44 to 64 px, seven across the column. Numbers in Button, days of the week in Small.','On phones under 390 px it grows into the margins, so a day stays 44 px.']),
('campo','Field',['56 and 60 px high, corner 12 px, line 1.5 px. The label is always above, 8 px away.','Email and phone stand side by side from 1101 px. The text box is 124 px high and can grow.']),
('erro','Error under a field',['Line 2.5 px in dark red, and a note 8 px under the field in Small, corner 6 px.','The note says what to do. It wraps and never covers the next field.']),
('caixa','Checkbox',['28 px, corner 6 px. The whole sentence can be tapped.','Text in Small, 12 px away. Links inside stay underlined.']),
('falhou','Not sent',['Pale red panel, corner 12 px, above the button. What was written stays.','Always offers WhatsApp as another way.'])],NB+' Every state is on the page “States”.')
parts(8,'Parts: lists, cards and photos',2110,'Lists, cards and photos',[
('lista','List with lines',['A brown line above every row, 20 and 24 px of space. Title in Subheading or Heading, text in Body.','Two columns from 1101 px, one under the other below that.']),
('pontos','List with dots',['The same list with a dot of 16 px: full is done, glowing is now, open is later.','The word next to it always says the same as the dot.']),
('contactos','Contact rows',['Rows of 58 and 66 px. The whole row can be tapped. An arrow shows that it leaves the site.','Under 360 px the label stands above the value, so an address fits.']),
('tres','Other ways',['Three columns from 701 px, 24 px apart, one column on a phone. Line, Subheading, Body, text link.','The links stand on one line, also when a text is short or missing.']),
('foto','Photo and caption',['Corner 12 px. The caption is in Small, 8 px under the photo, and may take two lines.','The photo fills its column and is cropped, never squeezed.']),
('mini','Small photos',['Four beside each other, corner 6 px, 8 and 16 px apart.','For things people can give. They have no caption.']),
('cesaltina','Cesaltina at sunset',['Only on Home, Sobre and Contacto. Corner 12 px, except on Home.','On Home the portrait always touches the right edge of the window.']),
('aviso','Dark notice',['Deep blue, corner 12 px, 20 and 24 px at the sides. Only for what people must know first.','Used once, on Contacto: the centre can’t receive anyone yet.'])],NB)
parts(9,'Parts: the day in pictures',1640,'The day in pictures',[
('regua','The day’s ruler',['Tells the hour of the section. 46 and 58 px high, with a dot of 19 px and the hour in Small, bold.','The first thing in a section. The title follows 32 to 56 px below.']),
('espelho','Headline on water',['Stands on the horizon and is mirrored in the water, 70% high, fading out.','The mirror is only a picture. Screen readers skip it.']),
('sombra','Headline on sand',['On O centro and Parceiros the headline casts a shadow, because there is no water.','The shadow falls away from the sun of that hour.']),
('margem','Shore',['Ends the scene on Home and five other pages, 44 and 80 px high. It stretches sideways.','The colour under it is always the ground of the next section.']),
('porsol','Sunset',['From the page into the night, 210 and 340 px high.','Six pages close with it: Sobre, O centro, Ajudar, Dar, Parceiros and Contacto.']),
('noite','Night river',['230 and 300 px high. The twenty lights are the twenty places in the centre.','On the same six pages, right before the footer. Home has its own, larger one.'])],NB)
# 10 long words, missing things
def two(k,t,a): return f'<div style="width: 513px"><img src="pictures/sistema-worst-{k}.jpg" alt="{t}" style="display: block; width: 513px; height: 420px; border-radius: 12px"><h3 style="margin: 18px 0 6px; font-size: 32px; line-height: 1.2; font-weight: 600">{t}</h3><p style="margin: 0; font-size: 26px; line-height: 1.38">{a}</p></div>'
board(10,'10 · Long words, missing things',1060,H('What happens when the content is not perfect',14)+f'<p style="margin: 0 0 36px; max-width: 1900px; color: {Q}">Tried on purpose with long names, long addresses, a missing photo and missing texts.</p><div style="display: flex; flex-wrap: wrap; gap: 48px 36px">'+two('email','Long address','Breaks inside its own row. The page never scrolls sideways.')+two('erro','Long error note','Wraps under its field. The next field moves down.')+two('dias','Many days chosen','On Dar the button counts them. It never lists them all.')+two('foto','Missing photo','Its place stays, in light brown, with the description of the photo as text.')+'</div><div style="display: flex; gap: 36px; margin-top: 48px">'+''.join(f'<div style="width: 513px; box-sizing: border-box; border-top: {LN}; padding-top: 20px"><b style="font-weight: 600; font-size: 30px">{a}</b><p style="margin: 6px 0 0; font-size: 26px; line-height: 1.38">{b}</p></div>' for a,b in(('Long words','Titles in narrow columns break with a hyphen, following Portuguese or English rules.'),('Missing text','A card or row without text closes up. No empty line, no dash.'),('Bigger letters','Text follows the letter size people set in their browser. Rows and buttons wrap. Tested at 125%, and at 200% on a phone.'),('No JavaScript, no motion','The page reads the same. Without JavaScript the forms point to WhatsApp and email.')))+'</div>')
