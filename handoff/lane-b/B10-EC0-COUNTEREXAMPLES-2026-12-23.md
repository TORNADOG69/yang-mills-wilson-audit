# B10: EC_0 is not group-blind. Two counterexamples, and the hypothesis that separates SU(2) (Lane B, Dec 23)

Statement tested (main's M16/M18). Block spin V_{X,μ} = U_{2X,μ}U_{2X+μ,μ} (b = 2 decimation along coarse lines).
- EC_0: m_V >= min(m(Mρ), M₀), where m_V is the e = 0 mass of the EXACT coarse marginal of V (coarse units), Mρ is the d-dim
  b = 2 MK image, and M₀ > 0 is any fixed cap.
- m_V <= 2 m_E (V): V-observables are fine observables, and coarse plaquettes of V couple to the lightest e = 0 state that couples
  to the energy-like operator. Near a continuous transition, or whenever the true mass is small, m_V is small with it.

## Counterexample A: 3D Z2 gauge theory just below β_c (outside MK's strong-coupling basin)
- Exact transfer matrix (b10/z2_3d_tm.py): temporal gauge, complete spatial tree gauge, e = 0 = invariant under both holonomy
  flips. L = 2, 3, 4 (2^17 states). Strong-coupling check: m(0.2, L=3) = 6.518 against -4 ln tanh 0.2 = 6.50.
- MK (d = 3, b = 2): β' = atanh(tanh(2β)^4). Fixed point β* = 0.683, against the true β_c = 0.7614 (3D Ising universality,
  continuous transition; C).
- For β in (β*, β_c) the MK image flows to the deconfined side. At β_c, β' = 0.8325 > β_c. That is the deconfined phase, which
  is gapped: by Kramers-Wannier it is dual 3D Ising at K = 0.191 < K_c = 0.2217, the disordered phase (V for the duality
  arithmetic).
- So, in infinite volume, 2m(β) -> 0 as β -> β_c^- while m(β') -> m(0.8325) > 0, and EC_0 fails for every M₀ > 0. (V given the
  C inputs: continuity of the 3D Z2 transition and positivity of the deconfined gap.)
- Exact finite-volume numbers (b10/ec_z2_results.txt) show the approach. At β = 0.76, 2m(β,L) - m(β',L) = 2.20, 1.26, 0.74 for
  L = 2, 3, 4. m(0.76, L)·L = 4.87, 4.79 (critical finite-size scaling), while m(0.8325, L) = 1.99, 1.66 is converging to a
  positive limit. The sign change is predicted at L ≈ 7-8, beyond exact reach.
- Inside MK's strong basin (β < β*) EC_0 with a cap HOLDS on the same data: m(β')/m(β) = 1.70 (0.4), 1.49 (0.5), 1.40 (0.6),
  1.21 (0.65) at L = 4. At β = 0.3 it is 2.005, the strong-coupling failure that the cap removes.

## Counterexample B: 3D U(1) at weak coupling (INSIDE MK's strong-coupling basin, no phase transition)
- MK flow (b10/mk_u1_3d.py, exact character arithmetic): β_eff -> ~β/2 + 0.2 per step, flowing to strong coupling from every β.
  For example 32 -> 16.4 -> 8.5 -> 4.5 -> 2.6 -> 1.5 -> 0.8 -> 0.24. This is the classical scaling of a dimensionful coupling,
  so ξ_MK grows only like β.
- True theory: confined at all β, but the mass is generated nonperturbatively by monopoles, m ∝ exp(-π² v(0) β), v(0) = 0.2527
  (Polyakov; rigorous two-sided control of the exponential order by Göpfert-Mack 1982 for the Villain action; C). So ξ_true
  grows exponentially in β.
- So m(Mρ)/m(ρ) ≈ exp(π² v(0)(β - β')) ~ e^{2.49(β/2 - 0.2)}. That is about 50 at β = 4 and grows without bound, so
  2m(ρ) < min(m(Mρ), M₀) for all large β. EC_0 FAILS throughout the weak-coupling regime, and so does SS-M_cap.
- Here FM is not the failing piece. Conditional on the block spins, the fluctuation field is near-Gaussian with mass ~1/(2a)
  (Gawędzki-Kupiainen type; C). So the failure is entirely in EC_0.

## Which hypothesis excludes them, and does SU(2) meet it?
- A is excluded by H2: the MK orbit of ρ flows to strong coupling. SU(2) meets H2 everywhere (SS-flow, CHECKED by main).
- B satisfies H2, so H2 is NOT enough. B is excluded only by H3, an exponent condition on the TRUE theory: the true mass falls no
  faster along the flow than the MK flow, ξ_true(β) <= C ξ_MK(β). In B it fails because the true mass carries an extra
  nonperturbative suppression on top of the coupling's running.
- For SU(2), H3 is the statement ξ_true ~ e^{c₀β} with c₀ = 2.692 <= c_MK = 2.773, i.e. that the gap is generated at the
  asymptotic-freedom scale Λ with no further suppression. That is checked numerically at intermediate β (M7, M12, D4: true
  decays faster) and believed asymptotically, but it is a statement about the true mass gap itself.
- Conclusion (V for the logic; C for the two literature inputs): EC_0 is NOT group-blind. It holds trivially for 4D U(1), but fails
  for 3D Z2 (near β_c) and for 3D U(1) (all weak coupling). Its content for SU(2) is exactly H3, the claim that the SU(2) mass
  scales with Λ. That is the gap's own scaling, so route W's open content (M18) is not a group-blind lemma plus SS-flow.
  The nonabelian input has to enter EC_0 itself.
- Next: FM in the same exact setups (item 2). Then the weakest EC_0 version that closes M14: EC_0 restricted to theories obeying
  H3 at the scale of the step, and whether H3 can be weakened to a one-step, checkable inequality.

## Part 2: FM in the same setups (N; b10/fm_z2_3d.py, raw b10/fm_z2_074.txt)
- 3D Z2 at β = 0.74 (just below β_c), L = 16 periodic, plaquette 0.876 from both hot and cold starts.
- Conditional measure given the decimation block spins: coarse-line pair flips (V preserved, checked) plus heatbath on off-line links.
- Observable: connected (1,2)-plaquette slice sums on odd slices, which are all fluctuation links. 3000 measurements each.
- Unconditioned C(r)/C(0) = 0.136, 0.042, 0.036 at r = 2, 4, 6: slow, near-critical.
- Conditioned on V (three equilibrium V's): 0.0165, -0.004, -0.001 on average. The individual V's give 0.007-0.029 at r = 2,
  then zero within noise.
- So FM holds with a large m_f even where the unconditioned mass is closing. In 3D U(1), FM holds by the Gaussian
  (Gawędzki-Kupiainen type) argument (C).
- Conclusion: FM survives both abelian tests. In counterexamples A and B the failing piece is EC_0 alone. FM looks genuinely
  group-blind; EC_0 does not.

## Part 3: the weakest EC_0 that still closes M14 (V as bookkeeping)
- The chain needs only an a priori bound ξ(β) <= C e^{cβ} with c < 2c₀ = 5.38 (the #128 window). Along the b = 2 MK flow, the
  number of steps from β to the base is n ≈ 4β asymptotically (1/t drops 1/2 per step and 1/t = 2β).
- Lossy SS-M_θ: m(ρ) >= θ m(Mρ) for every ρ on the flow. Iterated, it gives ξ <= C θ^{-n} = C e^{4β ln(1/θ)}. That lies in the
  window iff θ > e^{-5.38/4} = 0.260. So θ = 0.27 (c = 5.24) suffices, against SS-M's θ = ½.
- Margins of SS-M_0.27 on everything measured (it needs m(Mρ)/m(ρ) <= 3.70):
  - deep strong coupling, exact MK + leading 0++ mass: max ratio 2.50 (β = 0.1). It stays below 3.70 for all u > ~1e-8, so NO CAP
    is needed, and the strong-end hole and SS-M_cap's absolute instances disappear;
  - β = 1: 1.17;
  - β = 2.3-2.5 (D4): m(Mρ) coarse 1.1 against fine m = 1.2-1.3, ratio <= ~1;
  - weak coupling, perturbative: 1.96.
  The slack is a factor >= 1.5 everywhere.
- Counterexamples A and B violate SS-M_θ for every θ > 0 (ratios unbounded). So the lossy form still carries the nonabelian
  content: H3 with slack, ξ_true <= C e^{5.24β}, i.e. "the gap is not suppressed beyond twice the asymptotic-freedom rate".
- Proof status: the B8 obstruction applies unchanged. It is still a correlation-upper-bound comparison, and slack in θ does not
  change the direction RP can give. OPEN. But it is now the cleanest single statement on the board: one MK step multiplies the
  e = 0 mass in lattice units by at most 3.70, uncapped, along the SU(2) flow. It closes route W given the multi-step weak-coupling
  RG, with a factor >= 1.5 to spare at every tested coupling.
