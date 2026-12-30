# X93: audit of Dot's original-period source Gram comparison (STATUS-DOT 6b681d7, BSD section)

Verdict. Every identity in section 1 re-derives exactly (V). One indexing slip in the Hankel/Vandermonde paragraph (WRONG as written, conclusion V after the fix). L carries a book-ratio term, so it reads as a spectral loss only at late P (flag). The open marked-likelihood term E = D - L = E[(1-a/b)vv] is controlled exactly by a two-sided book defect (new lemma, V). It is automatic and vacuous at late P, and it fails in massless comparators at fixed P. It is never where the gap can be won: at late P the remaining input D >= cF is equivalent to the target.

Scripts: s/ident.py, s/chain.py, s/twostate.py, s/hankel.py, s/gauss.py, s/quad.py, s/gridcheck.py, s/richspan.py, s/booklemma.py, s/late.py (python3 -I, run from s/).

## 1. Identities (V)
Baseline: x ~ pi, z|x by the stationary Doob kernel T^d(x,z)Om_z/Om_x, y ~ pi independent of (x,z). Original: K_H(x,y)T^d(x,z)K_{H-d}(z,y)/Z. Checked exactly (300 random positive PSD T, dims 3-8, H 2-6, all d < H; realistic insertions M = T^k diag(o) T^{H-k} plus arbitrary M). All errors are below 5e-14:
density = a w; old marginal w^2; moved marginal ab; E[a|x,y] = w; E[w|z,y] = b; E[u|z,y] = v; E_orig[g|z,y] = v/b; D = F - E[(a/b)vv] equals the literal loss E[(E[O|x,y]-E[O|z,y])^2] in the full periodic chain (s/chain.py); L trace formula; D - L = E[(1-a/b)vv]; D, L PSD; replica form with weight a/(2b) and the Schur form.
Auxiliary collar: D_aux, the sin(theta) bound, |sqrt D_aux - sqrt J| <= sqrt L, equal marked masses, the TV formula and the bound M_g^2 sqrt(Z_{P-2d}/Z_P - 1)/(2F) all hold (V).
Flag (C, normalization): L = F - R <O(0)O(2k+2d)>_{P+2d}, with R = Z_{P+2d}/Z_P. L is not invariant under O -> O + c: the constant source has D = 0 but L = 1 - R. L equals the vacuum Hankel loss <OOm,(T^{2k}-T^{2k+2d})OOm> only as R -> 1 and H-k -> infinity. In the thermodynamic order, L -> F for every source. Example: massless free field, N = 256, H = 4: L/F >= 0.97 while the vacuum loss is 0.10.

## 2. Two-state example (V, strengthened)
sympy: D/F = lam^{2H}(1-lam^{2d})/(1-lam^{2H+2d}) exactly, with L = 0. The formula is for the Z2-symmetric chain only. Asymmetric Om still gives L = 0 and D > 0, with a different value. Massless limit lam -> 1: D/F -> d/(H+d).
New: M = Om phi^T needs no inverse pads. It is an exact linear combination of two interior odd insertions (k = 1, 3; coefficients -0.69, 1.91). For ANY T, M = Om psi^T gives L = 0 exactly and D = Z^{-1} sum pi_z psi_y^2 (1 - K_{H-d}/K_{H+d})(z,y).

## 3. Hankel (mixed)
- det(M_N - L_N)/det M_N = 1/binom(2N+2,N+1) for the uniform measure, exact for N = 0..7 (V). The all-N support equivalence is standard (V).
- Vandermonde: WRONG as written. M_N and L_N use the moments m_0..m_{2N+1}. Matching degrees <= N with N+1 atoms changes them (|dM| = 5e-3), and qM - L then detects the new atom (min eig -9e-4). The fix is 2N+2 atoms matching degrees <= 2N+1. Then M_N and L_N are unchanged to 1e-15 and qM - L stays PSD with an atom at 0.8 > q. The conclusion (fixed N cannot certify support) holds (V).
- D_N - E_N = G_C' - G_C0, and M - L >= kD <=> E_N <= (1-k)D_N: algebra (V). Polarization removing E_N: V. Not checked: the identification of G_C', G_C0 with Hankel M_N, L_N. The reflected-pair geometry is not specified enough to test.

## 4. The open term
Precisely open: (i) E = D - L <= (1-k)D, i.e. L >= kD, on the source class. The TV quantity only controls the auxiliary collar and is not needed for (i). Dot's chain to coercivity also needs (ii) D >= cF on that class. Literally (ii) fails in every theory: a far-held source g = f(y) has D = 0. So the class must exclude far-held directions.

Lemma B (V, new; s/booklemma.py: max ratio 0.47 <= 1 over 2000 cases). With delta := E_base(a-b)^2 = Z_{P-2d}/Z_P + Z_{P+2d}/Z_P - 2 >= 0 (log-convexity of Z):
|xi^T E xi| <= ||r_xi||_inf sqrt(delta) sqrt(xi^T(F-L)xi).
Proof: E[(1-a/b)v^2] = E[(b-a) r v] with r = v/b and |r| <= ||g||_inf; then Cauchy-Schwarz.
Corollary (V): if D >= cF and ||g_xi||_inf^2 <= B F_xi on the class, then L >= (1 - sqrt(B delta)/c) D and L >= (c - sqrt(B delta)) F. Converse (V): L >= k'F implies L >= k'D, since D <= F.

Comparators (exact Wick formulas, matched to a literal grid transfer matrix to 1e-6 relative):
- Gaussian linear and single-site quadratic sources, massless (antiperiodic) and gapped (m = 0.5), N up to 256, H up to 32: k* >= 0.67 everywhere (N).
- Rich span (all depths x 12 bounded bins), oscillator grid, d = 2. Gapped (omega P >= 10): max|D-L|/F <= 1e-2 and k* -> 1. Massless (lam = 0.93, omega P = 0.6-4.5): |D-L|/F = 0.16-0.53 and k* = 0.14-0.25 at D/F >= 1e-4 (N). Two-state: k* = 0 with D/F = O(d/(H+d)).
- max|D-L|/F tracks sqrt(delta) throughout (s/late.py).

Classification. (i) is governed by delta, which goes to 0 iff P x (finite-volume gap) is large; in infinite volume it needs P >> log V / m. So: (a) at late P in fixed volume, (i) holds automatically for any lattice theory, massless included, and D = L + o(F). Then (ii) is literally the source spectral coercivity, i.e. equivalent to the target. (b) At fixed P with small P x gap, or in the thermodynamic order, (i) is false in massless comparators. So it is a gap-dependent statement, implied by the target, not a cheaper input.

## 5. Obstruction (V)
By Lemma B and its converse, the BSD-style two-computation comparison carries no information beyond L at late P. Every route through E ends at D >= cF on non-far-held sources, and at late P that is L >= cF, the gap on the source's spectral support (uniform in a and volume). Before late P, E is a book/thermal effect that fails without a large P x gap. Named inputs that would close (i), not the gap: delta -> 0 (book or sublinear-pressure; needs X77-type UV control uniform in a) and bounded B. The gap stays exactly in (ii). No continuum gap claimed.
