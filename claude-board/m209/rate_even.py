# M209: effect of the even integer-spin sector on M204's rate. Each polymer X gets a factor <= exp(g|X|), g = q(u''), u'' = .245 gamma^4 (1-3q'')^-2.
import math
uu=0.24019; up=.35; q=.0105; fv=1.00202   # fv: M205 sec 2 higher half-integer spins
def S(x,g):
    r=2**(1/3)*(uu/up)*(math.exp(x)/(1-3*q))**2*fv**(4/3)*math.exp(g)
    if r>1: return float('inf')
    return 48*uu**6*math.exp(12*x)*fv**8*math.exp(6*g)+3*(q-4*up**6*(1-3*q)**12)*r**10
gam=0.9437; upp=.245*gam**4
print("u'' = %.4f (before (1-3q'')^-2)"%upp)
for lab,g in (("no even integer sector",0.0),("g = q(.196) ~ 2.0e-4 (N, MC 8^4)",2.0e-4),("g = q(.35) <= .0105 (Griffiths monotone, uses (Fq) only)",.0105)):
    b=max((x*1e-5-S(x*1e-5,g),x*1e-5) for x in range(1,8000)); print("%s: mu_max=%.5f at x=%.5f"%(lab,b[0],b[1]))
