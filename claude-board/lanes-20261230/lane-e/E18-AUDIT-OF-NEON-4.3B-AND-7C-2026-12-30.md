# E18: audit of Neon's Theorems 4.3B and 7C (fork @8c33038), and a many-box form of the witness (Lane E, Dec 30)
Labels V / C / N. **Not a gap proof.** One fresh hostile referee (e18/REVIEW-E18-E17.md: main results hold, two claims corrected, all fixes applied).
**Short answer.** Both theorems are correct as implications. Their hypotheses do not contain the gap: free Maxwell satisfies them. 4.3B is an exact restatement of the shear's threshold m_* > 0, so it is the gap in another form. 7C turns it into one positive quantity, delta(T), which is **open and at least as strong as the gap**. Pure-gauge locality (PG-1) holds in Maxwell too, so it is not the missing SU(2) input.

## 1. What H1 to H3 assume
Neon cites "AcceptanceSpec H1-H3" without writing them out. As used in the proofs:
- **H1:** the ordered continuum limit exists; reflection positivity, unique vacuum in each phase.
- **H2:** full Euclidean covariance in the limit, hence the spectrum lies in E >= |p| and the momentum shells are Lorentz invariant.
- **H3:** a real symmetric conserved stress tensor, and the registered shear is a nonzero multiple of J_12 (#64).
- **One more is used but not listed:** the last step, gap >= m_12/2, is #55/#64 and needs the bounded slab insertion (E1's H4) and the translation Ward identity for all words. It should read "H1 to H3 plus #55/#64". Also used and not listed: the phase measure has full support at the selected phase and the shear's spectral measures depend continuously on the phase (#64 section 4), needed for m_* <= m_12; and the ordered limit of the normalized reading exists, is nonzero, and is continuous in the spatial offset.
**Gap hidden? No (V).** Free Maxwell has all of them with m_* = 0. They are strong in another way: they are the existence of the continuum theory with its symmetries, which is not proved by us.

## 2. Theorem 4.3B: holds (V given H1 to H3)
- Shell weights, the bounds E[u] <= 8 and E[u^2] <= 72, the large-mass bound, the 3 and 7 limits, and the exclusion of heavier masses: rederived, correct. Numbers: T<p^2> = 3.001 (spin 2) and 7.003 (spin 0) at mass 1, T = 10^4; massless .706, .072, .0072 at T = 10^2, 10^3, 10^4.
- The constant 7/6 and the chain m >= m_12/2 >= m_*/2 are right. m_* is the smallest threshold over all phases: this helps the implication, not its converse (a gap in one phase alone does not give m_* > 0).
- **What it is.** T<p^2> lies between 3 m_* and 7 m_* at late T. So the same-time spatial shift carries the same information as the time decay rate m(t) of E13. "No time shift" is a real simplification of what must be compared on the lattice (E16's thermal condition is not needed), but not a weaker target: **EQ** with m_* > 0.
- **One T says nothing.** Delta_sp(T; c) > 0 at every finite T, also in Maxwell, where it falls like c^2/T. The statement needed is a floor that survives T -> oo, after mesh and period. This is E13's "beat the massless rate" again.

## 3. Theorem 7C: holds, with three remarks (V)
- Orthogonality in the full four-dimensional measure is right and repairs 4.3C's false example (i). Conditions, as Dot also notes: the map must read only links of the closed box, not only change interior ones.
- Bessel, the Sobolev step and the torus zero mode are right. Order: mesh, then period and M, then T.
- **Remark 1: "breaks in the adjoint theory" is not a pass of the second test.** What breaks there is the proof of the implication. An argument for delta > 0 is what must fail there. PG-1 is true in Maxwell, where delta -> 0 (V), and in SU(2) in d = 5, whose weak-coupling phase is expected to be massless (C). So PG-1 cannot be the reason for delta > 0.
- **Remark 2:** the best witness is Dot's u_0 = (P_J - P_D) h, so the unproved quantity can be written without any map T_0 or weight:
**delta(T; c) = |(P_J - P_D) h|^2 / |h|^2, needed: limsup delta > 0 as T -> oo**, for a box A of side c sqrt(T) around the origin, D its full boundary, C the cut, J = D with C inside A, h = the late forecast of the shear on C. In words: the field on the cut inside one diffusive box, once the box boundary is known, still carries a fixed share of what the slice knows about the source.
- **Remark 3: at least as strong as the gap (V).** delta <= 6 G(0) Delta_sp, so delta > 0 implies the gap. Nobody has shown that the gap implies delta > 0. It is true in Dot's massive Gaussian example. So it may be a harder target than the gap itself.

## 4. An equivalent many-box form, no witness needed (V)
Tile the cut region by boxes A_n, n in Z^3, side ell = c sqrt(T), with D_n, J_n as above. Let V_n = L^2(J_n) minus L^2(D_n) (orthogonal complement), u_n = P_{V_n} h.
**Proposition.** For every K,
Delta_sp(T; c) >= (1/(6 Lambda_K)) * sum_{|n| <= K} |u_n|^2 / |h|^2,
Lambda_K = the largest eigenvalue of the Green function of Z^3 restricted to |n| <= K. Hence
**gap >= (1/(14 Lambda_K c^2)) limsup_T Share_K(T), Share_K = sum_{|n| <= K} |u_n|^2/|h|^2.**
*Proof.* By the Markov property a function in V_m has mean zero given everything outside the interior of A_m, and functions in V_n do not see that interior; so the V_n are orthogonal. Translation by one box maps V_n to V_{n+e}. With c_n = the translate of u_n back to V_0, Bessel gives sum_i |h - tau_i h|^2 >= sum_i sum_n |c_n - c_{n-e_i}|^2 (norm of V_0). For a finite set B, sum_{B} |c_n|^2 <= lambda_max(G|_B) sum_i sum_n |c_n - c_{n-e_i}|^2 (Cauchy-Schwarz in Fourier space, vector valued). The left side is 6 |h|^2 Delta_sp. The torus zero mode goes away as in 7C. If ell does not divide the period, use the boxes in a large ball and a cutoff function. []
| K (boxes per direction) | 0 (1) | 1 (3) | 2 (5) | 3 (7) | 4 (9) | 6 (13) |
|---|---|---|---|---|---|---|
| 1/(14 Lambda_K) | 0.2826 | 0.0480 | 0.0182 | 0.0094 | 0.0057 | 0.0028 |
- K = 0 is 7C with the optimal witness. For K > 0 the source may be captured anywhere within K c sqrt(T), in any number of boxes; no map has to be found.
- **Not a weaker target once c is free (V, referee):** all V_n with |n| <= K lie in the space of one larger box, so Share_K(T; c) <= delta(T; (2K+1)c). A floor for Share_K gives a floor for one larger box. The gain is only additivity and a constant (at most 1.7).
- It still vanishes without a gap, for every K: Share_K <= 7 Lambda_K c^2 m_* + o(1).

## 5. Where the gap sits: two separate factors (C)
Share_K = (share of h carried by local innovations of all boxes) x (the part of that share within K c sqrt(T)).
- In a gapped theory the late forecast lives on the scale sqrt(T/m), so the second factor is of order 1 for large K. The first is an ordinary local fluctuation statement.
- For a free massless scalar with a linear source (the shear itself not computed) the late forecast is spread over the scale T, so the second factor falls like (sqrt(T)/T)^3. The first also falls, like sqrt(T)/T because waves of length T are almost fixed by the box boundary.
- So an input that only gives local fluctuations (positive conditional variance in every box, uniformly) cannot be enough: Maxwell has it. What is needed is that the *late forecast* is rough at scale sqrt(T): **the slice must not transmit the source by waves longer than sqrt(T).**
**Consistency test (V, given H1 to H3; it is only the contrapositive of 4.3B and the Proposition).** An argument whose hypotheses all hold in one theory with H1 to H3 and m_* = 0 cannot prove limsup Share_K > 0. Free Maxwell therefore rules out PG-1, reflection positivity, Markov property, conserved stress and uniform local variances, alone or together. Asymptotic freedom without PG-1 is ruled out only by E14's conjectural benchmark (C). **PG-1 together with asymptotic freedom is not ruled out by either:** that pair is exactly pure SU(2), and it is the pair a proof has to use.

## 6. State of the quantity
Open. No proof and no counterexample for SU(2). Main has the quadratic forecast. What this note offers it: aim at one box with c free, or at Share_K; do not fix c. Use u_n directly.
