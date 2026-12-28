# X78: the raw-source inputs of K_cut for the registered #210 source (Lane C, Dec 28 2026). Credit: Dot's right-arm criterion; Lane D's D44.
Analysis: a/REPORT.md (+ free2d.py, pscan.py, rpjensen.py). Fresh break pass: REVIEW.md (+ rev/), HOLDS WITH FIXES F1–F6, applied below. Not huge.

## Result
1. OBSTRUCTION (V as logic; C for c_a). D44's Jensen bound K_cut + 1 ≤ R4/kappa² applied to the RAW registered source fails: R4 ≥ 1 gives
   R4/kappa² ≥ (E s²/D_+)², and E s² ≥ c_a a^{−4} by conditioning on all links but a sparse set U (U-links farther apart than the stencil share no
   plaquette, so given the rest the source splits into independent one-link terms; with gauge fixing U must avoid fixed links), while
   D_+ = F_b(u) is the registered reading, finite by Accepted convergence. So the bound diverges like a^{−8} (up to c_a, plausibly polylog, C).
   Free 2D comparator (exact Gaussian, a = 1/4 … 1/32): E s² slope −1.99 (= −d), kappa_raw slope +1.95, R4/kappa² slope → −2d, while K_cut itself
   is flat (≈ 7.45). The failure is the bound's, not Dot's criterion's. The registered source IS raw in this sense (#64's P_q, dimension 4,
   physical space-time bump of radius 1/4, D = [T^b, X]); its physical time-smearing settles D44's sharp-time worry but not the contact divergence.
2. REPLACEMENT (V given X55's slab/trace dictionary). Apply Jensen to the WINDOW FORECAST S0 = E[f | window end slices] = D/K_w (Dot's own
   transfer path function; D44 review fix 4), with every link of f (temporal included) inside the window and K_w > 0. The Markov property for
   Wilson spatial-link slices (no gauge fixing needed) gives E[S0 | cuts] = H_+, hence K_cut + 1 ≤ E S0⁴ / D_+². The contact part E Var(f | ends)
   drops out; K_cut and this bound are scale-invariant, so multiplicative renormalization cancels. Free comparator: flat in a (R4(S0) = 7.09,
   kappa(S0) = .044, bound ≈ 3700 vs true K_cut + 1 = 8.45). Sharper form, ONLY for antipodal cuts on the P+2d circle (θ fixes both cut slices):
   K_cut + 1 ≤ ⟨S0², θS0²⟩/D_+² (650 in the comparator). Check antipodality before using it; nothing downstream needs it.
3. GAUSSIAN COMPARATORS (V). Conditioning on cuts preserves chaos order. Pure second chaos: K_cut = 2 + 12 Tr Y⁴/(Tr Y²)² ∈ (2, 14], 14 only at
   rank one; mixed 1+2: K_cut ≤ 80 (M156; ‖F‖₄ ≤ 3‖F‖₂, not sharp); Hilbert-valued: K_cut + 1 ≤ 15 resp. ≤ 81.
4. GENERIC ROUTES (V for the gap-strength claim). A norm-one 2→4 bound for E[· | cuts] on L²(window σ-algebra) forces maximal correlation ≤ 1/√3,
   i.e. at fixed spatial torus a quantitative finite-volume gap m_V δ ≳ ln√3 at window–cut distance δ: that route is gap-type. RP/chessboard are
   single-sheet; Hölder in time reproduces the window bound; the four-page book with K^{−2} is what blocks a direct proof. No no-go proved.
5. NEEDED UNIFORMITY (V as logic). eps_cut² = K_cut C− with log(1 + C−) ≤ 8 d G/P: it suffices that limsup_a K_cut = o(P / limsup_a G_a(P/2)) at each
   fixed reading u (constants may depend on u); G finite needs (UV0) (X77).

## Remaining inputs for K_cut (for SU(2); none infinite-volume gap-strength, C; all open)
(W1) sup R4(S0) < ∞ and (W2) sup E S0² < ∞ at fixed physical window thickness: window-book moments; need UV control of a slab's conditional law
given rough face data. (W3) liminf D_+ > 0 (the #210 anchor), with the source–cut distance fixed in physical units (if it grows with P, (W3)
becomes gap-strength). HIDDEN INPUT (F6, N): at fixed spatial side, a near-massless free comparator (m = .001) has D_+ falling and the S0 bound
growing like P^{1.2–1.5} because the spatial zero mode has no normalizable vacuum; so (W3) needs a normalizable isolated finite-volume vacuum of the
fixed-torus continuum Hamiltonian (plausibly implied by (UV0), C). These are inputs for K_cut only: the criterion also needs K_spec C+ → 0 and (UV0).
