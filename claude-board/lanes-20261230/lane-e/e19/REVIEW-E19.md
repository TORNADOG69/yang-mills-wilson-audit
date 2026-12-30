# Hostile review of E19 (Dec 30)
**Verdict: the formula and every table row are arithmetically right. The reading is not: one sentence is refuted by the note's own script, one misquotes E18, and the regime of validity is missing. Fix F1 to F4 before use.**

**Sources.** Read: E19, e19/rate.py, parts of E13, E14 and E18. NOT read: 1212.3818, 1602.01076, 1603.07307, Jack-Osborn 1990. arxiv.org is refused by this session's network settings, and I did not go round that. Two searches gave links only, no readable independent source. So the two literature coefficients are NOT confirmed at a source here. What is marked "recalled" below is from memory.

## 1. Derivation: holds
- dx/d ln mu = -2 b0 x^2 and mu = 1/t give dx/d ln t = +2 b0 x^2. ln S = -p ln t + ln(1 + c1 x + c2 x^2), so t m = p - 2 b0 c1 x^2 + O(x^3). Sign correct; c1 < 0 and b0 > 0 give a plus.
- The c2 term enters at 4 b0 c2 x^3, so it is not needed. Going from the spectral form to t changes x(w) to x(1/t) plus O(x^2) logs, whose t-derivative is O(x^3). Same c1 for zero momentum (p = 5) and point separation (p = 8). c1 and b0 do not depend on scheme.
- Trace anomaly: T_12 at zero momentum is pure spin 2. With momentum smearing, the spin-0 part has weight (beta/g)^2 = O(x^2), derivative O(x^3). Contact terms sit at t = 0. A constant lattice normalisation Z(g0) drops out of S'/S at fixed spacing.
- **Smearing does enter: see F3.**

## 2. Coefficients
- **Every row recomputed, all correct.** T = 1/2 per fundamental and 2 per adjoint Dirac flavour; dimensions 2 and 3; b0 = 22/3 - 4T/3; flip at T = 8 C_A/7 = 2.286 (between 4 and 5 fundamental flavours).
- Expected Jack-Osborn shape (2/9) n_V (C - (7/16) R_psi), R_psi counted per Weyl or Majorana fermion (recalled): a Dirac flavour has R_psi = 2T, giving (2/9)(7/16)(2T) = 7T/36. Agrees with E19.
- **Consistency check, not in the note.** N = 1 super Yang-Mills (one adjoint Majorana, T = C_A/2): E19's formula gives c = n_V/8 + n_V x C_A(-2/9 + 7/72) = (n_V/8)(1 - C_A x). The supersymmetric formula c = (1/24)(3 n_V + n_chi + n_V beta/g - ...) (recalled, Anselmi et al.), with beta/g = -3 C_A x, gives the same -n_V C_A x/8 exactly. This tests one combination of the two numbers and their relative sign, not each separately.
- "The pure-gauge term from the first source fits the same formula" is empty: the formula was assembled from it. The only overlap of the two sources is the free value 1/10.

## 3. Shear spectral function versus Weyl-squared coefficient: legitimate at this order
<TT> = Q^4 [A(g) ln(Q^2/mu^2) + B(g) + ...]. The renormalisation-group equation gives A = (Weyl coefficient) + beta(g) B'(g) terms. With B' = O(g) and beta = O(g^3) the difference is O(g^4) = O(x^2). So c1 is common, c2 is not. Massless quarks assumed. Say this in one line.

## 4. What is wrong, with fixes
**F1 (wrong).** "Both the nonabelian term (C_A) and asymptotic freedom (b0) are needed: it is their product."
Refuted by rate.py's own QED line, which the table leaves out: abelian, no asymptotic freedom, c1 = +1.30, b0 = -4/3, **t m(t) = p + 3.5 x^2**, the same number as the 1-adjoint row, and massless. Only the sign of b0 c1 matters, and minus times minus does it. (There the excess shrinks with t.) Also b0 = 11 C_A/3 is itself the nonabelian term in pure gauge, so these are not two separate inputs.
*Fix:* add the QED row and write: "The sign is that of -b0 c1. In pure SU(2) both factors come from C_A. QED with one massless flavour has the good sign too, with both factors reversed, and has no gap."

**F2 (wrong reference).** "This is the first computed place where the pair named in E18 acts together."
E18's pair is PG-1 (pure-gauge locality, no matter) together with asymptotic freedom. It is not C_A together with b0. PG-1 is not used in E19, and the 2-flavour row, which violates PG-1, has the good sign. "First computed" is also unsupported: the ingredients are textbook-level, and that perturbative c can move either way along a flow, depending on matter content, was discussed in the 1990s literature (recalled).
*Fix:* delete the sentence. If anything: "a direct consequence of known two-loop coefficients; no novelty claimed".

**F3 (missing condition, can reverse the sign).** p = 8 needs t much larger than the smearing radius. If the radius stays fixed, then p -> 5 as t -> 0, so "at the shortest scales" with p = 8 is false. For Gaussian smearing, with separation variance s^2 per spatial component, I find for the free field t m(t) = 8 - 32 s^2/t^2 + ... (checked numerically). This beats +65.2 x^2 unless
s/t < .011, .023, .034 at alpha_s = .1, .2, .3.
Lattice artefacts of order a^2/t^2 have the same problem.
*Fix:* state "in the continuum, for a << s << t << 1/Lambda, with s/t below about 1 to 3 percent; or measure the excess against the free field with the same smearing". Alternatively use zero momentum with p = 5, where spatial smearing drops out.

**F4 (overstated).** "The gap needs t m(t) to grow without bound" is right, but "beats the massless rate" is not specific. Massless theories with p at both ends still have t m > p in between: the integral of (t m - p) d ln t equals ln(c_short/c_long), with c the coefficient of t^{-p}. So the sign only says that the effective c starts to fall.
*Fix:* add that sentence, and change the title to "...the first correction to the free rate has the favourable sign, which QED and light-quark theories share".

**F5 (small).**
- The numbers .004, .017, .037 are right for the leading term. The known part of the next order (b1 and c1^2) adds about 8, 17 and 25 percent; c2 is unknown. Say "leading term only, at least 25 percent uncertain at alpha_s = .3".
- "All of the growth must come from the strong-coupling scales": write "practically all".
- "In both of E14's comparison theories the sign is the opposite": true, but only for these flavour numbers. 2 to 4 fundamental flavours and 1 adjoint have the good sign.
- "Believed to be gapless (pions)" is fine for exactly massless quarks. Say "massless", not "light": quarks with a mass give a gap.
- "As read by a fetch tool" is honest. Keep it, and list the coefficients as unverified by the referee.
- The final conclusions (consistency check, not a proof input, does not separate the gap) are correct and are strengthened by F1.
