# B66: checks of Dot's 3^3 staple-moment chain. (1) every pair of the 4 staples of a link closes a 6-link loop with two
# mutually co-plaquette-free links; (2) r2=I3/I1 <= k^2/24 and sup_{[1,4]} r2^3/k^2 vs .00252; (3) arithmetic of the chain.
import itertools
from mpmath import mp, besseli, mpf
mp.dps=30
n=3
def sh(x,a,s=1): y=list(x); y[a]=(y[a]+s)%n; return tuple(y)
def L(x,a): return (x,a)
def plaq_links(x,a,b): return {L(x,a),L(sh(x,a),b),L(sh(x,b),a),L(x,b)}
allp=[plaq_links(x,a,b) for x in itertools.product(range(n),repeat=3) for a in range(3) for b in range(a+1,3)]
def copl(e,f): return any(e in p and f in p for p in allp)
x0=(0,0,0); a=0; e=L(x0,a)
staples=[]
for b in (1,2):
    for s in (1,-1):
        p=[q for q in allp if e in q and any(l[1]==b for l in q) and (L(x0,b) in q if s==1 else L(sh(x0,b,-1),b) in q)]
        assert len(p)==1; staples.append(frozenset(p[0]-{e}))
ok=True
for S,T in itertools.combinations(staples,2):
    loop=S|T; assert len(loop)==6
    pairs=[(f,g) for f,g in itertools.combinations(sorted(loop),2) if not copl(f,g)]
    ok&= len(pairs)>0
    print("staple pair: 6-loop, co-plaquette-free link pairs:",len(pairs))
print("(1) every staple pair has a co-plaquette-free pair:",ok)
r2=lambda k: besseli(3,k)/besseli(1,k)
print("(2) r2(4)^3/16 =",mp.nstr(r2(4)**3/16,12),"; sup on grid [1,4]:", mp.nstr(max(r2(mpf(1)+3*mpf(i)/3000)**3/(mpf(1)+3*mpf(i)/3000)**2 for i in range(3001)),12))
print("    max r2(k)/(k^2/24) on (0,4]:", mp.nstr(max(r2(mpf(i)/1000)/((mpf(i)/1000)**2/24) for i in range(1,4001)),12))
rho=besseli(2,4)/besseli(1,4); print("(3) rho=r1(4)=",mp.nstr(rho,10)," Ek^2<=4+12rho^2=",mp.nstr(4+12*rho**2,13))
Er23=mpf('0.00252')*(4+12*mpf('0.658048')**2); print("    E r2^3 <=",mp.nstr(Er23,15)," E chi^2 <=",mp.nstr(1+3*Er23,12))
r1=besseli(2,1)/besseli(1,1); print("    r1(1)=",mp.nstr(r1,12)," 27 r1^6 (E chi^2)^2 =",mp.nstr(27*mpf('0.2402')**6*(1+3*Er23)**2,10))
print("    L >= 1+81*4*r1^6 =",mp.nstr(1+324*r1**6,12),"  E target .00875 L^2 =",mp.nstr(mpf('0.00875')*(1+324*r1**6)**2,12))
