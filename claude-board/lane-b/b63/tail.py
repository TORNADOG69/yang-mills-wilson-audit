# B63: independent recomputation of Dot's matching-polynomial far simple tail (floating, high precision, with
# exact counts where known). Uses Dot's cited inputs r1<=.2402, ||r2||<=.275 as stated; checks the combinatorics.
from mpmath import mp, mpf, binomial, factorial, findroot, log, exp, ceil
mp.dps=40
def Z(t): return sum(binomial(6,j)**2*factorial(j)*t**j for j in range(7))
def Mk_bound(k):
    # minimize Z(t)^(16/3)/t^k over t>0 via derivative in log t
    f=lambda u: (mpf(16)/3)*log(Z(exp(u)))-k*u
    best=None
    for u0 in [x/4 for x in range(-40,40)]:
        v=f(mpf(u0)); best=v if best is None or v<best else best
    # refine
    import mpmath
    g=lambda u: mpmath.diff(f,u)
    try:
        us=[mpf(x/4) for x in range(-40,40)]; um=min(us,key=f); u=findroot(g,um); best=min(best,f(u))
    except Exception: pass
    return exp(best)
def N_bound(L):
    k=L//2
    mb=Mk_bound(k)*mpf(120)**(mpf(k)/5)/2
    nb=mpf(64*6)*mpf(5)**(L-2)/(2*L)
    return min(mb,nb), mb, nb
exact={12:12226560,14:203258880,16:3257746560,18:50170598400}
for L in (12,14,16,18):
    b,mb,nb=N_bound(L); print("L",L,"exact",exact[L],"matching bound %.4g"%mb,"NB bound %.4g"%nb)
r1=mpf('0.2402'); 
def V(L): return 1+3*mpf('0.275')**int(ceil(mpf(L)/7))
for L0 in (54,56,58,60):
    tr=sum(N_bound(L)[0]*r1**L*V(L) for L in range(L0,400,2))
    print("L>=%d trace %.9g HS2 %.6g"%(L0,tr,tr*tr))
