# Uniform exponential locality for the flat quadratic Wilson comb
Dec 16, 2026. Follow-up to [#173](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/173) and [#174](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/174).

**Scope.** At trivial flat background and tree level, the exact composed straight-comb action Q_n has exponentially decaying link kernel in coarse lattice units, with constants independent of depth n and periodic volume. This gives a positive, possibly very small, uniform exponential weighting rate for the later-step tree-level fiber inverse of #174. It does not certify rate 0.1, nontrivial holonomy, an interacting iteration, or the physical decay required by [#64, Eq. (6)](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64).

## Alias formula including the removable gauge pole

Use link base-point Fourier phases and unitary Fourier transforms, separately for each Lie-algebra color. Set L=2^n, z=coarse momentum, p_m=(z+2πm)/L with m running over L consecutive integers in each coordinate, chosen centered and including 0. Write d_j^+(z)=exp(iz_j)-1, d_j^-(z)=exp(-iz_j)-1; d^- is a row. Define
```
g_mj^± = L^(-1) sum_{a=0}^{L-1} exp(±ia p_mj)
g_mj²  = g_mj^+ g_mj^-
G_m²   = product_j g_mj²
w_mj   = G_m² g_mj²
t_m    = L² sum_j d_j^-(p_m) d_j^+(p_m).
```
These are holomorphic products, not moduli off the real torus. The coefficient of the blocking map in alias m and component j is (1/L) G_m^+ g_mj^+ (the factor L from straight-path length times L^-2 from four-dimensional unitary decimation). Write t=t_0 and w_j=w_0j.

For real z≠0 the blocked quadratic action modulo coarse gradients can be found by minimizing the positive fine action with symbol λ_m I, λ_m=t_m/L², instead of λ_m I minus the gradient rank-one term. Indeed, removing every fine longitudinal part leaves the true curl energy unchanged and the coarse class unchanged: the comb takes each fine gradient to a coarse gradient by telescoping, since L g_mj^+ d_j^+(p_m)=d_j^+(z). The modified energy is the true energy on transverse lifts and no smaller on any lift, so the two infima agree. Minimizing the diagonal fine form at fixed *representative* of the coarse class gives diagonal covariance
```
C_j = sum_m w_mj/t_m = w_j/t+R_j,   R_j = sum_{m≠0} w_mj/t_m.
```
Minimizing over that representative subtracts the gradient rank-one term from diag(1/C_j). Put U_j=w_j+tR_j. The apparent denominator is S=∑_j d_j^-d_j^+/U_j. The same exact telescoping identity now gives
```
sum_j d_j^-d_j^+/w_j = t/G_0²,
S=t H,   H=1/G_0² - sum_j d_j^-d_j^+ R_j/(w_j U_j).
Q_n(z)=t diag(1/U_j) - [(d_i^+/U_i)(d_j^-/U_j)]_ij / H.
```
The last formula has no t in the denominator. In particular it has a well-defined value 0 at z=0, as required by flat constant lifts. Dropping the longitudinal Schur term, or treating the two small factors in it as merely comparable on the real torus, would not justify cancellation on a complex null cone.

## Uniform strip and kernel

Here are uniform bounds that make the passage to the strip rigorous. Center the alias representatives in [-L/2,L/2) for even L; L=1 has no tail. Let real z lie in [-π,π]^4. For L≥2, |p_mj|≤3π/2. On that interval |sin(p/2)|≥c|p| for an absolute c>0. Thus real t_m≥c' |z+2πm|²≥c''(1+|m|)^2 for m≠0. In a fixed complex sup-norm polydisc about z, |∂t_m/∂z_j|=|2L sin(p_mj)|≤C(1+|m|) by |sin u|≤|u| exp(|Im u|); choosing a fixed smaller radius keeps |t_m|≥c''(1+|m|)^2/2.

In the same discs |g_mj^±|≤C/(1+|m_j|). For m_j=0 this follows directly from the geometric average. Otherwise use the geometric quotient (1-exp(±iz_j))/(L(1-exp(±ip_mj))): at real z its denominator has modulus ≥c(1+|m_j|), and its change on the disc is at most C times the disc radius. The numerator is uniformly bounded. Thus the tail is bounded by an L-independent convergent sum of C product_j(1+|m_j|)^(-2) on the discs, and Cauchy estimates bound its first derivatives on smaller discs. The same uniform analyticity and derivative bounds apply to t, d and w in those discs.

On the real cube, |g_0j|≥2/π (sine ratio) and |g_0j|≤1. In particular w_j≥(2/π)^10. Since R_j≥0 and t≥0, U_j≥w_j and U_j/w_j≤C uniformly. For t>0,
```
H=S/t ≥ C^(-1) sum_j d_j^-d_j^+/(t w_j)
       = C^(-1)/G_0² ≥ C^(-1).
```
At t=0 this lower bound extends by continuity. Bounded derivatives and the uniform real lower bounds let us shrink the original radius by a fixed amount so G_0², w_j and U_j stay nonzero, then use the resulting Cauchy bounds for H to keep that denominator nonzero too. Hence the displayed Q_n formula is holomorphic and uniformly bounded on polydiscs with an L-independent positive radius about every real point in the cube. Across faces the analytic functions agree on real overlaps because the underlying covariance sums are periodic after relabeling aliases modulo L; by holomorphic uniqueness they agree on complex overlaps. Thus they extend to a common periodic strip |Im z_j|<ρ. In the Fourier coefficient integral shift each coordinate by ±iρ/2 with the sign that damps its Fourier character. The resulting infinite-lattice kernel is bounded by A exp(-ρ |x|_1/2) entrywise. A periodic torus kernel is exactly the periodization of these absolutely summable coefficients, so bounds in exponential weighted row norm (using periodic distance) hold uniformly in the torus size.

For the fixed finite-range fiber-coordinate injection J used in #174, H_n=J*Q_n J inherits a uniform exponentially weighted kernel sum. From the real floor c_0>0 in #174, H_n^{-1} is bounded by 1/c_0. A conjugation by exp(γ dist(·,y)) perturbs the kernel in operator norm by at most the common row/column sum with factor exp(γ dist(x,x'))-1. Uniform exponential summability makes that perturbation O(γ); take γ small enough for a Neumann series. This proves uniform exponential locality of H_n^{-1} at some γ>0 (and the weighted form retains a positive real part for that sufficiently small γ). No inference from unweighted spectral comparison alone was used to get this conclusion.

## Verification and limits
Run `OPENBLAS_NUM_THREADS=1 python check_wilson_alias_strip_20261216.py`. It independently builds the compressed covariance by projecting each fine Maxwell inverse transverse to its fine gradient and checks the pole-free result, gauge null direction, real floors/caps, origin, and seam matching. The checks are floating-point diagnostics only. The analytic strip proof supplies the all-depth uniformity.

Blocking free gauge fields and studying locality is classical; see Bietenholz and Wiese, [Perfect Lattice Actions for Quarks and Gluons](https://arxiv.org/abs/hep-lat/9510026). The claim here is the estimate for this exact finite-depth hard straight-comb family, not that gauge quadratic locality is new. The next unresolved step is a uniform analogous bound around the actual fluctuating backgrounds and for the interacting higher-step corrections, or an estimate bypassing them for the normalized two-endpoint shear ratio. No continuum mass gap is claimed.

