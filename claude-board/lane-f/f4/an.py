import re,math,collections
d=collections.defaultdict(list)
extra="""g 2 L 8 beta 2.500 bs2 0.00 bm2 0.000 W 0.03441 0.00130
g 2 L 8 beta 2.500 bs2 16.00 bm2 4.000 W 0.01005 0.00124
g 2 L 8 beta 2.500 bs2 4.00 bm2 1.000 W 0.01769 0.00139
g 2 L 8 beta 2.500 bs2 8.00 bm2 2.000 W -0.00447 0.00132
g 1 L 8 beta 2.000 bs2 0.00 bm2 0.000 W 0.39231 0.00276
g 1 L 8 beta 2.000 bs2 16.00 bm2 4.000 W -0.23836 0.00340
g 1 L 8 beta 2.000 bs2 4.00 bm2 1.000 W 0.21585 0.00360
g 1 L 8 beta 2.000 bs2 8.00 bm2 2.000 W -0.17154 0.00396"""
for l in (open('out.txt').read()+extra).splitlines():
    t=l.split()
    if len(t)>12: d[(t[1],t[5],float(t[7]))].append((float(t[11]),float(t[12])))
def c(k):
    w=[1/e**2 for _,e in d[k]];return sum(x*y for (x,_),y in zip(d[k],w))/sum(w),sum(w)**-.5
for g,b,f in sorted(d):
    if f:
        a,ea=c((g,b,f));z,ez=c((g,b,0.0));r=a/z;er=math.hypot(ea/z,r*ez/z)
        print(f"group {'SU2' if g=='2' else 'U1'} beta {b} bs2 {f}: W_b/W_0 = {r:.3f}({er:.3f})  cos(bm2) = {math.cos(f/4):.3f}")
