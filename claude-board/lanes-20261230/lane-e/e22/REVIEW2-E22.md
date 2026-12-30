# Second hostile review of E22, section 1 only (Dec 30). Verdict: HOLDS WITH EXACT REPLACEMENT WORDING
Theorem 2 is no longer empty and its proof is correct. No error in Theorem 1 or in the Corollary's proof. Five statements need rewording (section 5): R1 (what a_* and A depend on), R2 (s = 0), R3 (Maxwell satisfies RARE only for some triples), R4 (which pairs are known not to suffice), R5 (the "So for bounded fields" sentence covers more than was proved). One label can be raised: rho < 1 in Maxwell is provable (section 4).
Labels: V re-derived here; N numerics here; C from a source; O open.

## 1. Theorem 1: holds (V, given the listed inputs, E20 Theorem 2 and E21 section 1)
- K <= E[O_c^4]/S_O(2b)^2 <= 4 a^{2q}. D = S_O(b/2)/S_O(2b) <= p/S_O(2b) <= 2 a^q, by p^2 <= E[O_c^4]. Since b >= a these are <= 4 b^{2q}, 2 b^q.
- With c(b/A) <= C (b/A)^{-d} the exponents are (1-w)(4+q) - w(d-2q)/2 and -(d-2q)/2, both negative for A large. The integral is <= (2C'/g) a^{-g} < ln 2. S_O is continuous (Laplace transform), so the condition cannot stop, S_O(oo) >= S_O(2a)/2 > 0, against the unique vacuum. a >= 4 s0 is needed.
- O must be real. |O| <= 1 gives E[O_c^4] <= 4p, hence the factor 2; for an indicator |O_c| <= 1 and the factor is 1.
- **No constant depends on O or E.** But a_* is not a function of q and d only: it depends on A, on C of DECAY_d, on kappa_0 and on s0, i.e. on the phase. This matters if several phases, or phases along a sequence, are compared.
- Two-ball bullet: right. The midplane is at distance a from both; each field is of size a/A measured from there; Cov = <Theta O_2, O_1>, Cauchy-Schwarz.

## 2. Corollary and "from fields to events": hold (V)
- With E[O_c^4] <= p: p a^{-eps} < p^{1/2} a^{-q} gives p < a^{-2(q-eps)}. Choose q strictly between s/2 + eps and d/2. So A = A(s, eps, d), and "large a" is uniform in E.
- s = 0 says nothing (p <= 1/4 < 1 always).
- Complements: 1_{E^c} - P(E^c) = -(1_E - P(E)), so S and p are the same and the definition is consistent. p < a^{-s} gives min(P(E), P(E^c)) <= 2p. P(E) = 0 or 1 gives S = 0: does not persist.
- Fields to events: S^{1/2} is a seminorm and O_c = int (1{O>u})_c du over [-1,1], so the first inequality holds. The second: with v = p^{1/2} + |u - E O|, Cauchy-Schwarz gives (int p_u^{1/2} du)^2 <= (int p_u v du)(int du/v) <= (3p/2) * 2 ln(1 + 2 p^{-1/2}). So a single logarithm is right (N: largest ratio seen .98 on 20000 random laws; .29 to .32 on p_u ~ e/u^2). p >= a^{-N} is used to absorb the logarithm.

## 3. Theorem 2: correct and not empty (V)
Proof written out: no gap -> (REACH) persisting events at a_j -> oo -> (DECAY_d, Corollary) p < a_j^{-s} for large j -> (RARE) impossible. Each hypothesis is used exactly once. The quantifiers fit: RARE and the Corollary hold for all large a, REACH along one sequence, same s, eps, A.
**Why the old collapse is gone.** The old RARE alone meant "nothing persists", because a field can be scaled down. An event cannot. RARE alone is now strictly weaker than "nothing persists": Maxwell has RARE and has persisting events.
**What remains of it, and should be said:** GIVEN DECAY_d, the Corollary makes RARE equivalent to "for large a no event of size a/A persists". So the content is the Corollary; Theorem 2 is one step of logic on top of it.
**Do two of the three suffice?**
- RARE + REACH: no. Maxwell, for triples as in R3 (needs H1 to H4 and H3b in free Maxwell: C).
- DECAY_d + RARE: gives "nothing persists", which is a gap only through REACH. Whether H1 to H4 supply REACH is open (O).
- DECAY_d + REACH: leaves type (a). Open (O).
- For the last two pairs no counterexample exists, because no gapless example with H1 to H4 and DECAY is known (E21 section 4). If DECAY_d alone gave the gap, the theorem would be redundant, not false. Do not write "no two of them suffice".
**All three follow from the gap:** right. The spectral measure of the event has mass S(0) <= p on [m, oo), so S(2a) <= p e^{-2ma} < p a^{-eps} for large a; DECAY_d holds for every d; REACH is an implication with a false premise. "Gap" must mean the gap on the enlarged space of H3b. E1's Theorem 1 applies there, since T generates its Hamiltonian.
**REACH alone equivalent to the gap, given DECAY_d and RARE:** right, both directions. REACH says "gap, or something persists arbitrarily far out". It is satisfiable with its premise true (Maxwell). It becomes weaker as eps grows and as A falls (an event of size a/A' is one of size a/A for A' >= A).

## 4. Free Maxwell (V except H1 to H4, H3b: C)
- **RARE.** Let rho be the largest correlation, in ordinary variance, of linear fields in the two mirror regions. Gaussian hypercontractivity: E[f g] <= ||f||_{1+rho} ||g||_{1+rho}. For f = 1_E - P: ||f||_{1+rho}^{1+rho} = p [P^rho + (1-P)^rho] <= 2^{1-rho} p. The mirror event has the same norm. So S <= (2^{1-rho} p)^{2/(1+rho)} <= (4p)^{2/(1+rho)}. It is symmetric in P and 1-P, so it covers rare and almost sure events. (N: half-lines at rho = .05, .3, .687, .9: S is at most .71 of the sharper bound.)
- S/p <= 16 p^{(1-rho)/(1+rho)}, so RARE holds for eps < s(1-rho)/(1+rho). **This condition is needed up to equality:** half-space events of the best correlated field with p just below a^{-s} have S/p = p^{(1-rho)/(1+rho) + o(1)} and persist when eps > s(1-rho)/(1+rho). So Maxwell does not satisfy RARE for every triple.
- **rho < 1 can be proved, uniformly in a.** F(f) = A(J), J = delta f a conserved current supported in the region, variance = sum_mu ||J_mu||^2 in the homogeneous H^{-1}. Take chi = 1 for |x| <= r, 0 for |x| >= R, linear in ln|x| between. Hardy in d = 4 (constant 1) gives ||grad(chi u)|| <= C ||grad u||, C = 1 + 1/ln(R/r). By duality ||J_1|| = ||chi(J_1+J_2)|| <= C ||J_1+J_2||, so 1 - rho^2 >= 1/C^2. The first region lies in a ball of radius r = 1.118 a/A about its centre, the mirror region outside R = 2a. Hence rho <= .687 for A = 8 (.638 for 16, .564 for 64), nonincreasing in A and -> 0. So (1-rho)/(1+rho) >= .185 for A >= 8, and **eps <= s/6, A >= 8 is enough.** The bound is crude.
- **REACH.** For f of size a/A scaled with a, E = {F_12(f) > 0}: p = 1/4, S = arcsin(rho')/(2 pi), rho' = S_{F(f)}(2a)/Var F(f). Var is finite (F has a bounded symbol in momentum space, f is square integrable). rho' > 0 because S_{F(f)}(2a) = int e^{-2aE} dmu > 0 for a nonzero state, and it is scale free.
- **Reflection sign.** In time reflection F_ij keeps its sign and F_0i changes it. The ordinary correlator on the axis is + for F_12, - for F_01 (N). S uses the reflected event: for {F_01(f) > 0} it is {-F_01(theta f) > 0}, so S > 0 again, while the ordinary covariance of the two unsigned events is negative. Choose F_12, or say that Theta carries the sign.
- "0 < x_0 <= a/A" is the support before translation: S(2a) compares E moved by 2a with Theta E, gap 2a.
- DECAY_d fails: S ~ t^{-8} exactly, c(a) has a positive limit.

## 5. Exact replacements
- **R1, Theorem 1:** "For every q < d/2 there are A = A(q, d) and a_* (depending on q, A and the phase through C, kappa_0, s0, but not on O) with ... for all real O of size a/A with finite fourth moment."
- **R2, Corollary:** "Let 0 < s < d, 0 < eps < (d-s)/2, A >= A(s, eps, d). Under DECAY_d there is a_1, not depending on E, such that for a >= a_1 a persisting event of size a/A has p < a^{-s}: it or its complement has probability < 2a^{-s}." In Theorem 2 delete "s > 0".
- **R3, Maxwell:** "Free Maxwell fails DECAY_d. It has REACH, and it has RARE for every triple with eps < s(1-rho)/(1+rho), for instance A >= 8 and eps <= s/6 (rho <= .687, V). For larger eps it can fail RARE. REACH: {smeared F_12 > 0}, p = 1/4, S = arcsin(rho')/(2 pi), rho' > 0 independent of the scale. RARE: S <= (4p)^{2/(1+rho)}, rho the largest linear correlation of the two mirror regions." In Theorem 2 it is cleanest to add "eps <= s/6, A >= 8", which only restricts the constants (a smaller eps makes RARE weaker and REACH stronger).
- **R4, add after 'All three follow from the gap':** "RARE + REACH alone do not give the gap (Maxwell). For the other two pairs this is open: no gapless example with DECAY is known. Given DECAY_d, RARE says the same as 'no event of size a/A persists at large a'; without DECAY_d it is weaker."
- **R5, line 22:** "So under DECAY_d a gapless phase is of one of two types: (a) events persist at arbitrarily large scales, and all of them are rare or almost sure; or (b) for large a no event of size a/A persists. In case (b), for every eps' < eps and N, no field |O| <= 1 of size a/A with p >= a^{-N} has S_O(2a) > p a^{-eps'} for large a. A possible reading (G): the low modes are too extended, or too weak against shorter-distance fluctuations." The present text drops p >= a^{-N} and the loss in eps, and gives the reading as a conclusion.

## 6. Not verified
H1 to H4 and H3b in the Lean source or for bounded functionals of free Maxwell; E20 Theorem 2 and E21 section 1 beyond their use here (read, not re-derived line by line); Gaussian hypercontractivity is quoted (standard); whether RARE or REACH holds in any interacting theory; literature. Sections 2 to 4 of E22 were not reviewed.
