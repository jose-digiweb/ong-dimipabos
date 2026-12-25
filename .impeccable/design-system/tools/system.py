#!/usr/bin/env python3
"""The one source of the design system's values. Each value has a phone (390) and a desktop (1440) size;
in between it follows a straight line, and it stops growing at 1440 and shrinking at 390.
Usage: python3 .impeccable/design-system/tools/system.py            prints the table
       python3 .impeccable/design-system/tools/system.py --trial D  writes copies of the 22 drawn pages with the system applied into D
       … --trial D --fluid     the same, but the pages work at every width (fluid.css) instead of being enlarged or shrunk"""
import sys,os,re
P,D=390,1440
# name: phone, desktop, weight, line height, tracking, for
TYPE={'title':(36,68,600,1.05,-.022,'section titles'),'statement':(30,52,600,1.15,-.018,'one sentence that stands alone'),'heading':(27,36,600,1.15,-.015,'headings inside a section'),
'subheading':(24,30,600,1.15,-.012,'list and card headings'),'lead':(19,24,400,1.42,0,'the text under a headline'),'button':(20,22,600,1,0,'buttons and calendar days'),
'body':(18,21,400,1.5,0,'all running text, labels and links in bold'),'small':(17,19,400,1.4,0,'menu, footer, captions, choices, notes'),'tiny':(12,14,500,1,0,'inside a calendar day only')}
SPACE={'margin':(20,72,'page edge'),'section':(52,104,'under a section'),'ruler':(32,56,'ruler to title')}
fl=lambda p,d:f'clamp({p}px,calc({p-(d-p)/(D-P)*P:.3f}px + {(d-p)/(D-P)*100:.4f}vw),{d}px)'
# text in rem, so it follows the letter size people set in their browser
flr=lambda p,d:f'clamp({p/16:g}rem,calc({(p-(d-p)/(D-P)*P)/16:.4f}rem + {(d-p)/(D-P)*100:.4f}vw),{d/16:g}rem)'
at=lambda p,d,w:min(max(p,p+(d-p)*(w-P)/(D-P)),d)
def tokens(): return ':root{'+''.join(f'--t-{n}:{flr(v[0],v[1])};' for n,v in TYPE.items())+''.join(f'--s-{n}:{fl(v[0],v[1])};' for n,v in SPACE.items())+'--r:12px;--r-s:6px;--line:#42323540;--line-n:#ffffff33;--field:#766865;--night:#f4efe6;--night-q:#c9cdd6}'
# which drawn element takes which step
MAP={'title':'h2,.p-index .morn h2,.top h1,.mn a.i','statement':'.ways>ul>li:not(.later) h2,.who p.big,.p-centro .who p.big,.back .tx .q',
'heading':'.rooms h3,.p-centro .rooms h3,.steps h3,.p-centro .steps h3,.doc h2',
'subheading':'.ways>ul>li.later h2,.ways .later h2,.else h3,.goods h3,.p-index .goods h3,.give h3,.log b,.p-index .log b,.now b,.sim li,.p-sobre .sim li,.word li,.p-sobre .word li,.care h3,form>.care h3,.nj b',
'lead':'.say p,.how .tx,.p-sobre .how .tx,.far p,.p-index .far p,section.top p:not(.up),.p-sobre .who p.q,.back .tx .q+p,.who .q,.p-centro .who .q,.fail b',
'button':'.btn,.g label span,.g span.off,.wk span,.days span',
'body':'body,.sim p,.p-sobre .sim p,.dusk .in>p,.p-index .dusk .in>p,.pick .l>p,.p-index .pick .l>p,.ways p,.ways .later p,.goods .ask,.p-index .goods .ask,.two p,.top>p,.reach a,.reach div,legend,.lab,.f input,.f textarea,footer .n+p,.care p,form>.care p,.else p,.doc p,.doc li,.fail .ln',
'small':'header .n1,header .n2,.rule p,.ways .rule p,.chips span,.what span,.p-index .what span,.tick,.priv,.top .up,figcaption,.back figcaption,.log li,.p-index .log li,.dial p,.p-index .dial p,.rooms p,.p-centro .rooms p,.give p,.steps p,.now span,footer,.doc nav a,.e,.fail p,.g .w,.days .w,.p-index .days .w,.wk small',
'tiny':'.g small,.days small,.p-index .days small,.wk span i'}
BOLD='.btn,.g input:checked+span,.days input:checked+span,.p-index .days input:checked+span,.fail b,.nj b'
def trial():
    o=[tokens()]
    # body text and small text keep the line height of their step only where a line can wrap
    for n,s in MAP.items():
        lh='' if n in('button','tiny') else f'line-height:{TYPE[n][3]}!important;'
        if n in('small','body'): lh=''
        tr=f'letter-spacing:{TYPE[n][4]}em!important' if TYPE[n][4] else ''
        o.append(f'{s}{{font-size:var(--t-{n})!important;{lh}{tr}}}')
    o.append('.log li,.p-index .log li,.dial p,.p-index .dial p,.rooms p,.p-centro .rooms p,.give p,.tick,.fail p,figcaption,.priv{line-height:1.4!important}.doc nav a{line-height:1.25!important}')
    o.append(MAP['subheading']+','+MAP['heading']+'{text-wrap:balance}')
    o.append(BOLD+'{font-weight:600!important}')
    # a title in a half-width column steps down on the tablet, as drawn
    o.append('@media(min-width:701px) and (max-width:1100px){.p-index .pick h2,.p-sobre .who h2{font-size:var(--t-statement)!important}}')
    # the English title fills its half of the page to the last pixel: it may run 24px into the gap (96px)
    o.append('@media(min-width:1280px){.p-index .pick h2{margin-right:-24px}}')
    o.append('.goods img,.gd img,.site,.how figure img,.pub img,.her,.p-sobre .her,.rm,.back figure img{border-radius:var(--r)!important}.gd img{border-radius:var(--r-s)!important}.tick input{border-radius:var(--r-s)!important}')
    o.append('.dusk .reach,.p-index .reach,.p-dar .else li{border-top-color:var(--line)!important}.p-index .else li,.ways>ul>li,footer .a,footer .z{border-top-color:var(--line-n)!important}')
    o.append('.pick .l>p,.p-index .else p,.ways p,.ways .later h2,.days .w,.wk small,.days .off{color:var(--night-q)!important}')
    # focus: one ring, in the colour of the text around it (cream on water, sand scenes and night), never in the colour of the button's own text
    o.append('.ls:focus-visible{outline-width:3px!important}.btn:focus-visible,.g input:focus-visible+span,.days input:focus-visible+span,.chips input:focus-visible+span,.what input:focus-visible+span{outline:3px solid var(--ring,#423235)!important;outline-offset:4px!important}.say,.p-index .pick{--ring:#f4efe6}header .lg:focus-visible svg{outline:3px solid #423235!important;outline-offset:-3px!important}')
    # every section lies 1px over what is above it, or thin lines show at screen scales like 1.25, 2.625 and 2.75; choices have one height
    o.append('.hero+section,.hero+main,.hero+div,.hero+form{position:relative;z-index:4;margin-top:-1px!important}section+section:not(.hero,.doc section),section+main,.top+div,.edge,.river,.river+footer,section+footer,main+footer{position:relative;margin-top:-1px!important}.what span{min-height:50px!important}@media(max-width:700px){.what span{min-height:48px!important}}')
    return '\n/* design system, trial layer */\n'+'\n'.join(o)
COLOUR=(('brown','#423235'),('red','#da2e1b'),('green','#11a461'),('sky','#a9d9ef'),('white','#ffffff'),('yellow','#ffc94d'),('sand','#efe6d6'),('deep','#0f2a36'),
('brown-deep','#291b1d'),('red-pale','#fde5e0'),('red-deep','#9d1a0c'),('green-pale','#d7f4e0'),('green-deep','#036a3c'),('quiet','#655655'),('field-line','#766865'),('field','#fffaf0'),
('line','#42323540'),('line-night','#ffffff33'),('night','#0b1526'),('night-end','#091220'),('cream','#f4efe6'),('night-quiet','#c9cdd6'),('yellow-hover','#ffd873'),('yellow-sending','#ffe3a1'))
GAPS=(4,8,12,16,20,24,32,44,56,72,104); KEEP=(52,)  # 52 is the phone end of the section step
TIE={6:8,10:8,14:12,18:20,22:24,28:24,38:44,64:56,88:72}
# stays as drawn: logos, header and menu, scenes and what stands in them, the calendar grid, the path on Home, the ruler
OFF=re.compile(r'header|nav|\.lg|\.hero|\.ls|\.menu|\.mn \.hd|\.mn\b.*h1|(^|,|\s)\.g$|\.days \.g|\.dial|\.log|\.dusk \.c|\.pan|\.rule|\.ne$|\.wk$|\.say$')
def snap(x):
    if x<=3 or x in GAPS or x in KEEP: return x
    return TIE.get(x) or min(GAPS,key=lambda g:(abs(g-x),-g))
def spacing(css,log=None):
    """every margin, padding and gap in a page's own CSS goes to the nearest of the eleven gaps"""
    def rule(m):
        sel=re.sub(r'/\*.*?\*/','',m[1],flags=re.S).strip()
        if OFF.search(sel): return m[0]
        def dec(d):
            if re.search('calc|clamp|max|min',d[2]): return d[0]
            v=re.sub(r'(?<![\w.-])(\d+(?:\.\d+)?)px',lambda n:f'{snap(float(n[1])):g}px',d[2])
            if v!=d[2] and log is not None: log.append((sel,d[1],d[2],v))
            return d[1]+':'+v
        return m[1]+'{'+re.sub(r'(?<![\w-])((?:margin|padding)(?:-(?:top|bottom|left|right))?|(?:row-|column-)?gap)\s*:\s*([^;}]+)',dec,m[2])+'}'
    return re.sub(r'([^{}@;]+)\{([^{}]*)\}',rule,css)
def theme():
    """the same values as a Tailwind v4 theme, for DESIGN.md"""
    o=['@theme {','  --font-sans: Rosario, sans-serif;','','  --breakpoint-tablet: 43.8125rem; /* 701px */','  --breakpoint-desktop: 68.8125rem; /* 1101px */','  --breakpoint-wide: 80rem; /* 1280px */','']
    for n,(p,d,w,l,t,_) in TYPE.items(): o+=[f'  --text-{n}: {flr(p,d).replace(",",", ")}; /* {p} to {d} */',f'  --text-{n}--line-height: {l};',f'  --text-{n}--font-weight: {w};']+([f'  --text-{n}--letter-spacing: {t}em;'] if t else [])
    o.append(''); names={'margin':'edge','section':'section','ruler':'ruler'}
    for n,(p,d,_) in SPACE.items(): o.append(f'  --spacing-{names[n]}: {fl(p,d).replace(",",", ")}; /* {p} to {d} */')
    o+=['','  --radius-md: 12px;','  --radius-sm: 6px;','']+[f'  --color-{n}: {h};' for n,h in COLOUR]
    o+=['','  --ease-out: cubic-bezier(.23, 1, .32, 1);','  --ease-move: cubic-bezier(.77, 0, .175, 1);','  --ease-day: cubic-bezier(.22, .61, .36, 1);','}']; return '\n'.join(o)
SCR="""<script>(()=>{const R=document.documentElement,H=document.querySelector('.hero'),z=()=>{const w=innerWidth,[b,c]=w>1100?[1440,1440]:w>700?[834,1100]:[390,480],k=Math.min(w,c)/b;R.style.setProperty('--k',k);R.style.setProperty('--c',Math.max(1,w/(b*k)));
if(H){H.style.minHeight='';const S=[...H.querySelectorAll('.say')].find(e=>e.offsetParent!==null||e.getClientRects().length),h=H.getBoundingClientRect(),low=Math.max(...[...S.querySelectorAll('p,.act')].filter(e=>e.getClientRects().length).map(e=>e.getBoundingClientRect().bottom))-h.top+(w>700?52:92);H.style.height='';if(low>H.getBoundingClientRect().height)H.style.setProperty('height',low/k+'px','important')}};
document.querySelectorAll('.shore,.river svg,.far svg,.bank').forEach(e=>e.setAttribute('preserveAspectRatio','none'));z();addEventListener('resize',z);document.fonts.ready.then(z)})()</script>"""
if __name__=='__main__':
    if '--trial' in sys.argv:
        T=sys.argv[sys.argv.index('--trial')+1]; S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../mocks/site'); FL='--fluid' in sys.argv; css=trial()+(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fluid.css'),encoding='utf8').read() if FL else ''); os.makedirs(T+'/en',exist_ok=True); k=0; LOG=[]
        for l in('','en/'):
            for f in os.listdir(os.path.join(S,l)):
                if f.endswith('.html'): s=open(os.path.join(S,l,f),encoding='utf8').read(); s=re.sub(r'(?:/\*[^*]*\*/\s*)?\(\(\)=>\{const z=\(\)=>document\.documentElement\.style\.zoom=.*?\}\)\(\);?','',s,flags=re.S).replace('</body>',SCR+'</body>') if FL else s; s=re.sub(r'(<style[^>]*>)(.*?)(</style>)',lambda m:m[1]+spacing(m[2],LOG)+m[3],s,flags=re.S) if '--no-gaps' not in sys.argv else s; i=s.rindex('</style>'); open(os.path.join(T,l,f),'w',encoding='utf8').write(s[:i]+css+s[i:]); k+=1
        print(k,'pages written to',T,'|',len(set(LOG)),'gaps moved'); open(T+'/gaps.txt','w',encoding='utf8').write('\n'.join(sorted({' | '.join(x) for x in LOG})))
    elif '--css' in sys.argv: print(trial().strip())
    elif '--theme' in sys.argv: print(theme())
    else:
        for n,v in TYPE.items(): print(f'{n:11}',*(f'{at(v[0],v[1],w):5.1f}' for w in(320,390,600,834,1024,1180,1440,1920)),v[2:5])
        for n,v in SPACE.items(): print(f'{n:11}',*(f'{at(v[0],v[1],w):5.1f}' for w in(320,390,600,834,1024,1180,1440,1920)))
