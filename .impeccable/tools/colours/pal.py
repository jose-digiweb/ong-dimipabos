from c import *
def shade(h,L,c=1): o=ok(h); return hexo(L,o[1]*c,o[2])
LOGO=dict(brown='#423235',red='#da2e1b',green='#11a461',blue='#a9d9ef',white='#ffffff')
P=dict(LOGO,brown_deep=shade('#423235',.24),red_deep=shade('#da2e1b',.45,.8),green_deep=shade('#11a461',.46,.75),blue_deep=shade('#a9d9ef',.27,.68),
 red_pale=shade('#da2e1b',.94,.13),green_pale=shade('#11a461',.94,.27),blue_pale=shade('#a9d9ef',.95,.4),yellow='#ffc94d',sand='#efe6d6')
if __name__=='__main__':
    for k,v in P.items(): o=ok(v); print(f'{k:11}{v} L{o[0]:.2f} C{o[1]:.3f} H{o[2]:.0f}')
    T=['brown','red','red_deep','green','green_deep','blue_deep','white','yellow','blue']; B=['white','sand','blue_pale','blue','green_pale','red_pale','yellow','brown','blue_deep','green_deep','red_deep','red']
    print(' '*11+''.join(f'{b[:9]:>10}' for b in B))
    for t in T: print(f'{t:11}'+''.join(f'{cr(P[t],P[b]):10.1f}' for b in B))
