# REVIEW-M114 (adversarial reviewer, Dec 24). Target: SMALL-ASPECT-FALSIFIER.md + scripts in this folder.
Reruns: all six scripts rerun; outputs byte-identical to the stored *_out.txt. certify_fermion.py reran in 6 s, same intervals
(k=1/2, n0=128: one-mode [3.05781382043e-4], Dirac [1.22312553e-3]). Extra check (numpy): one-mode z^(1/2) for even n = 32..258 is
strictly decreasing; z(256) = 3.01810e-4; n -> inf limit ~ 16 e^{-2 sqrt3 pi} = 3.00457e-4.

## Overall: HOLD WITH FIXES. The main result (fermion falsifier, cap e < 3.0579e-4) stands. All fixes are about scope and wording.

## (1) Zero-mode-deleted Gaussian: OK, one wording FIX
- RP failure checked. The lattice 1D zero-mode-deleted G at r = L/2 is -L/8 + (L^2-1)/(12L) = -0.34375 for L = 8, which matches. The
  Gaussian measure is RP iff the covariance is RP on linear functions, so the witness is valid. Min eig -0.807 and the holonomy
  values were reproduced.
- (T) failure checked. d = -alpha log t + alpha log 2 - (1/2)log 2pi + Fock gives -4.385 at t = 64, as stated.
- FIX F3. §0 and the §1 header say flatly "NOT (T)". §1(d) shows that Z = V det'^{-1/2} IS (T), with a vol_S-degenerate vacuum. Say
  "not (T) in M113's normalizations; the only symmetric (T) normalization has d -> log vol_S". The measure is not RP in any normalization.

## (2) Wilson fermion: OK
- Identity checked by hand. With M = M_s + 1 - cos p0, M^2 + s^2 = 2(M_s+1)(cosh E - cos p0), which is linear in cos p0. That is the
  r = 1 property. With antiperiodic p0: prod = (M_s+1)^t (2cosh tE + 2) = (M_s+1)^t e^{tE}(1+e^{-tE})^2. E matches Lüscher's
  cosh E = 1 + (M_s^2+s_s^2)/(2(1+M_s)). This is a plain algebraic identity (Check 1, 2.8e-16), so there is no trace-vs-supertrace
  ambiguity: the weights are all positive (antiperiodic => trace). Z = det D_W = prod (M^2+s^2)^2 > 0. Z is symmetric in the axes, so
  the same formula holds in every direction, t = 1 included.
- C_S^t: d_i compares (t, S) with (2t, S) on the same slice, so the term 2t log C_S - 2t log C_S cancels exactly. Shape independence of the
  constant is not needed.
- Z^{1/4}(t,S) = C'_S^t Tr_{(x)_p C^2} ((x)_p diag(1, e^{-E_p}))^t. This is a spinless-fermion Fock trace, exact because the 4 Dirac modes
  at each p_s have the same E. It is (T) as a function of shape. The note correctly does not claim it is a local RP theory and gives the
  Dirac value for that case.
- Gapless: the vacuum is unique (antiperiodic p_s != 0, so all E > 0). Gap = E_1(l) with l E_1 -> sqrt3 pi. Checked.
- Certificate: the half-space symmetry (x8) is valid for even l (no p = pi). Numbers verified.

## (3) Theorem: OK as stated, scope FIX
- Logic: Dot's M106 uses only (T) and Z > 0 (Steps 1-9). Its conclusion is a gap >= c/n0 on ALL slices of side >= 2n0. The fermion has
  z(128) <= e for e >= 3.0579e-4 and gap ~ 5.44/l -> 0 as l -> inf at fixed n0. So the implication fails for every c, C. Correct.
  (This is "gap -> 0 as l -> inf at fixed n0", not "faster than c/n0".)
- FIX F1. State the scope in §0 ("NO k = 1/2 seed theorem valid under (T)") and in §4. The refuted conclusions are the volume-uniform ones.
  Not refuted: (a) a gap bound confined to slices of side <= C'n0 (the fermion has n E_1 ~ 10.9 on its own seed slice, consistent with
  the §3 purity lemma); (b) the bare invariance "z(n) <= e => z(2n) <= e" (the fermion's z decreases in n, N). Also refuted: any
  contraction z(2n) <= A z(n)^2 with q = A e < z(2n0)/z(n0) (~ 0.987 at n0 = 128).
- FIX F2. The "z(n) <= e for all n >= n0" variant does not weaken the cap to 3.93e-4. With the decreasing tail (N, checked to n = 258)
  the same 3.058e-4 holds at n0 = 128. The 3.93e-4 is only the n0 = 32 instance. The sharp (N) cap is inf_n z = lim ~ 3.0046e-4. A
  rigorous all-n version needs a certified tail.

## (4) Massive scalar lemma and compact U(1): OK, small FIXes
- Purity lemma rederived. sum p^2 <= p0^2 + p1(1-p0) = (1-r)p0^2 + r p0 is increasing in p0 <= 1/(1+r), so the max is (1+r^2)/(1+r)^2.
  Correct. Mode bound x <= tanh(eps/2) and the numbers 4.51 / 7.60 / 8.81 checked.
- FIX F5. "The zero mode e^{-nm} is exactly the gap": write e^{-n w0}, w0 = 2 asinh(m/2), as the script uses.
- U(1): electric and magnetic flux energies rederived (e^2 l_j/(2b l_k l_m), 2pi^2 b m^2 l_c/(l_a l_b)). The duality floor of
  24 e^{-pi/k} (12 states at level pi/l at b = 1/2pi, minimum over b by AM-GM) checked against the table. Check 1 (4.6e-13) confirms
  that the FORMULA is (T). Whether it equals monopole-free Villain is still the unreviewed 4D Hodge step. That step is not load-bearing.
- FIX F4. "z^(1/2) >= 1.90 (b = 0.65)" is 1.8969 in the output, so write ~1.90 (or >= 1.89). "≳ 0.52" is 0.5165. Both are monopole-free
  values with monopoles unbounded (C), so "≥" should not appear in §0 either.

## (5) Labels and SU(2): OK with FIX
- The SU(2) section is labelled GUESS and uses M113's gas. The reruns match (2.33 / 2.47; k = 1/4: 2.45 / 2.52).
- FIX F6. The last line of §0, "Small aspect does not move the seed into control", rests on the §5 GUESS. Label it GUESS.
- Minor F7. §4 "k = 1 bottoms out at 0.277" is the n -> inf limit (0.285 at n = 64). §5 "z ~ N e^{-lE1/k}": N = 2 x (lowest-level
  degeneracy), e.g. 16 = 2 x 8 for the one-mode fermion.
- Literature items (Osterwalder–Seiler, Fröhlich–Spencer, Villain b_c ~ 0.64) are labelled C or GUESS. Fine.
