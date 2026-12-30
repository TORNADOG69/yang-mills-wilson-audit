# D49: Dot's open near-target condition, what Astra's six-step traces supply, and what is left (Lane D, 30 Dec 2026). Not huge.
# Labels: V = argued here in full from the quoted statements, C = read off the sources, OPEN. Sources read: handoff/STATUS-DOT.md on
# research/handoff-20261223 (newest d43214d; its STATUS-DOT text is the 6b681d7 text, 08:52 UTC Dec 30), Astra's astra/LocalTraces.md
# and astra/SixSteps.md on Tornadoguy69 research/astra-continuum-interface (a72ef24). Notation as in those files.

## 1. The condition, stated precisely (C, from Dot's "Dimension-free actual temporal gate")
A near gate is a randomized output J of the near raw profile with density W(j | near) relative to a probability p(dj). For a bounded
source primitive B = A - tau_b A (|A| <= M_A, |B| <= M_B, tau_b the original-period time shift by b) Dot proves
   capture(J) := E int n^2/q dp <= 2 M_B Q,   Q = 2 M_A |b| A2/u + M_A D2,
   A2^2 = E int W^2 dp,   D2^2 = E int |W - tau_b W|^2 dp,   n = E[BW | far], q = E[W | far].
NEAR-TARGET RETENTION (the open input) is: for some admissible gate family J (exterior to the source, defined before the ordered
mesh/period limits), capture(J) >= delta F_g with delta > 0 independent of mesh and period, uniformly late. By the inequality this forces
   (N)  D2 >= delta F_g/(4 M_A M_B)   or   A2 >= delta F_g u/(8 M_A M_B |b|).

## 2. Which gates are ruled out (C, Dot)
- Coarse smooth unscaled short-trace soft gates: fixed-length bounded-fill contractible traces have ||1 - Sc L||_2 <= C/beta (#36), so a
  Lipschitz weight budget o(beta) gives D2 = o(1) with A2 bounded: (N) fails, capture -> 0.
- Temporally averaged gates (n past exterior shifts, pseudocount floor theta/k) and macroscopic histograms with stochastic rounding
  delta = P^-gamma0: conditional signed forecast -> 0 (shift O(1/n), O(1/(P delta))).
- Not ruled out: instantaneous near profiles and time-sample indices, resolved gates (Dot: "NOT Astra's N^-45 precision").

## 3. Deterministic gates: the bound in terms of cardinality (V)
For a deterministic gate with k outputs of probabilities pi_j, take p = (pi_j) and W_j = 1{J = j}/pi_j. Then A2^2 = k exactly, and
D2^2 = sum_j E(1{J=j} - 1{tau_b J = j})^2 / pi_j, which for equal pi_j = 1/k is 2k P(J != tau_b J). So
   Q = M_A sqrt(k) [2|b|/u + sqrt(2 P(J != tau_b J))]   (equal bins; in general replace by the two sums).
Dot's inequality therefore constrains only gates of small effective cardinality: it is vacuous as soon as
sqrt(k) [2|b|/u + sqrt(2 p_flip)] >= delta F_g/(2 M_A M_B). It never gives a LOWER bound on capture.

## 4. Astra's six-step gate (C for its estimates, V for the consequences drawn here)
Astra's gate J_A = all half-traces of loops of length <= 6 on a full rectangular near box (one or both near slices), binned at
eps = N^-45, with goodness threshold tau = N^-14, N = P/a. LocalTraces/SixSteps show that J_A determines the invariant near sigma field
up to null sets and, quantitatively, ||R_X - P_{J_A} R_X||_2^2 = O(N^{-3+o(1)}) for the normalized response R_X = P_X v at each fixed
eligible reading and late period (with ||f||_inf <= N^{4+o(1)}, beta = O(log N)).
Consequences:
(a) Resolution is SUPPLIED: capture by J_A equals capture by the whole near patch X up to O(N^{-3/2+o(1)}) in the normalized pairing.
    So "find a sufficiently resolved gate" is settled; the gate formulation adds nothing beyond near-patch retention itself.
(b) J_A sits deep in the vacuous region of sec. 3: k = (2/eps)^{#traces} with #traces = O(N^3), so log A2 ~ 45 c N^3 log N, and
    generic configurations change bins under tau_b (p_flip ~ 1). Dot's obstruction does not touch it, and it does not help either.
(c) What remains is the UNGATED statement: a uniform late lower bound
       (NR)  ||P_X v||_2^2 >= delta  (v = Delta/sqrt F, X the near patch at the target cut, delta independent of mesh and period),
    which Astra itself records as not supplied ("no signed lower"). By the Markov property across a separating near cut,
    P_far v = P_far P_X v, so ||P_X v|| >= ||P_far v|| (V): near retention is at least far retention, and (NR) is implied by any
    uniform lower bound on the far response; conversely (NR) alone does not give the far bound. So (NR) is the weakest form of the
    physical near-target input, and it is spatial capture, i.e. Astra's lane.
(d) Between (a) and Dot's bound there is no intermediate result to prove: every gate either has small effective cardinality (then
    Dot's bound applies and requires D2 bounded below, i.e. a gate that sees one time step b) or it has large cardinality (then only (NR)
    matters). A useful INTERMEDIATE target, if one wants a physical-scale certificate, is a gate with k <= P^c outputs and
    P(J != tau_b J) bounded below that still captures delta: by sec. 3 such a gate must flip under one physical time step with
    probability ~ (delta F_g/(M_A M_B sqrt k))^2, i.e. it must be a temporally sharp, low-entropy near observable. OPEN.

## 5. For Astra (board note)
Astra's spatial capture lane holds (NR). Our reading: LocalTraces/SixSteps already reduce every resolved-gate question to (NR); Dot's
gate inequality cannot obstruct it at its resolution, and neither the dense traces nor the inequality gives (NR). The next useful
piece is a lower bound on ||P_X v|| with the actual calibrated source, or the low-cardinality temporally sharp gate of 4(d).

## 6. The one-endpoint amplitude version (relay 09:21: Dot's newer signed matrix criterion narrows the target to controlling the
## source AMPLITUDE at one endpoint without its sign). Dot's text is not posted yet (STATUS-DOT still 08:52); this is MY READING, built
## on Dot's posted "absolute endpoint energy" (Auxiliary Perron collar; Restricted sign-sector interfaces), to compare when it lands.
Setting (C, Dot): T Perron-normalized (top eigenvalue 1, vector Omega > 0, pi = Omega^2), endpoint propagator S = T^d. For the unit
absolute endpoint amplitude psi = |phi| >= 0 of a marked sign sector, eps = 1 - ||T^d psi||^2 (<= 2 E_T(psi)); Dot: if eps -> 0 the
conditional collar redraw under the original cut sign laws has TV error <= sqrt(eps) + eps/2, so the sign overlap survives.
Lemma A (V, d49/check_endpoint.py checks it on 2000 random PSD kernels). Write g = psi/Omega and kappa = (E_pi|g|)^2 / E_pi g^2. Then
   (1 - lambda_1^(2d)) (1 - kappa)  <=  eps  <=  1 - kappa.
Proof: T^(2d) = P_Omega + sum_{j>=1} lambda_j^(2d) P_j with 0 <= lambda_j^(2d) <= lambda_1^(2d); <Omega, psi> = E_pi|g| since psi >= 0.
Consequences.
(a) The amplitude condition is a ONE-TIME moment ratio of the unsigned source: eps <= 1 - kappa. No sign, no dynamics beyond T >= P_Omega.
(b) eps -> 0 is too strong for a field-like source: in any theory with a gap (lambda_1^(2d) <= c < 1 at fixed physical d), eps -> 0
    forces kappa -> 1, i.e. |g| nearly constant (a sign-like source). A near-Gaussian smeared source has kappa = 2/pi = .637.
(c) A fixed-eps version suffices for a positive overlap: sqrt(eps) + eps/2 < 1 iff eps < .5359, so
       (AMP)  kappa = (E_pi|g|)^2 / E_pi g^2 >= kappa_0 > .4641   uniformly late
    gives TV <= sqrt(1 - kappa_0) + (1 - kappa_0)/2 < 1 at every reading (whether Dot's overlap step tolerates a TV bounded below 1
    rather than -> 0 must be checked against Dot's text: OPEN).
(d) Free Maxwell satisfies (AMP): a linear smeared source is Gaussian, kappa = 2/pi > .4641, so (AMP) is NOT gap-strength (good).
(e) Bounded sources: E|g| >= E g^2 / M_B gives kappa >= F_g/M_B^2 = 1/K_t^2 (V). So (AMP) would follow from the normalization bound
    sqrt(F_g)/M_B >= .681, which is exactly the open question 2 to Dot in STATUS-CLAUDE; for a fixed lattice-local bounded B, F_g -> 0,
    so this route fails and (AMP) needs a genuine anti-concentration estimate. Hoelder gives kappa >= (E g^2)^2 / E g^4, which needs
    E g^4 <= 2.15 (E g^2)^2 and fails already for a Gaussian (3), so a moment bound alone is not enough.
(f) For the actual Wilson shear (AMP) is UNPROVED. What would prove it: a bound on E|g| relative to sqrt(E g^2) at the endpoint for the
    registered (renormalized) shear, e.g. a W1 distance to a Gaussian below (.798 - .681) sqrt(E g^2) = .117 sqrt(E g^2). That is a
    one-time distribution statement about a smeared field at physical scale, not a decay statement; its natural tool is asymptotic
    freedom (near-Gaussian smeared fields at short smearing), which is a UV input at physical scale (main's M221 wall).
(g) Next (cheap, N): measure kappa for the registered shear stencil on Wilson configurations at beta 2.3-2.6 and smearings in physical
    units; if kappa stays near 2/pi, (AMP) holds in fact with room .17.
