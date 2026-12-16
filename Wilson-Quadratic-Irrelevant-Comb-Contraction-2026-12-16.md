# The flat quadratic irrelevant remainder contracts under the exact comb
Dec 16, 2026. Follow-up to [#173](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/173), [#180](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/180), [#181](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/181).

**Result.** In four dimensions, perturb the flat fine Wilson quadratic symbol by a Hermitian, gauge-null D(p) with ||D(p)||≤ε λ(p)^2, where λ(p)=sum_j |exp(ip_j)-1|². Suppose ε≤1/32 so the fine transverse energy stays positive. Under the exact composed hard comb of side L=2^n, the coarse correction obeys, as real-momentum quadratic forms,
```
±(Q_L^D−Q_L^0) ≤ C ε L^(-2) W_coarse².
```
Here W_coarse is the coarse Wilson symbol and square means matrix square; the constant is uniform in depth, volume, and allowable real momenta. Thus a flat quadratic remainder after the #181 subtraction does not regenerate a degree-two contribution *by quadratic blocking alone*. This is a finite-perturbation estimate, not just a derivative in ε. It does not say the covariance-generated correction of the nonlinear integral in #180 vanishes, does not prove an exponential *weighted kernel* contraction, and does not supply a useful step-by-step factor from the crude constants.

## Proof

Work at a nonzero real coarse momentum k, first in the untwisted identity sector (the real shifted-momentum reduction of #177 also applies where the symbols obey the same hypotheses). Let p_m=(k+2πm)/L be the L⁴ fine aliases. Use the unitary Fourier normalization of #176: the map for alias m is diagonal with entries
```
B_m,j = L^(-1) G_m g_mj,   g_mj=L^(-1) Σ_(a=0..L−1) exp(i a p_mj),
G_m = Π_j g_mj.
```
The L^-1 is the length L divided by L² from four-dimensional unitary decimation. The scalar alias Parseval identity Σ_(m_j=0..L−1) |g_mj|²=1 is just finite character orthogonality. Since |g_mj|≤1, it implies
```
Σ_m B_m B_m* ≤ L^(-2) I.
```
Do not replace this by a pointwise bound summed over L⁴ aliases.

For α=0,D, set A_m=λ_m I+α(p_m). Write d_m=(exp(ip_mj)−1)_j and d=(exp(ik_j)−1)_j. On fine transverse vectors, A_m is the desired action; on fine gradients it adds λ_m compared with the gauge-null physical action. Adding it leaves the constrained infimum on the coarse quotient unchanged, by the same argument as in #176: delete fine gradient components without changing the coarse gauge class because B_m d_m is a scalar multiple of d, and the modified action is exact on the remaining transverse lift. All λ_m>0 at k≠0; on the full fine space A_m≥(1−16ε) λ_m I, with 16=max λ in four dimensions.

Choose the unique full-energy minimizer z=(z_m) with constraint Σ_m B_m z_m∈y+span(d) for a coarse input y. Its Lagrange multiplier w is orthogonal to d and satisfies
```
A_m z_m=B_m* w,   w=Q_L^α y.
```
For the second equality, the variation of minimized energy ½ y*Q_L^α y under y→y+δy is Re(w*δy), since the coarse gradient multiplier vanishes and the constraint is affine. Alternatively invert the full coarse covariance and minimize over the chosen representative as in #176. It follows that each minimizer has
```
Σ_m λ_m² ||z_m||² ≤ (1−16ε)^(-2) Σ_m ||B_m* Q_L^α y||²
                  ≤ (1−16ε)^(-2) L^(-2) ||Q_L^α y||².
```
The energies are comparable on all fine fields modulo gradients, so (1−16ε) Q_L^0 ≤Q_L^D≤(1+16ε)Q_L^0. By #173, Q_L^0≤(π/2)^12 W_coarse. Both coarse forms kill d; on its orthogonal complement W_coarse is exactly λ_coarse I. Thus ||Q_L^α y||²≤[(1+16ε)(π/2)^12]² y*W_coarse² y. Evaluate the perturbed variational form on the unperturbed minimizer for an upper bound on Q_L^D−Q_L^0, and the unperturbed form on the perturbed minimizer for the lower bound. In each case the absolute energy difference on that trial is at most ε Σ_m λ_m² ||z_m||² (in Hessian normalization, the common ½ cancels). Combining gives the theorem, e.g. C=9(π/2)^24 for ε≤1/32. At k=0, coarse constants have constant fine lifts, and both nonnegative minimized symbols vanish there. There is no need to invert their zero modes.

If one first subtracts κW from a localized symmetric Ward correction via #181, its residual is O(|p|^4) near zero and annihilates d_m. Away from zero a global bound of the required type follows from a global symbol bound and the infrared estimate; no claim about sign or the renormalized κ itself is needed for this linear mechanism. The rate L^-2 is consistent with lattice power counting. The nonlinear induced quadratic term of #180 still has to be extracted at each step, and the correct β flow, locality in the propagation norm, large-field control and [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64) remain open.

**Checker.** Tests the alias sum and the finite-perturbation scaling on actual composed flat symbols for D=±ε λW. This is floating-point verification, separately from the minimizer proof.

