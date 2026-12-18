# The filtered Wilson watchpoint and the exact finite-circle remainder

18 December 2026. Follow-up to [#209](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/209) and the ordered, phase-averaged target in [#64 §4](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64). This is a conditional reduction, not an interacting Wilson decay estimate.

Fix a positive integer physical shift b on the registered mesh sequence. Use F(t)=B(t-b)+B(t+b)-2B(t) at a fixed period, with the same Hermitian slab insertion and valid buffers. By #209, this is a nonnegative sum of exponentials in t: each ordered spectral pair carries factor 2(cosh(b(E_i-E_j))-1). Thus F is log-convex wherever it is positive (Cauchy–Schwarz). It is either positive throughout the valid interval or identically zero there in the strictly positive transfer case. A single positive filtered ratio F(u+b)/F(u)<=q<1, evaluated at u before the midpoint and aligned to the b-grid, bounds every earlier ratio on that grid by q. A shift of the time origin by the fixed reflection separation in #64 does not change this argument. No denominator from a different period is used.

## Ordered limit: the reference does not need a separate lower bound

Write R(n)=lim B(n)/B(0) with the ordered mesh-then-period limits of #64. Let nu be its phase-averaged spectral probability on lambda=exp(-E) in [0,1]. At fixed n>=b, F(n)/B(0) converges in that same order to

    G(n) = integral lambda^(n-b) (1-lambda^b)^2 dnu(lambda).

Only three of the convergent #64 moments enter this statement; no uniform estimate on the bare normalization is needed. By #64 the selected smeared singleton has nonzero finite positive-energy weight. Therefore there is a continuous nonnegative test supported inside (0,1) with positive selected expectation. Its expectation is continuous in the phase by the polynomial approximation argument in #64; phase full support gives positive averaged weight and hence G(b)>0. This uses the hypotheses of #64, not a finite-period assumption about B's plateau.

Sufficient hypothesis: for every integer k>=1, on all sufficiently late extracted periods (depending on k) and all sufficiently fine meshes at each such period, find one valid aligned watchpoint u>=b+kb with positive F(u) and F(u+b)/F(u)<=q with the same q<1. The watchpoint may depend on mesh and period; the readings that pass to the limit do not. Telescoping the earlier ratios and then taking the ordered limits proves G(b+kb)<=q^k G(b). If the selected phase has any energy in (0,-log(q)/b), choose a nonnegative continuous spectral test supported on a compact subinterval of (q^(1/b),1) giving positive selected expectation. The filter is bounded below there and phase full support gives a lower bound c L^(kb), L>q^(1/b). This contradicts the ordered estimate. The spectral edge comparison of #64 gives a full selected gap of at least -log(q)/(2b). This argument does not identify the selected phase with the mixture. It also does not infer a good raw periodic ratio from a good filtered one.

## Exact finite-circle remainder

If m is the midpoint on the same b-grid, and symmetry gives B(m+b)=B(m-b), set L=(m-t)/b a nonnegative integer. For L>=1, successive differences B(v)-B(v+b) obey

    B(t)-B(m) = sum_(j=1)^(L-1) j F(t+jb) + (L/2) F(m).

Proof: the last slope equals F(m)/2 by symmetry. Each earlier slope is that last slope plus the intervening second differences. Sum the L slopes. Thus the contrast determines every raw value above the midpoint, with an explicit positive boundary term, but cannot determine B(m). In particular dropping the boundary term on a finite torus is unjustified. The result extends to any symmetric sequence for which the readings exist.

## Exact checks (Python)

    from itertools import product
    checks = sums = 0
    for m,x,y,z,w in product(range(3,9),range(1,5),range(1,5),range(1,5),range(1,4)):
        T = 2*m
        B = lambda t: 3+w*(x**t*y**(T-t)+y**t*x**(T-t)) + x**t*z**(T-t)+z**t*x**(T-t)
        F = lambda t: B(t-1)+B(t+1)-2*B(t)
        for t in range(2,m):
            assert F(t)**2 <= F(t-1)*F(t+1)
            assert F(t+1)*F(m-1) <= F(t)*F(m)
            checks += 1
        for t in range(1,m):
            L = m-t
            assert 2*(B(t)-B(m)) == L*F(m)+2*sum(j*F(t+j) for j in range(1,L))
            sums += 1
    assert (checks,sums) == (4032,5184)

Remaining Wilson input: prove a uniform q<1 for the same actual filtered measurements at sufficiently late physical watchpoints under the ordered quantifiers. Positivity, the filter, and the exact finite-circle identity do not prove this input.
