import math
def lin(h): v=[int(h[i:i+2],16)/255 for i in(1,3,5)]; return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v]
def L(h): r=lin(h); return .2126*r[0]+.7152*r[1]+.0722*r[2]
def cr(a,b): a,b=L(a),L(b); return (max(a,b)+.05)/(min(a,b)+.05)
def ok(h):
    r,g,b=lin(h); l=(.4122214708*r+.5363325363*g+.0514459929*b)**(1/3); m=(.2119034982*r+.6806995451*g+.1073969566*b)**(1/3); s=(.0883024619*r+.2817188376*g+.6299787005*b)**(1/3)
    A=1.9779984951*l-2.4285922050*m+.4505937099*s; B=.0259040371*l+.7827717662*m-.8086757660*s
    return (.2104542553*l+.7936177850*m-.0040720468*s, math.hypot(A,B), math.degrees(math.atan2(B,A))%360)
def hexo(Lv,C,H):
    while True:
        a,b=C*math.cos(math.radians(H)),C*math.sin(math.radians(H)); l=(Lv+.3963377774*a+.2158037573*b)**3; m=(Lv-.1055613458*a-.0638541728*b)**3; s=(Lv-.0894841775*a-1.2914855480*b)**3
        r=[4.0767416621*l-3.3077115913*m+.2309699292*s,-1.2684380046*l+2.6097574011*m-.3413193965*s,-.0041960863*l-.7034186147*m+1.7076147010*s]
        if all(-1e-4<=x<=1.0001 for x in r) or C<.002: break
        C-=.002
    return '#'+''.join('%02x'%round(255*(12.92*x if x<=.0031308 else 1.055*x**(1/2.4)-.055)) for x in [min(1,max(0,x)) for x in r])
if __name__=='__main__':
    for n,h in dict(logo_brown='#423235',logo_red='#da2e1b',logo_green='#11a461',logo_blue='#a9d9ef',site_ink='#0f2a36',site_night='#091220',site_action='#ffc94d',site_sand='#efe6d6',site_disc='#f3eee0').items():
        o=ok(h); print(f'{n:12} {h} L{o[0]:.3f} C{o[1]:.3f} H{o[2]:.0f}  on white {cr(h,"#ffffff"):.1f}  on sand {cr(h,"#efe6d6"):.1f}  white text on it {cr("#ffffff",h):.1f}')
