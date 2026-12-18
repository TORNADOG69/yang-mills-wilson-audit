# Same-period backward certificate for the Wilson shear watchpoint

2026-12-18. Exact finite-cutoff positive-transfer inequality, not a Wilson decay estimate or a continuum gap proof. See [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64) for the target and [#206](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/206) for the spectator obstruction when shortening the total period. Here the period is fixed.

Let B(t)=Tr(exp(-tH) A exp(-(T-t)H) A) for a Hermitian insertion A and a self-adjoint H with finite indicated traces. Take B(t)>0, b>0, h=T/2-t>=b and t-2b>=0; when using a supported insertion, all times must leave the required buffers. Put r=B(t-b)/B(t), s=B(t-2b)/B(t), D=1-B(t+b)/B(t). Then

    (r-1)^2/(s+r-2) <= D <= r-1,

with zero on the left if the denominator is zero. Only three readings at or before t are needed for the lower bound. With a decoupled spectator and insertion A tensor identity, every B gets the same factor Tr(exp(-T H_spectator)); this cancels exactly.

## Proof

Pair the two ordered terms with energy difference Δ=|E_i-E_j|. Their dependence on t is proportional to cosh(hΔ); normalize the paired weights at t to probability μ. Let z=bΔ, x=hΔ, X=cosh z, k=cosh(x-z)/cosh x, Y=cosh(x+z)/cosh x, Z=cosh(x+2z)/cosh x. Then D=Eμ(1-k), r=EμY, s=EμZ. Log-convexity of cosh gives Yk>=1 and Y²<=Z. The condition x>=z gives k<=1/X (use tanh x>=tanh z). Hence Y-1=2(X-1)+(1-k)<=(2X+1)(1-k)<=(Y+2)(1-k), since Y+k=2X and k<=1. Integrating Y>=1/k gives the upper bound. Cauchy-Schwarz gives the lower bound:

    (Eμ(Y-1))² <= Eμ[(Y-1)/(Y+2)] Eμ[(Y-1)(Y+2)] <= D (s+r-2).

## What remains

On a family of physical watchpoints, r>=1+η and s<=M imply D>=η²/(2M-2), using r<=s. On each circle log-convexity of B makes B(t-2b)/B(t) nonincreasing with t, so an upper bound at one fixed early reference time supplies M for every later watchpoint. One still has to justify that upper bound along the required ordered-limit sequence (e.g. convergence of both normalized reference correlations to finite values with positive denominator). More importantly, one needs the uniform floor on r-1 for the actual registered shear. If both bounds hold at arbitrarily late valid watchpoints on an ordered-limit sequence, log-convexity transfers the forward ratio bound to earlier steps there. This is a criterion, not a proof of either Wilson input.

An earlier rise alone is insufficient: put μ mass 1/(Y(L)-1) on Δ=L and the rest on Δ=0, for large L. Then r=2 but D<=1/(Y(L)-1)→0 and s diverges. Two orthogonal two-state blocks with energies (0,0) and (0,L), off-diagonal Hermitian insertions, and squared amplitudes chosen to give those paired weights realize the marks. This is a toy counterexample to omitting the second earlier reading, not a Wilson counterexample.

## Reproducer (2,744 exact rational cases)

~~~python
from fractions import Fraction as Q
from itertools import product
def c(q,n): return (q**n+q**(-n))/2
def data(q,h): return [c(q,h+j)/c(q,h) for j in (-1,1,2)]
n=0
for h,a,b,w in product(range(1,9),range(1,8),range(1,8),range(1,8)):
    x=data(Q(a,8),h); y=data(Q(b,8),h)
    k,r,s=[(w*u+(8-w)*v)/8 for u,v in zip(x,y)]
    d=1-k
    assert 0<=d<=r-1 and (r-1)**2<=d*(s+r-2)
    n+=1
print(n)
~~~
