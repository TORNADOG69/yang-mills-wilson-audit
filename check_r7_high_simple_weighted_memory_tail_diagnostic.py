from fractions import Fraction as F
# Exact outward Collatz bounds from W=10 finite side-4 state checker
r=F(2402,10000); s=F(778,1000); eta=F(4505867580,10**9); lam=F(4377414400,10**9)
assert s*s>=F(605,1000)
sumq=5909511115423617480; qmin=195615238279
qminw=242868530470
vs=F(100);vp=F(110);ws=1/s;wp=s
assert ws*vs>=wp*vp
old=max((ws*vs+4*wp*vp)/vs,(2*ws*vs+3*wp*vp)/vp)
pref=(2*ws*vs+4*wp*vp)*old**9/min(vs,vp)
def NA(L): return F(32*sumq,L*qmin)*eta**(L-10)
def BW(K): return F(32,K)*pref*F(10**12,qminw)*lam**(K-10)
def bound(D):
 return sum(16*NA(L)*(r*s)**L*BW(K)*r**K*(1 if L==K else 2)
            for L in range(D,65,2) for K in range(D,L+1,2))
print('product growth rate',(r*s*eta*r*lam),float(r*s*eta*r*lam))
for D in (20,30,40,50,58,60,64):print(D,float(bound(D)))
# this is a valid geometric bound but must be measured against actual seed budget, not merely convergent
