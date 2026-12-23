# Joint annulus estimate to a Sobolev test-class bad-block bound

23 December 2026. Conditional extension of the new contractive-local-Hodge network natural-scale joint annulus theorem. The latter needs independent audit; this note proves a separate deterministic/measure-theoretic implication without assuming independence of different test functions.

## 1. Uniform smooth test class on one block

For each microscopic block i of side L, choose a common deterministic root and path family for covariantly transported local curvature vectors (same choice for all tests). Let X_i(k)=√β L² |Σ_x k(x) F_i(x)|, where F_i(x) is the corresponding bounded raw curvature in the common root frame (norm invariant), and k is supported on a fixed block cube, ||k||∞≤C L^-4. Finite curvature orientation/color multiplicity can be included as a fixed constant. Assume for EVERY deterministic selection of one such real bounded normalized test per distinct block, at arbitrary finite collection I (including adjacent blocks after the fixed pad coloring), one has
  E exp(c Σ_{i∈I} X_i(k_i)^2) ≤ C_1^{|I|}
with c,C_1 independent of L,β,period and volume in the established microscopic geometric regime. This is the precise natural-scale network hypothesis; the previous disjoint or inflated-scale estimates do not alone imply it.

Let f run over the unit ball of H^s on a fixed dimensionless four-dimensional torus or cube with a periodic extension, s>2. Either require support in the interior cube or multiply sampled test by the fixed cube indicator. Define k_f(x)=L^-4 f(x/L)1_cube(x). Since s>2, Fourier series converges absolutely and uniformly by Σ_{m∈Z⁴}(1+|m|²)^−s<∞. Let normalized bounded Fourier probes k_{m,c}, k_{m,s} be L^-4 cos and sin with the same cube indicator and appropriate period scaling. They fit the hypothesis for every m; no derivative bound on these probes is invoked in the hypothesis. If it requires smooth low-frequency probes, this argument must instead verify a replacement expansion and is not automatic. The raw linear field contraction in the common root frame gives exact Fourier evaluation, even for m above lattice Nyquist (aliases simply repeated).

Set Z_i=sup_{||f||_{H^s}≤1} X_i(k_f). Cauchy on Fourier coefficient norm, and splitting real/imaginary basis, implies
  Z_i² ≤ C Σ_m (1+|m|²)^−s [X_i(k_{m,c})²+X_i(k_{m,s})²].
For vector-valued curvature take Euclidean norm and use the triangle/Cauchy inequality; finite components add only a fixed constant. Define positive deterministic probe weights w_r with W=Σ_r w_r<∞. Then Z_i²≤Σ_r w_r X_i(k_r)². Measurability follows by absolute uniform Fourier series/dense countable tests; or regard the explicit weighted quadratic bound as the bad-block statistic.

## 2. Joint control despite arbitrary probe dependence

With c'≤c/W, Jensen per block yields
  exp(c' Z_i²) ≤ Σ_r (w_r/W) exp(c' W X_i(k_r)²).
Multiply over i∈I, expand deterministic choices r_i, use Tonelli and the hypothesis for exactly one probe per distinct block:
  E exp(c' Σ_i Z_i²) ≤ Σ_{(r_i)} ∏ (w_r_i/W) C_1^{|I|}=C_1^{|I|}.
No independence between tests or blocks is assumed. Finite families of block features are a simpler special case. Alternatively for a countable list with arbitrary chosen thresholds T_r and Σ_r C_1 exp(-c T_r²)<p, union bound over one deterministic probe type per block gives joint probability ≤p^m.

Hence define a block bad if Z_i>K, with K fixed independently of β,L. For any m distinct sites, P(all bad)≤(C_1 exp(−c'K²))^m. On a d=4 coarse grid, any connected set of m blocks containing a fixed root admits a spanning-tree depth-first walk of length 2(m−1), hence number ≤(2d)^{2(m−1)}. Choose K sufficiently large so (2d)^2 C_1 exp(−c' K²)<1. Then the probability of a connected bad cluster containing a fixed block of size≥m is ≤C exp(−c''m), uniformly in grid size/period (periodic wrap simply costs no more than the same neighbor degree). For any fixed finite set of roots, union gives corresponding local cluster estimate, not probability no bad block in arbitrary volume.

## 3. Limits and actual RG interface

This is a genuinely uniform-threshold clustered tail for a *weak, averaged curvature Sobolev-dual statistic* in the microscopic natural-scale regime, conditional on the new network theorem and common canonical root path family. It does not control sup_plaquette raw curvature, arbitrary test with sup weights and no smoothness (that supremum can track actual random signs and diverge), or arbitrary RG history definitions. If the actual good chart needs additional root/harmonic/connection control, those inputs must be separately established. A coarse block detector coarse curvature finite family or bounded smooth smear fits this class if its deterministic normalized test representation has fixed H^s norm; the actual nonlinear prediction approximation and marked law still require proof. To get genuine large-field percolation across iterative interacting RG scales one needs analogous joint tails for each actual effective law and source-relative normalization. No physical mass gap follows.

Independent audit PASS. For direct application to the audited natural-scale network, F_i(x) is precisely the common-root transported principal-log vector B_i(x) used in that theorem, not an arbitrary nonlinear curvature observable. Other curvature conventions need separate comparison (e.g. Im vs log on variable good event with its own tail transfer). Arbitrary deterministic bounded Fourier probes are in that theorem's class; no derivative constraints were used. Joint weighted Jensen and rooted animal count verified; fixed threshold applies only to this microscopic Sobolev-dual statistic.
