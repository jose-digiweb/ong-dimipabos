"""Rebuilds mocks/estados/controlos.html, every control in every state, from the styles in mocks/site/dar.html. Usage: python3 .impeccable/tools/control-sheet.py"""
import re
I='/Users/josefurtado/Projects/client/ong-dimipabos/.impeccable/'
s=open(I+'mocks/site/dar.html',encoding='utf8').read(); css=''.join(re.findall(r'<style>(.*?)</style>',s,re.S)); link=re.findall(r'<link[^>]*(?:fonts)[^>]*>',s)
b=s[s.index('<body'):]; ls=re.search(r'<a class="ls ".*?</a>',b,re.S)[0]; menu=re.search(r'<button class="menu".*?</button>',b,re.S)[0]; sun=re.search(r'<span class="bz".*?</svg></span>',b,re.S)[0]
menu=re.sub(r'<button class="menu"[^>]*>','<span class="mb">',menu).replace('</button>','</span>')
btn=lambda st='',c='<span aria-hidden="true">→</span>':f'<span class="btn" style="width:300px;{st}">Dar o dia {c}</span>'
col=lambda t,x,d='':f'<div class="c{d}"><p class="t">{t}</p>{x}</div>'
row=lambda h,*c,d='':f'<section class="rw{d}"><h2>{h}</h2><div class="g4">{"".join(c)}</div></section>'
F='outline:3px solid #423235;outline-offset:4px;'
ln=lambda st='':f'<span><a class="ln" style="{st}">Propor uma parceria</a></span>'
day=lambda sp='',ck='',x='14':f'<div class="g" style="display:block;width:62px"><label style="display:block;width:62px;height:62px"><input type="checkbox" {ck}><span style="{sp}">{x}</span></label></div>'
chip=lambda sp='',ck='':f'<div class="chips" style="margin:0"><label><input type="checkbox" {ck}><span style="{sp}">Construção</span></label></div>'
fld=lambda v='',st='',e='',c='':f'<div class="f {c}"><label class="lab">O seu nome</label><input value="{v}" style="{st}">{e}</div>'
H=''.join([
 row('Botão',col('Normal',btn()),col('Rato por cima',btn('background:#ffd873','<span style="display:inline-block;transform:translateX(4px)">→</span>')),col('Com o teclado',btn(F)),col('Ao carregar',btn('transform:scale(.97)')),col('A enviar',f'<span class="btn" style="width:300px;background:#ffe3a1">{sun.replace(chr(34)+"bz"+chr(34),chr(34)+"bzz"+chr(34))}</span>')),
 row('Ligação',col('Normal',ln()),col('Rato por cima',ln('text-decoration-thickness:3px')),col('Com o teclado',ln(F+'border-radius:6px')),col('Ao carregar',ln('opacity:.62'))),
 row('Dia',col('Normal',day()),col('Rato por cima',day('background:#42323514')),col('Com o teclado',day(F)),col('Escolhido',day('','checked')),col('Hoje, não se pode escolher','<div class="g" style="display:block;width:62px"><span class="off">25<small>hoje</small></span></div>')),
 row('Escolha',col('Normal',chip()),col('Rato por cima',chip('background:#42323514')),col('Com o teclado',chip(F)),col('Escolhida',chip('','checked'))),
 row('Campo',col('Vazio',fld()),col('A escrever',fld('Nome','outline:3px solid #423235;outline-offset:1px')),col('Preenchido',fld('Nome Apelido')),col('Com erro',fld('','','<p class="e">Escreva o seu nome.</p>','bad')),col('Enquanto envia',f'<div class="sending">{fld("Nome Apelido")}</div>')),
 row('Língua e menu',col('Normal',f'<div class="w1">{ls}</div>'),col('Rato por cima',f'<div class="w1 hv">{ls}</div>'),col('Com o teclado',f'<div class="w1 fc">{ls}</div>'),col('Menu, só no telemóvel',menu),col('Menu ao carregar',menu.replace('class="mb"','class="mb pr"')),d=' dk'),
])
X='''body{background:#efe6d6!important;width:1984px;overflow:visible}.rw{padding:44px 72px 48px;border-top:1.5px solid #42323540;display:grid;grid-template-columns:230px 1fr;align-items:start}.rw:first-child{border:0}.rw h2{font-size:32px!important;margin:0!important;line-height:1.15}.g4{display:grid;grid-template-columns:repeat(5,300px);gap:18px}.t{font-size:17px;color:#655655;margin-bottom:14px}.dk{background:linear-gradient(#24506a,#17384a);color:#fff;border:0}.dk .t{color:#e4edf0}.bzz{display:inline-flex;align-items:center;gap:14px}.bzz svg{width:40px;height:26px;overflow:hidden}.bzz circle{transform:translateY(4px)}.w1{position:relative;height:66px}.w1 .ls{position:relative}.hv .up{transform:translateX(3px)}.hv .dc{fill:#fff}.hv .lnm,.fc .lnm{opacity:1!important;transform:none!important}.fc .ls{outline:2px solid currentColor;outline-offset:4px;border-radius:30px}.mb{display:flex;align-items:center;justify-content:center;width:44px;height:44px}.mb svg{transform:scale(1.35)}.pr svg{transform:scale(1.18)}.f{margin:0!important}'''
import os; os.makedirs(I+'mocks/estados',exist_ok=True)
open(I+'mocks/estados/controlos.html','w',encoding='utf8').write('<!doctype html><html lang="pt"><meta charset="utf-8"><title>Botões, ligações e campos · DI MI PA BÔS</title>'+''.join(link)+f'<style>{css}\n{X}</style><body class="p-dar">{H}</body></html>')
