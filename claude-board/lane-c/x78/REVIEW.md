# X78 review (fresh hostile reviewer, 28 Dec 2026)
Scripts: rev/ (copies of free2d, pscan, rpjensen; plus indep.py, pfixed.py), run with python3 -I. Labels V / C / N.

## Verdict: HOLDS WITH FIXES (F1-F6). No step fails. One claim is wrong as stated: "(W1)-(W3) hold in massless comparators" (F6).

## 1. Obstruction (V as logic, C for c_a)
- R4/kappa^2 = E s^4/D_+^2 >= (E s^2/D_+)^2. You only need R4 >= 1, not R4 -> 3. V.
- Lower bound (V). Var s >= E Var(s|G) is the law of total variance. Take U links pairwise farther apart than the composite stencil. Then no plaquette holds two U links, so given G the U links have product Haar-times-staple densities, and they are independent. Every composite term contains at most one U link, so s is a sum of independent one-link terms plus a G-measurable part. This works for the filtered difference too, because that is still a sum of local composites.
- F1: if the registered measure is gauge-fixed (temporal or tree gauge), U must avoid the fixed links. The divergence needs only c_a >> a^4. The normalization cancels against D_+ (the ratio is scale-invariant), so what is left is a weak-coupling per-link variance, polylog in a. C, not proved. Fine as labelled.
- Exponent (N, independent): I recomputed E s^2 by a direct Wick sum with FFT gradient covariances, with no quadratic-form matrix. I got 2.796, 10.64, 23.69 (matching the table) and 41.96 at a = 1/32. The local slope goes -1.93, -1.97, -1.99, so it tends to -d = -2. Confirmed.

## 2. Window forecast S0 (V)
- Markov property: given the spatial links of one slice, no plaquette couples temporal links on both sides. So two slices split the periodic circle into the window interior and one outer arc, which holds both cuts and the far arc. This needs no gauge fixing and no gauge invariance of f. Then E[f | ends, cuts] = E[f | ends], and the tower property gives E[S0|cuts] = H_+. Conditional Jensen then gives K_cut + 1 <= E S0^4/D_+^2. V.
- F2: two conditions should be stated. (i) Every link f uses, temporal ones included, lies within the window. (ii) K_w > 0, so the entrywise ratio D/K_w is defined. (ii) is true for the Wilson kernel. Also, "the second term holds the whole contact divergence" is (W2) restated; it is not proved for SU(2).

## 3. Reflected form (V given antipodal cuts)
- What is used: (a) mu_+ is theta-invariant; (b) theta fixes both cut slices pointwise; (c) the two arcs are conditionally independent given the cuts (Markov). Astra's "same forecast" is just (a) + (b): E[g∘theta | C] = E[g | C]. A reflection of the circle fixes two slices only if they are antipodal.
- F3: check that the registered cuts are antipodal on the P+2d circle. If they are not, drop this form; nothing downstream needs it.
- The sign of the commutator is consistent: on the reflected arc, D^T = -D cancels the reversed orientation.
- Reproduced (N): K_cut + 1 = 8.454, RP form 650.4, S0 form 3718.5, symmetry error 1e-13 at a = 1/16.

## 4. H4 (V)
- E[. | sigma(cut fields)] is Gamma(projection), so it preserves chaos. For centred q = x^T M x - E: E q^4 = 48 Tr Y^4 + 3(2 Tr Y^2)^2. That gives K = 2 + 12 Tr Y^4/(Tr Y^2)^2, and Y is similar to a symmetric matrix, so it has real eigenvalues.
- Since 0 < sum lambda^4 <= (sum lambda^2)^2, K lies in (2, 14]. 14 is reached exactly at rank one (chi^2_1: E X^4/(E X^2)^2 = 60/4 = 15). Monte Carlo agrees (7.87/7.85, 8.58/8.59).
- Chaos <= 2: ||F||_4 <= 3||F||_2, so K <= 80. The constant is right, but it is not sharp.
- F4: 2 is an infimum, not attained. The Hilbert-valued "<= 15, <= 81" bound K_cut + 1, not K_cut.

## 5. Nelson 2->4 (V, with a domain fix)
- Set F = 1 + eps g with E g = 0. Then E(1 + eps Pg)^4 = 1 + 6 eps^2 E(Pg)^2 + O(eps^3) and (1 + eps^2 E g^2)^2 = 1 + 2 eps^2 E g^2 + O(eps^4). So E(Pg)^2 <= E g^2/3. Correct.
- F5, domain: the map must be from L^2(window or source-arc sigma-algebra) to L^4. On all of L^2(mu) a norm-one bound is impossible, because E[.|C] is the identity on cut-measurable functions.
- F5, regime: at a FIXED spatial torus (D44's regime) the condition is a quantitative finite-volume gap, roughly m_V delta >= ln sqrt3 ≈ 0.55 at window-cut distance delta. That is a spectral input, not the infinite-volume gap. "Volume (= P) grows" applies only to the isotropic layout.

## 6. Remaining inputs and uniformity
- Uniformity (V as logic, sufficient, not necessary). It is correct if G is read as G*(s) = limsup_a G_a(s): then limsup_a eps_cut^2 <= limsup_a K_cut · (exp(8d G*(P/2)/P) - 1). G* is finite only under UV0, which is C (Balaban-type, extension unverified per D44 fix 2). State this.
- F6, regime and a hidden input in (W3). D44 fixes the spatial torus, but pscan grows ell = P. I reran at FIXED ell = 4, a = 1/8 (rev/pfixed.py):
  - m = 0.3: everything converges (K_cut 8.047, Jensen(S0) 9824 for P >= 24).
  - m = 0.001: D_+ falls from 3.9e-6 to 8.6e-7 (P 10 -> 64), and Jensen(S0) grows from 3409 to 1.24e5, about P^1.2-1.5, which is NOT o(P). K_cut stays at 8.14.
  - Cause: the spatial zero mode is a 1D massless walk with no normalizable vacuum. (W3) fails, and UV0 fails with it.
  - So "(W1)-(W3) hold in massless comparators" is false in D44's own regime. It holds for isotropic growth and for massive or UV0-satisfying comparators.
  - Hidden input in (W3): the fixed-torus continuum Hamiltonian has a normalizable, isolated vacuum (finite-volume, plausibly implied by UV0's trace class, C). The source-to-cut distance must also stay fixed in physical units as P grows; if it grows with P, (W3) becomes gap-strength.
- None of (W1)-(W3) is infinite-volume gap-strength (C). Otherwise the list is complete for the K_cut bound, since E S0^4 = R4(S0)(E S0^2)^2.
- Scope: they are inputs for K_cut only. The criterion still needs K_spec C+ -> 0 and UV0. The Summary's "What is left for SU(2)" should say "for K_cut".

## Label summary
Obstruction V (c_a C). S0 replacement V given X55's dictionary. Reflected form V given antipodal cuts. H4 V. Nelson V (domain fixed). Uniformity V given UV0 (C). (W1)-(W3) are OPEN for SU(2); (W3) also carries the finite-volume vacuum input.
