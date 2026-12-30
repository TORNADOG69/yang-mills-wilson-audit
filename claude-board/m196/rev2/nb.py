import itertools, math
from scipy.special import iv
exec(open('/tmp/m196ref/cycenum.py').read().split("mode=sys.argv")[0])
O=(0,0,0,0)
C0=(O,(0,1,2))
# distinct cubes sharing >=1 link with C0, by intersection type
L=cube_links(C0)
nbr={}
for l in L:
    for c in cubes_of_link(l):
        if c==C0: continue
        nbr[c]=len(cube_links(c)&L)
from collections import Counter
print("links per cube",len(L),"cubes per link",len(cubes_of_link((O,0))))
print("distinct link-neighbours",len(nbr),Counter(nbr.values()))
# pairs of cubes sharing exactly one link, union containing L0
L0=(O,0)
pairs=set()
for c1 in cubes_of_link(L0):
    for l in cube_links(c1):
        for c2 in cubes_of_link(l):
            if c2!=c1 and len(cube_links(c1)&cube_links(c2))==1:
                pairs.add(frozenset([c1,c2]))
print("link-glued cube pairs containing L0:",len(pairs))
u=iv(2,1)/iv(1,1); u1=iv(3,1)/iv(1,1)
print("u",u,"u1",u1,"4u^6",4*u**6,"12*4u^6",48*u**6)
for a in [0,.02,.03,.04,.05,.06,.07,1/12]:
    w=4*u**6*math.exp(12*a); r=math.e*132*w; rr=math.e*len(nbr)*w
    s=12*w/(1-r) if r<1 else float('inf'); s2=12*w/(1-rr)
    # true-ish: single cube + pairs
    t=12*w+len(pairs)*(4*u**6)**2*math.exp(23*a)
    print(f"a={a:.3f} r={r:.3f} sector={s:.4f} room={a-s:.4f} | with distinct Delta={len(nbr)}: r={rr:.3f} sector={s2:.4f} room={a-s2:.4f} | 1+2 cubes exact={t:.4f}")
