# Adversarial review of D44 (27 Dec 2026)
Sources read: D44 note, d44/check.py, Dot PROOF.md + AUDIT.md (74a8e0d zip), Astra OppositeArm.md (9149217).
Own checks: review/rcheck.py, output review/rcheck.out.

Verdict: HOLDS WITH FIXES. Sections 1 and 2 algebra correct. Section 3 correct with regime caveats.
Section 4 inequality correct, but two claims are overstated: "no inverse kernel survives" and "reduces exactly".
Section 5 conclusion right, mechanism half-stated.

## Checks run
- check.py: only 498 of 3000 draws are tested (the rest fail the entrywise-positivity filter). 0 violations.
  Its mark is a single-time diagonal f only.
- rcheck (a): generic width-w commutator D=[K_b,X], X a generic Hermitian kernel (no product form). Minimal path function
  S=D/K_w on the slab endpoints. Result: K_cut+1 <= E|S|^4/D_+^2 holds, 786 tested, 0 violations.
- rcheck (b): Dot's sec-6 comparator, n=8..128. K_cut+1 = 3.5..33.5 and R4/kappa^2 = 6e7..2e18.
- rcheck (c): the same comparator at fixed n=8 with eps -> 0. K_cut+1 = 3.5 fixed, kappa = eps^2 -> 0,
  R4/kappa^2 = 3.5/eps^4 -> infinity.

## Errors and fixes
1. Sec 1 check claim. "3000 random positive transfers" should read "498 strictly positive transfers (of 3000 draws)".
   The bracket itself is right: numerator = sum w(1-x)^2 + [S sum w x^2 - (sum w x)^2] with the bracket in [0, nu^2],
   and sum w(1-x)^2 <= nu. It needs only T >= 0 and lambda_0 > 0. No handling of a degenerate top eigenvalue is needed:
   x = 1 terms drop out of the lower bound, and Jentzsch's theorem gives a simple lambda_0 anyway for a strictly positive kernel.
   The beta=1, 2x3^3 number: P=2 admits no d < h. State it as nu_P <= nu_2^{P/2} for even P >= 4, so C+ <= nu_2(1+nu_2) = 7.0e-3.
2. Sec 2 attribution. Replace "(Balaban CMP 1987-89; M151: bounds only, C)" with:
   "(C, Balaban-type. Balaban's stability bounds are stated relative to his own explicit normalization on a periodic torus,
   at weak bare coupling along the asymptotic-freedom flow. Not verified here: (i) that they hold on anisotropic tori V x s
   uniformly for ALL s >= s0, which the s -> infinity step for log lambda_0 needs; (ii) that his normalization equals
   exp(-e_a V s) up to O_V(s) terms uniformly in a. The free Gaussian determinant on V x s has Casimir and zero-mode corrections;
   any E = E(V) suffices, so linearity in V is not needed.)"
   The algebra G_a(s0) <= 2 E V s0 is correct. Do not say "constants linear in physical 4-volume, all temporal lengths"
   as Balaban's statement.
3. Sec 3 regime. The free massless Var_s(H) ~ V/s^5 holds only for s << V^{1/3}. For s >> L the massless box value is
   exponentially small in s/L. The fixed-P, V -> infinity conclusion is unaffected. Replace "impossible in any theory" with
   "impossible in any theory with extensive thermal energy variance (generic for local theories; not proved for SU(2))".
   Write the massless threshold as P >~ (d^2 V)^{1/5}.
4. Sec 4 "no inverse kernel survives". Wrong as stated. Replace with:
   "Jensen applies to any real path function S on the source arc with E[S | slab endpoints] = D/K_w. The minimal choice is
   S_0 = D/K_w, so R4 carries K_w^{-1} entrywise at the source width. More generally, S_delta = (K_delta D K_delta)/K_{w+2 delta},
   with 0 <= delta <= min(i, j+d), interpolates up to the book itself. Only when the registered source is natively a function
   of the field configuration is R4 an ordinary moment, and then it is the RAW (unfiltered) contact moment, which Dot sec 3
   says may diverge mesh-first."
   For commutators: D=[K_b,X] with X a function insertion (Astra's X_a, an average of W/K_a bond marks) gives
   S = X o tau_b - X, a real function of the path, so Jensen applies. For a generic Hermitian X (Dot sec 6),
   use S_0 = D/K_w, which is valid because K_w > 0 strictly.
5. Sec 4 / Verdict "reduces exactly". It is a one-sided bound and can be arbitrarily lossy. rcheck (c) shows K_cut bounded
   while R4/kappa^2 -> infinity, because kappa is killed by source content that the fixed buffer filters out.
   Replace with "K_cut + 1 <= R4/kappa^2 (one-sided; strict loss whenever the raw source has content the buffer i filters out)".
   Add that kappa bounded below is a spectral-content condition at the fixed reading i. It fails for lattice-scale marks.
   It needs sources smeared in time at physical scale. A sharp-time dimension-4 composite smeared only in space has divergent
   contact variance in 4D, so kappa -> 0 for it. D44 does not check that the registered #210 source is time-smeared.
6. Sec 4 uniformity. R4 and kappa live on the stretched circle P+2d, with the right cut at distance j+d ~ P/2. The needed
   input is sup over a <= a0 and large P (or growth o(P / G)), not "uniform in a at fixed reading" alone.
7. Sec 5 mechanism. Astra's mark has S ~ a^{-2} on an event of probability ~ a^2 while D_+ stays bounded. So E S^2 ~ a^{-2},
   kappa ~ a^2 and R4 ~ a^{-2}, giving R4/kappa^2 ~ a^{-6}. These are my scaling estimates, not exact. Both inputs fail,
   so replace "forces R4/kappa^2 -> infinity ... contact moments diverge" with "forces R4/kappa^2 -> infinity; there both
   R4 -> infinity and kappa -> 0". The rest of sec 5 is right: by the criterion, K_cut C- does not go to 0, and K_cut + 1 <= R4/kappa^2.
