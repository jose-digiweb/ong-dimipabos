"""Reads the accepted logo files and hands their shapes to build.swift (arcs become curves)."""
from parts import *
import json,math,re
def arc(x1,y1,rx,ry,phi,fa,fs,x2,y2):
    phi=math.radians(phi); c,s=math.cos(phi),math.sin(phi); dx,dy=(x1-x2)/2,(y1-y2)/2
    a=c*dx+s*dy; b=-s*dx+c*dy; l=a*a/rx/rx+b*b/ry/ry
    if l>1: rx*=math.sqrt(l); ry*=math.sqrt(l)
    q=max(0,(rx*rx*ry*ry-rx*rx*b*b-ry*ry*a*a)/(rx*rx*b*b+ry*ry*a*a)); k=(-1 if fa==fs else 1)*math.sqrt(q)
    cxp,cyp=k*rx*b/ry,-k*ry*a/rx; cx=c*cxp-s*cyp+(x1+x2)/2; cy=s*cxp+c*cyp+(y1+y2)/2
    t1=math.atan2((b-cyp)/ry,(a-cxp)/rx); t2=math.atan2((-b-cyp)/ry,(-a-cxp)/rx); d=t2-t1
    if fs and d<0: d+=2*math.pi
    if not fs and d>0: d-=2*math.pi
    n=max(1,math.ceil(abs(d)/(math.pi/2)-1e-6)); h=d/n; al=4/3*math.tan(h/4); out=[]
    P=lambda t:(cx+rx*math.cos(t)*c-ry*math.sin(t)*s, cy+rx*math.cos(t)*s+ry*math.sin(t)*c)
    T=lambda t:(-rx*math.sin(t)*c-ry*math.cos(t)*s, -rx*math.sin(t)*s+ry*math.cos(t)*c)
    for i in range(n):
        a0,a1=t1+i*h,t1+(i+1)*h; p0,p1,d0,d1=P(a0),P(a1),T(a0),T(a1)
        out.append(('C',[p0[0]+al*d0[0],p0[1]+al*d0[1],p1[0]-al*d1[0],p1[1]-al*d1[1],p1[0],p1[1]]))
    return out
def cmds(d):
    out=[]; cur=(0,0); start=(0,0)
    for c,a in re.findall(r'([MLCAZ])([^MLCAZ]*)',d):
        n=[float(v) for v in re.findall(r'-?\d*\.?\d+(?:e-?\d+)?',a)]
        if c=='Z': out.append(('Z',[])); cur=start; continue
        k={'M':2,'L':2,'C':6,'A':7}[c]
        for i in range(0,len(n),k):
            v=n[i:i+k]
            if c=='A': out+=arc(*cur,v[0],v[1],v[2],int(v[3]),int(v[4]),v[5],v[6])
            else: out.append(('L' if c=='M' and i else c,v))
            cur=(v[-2],v[-1])
            if c=='M' and i==0: start=cur
    return out
R={}
for key,sm in (('grande',False),('pequeno',True)):
    p=pieces(sm); tx,ty,sc=[float(v) for v in re.findall(r'-?\d*\.\d+|-?\d+',p['g'])][:3]
    R[key]=dict(t=[tx,ty,sc],s0=cmds(p['subs'][0]),**{k:cmds(p[k]) for k in ('name','line','brain','hand','brown','lines','heart')})
    R[key]['motto']=[] if sm else cmds(p['motto'])
json.dump(R,open('shapes.json','w'))
