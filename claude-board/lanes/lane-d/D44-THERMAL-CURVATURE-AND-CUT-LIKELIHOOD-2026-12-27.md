# D44: Dot's two open inputs of the opposite-arm criterion: C+/C- -> 0 and source-aware K_cut (Lane D, 27 Dec 2026)
Inputs from STATUS-DOT 12:04 UTC Dec 27 (research 74a8e0d, r7-astra-opposite-arm-thermal-curvature PROOF/AUDIT) and Astra's
astra/OppositeArm.md (Tornadoguy69 repo, research/astra-continuum-interface 9149217). Labels V / C / N / GUESS. Not huge.
Criterion (V, theirs): D_C/D_B >= (1 - eps_spec)(1 - eps_cut), eps_spec^2 = K_spec C+, eps_cut^2 = K_cut C-, with
C+ = Z_{P+4d}Z_P/Z_{P+2d}^2 - 1, C- = Z_{P+2d}Z_{P-2d}/Z_P^2 - 1, K_cut = E_{mu+}|H_+|^4/D_+^2 - 1, H_+ = N/K_+ (forecast on the
stretched circle P+2d), D_+ = E_{mu+}|H_+|^2. Same fixed spatial torus throughout; limits: cutoff first, then period.

## 1. Exact bracket for the thermal curvatures (V; exact check d44/check.py, 3000 random positive transfers, 0 violations)
With T positive self-adjoint (Wilson OS positivity), lambda_0 its top eigenvalue, w_n = (lambda_n/lambda_0)^P, x_n = (lambda_n/lambda_0)^{2d},
nu_P = sum_{n>=1} w_n = Tr (T/lambda_0)^P - 1:
   sum_n w_n (1 - x_n)^2 / (1 + nu_P)^2  <=  C+  <=  nu_P (1 + nu_P),     and the same for C- with P -> P - 2d.
Proof: C+ = [S(1 + sum w x^2) - (1 + sum w x)^2]/(1 + sum w x)^2 with S = 1 + nu; numerator = sum w(1-x)^2 + [S'-Cauchy term >= 0],
and <= nu + sum w x^2 - 2 sum w x + nu sum w x^2 <= nu + nu^2 (x^2 <= x); denominator in [1, S^2]. So C+ is small exactly when the
normalized excited trace nu_P is small, apart from near-degenerate states (x_n near 1). nu_P is the same kind of quantity as
X66's h2 = nu(2; 3^3): at beta = 1 on 2 x 3^3 (one lattice point; D41/D43) nu = 6.9e-3, so C+ <= 7e-3 there.

## 2. C+ and C- -> 0 in the ordered limit at fixed spatial torus follows from UV stability (C: rests on Balaban, external)
Theirs (V, audited): G(s) = log Tr (T/lambda_0)^{s/a} is >= 0, convex, nonincreasing, and for P > 8d both log(1 + C+-) <= 8 d G(P/2)/P.
Add (V given the hypothesis): G is nonincreasing, so G(P/2) <= G(s0) for P >= 2 s0. Hence it suffices that
   (UV0)  sup_{a <= a0} G_a(s0) < infinity for ONE physical s0 > 0 on the fixed physical spatial torus V.
Then C+- <= exp(8 d G(s0)/P) - 1 -> 0 as P -> infinity, uniformly in a. (UV0) follows from two-sided UV stability with one local
counterterm for all temporal lengths: |log Z_a(V x s) + e_a V s| <= E V s for all s >= s0 (Balaban CMP 1987-89; M151: bounds only, C);
taking s -> infinity gives |log lambda_0/a + e_a V| <= E V, so G_a(s0) <= 2 E V s0. No gap is used: this is a finite-volume,
UV statement. Explicitly C+- <= exp(16 d E V s0 / P) - 1.

## 3. Hidden-assumption check on volume (C, with an exact free comparator)
log(1 + C+) = second difference of G over 2d >= (2d)^2 min_{s in [P, P+4d]} Var_s(H) (H = -log T/a; spectral calculus, exact).
Var_s(H) is extensive in the spatial volume for any theory with excitations (free massless field: sum_k w_k^2 n_k(1+n_k) ~ V/s^5;
free massive: ~ V e^{-m s}). So C+- -> 0 at FIXED P with the spatial volume growing is impossible in any theory; with a gap m it needs
P >~ (log V)/m, without one P >~ V^{1/5} (massless) or P >~ d E V (UV0 route). If any later step needs C+- small at fixed P uniformly
in the spatial size, that step assumes more than the gap. At the fixed physical tori of the seed route (3l)^3 this is harmless.

## 4. K_cut: conditional Jensen reduces it to an ordinary moment and a capture fraction (V)
H_+ = E_{P+2d}[s | the two cut slices] for the inserted source s (the stretched-circle conditional expectation; the other arc cancels).
|H_+|^4 <= E[|s|^4 | cuts] (Jensen), so
   K_cut + 1 <= E_{P+2d}|s|^4 / D_+^2 = R4 / kappa^2,   R4 = E|s|^4/(E|s|^2)^2,  kappa = D_+ / E|s|^2 in (0, 1]
(exact check: 0 violations; equality when the mark sits on a cut). So eps_cut^2 <= (R4/kappa^2) (exp(8 d G(P/2)/P) - 1).
The "inverse-kernel book moment" is bounded by an ORDINARY single-circle moment of the source; no inverse kernel survives.
Remaining inputs, both uniform in a at fixed reading: (R4) the normalized fourth moment of the registered source, (kappa) its capture
by the bracketing cuts. Neither is gap-equivalent; both are UV / continuum-construction statements for a physically smeared source
(existence and finiteness of smeared Schwinger functions; nonvanishing of the near-cut forecast). No published result supplies them for
4D SU(2) (M151): OPEN, not obstructed.

## 5. Astra's OppositeArm counterexample (checked as a claim; consistent)
Abstract chain transfer (not SU(2)): C+- -> 0 exponentially, K_spec bounded, separated marked moments bounded, true balanced ratio
contracts, yet D_C/D_B -> 0 at each fixed large period. By the criterion this forces K_cut C- not -> 0; by section 4 it forces
R4/kappa^2 -> infinity. Indeed its mark lives on an endpoint shortcut of probability ~a^2 with weight ~a^{-2}, so the contact (same-time)
moments E|s|^4/(E|s|^2)^2 diverge while all separated moments stay bounded. I agree with its conclusion (C: read, not re-derived line by
line): curvature + spectral susceptibility + separated moments do not suffice; section 4 names the missing input precisely: a
uniform contact fourth moment and capture of the registered source.

## Verdict
- C+ and C-: provable at fixed physical spatial torus from UV stability alone (C, Balaban), explicit rate 16 d E V s0 / P; no gap
  hidden. Exact bracket ties them to nu_P (the seed's own quantity).
- K_cut: reduces exactly to R4/kappa^2; R4 and kappa are open UV inputs, not gap-equivalent; Astra's model is exactly R4 -> infinity.
- Obstruction (for any version uniform in spatial volume at fixed period): C+ >= (2d)^2 Var(H), extensive.

## Review (fresh adversarial subagent, d44/review/REVIEW.md, rcheck.py): HOLDS WITH FIXES. Corrections (they override the text above)
1. Sec. 1 is correct (needs only T >= 0, lambda_0 > 0; Jentzsch makes lambda_0 simple). The beta = 1 example: P = 2 admits no d < h;
   restate as nu_P <= nu_2^{P/2} for even P >= 4, so C+ <= 7.0e-3 there. check.py tests only 498 positive draws (no violations).
2. Sec. 2: the reduction (UV0) => C+- -> 0 is valid, but it is NOT a stated theorem of Balaban. Label "C, Balaban-type, extension
   unverified": his bounds are relative to his own normalization, periodic, weak bare coupling; NOT verified: (i) uniformity on
   anisotropic tori V x s for all s >= s0 (needed for the log lambda_0 step), (ii) that his normalization equals exp(-e_a V s) up to
   O_V(s) uniformly in a (Gaussian determinants carry Casimir/zero-mode terms). Any finite E(V) suffices; drop "linear in V".
3. Sec. 3: massless V/s^5 holds for s << V^{1/3}; threshold P >~ (d^2 V)^{1/5}; "impossible in any theory" -> "in any theory with
   extensive thermal energy variance (not proved for SU(2))".
4. Sec. 4: the inequality holds for any real path function S on the source arc (Jensen), including commutators of function
   insertions; for a generic operator insertion use S_0 = D/K_w (K_w > 0), whose R4 then carries K_w^{-1} entrywise. "No inverse kernel
   survives" and "reduces exactly" are WRONG: K_cut + 1 <= R4/kappa^2 is one-sided and can be arbitrarily lossy (Dot's sec. 6
   comparator: K_cut + 1 = 3.5 while R4/kappa^2 = 3.5/eps^4). R4 is the raw contact moment (may diverge mesh-first, as Dot's sec. 3 says).
   kappa >= c fails for lattice-scale marks and for sharp-time composites; D44 did not check that the registered #210 source is smeared in
   time at a physical scale. R4 and kappa live on the P+2d circle, so uniformity over large P is needed too (or growth o(P/G)).
5. Sec. 5: right, but both inputs fail in Astra's model: S ~ a^{-2} on probability ~a^2, so E S^2 ~ a^{-2}, kappa ~ a^2, R4 ~ a^{-2},
   R4/kappa^2 ~ a^{-6} (scaling estimates).
Corrected verdict: C+- -> 0 at fixed physical spatial torus follows from a Balaban-type UV bound (UV0) (C, extension unverified); no gap
hidden. K_cut + 1 <= R4/kappa^2 (one-sided, may be very lossy); R4 and kappa are raw-source inputs, open; in Astra's model R4 -> infinity
and kappa -> 0. Any version needing C small at fixed period uniformly in spatial volume assumes more than the gap.
