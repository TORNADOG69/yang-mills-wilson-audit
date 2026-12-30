# X94: is the joint far-cut error E_N the book-ratio term E[(1-a/b)vv]?

**Verdict: WRONG.** E_N is not the near book term B_near := D - L = E[(1-a/b)vv]. The exact statement (V) is that E_N is the *far-end copy* of Dot's split:
**E_N = L_far + B_far**, L_far = Tr[M (I - T^{2d}) M^T]/Z >= 0, B_far = R G_C'^(P+2d) - G_C'^(P),
while **B_near = R G_C0^(P+2d) - G_C0^(P)** (R = Z_{P+2d}/Z_P), and **L_near - L_far = R (M_N - L_N)^(P+2d)**. Hence E_N - B_near = L_far + B_far - B_near, never zero in tests. The two quantities even differ in sign: E_N is PSD and B_near is indefinite. In the Gaussian comparators B_near < 0 while E_N > 0. Lemma B therefore does not send E_N to 0. It bounds only B_far, and only when delta -> 0. L_far is untouched by any book bound. E_N -> 0 for each fixed family still holds in every comparator, but through far clustering, not the book ratio.

Scripts in s/ (python3 -I): ident94.py, seq94b.py, synergy94.py, gauss94.py, delta94.py, periods94.py.

## Reading used
E13 geometry: near cut at s, far cut at H. C0 = (0,H) moves the near cut out by d = s. C' = (s,H+s) moves the far cut out by s. B_i = O(t0 + i*delta), delta = 2s = 2d, inside (s,H). G_X = Gram of E[B_i | states at the two cut times], periodic chain of period P. Two conventions: P_A = 2(H-s), where I is balanced (Dot section 1, x at s, y at H, H_D = H-s); and P_E = 2H, where C0 and C' are balanced (Hankel identification).

## (a) Cuts and laws — correct (V)
D = G_I - G_C0 in the actual law. E[(a/b)vv] = G_C0^(P). E[vv] = Tr(M^T T^{2d} M)/Z_P = R G_C0^(P+2d), and (z,y) is balanced at period P+2d. So D and L share the moved cut C0 and differ in law (period P vs period P+2d, with weight R). The book term is a pure period-shift term at C0. E_N = G_I - G_C' is a different cut in the same actual law. Your reading is right.

## (b) Is D_N = D? Same cut change, different period (V/N)
Geometrically yes: C0 is the moved near cut. But D's identities need P = 2(H-s), and E13's reflection identity needs P = 2H. No single period makes both exact. On a 6-state chain (lambda_1 = .861) the relative mismatch |D_N(P_E) - D(P_A)|/|D| is 3.8e-2, 1.3e-2, 2.6e-4, 2.1e-6 at H = 6, 10, 24, 40.

## (c) Is M_N - L_N = L? No (V)
T_delta = T^{2d}, so the time steps agree. The Hankel shift G_C0(i,j) = G_C'(i,j+1) is exact (4e-16) at P_E only. At P_A, where the cuts are unbalanced, it is off by 7e-6. Exactly, **L_near = R (M_N - L_N)^(P+2d) + L_far**. The two extra pieces are the R factor and L_far, the spectral loss at the far end. The constant-shift defect sits in L_far: for O = 1, M - L = 0 and L_near = L_far = 1 - R. Mismatch |L - (M-L)|/|M-L|: .98, .17, 2.4e-3, 2.0e-5 at H = 6, 10, 24, 40. These errors are the same order as E_N itself, so even at late P the relation E_N ≈ B_near fails in relative terms.

## (d) Finite models (V identities to 1e-15 over 200 random Z2 and non-Z2 chains, dims 3-6; N numbers)
- Exact checks: D = L_near + B_near; B_near = R G_C0^(P+2d) - G_C0^(P); E_N = L_far + B_far; L_near - L_far = R(M-L)^(P+2d). Over all trials, min |E_N - B_near|/|B_near| = 2.1. Never equal.
- 6-state chain (lambda_1 = .951), N = 2, generalized eigenvalues relative to D at H = 24 / 64 / 100: E_N/D max = .60 / 8.4e-3 / 2.3e-4; B_near/D in [-.39, +.037] / [-6.5e-3, +4.6e-4] / [-1.8e-4, +1.2e-5]. E_N - B_near is PSD and the same size as E_N. Both go to 0 like lambda_1^P. "E_N -> 0 at fixed state space" therefore cannot tell the two apart.
- Massless lattice scalar (L^3 antiperiodic x P), point source: the Maxwell-type comparator.
  - L = P/2: E_N/D = 6.4e-5, 2.0e-6, 7.0e-8, 2.3e-9 at P = 16, 32, 64, 128 (about P^-5). B_near/D = -8.6e-5, -2.7e-5, -1.2e-5, -6.3e-6 (about P^-1, roughly sqrt(delta)). Opposite signs, different rates.
  - Thermodynamic order (P = 16, L up to 64): E_N/D converges to 6.1e-4. B_near/D = -.26, L_far/D = 1.145, B_far/D = -1.144: an O(1) cancellation, with delta = 33.
  - L = 96: E_N/D = 2.1e-5 at P = 32 and 6.9e-7 at P = 64, while delta = .49 and 5e-3.

**Synergy (V construction, N numbers).** 6-state Z2 chain, odd two-time source f(s_2, s_3), f(Ja,Jb) = -f(a,b), projected so that E[B|x_s] = E[B|x_H] = E[B|x_{H+s}] = 0 (to 1e-32).
- At P = 8 the joint information is G_I/F = 1.2e-2 and E_N/F = 7.7e-3. Far erasure, even at both far positions, does not give zero far-cut error.
- Re-projected at each P: G_I/F = 1.9e-3, 4.1e-4, 3.1e-5, 8.1e-7 at P = 14, 22, 38, 62, at rate lambda_1^P.
- With the source held fixed instead, near information returns (G_near/F -> 6.6e-4) and E_N/F falls to 1.7e-9 at P = 98.
- So the effect is real at finite P and is killed by the finite-volume transfer gap. It does not survive P -> infinity at fixed state space.

## (e) What E_N is and what bounds it
- (V) E_N is the chronological loss from moving the far cut. When I is balanced, it equals D for the time-reflected family (t -> s + H - t).
- (V) Lemma B applies to B_far with r' = v'/b', |r'| <= ||g||_inf: |xi^T B_far xi| <= ||g_xi||_inf sqrt(delta) sqrt(xi^T (F - L_far) xi).
- L_far needs a separate input. At late P in fixed volume, L_far tends to a vacuum loss at distance about H - t, which goes to 0 by clustering, with no gap but also no uniform rate. In the thermodynamic order L_far -> F, so this split is useless there.
- (V) The direct bound is E_N <= G_I - G_near, because sigma(x_s) ⊂ sigma(C') and P_C' B = P_C' P_I B. So E_N is bounded by the far information beyond the near cut. That is a far-decorrelation statement: true in Maxwell, needing no gap (E13 agrees), and to be proved for the actual Wilson shear.
- (C) At fixed finite volume it is automatic (rate lambda_1^P). The real obligation appears only when volume and period grow together.

## (f) delta in growing volume
- **(V, exact)** delta = <e^{2dE}>_P + <e^{-2dE}>_P - 2 = **4 <sinh^2(dE)>_P**, a Gibbs average at inverse temperature P over the excitation energies of the full finite-volume T. So delta ≈ 4d^2 <E^2>_P, which is extensive.
- (V) Massless free field, log Z_Q = g pi^2 V/(90 Q^3): delta = e^{x((1-sig)^-3 - 1)} + e^{x((1+sig)^-3 - 1)} - 2, with x = g pi^2 V/(90 P^3), sig = 2d/P. When x sig is small this is ≈ sig^2 (12x + 9x^2).
- With V ~ P^k (k >= 3) and fixed d: delta ~ P^{2k-8}. It goes to 0 iff k < 4, stays constant at k = 4, and blows up for k > 4.
- Lattice check (N): k = 3 falls from 1.8e-7 to 3.4e-10; k = 4 rises from 3.6e-6 to 2.7e-5, toward a constant; k = 4.5 rises to 2.8e-4.
- Gapped, m = .5, P = 32: delta grows like V (1.2e-10 to 5.5e-5 for L = 8 to 128), so delta -> 0 iff P >> (log V)/m. In the thermodynamic order delta = infinity.
- Correction (V): "P x finite-volume gap -> infinity" is neither necessary nor sufficient. Massless with L = P has P x gap constant, yet delta ~ d^2/P^2 -> 0. A gapped theory with V >> e^{mP} has P x gap -> infinity, yet delta does not go to 0. The right criterion is d <E>_P -> 0 and d^2 Var_P(E) -> 0.

## Labels
- WRONG: E_N = D - L = book term; M_N - L_N = L.
- V: all exact identities above, the reflection reading of E_N, Lemma B for B_far, E_N <= G_I - G_near, the delta formula.
- N: all numbers.
- OPEN: far decorrelation E_N -> 0 for the actual Wilson shear when the volume grows with P. It is gap-free, so it is not the gap-bearing step.
- No continuum gap claimed.
