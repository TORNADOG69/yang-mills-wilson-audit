# Quadratic sources injected at every flat blocking step: a geometric sum
Dec 16, 2026. Follow-up to [#181](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/181), [#182](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/182), [#183](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/183).

**Result.** For the exact real flat comb on quadratic forms, suppose that after each step a Hermitian gauge-null source E_j is injected, satisfying ±E_j≤ε_j W² in that step's coarse units. For a sufficiently small depth-independent sup ε_j, the resulting actions remain uniformly comparable to W, and their difference from the unforced tree-level action at depth n is at most
```
±(A_n−Q_n) ≤ K [Σ_(j=1)^n 4^(-(n-j)) ε_j] W².
```
This is a deterministic all-depth real-symbol stability lemma. In particular, sources with their marginal quadratic term already removed do not accumulate linearly with depth. It is not a proof that the actual interacting Wilson remainder, on the retained scales, produces such an E_j, nor a bound in a single invariant weighted analytic norm.

## A baseline-independent suppression estimate

Let B_L be exact hard straight-comb blocking, minimizing modulo gradients, and use W for the Wilson form at whichever scale is indicated. Fix any two fine gauge-null Hermitian forms F,G with c W≤F,G≤b W and ±(F−G)≤ε W², for constants c>0 and b finite. Use the #182 unitary Fourier representation at k≠0. On each fine alias add the fine gradient penalty d_m d_m* (with d_m the fine forward difference). By gradient telescoping its presence does not change the quotient minimum. The resulting A_m has inverse norm at most 1/(min(c,1)λ_m). In the minimizing lift z_m=A_m^-1 B_m* B_L(F)y (or G in place of F), exact alias Parseval gives Σ_m B_m B_m*≤L^-2 I. Thus
```
Σ_m λ_m² ||z_m||² ≤ [b C0 / min(c,1)]² L^-2 y*W² y,
C0=(π/2)^12,
```
where B_L(F), B_L(G)≤b B_L(W)≤b C0 W by variational comparison and #173. Each coarse form kills the coarse gradient; its norm on the transverse space is bounded by b C0 λ_coarse. Compare opposing minimizing lifts as trials, as in #182. This proves
```
±(B_L(F)−B_L(G)) ≤ K(c,b) ε L^-2 W².
```
The zero mode costs zero by constant lifts (F,G vanish at fine momentum zero). The estimate uses neither translation-invariant isotropy beyond the actual comb nor a complex-momentum bound on F,G, but it does use translation-invariant symbols and the exact feasible coarse classes. Positive finite coefficients, not formal expansions, are being minimized.

## Telescoping and the bootstrap

Let A_0=W and A_j=B_2(A_(j-1))+E_j. Pure minimization composes, B_(2^r)∘B_(2^s)=B_(2^(r+s)), since the next coarse constraint is imposed on the previous coarse class and both infima are taken over the same concatenated feasible lifts. This does not require the nonlinear map B to be additive. For a fixed n telescope actual differences:
```
A_n−Q_n =
  Σ_(j=1)^n [ B_(2^(n-j))(A_j) − B_(2^(n-j))( B_2(A_(j-1)) ) ].
```
The equality follows by substituting the composition in the second term; all consecutive terms cancel. Apply the baseline-independent estimate to each pair.

For a closed choice of constants, use the induction target ½ W≤A_j≤(C0+1)W, and the tree comparisons W≤Q_j≤C0 W from #172/#173. Assume the target through n−1. By order preservation ½ W≤B_2 A_(n-1)≤(C0+1) C0 W. Since W²≤16W, take barε=max_j ε_j≤1/64; then A_n provisionally lies between ¼ W and b W with b=(C0+1)C0+1. The same provisional interval covers every earlier pair in the telescope. With c=1/4 and K=K(c,b), the bound is ≤(4/3)K barε W². Taking also 16(4/3)K barε≤1/2 makes this ≤½W and closes the target against Q_n. This gives an explicit sufficient smallness threshold (not an optimized useful physical constant) and gives the displayed sharper history-dependent sum. If an injection contains κ_j W, it must be handled as a running quadratic term, not included in these E_j. The argument as stated does not track changing overall coupling or anisotropic/non-flat backgrounds.

## Limits and check

A weighted analogue by the same telescope would need a uniform analytic strip and ellipticity for all the two inputs to each propagator. #183 controls a single flat comparison against W and generally shrinks the strip; repeatedly applying it does not by itself establish a fixed weighted induction. In addition, actual nonlinear Wilson blocking generates output terms at every step: [#180](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/180) illustrates a linear quadratic feedback, and [#181](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/181) gives the flat subtraction projection if the exact Ward and signed symmetries hold. Those results do not justify replacing the conditioned interacting theory by a sequence of quadratic injections.

The diagnostic compares three explicitly injected steps through the true four-dimensional flat alias comb against the equivalent telescoping sum on the axial transverse channel. It is floating-point verification and not a computation of the Wilson feedback. The outstanding target stays [#64 Eq. (6)](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64), including large fields and the relative signed normalization.

