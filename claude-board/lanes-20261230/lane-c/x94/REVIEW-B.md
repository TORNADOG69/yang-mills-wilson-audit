# REVIEW-B: hostile referee pass on Lemma B (x93/REPORT.md section 4)

Verdict: HOLDS WITH FIXES. The fixes are hypotheses and wording; the math is correct. Script: revb/check.py (own code, python3 -I). It ran 1500 random T with positive entries (half PSD, half indefinite), n 2-7, H 1-5, 1 <= d <= H, with bounded random g plus interior insertions and xi sampled from the span.

## (1) Laws and identities (V)
All expectations are baseline: (x,y) and (z,y) are both pi x pi.
- E a^2 = Z_{P-2d}/Z_P, E b^2 = Z_{P+2d}/Z_P, E ab = 1.
- So delta = Z_{P-2d}/Z + Z_{P+2d}/Z - 2 (errors <= 4e-15).

These steps use T = T^T (sum (T^n)^2 = Tr T^{2n}, and x|z is the reversed Doob kernel). So does b = E[w|z,y].

E_orig[g|z,y] = v/b, computed directly from the triple density K_H T^d K_{H-d}/Z (err 1e-15). F = E_base[u u^T] = E_orig[g g^T], and F - L = E[v v^T]. Also D - L = E[(1 - a/b) v v^T], and 0 <= D <= F.

Exact form, also V: delta = Z_P^{-1} sum_i lam_i^{P-2d} (1 - lam_i^{2d})^2.

Proof of the lemma: E_xi = E[(b - a) r v], then Cauchy-Schwarz. Measured max ratio 0.81 <= 1 (V). A version without the sup also holds: |E_xi| <= sqrt(E[(a-b)^2 r^2]) sqrt(E v^2) (max ratio 0.9997, V).

## (2) delta -> 0 (V)
At fixed finite state space with a simple Perron root, delta <= (Z_{P-2d} - 1)/Z_P ~ N_low e^{-(P-2d) m}. Numerically, delta tracks lam_2^{P-2d} to 2% for H = 2..32. Eigenvalues with lam^{2d} = 1 contribute 0.

In 4D, T is compact and positivity improving at finite lattice volume, so the same holds. But N_low grows with the volume, and uniformity in the mesh needs control of Z_{P +/- 2d}/Z_P (a finite-volume pressure input, C, not gap-bearing). The report says this.

## (3) Norm and usefulness (V / C)
||r_xi||_inf <= ||g_xi||_inf <= ||O||_inf, because r is an original-law conditional mean. So the norm is right and finite. Normalized, with K = ||g_xi||_inf / sqrt(F_xi):
|E_xi|/F_xi <= K sqrt(delta).

It is useful iff K^2 delta << c^2.
- At fixed volume and fixed mesh, K subexponential in P suffices, as does e^{gamma P} with 2 gamma < m_V. That uses no SU(2) input.
- K_t growing in t is harmless if P -> infinity first.
- If F ~ a^{2s} with ||g|| = O(1), then K ~ a^{-s} and one needs P_phys >~ (s/m) log(1/a). That ties the period to the mesh unless K is uniform in the mesh, as STATUS claims but nothing here proves (C).
- For Wilson sources the sup is over worst-case cuts, so the weighted form above is the better tool.

## (4) Corollary and converse (V)
L_xi = D_xi - E_xi >= (c - sqrt(B delta)) F_xi, using F - L <= F. Also L >= (1 - sqrt(B delta)/c) D.

Fix 1: B must be the sup over the whole span of ||g_xi||^2 / F_xi, not a per-generator bound. Near-cancelling combinations make F_xi small with ||g_xi|| = O(1).

The converse follows from D <= F, since a/b > 0.

## (5) Hidden assumptions to state
- (a) T symmetric (reflection positivity).
- (b) Simple Perron root with Omega > 0.
- (c) b > 0, or M = K_H g with g bounded (then v = 0 where b = 0). An arbitrary M has no g.
- (d) d <= H and P = 2H.
- (e) F is a second moment, not a variance. Constants and far-held g = f(y) have D = 0, so c > 0 needs centered sources away from the far-held directions.
- (f) Clamp delta >= 0 numerically (rounding of -1e-17).

## Labels
- V: the identities, the delta formula, Lemma B and its weighted form, the corollary, the converse.
- C: delta -> 0 and bounded B uniformly in mesh and volume.
- N: random-T checks only.

I agree with the report: at late P the lemma makes D = L + o(F) automatic in any theory, so the gap stays in D >= cF, which is the spectral target. No gap claim.
