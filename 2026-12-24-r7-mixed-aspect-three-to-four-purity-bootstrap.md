# Mixed aspect positive-transfer purity bootstrap: substantially larger finite seed tolerance
2026-12-24 11:27 UTC. **PROVED conditional finite-size criterion, independently checked mixed-ratio algebra and full exact rational replay PASS.** No full β=1 isotropic seed and no continuum result. New idea: exploit the already accessible actual 4³ spatial covariance at time THREE instead of time TWO, then grow through a chain of mixed aspect ratios before ordinary doubling. This allows the generic omitted covariance HS² budget .00359 instead of .00003065, more than a hundredfold increase, without changing the known included families. It is a stronger finite target, not a completed bound.

## 1. Mixed-ratio spectral defect from actual positive transfer
Use one fixed numerical isotropic Wilson coupling on ALL synthetic rectangular tori, ordinary all electric sectors and normalized periodic partition B=log Z. At fixed transverse sizes S, Z(n,S)=Tr T_S^n. For integer n<m, r=m/n>1, write d_r^i(x)=r B(x)−B(D_i^r x), with D_i^r multiplying side i by r (used only where integer). At a fixed transfer spectrum, let λ0 be the largest eigenvalue, q_j=(λ_j/λ0)^n for j>0 and ν=Σ q_j; put p_j=λ_j^n/Z(n). Then e^{-d_r}=Σ p_j^r≤p0^(r−1); hence d_r≥0 and ν<1 whenever d_r<(r−1)log2. Also Σ q_j^r≤ν^r, so
  d_r ≥ g_r(ν):=r log(1+ν)−log(1+ν^r).
The derivative is r(1−ν^(r−1))/[(1+ν)(1+ν^r)]>0 on 0≤ν<1. For u≥d_r with u<(r−1)log2 and any 0<t<1 such that g_r(t^q)≥u, where r=p/q reduced rational, it follows ν≤t^q. After increasing time to m, excited trace ν_m=Σ q_j^r≤t^p. For any further rational s=k/m>1 with integer k,
  d_s^i(D_i^r x) = s log(1+ν_m)−log(1+Σ q_j^(rs)) ≤ s t^p.
This conservative bound does not require an operator-norm estimate or degeneracy of excited states.

## 2. Exact cross-axis mixed-ratio algebra
For i different from j,
 d_r^i(D_j^s x) = s d_r^i(x) + d_s^j(D_i^r x) − r d_s^j(x)
 ≤ s d_r^i(x) + d_s^j(D_i^r x).
It is the commuting finite-difference identity for (r−D_i^r),(s−D_j^s), not a comparison of transfer spectra across distinct spatial shapes. Same-row coupling and positive transfer in every axis essential. No permutation invariance needed.

Define z(n,m)=max_i d_(m/n)^i(shape side i=n, other sides m).
For each chosen axis order, set a_i = d_s^i(shape with the previous axes k and remaining axes m), i=0,...,3. Starting with z at side i=n, others m, enlarge previous transverse axes in order. Repeated cross inequality bounds d_r^i before changing time n→m by
 u_i=s^i z+Σ_{j<i} s^(i−j−1) a_j.
(The d_s^j(D_i^r shape) correction is exactly a_j at its prior intermediate shape with all not-yet-enlarged axes m.) Choose t_i with g_r(t_i^q)≥u_i and u_i<(r−1)log2; then a_i≤s t_i^p. Taking each desired final direction last gives z(m,k)≤a_3 bound. Rectangular shapes integer throughout, including odd n. Wilson positive transfer exists at every cited length. This extends the old doubling relation; it does not assume RG or vacuum dominance.

## 3. Explicit rational chain
Use sequence n_j=[3,4,6,9,14,21,32,48,96]. Initial z(3,4)≤.0047. Exact certificates t_i on 10^8 grid listed in checker; all satisfy u_i<(r−1)(2/3) (log2>2/3), g_r(t_i^q)>u_i using even-16 alternating lower for log(1+t_i^q) and odd-17 upper for log(1+t_i^p). Round a_i=s t_i^p upward on 10^10 grid. Result by (n,m,k):
 - (3,4,6) -> z(4,6)≤.0109206392
 - (4,6,9) -> z(6,9)≤.0105072293
 - (6,9,14) -> z(9,14)≤.0122610309
 - (9,14,21) -> z(14,21)≤.0086717355
 - (14,21,32) -> z(21,32)≤.0075437678
 - (21,32,48) -> z(32,48)≤.0044573511
 - (32,48,96) -> z(48,96)≤.0119179974<.012.
Now apply same-row exact dyadic criterion (z≤.0232, C_z=43.04, C_H=74) from n0=48. Since z(48,96)<.012, q=43.04·.012=.51648<1 suffices in the subsequent dyadic square induction. Uniform positive lattice gap ≥log(1/.51648)/48 on all comparable spatial slices sides≥96, using cube interpolation as before. No claim for initial smaller rectangles; no continuum inference upon changing β. No direct numerical partition on enormous synthetic cubes required if initial actual seed proved.

## 4. Consequence for covariances on actual 4³ spatial Wilson at β=1
Let normalized sandwich rank-one + covariance self-adjoint G=a a*+C (same nonzero spectrum as transfer divided by spatial partition), L=top≥1.156195 from independently audited actual rectangle/prism/score lower. E=||C||HS². h_j=Tr(T/λ0)^j−1. Rank-one minmax / sharper Rayleigh bound already proved h2≤E/L². Then h3≤h2^(3/2) by positive sequence ℓ_p norm inequality. Thus on actual 4³ isotropic spatial slice
 z(3,4) = (4/3)log(1+h3)−log(1+h4) ≤ (4/3)(E/L²)^(3/2).
Exact rational square verifies E≤.03096 implies z(3,4)<.0047. Existing included through-degree8 and mixed low-label covariance aggregate E_K<.013463704. For the entire omitted frame H, if E_H=||C_H||HS²≤.00359, sample-space Gram triangle gives ||C||HS²≤(sqrt E_K+sqrt E_H)^2<.03096. Thus unverified residual budget is now .00359. This does not assert that the omitted modes or unrestricted aggregate satisfy it. Need actual complete residual certificate including all higher-spin, multicomponent and high-connectivity modes. Current proof is strictly finite fixed coupling β=1. Even an achieved finite seed would not establish the accepted asymptotically free cutoff trajectory, crossover, large-P continuum gap, or full registered shear source ratio.

Run `python check_r7_mixed_aspect_purity_bootstrap.py`, all arithmetic exact fractions. The earlier direct 3→4→8 path gave .02181 sufficient and .001 residual; this stronger chain supersedes that intermediate target. Independent audit of the mixed-ratio algebra and 3→4→8 pass, independent full chain checker replay requested. No actual finite seed or mass gap.
