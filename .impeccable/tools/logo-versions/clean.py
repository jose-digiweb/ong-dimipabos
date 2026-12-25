"""Fits clean curves through the worked-out outlines and writes every version as SVG. Usage: python3 clean.py <folder>"""
import json,math,re,sys
from shapes import cmds,R
OUT=sys.argv[1]; raw=json.load(open('raw.json'))
def flat(d):
    subs=[];cur=None
    for c,v in re.findall(r'([MLCQZ])([^MLCQZ]*)',d):
        n=[float(x) for x in v.split()]
        if c=='M': cur=[(n[0],n[1])]; subs.append(cur)
        elif c=='L': 
            x0,y0=cur[-1]; k=max(1,int(math.hypot(n[0]-x0,n[1]-y0)/2)); cur+=[(x0+(n[0]-x0)*i/k,y0+(n[1]-y0)*i/k) for i in range(1,k+1)]
        elif c in 'CQ':
            p0=cur[-1]
            if c=='Q': q=(n[0],n[1]);e=(n[2],n[3]); a=tuple(p0[i]+2/3*(q[i]-p0[i]) for i in(0,1)); b=tuple(e[i]+2/3*(q[i]-e[i]) for i in(0,1))
            else: a,b,e=(n[0],n[1]),(n[2],n[3]),(n[4],n[5])
            L=math.dist(p0,a)+math.dist(a,b)+math.dist(b,e); k=max(2,int(L/2))
            for i in range(1,k+1):
                t=i/k;u=1-t; cur.append(tuple(u**3*p0[j]+3*u*u*t*a[j]+3*u*t*t*b[j]+t**3*e[j] for j in(0,1)))
    r=[]
    for s in subs:
        q=[s[0]]
        for p in s[1:]:
            if math.dist(p,q[-1])>.25: q.append(p)
        if len(q)>1 and math.dist(q[0],q[-1])<.25: q.pop()
        ar=abs(sum(q[i][0]*q[(i+1)%len(q)][1]-q[(i+1)%len(q)][0]*q[i][1] for i in range(len(q)))/2)
        if len(q)>3 and ar>14: r.append(q)     # specks go
    return r
def unit(x,y): l=math.hypot(x,y) or 1; return x/l,y/l
def corners(q,span=3.5,deg=38):
    n=len(q); S=[0]
    for i in range(n): S.append(S[-1]+math.dist(q[i],q[(i+1)%n]))
    ang=[0]*n
    for i in range(n):
        a=i;l=0
        while l<span: l+=math.dist(q[a%n],q[(a-1)%n]); a-=1
        b=i;l=0
        while l<span: l+=math.dist(q[b%n],q[(b+1)%n]); b+=1
        u=unit(q[i][0]-q[a%n][0],q[i][1]-q[a%n][1]); v=unit(q[b%n][0]-q[i][0],q[b%n][1]-q[i][1])
        ang[i]=math.degrees(math.acos(max(-1,min(1,u[0]*v[0]+u[1]*v[1]))))
    out=[]
    for i in range(n):
        if ang[i]<deg: continue
        ok=True
        for sgn in(1,-1):
            j=i;l=0
            while l<span:
                l+=math.dist(q[j%n],q[(j+sgn)%n]); j+=sgn
                if ang[j%n]>ang[i] or (ang[j%n]==ang[i] and sgn<0): ok=False;break
        if ok: out.append(i)
    return out
def bez(b,t): u=1-t; return tuple(u**3*b[0][j]+3*u*u*t*b[1][j]+3*u*t*t*b[2][j]+t**3*b[3][j] for j in(0,1))
def gen(p,u,t1,t2):
    c00=c01=c11=x0=x1=0; a,z=p[0],p[-1]
    for q,t in zip(p,u):
        b0,b1,b2,b3=(1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3
        A=(t1[0]*b1,t1[1]*b1);B=(t2[0]*b2,t2[1]*b2)
        c00+=A[0]**2+A[1]**2;c01+=A[0]*B[0]+A[1]*B[1];c11+=B[0]**2+B[1]**2
        T=(q[0]-(a[0]*(b0+b1)+z[0]*(b2+b3)),q[1]-(a[1]*(b0+b1)+z[1]*(b2+b3)))
        x0+=A[0]*T[0]+A[1]*T[1];x1+=B[0]*T[0]+B[1]*T[1]
    det=c00*c11-c01*c01; L=math.dist(a,z)
    if abs(det)>1e-9: al,ar=(x0*c11-x1*c01)/det,(c00*x1-c01*x0)/det
    else: al=ar=0
    if al<L*1e-3 or ar<L*1e-3 or al>4*L or ar>4*L: al=ar=L/3
    return [a,(a[0]+t1[0]*al,a[1]+t1[1]*al),(z[0]+t2[0]*ar,z[1]+t2[1]*ar),z]
def repar(b,p,u):
    d1=[tuple(3*(b[i+1][j]-b[i][j]) for j in(0,1)) for i in range(3)]; d2=[tuple(2*(d1[i+1][j]-d1[i][j]) for j in(0,1)) for i in range(2)]; r=[]
    for q,t in zip(p,u):
        v=1-t;P=bez(b,t);D=tuple(v*v*d1[0][j]+2*v*t*d1[1][j]+t*t*d1[2][j] for j in(0,1));E=tuple(v*d2[0][j]+t*d2[1][j] for j in(0,1))
        n=(P[0]-q[0])*D[0]+(P[1]-q[1])*D[1]; m=D[0]**2+D[1]**2+(P[0]-q[0])*E[0]+(P[1]-q[1])*E[1]
        r.append(min(1,max(0,t-n/m)) if abs(m)>1e-9 else t)
    return r
def tang(p,i,sgn,k=4):
    j=max(0,min(len(p)-1,i+sgn*k)); return unit(p[j][0]-p[i][0],p[j][1]-p[i][1])
def fit(p,t1,t2,err):
    if len(p)<3 or math.dist(p[0],p[-1])<1.2 and len(p)<5: L=math.dist(p[0],p[-1])/3; return [[p[0],(p[0][0]+t1[0]*L,p[0][1]+t1[1]*L),(p[-1][0]+t2[0]*L,p[-1][1]+t2[1]*L),p[-1]]]
    S=[0]
    for a,b in zip(p,p[1:]): S.append(S[-1]+math.dist(a,b))
    u=[s/S[-1] for s in S]
    for _ in range(12):
        b=gen(p,u,t1,t2); e=[math.dist(bez(b,t),q) for t,q in zip(u,p)]; m=max(range(len(p)),key=e.__getitem__)
        if e[m]<err: return [b]
        if e[m]>err*12: break
        u=repar(b,p,u)
    m=max(1,min(len(p)-2,m)); a=max(0,m-3);z=min(len(p)-1,m+3); c=unit(p[a][0]-p[z][0],p[a][1]-p[z][1])
    return fit(p[:m+1],t1,c,err)+fit(p[m:],(-c[0],-c[1]),t2,err)
def straight(p,tol=.22):
    a,z=p[0],p[-1];L=math.dist(a,z)
    return L>1 and all(abs((z[0]-a[0])*(a[1]-q[1])-(a[0]-q[0])*(z[1]-a[1]))/L<tol for q in p)
def clean(d,err=.3):
    out=[]
    for q in flat(d):
        c=corners(q); closed=not c
        if closed: c=[0]
        q=q[c[0]:]+q[:c[0]]; c=[i-c[0] for i in c]+[len(q)]; q=q+[q[0]]
        out.append(('M',list(q[0])))
        for a,b in zip(c,c[1:]):
            p=q[a:b+1]
            if straight(p): out.append(('L',list(p[-1]))); continue
            if closed: t=unit(q[1][0]-q[-2][0],q[1][1]-q[-2][1]); t1,t2=t,(-t[0],-t[1])
            else: t1,t2=tang(p,0,1,2),tang(p,len(p)-1,-1,2)
            out+=[('C',[v for pt in s[1:] for v in pt]) for s in fit(p,t1,t2,err)]
        out.append(('Z',[]))
    return out
def tr(c,t): return [(k,[round(x*t[2]+t[i%2],2) for i,x in enumerate(v)]) for k,v in c]
def rd(c): return [(k,[round(x,2) for x in v]) for k,v in c]
def num(x): return ('%.1f'%x).rstrip('0').rstrip('.').replace('-0','0') if abs(x)<.05 else ('%.1f'%x).rstrip('0').rstrip('.')
def d(c): return ''.join(k+' '.join(num(x) for x in v) for k,v in c)
BR,RED,GR,LB,WH='#423235','#da2e1b','#11a461','#a9d9ef','#ffffff'
F={}
for key,sfx in (('grande',''),('pequeno','-pequeno')):
    r=R[key];t=r['t'];w=raw[key]; I=[0,0,1]
    name,mot=(rd(clean(w['bold'],.12)) if sfx else rd(r['name'])),rd(r['motto']); line=rd(clean(w['line'],.15))
    white,face,ink,light=[tr(clean(w[k]),t) for k in('white','face','ink','light')]
    brown,lines,heart=[tr(r[k],t) for k in('brown','lines','heart')]; brain,hand=tr(r['brain'],t),tr(r['hand'],t)
    n='logo-redondo'+sfx
    F[n+'-fundo-claro']=[(RED,'nonzero',name),(GR,'nonzero',mot),(LB,'nonzero',line),(WH,'nonzero',brain),(WH,'nonzero',hand),(BR,'evenodd',brown),(BR,'nonzero',lines),(RED,'nonzero',heart)]
    F[n+'-fundo-escuro']=[(WH,'nonzero',name),(WH,'nonzero',mot),(LB,'nonzero',line),(WH,'nonzero',white),(BR,'evenodd',face),(RED,'nonzero',heart)]
    # the heart is always red (jose, 2026-12-24); the -1cor files are for one real ink, and white on red
    F[n+'-branco']=[(WH,'nonzero',name),(WH,'nonzero',mot),(WH,'nonzero',line),(WH,'evenodd',light),(RED,'nonzero',heart)]
    F[n+'-branco-1cor']=[(WH,'nonzero',name),(WH,'nonzero',mot),(WH,'nonzero',line),(WH,'evenodd',ink)]
    def one(col,h): return [(col,'nonzero',name),(col,'nonzero',mot),(col,'nonzero',line),(col,'evenodd',brown),(col,'nonzero',lines),(h,'nonzero',heart)]
    F[n+'-preto']=one('#000000',RED); F[n+'-preto-1cor']=one('#000000','#000000'); F[n+'-castanho-1cor']=one(BR,BR)
for n,L in F.items():
    L=[l for l in L if l[2]]; F[n]=L
    open(f'{OUT}/{n}.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" role="img" aria-label="DI MI PA BÔS"><title>DI MI PA BÔS</title>'+''.join(f'<path fill="{c}"'+(' fill-rule="evenodd"' if e=='evenodd' else '')+f' d="{d(p)}"/>' for c,e,p in L)+'</svg>\n')
    print(n,'points',sum(len(p) for _,_,p in L))
json.dump(F,open('layers.json','w'))
