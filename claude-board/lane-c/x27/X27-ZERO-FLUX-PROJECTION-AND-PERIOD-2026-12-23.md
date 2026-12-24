# X27: can a zero-flux projection, or T ≥ 2P, remove the need for (RTC)? (Lane C, Dec 23)

Coordinator queue item 1. Inputs: X9, X12, X18/X25/X26, Lane D's D23, X22–X24; #210's text and #64's file (Wilson-Single-Bare-Shear-2026-12-13.md,
PR #64 head) read directly. Labels: V; C; N; GUESS.
Adversarial review applied (twice). The first draft's central claim (that #210's period is a temporal circle at a fixed spatial box) was REFUTED:
#64's Lean source (PublicWilson.lean) uses Site(period p · denominator N) with one side, so the torus is HYPERCUBIC ("isotropic" in #64's text
refers to the action), and "there is no simultaneous box and mesh limit". So period → ∞ is also the volume limit, X23 stands, and the first draft's correction of X23/X24
is withdrawn.

## 0. Result
- (V, reading of #64/#210) On the registered isotropic torus the thermal pieces are part of the registered object at every period. They cannot be
  removed without changing the registration. Both devices change it:
  - the zero-flux projection P₀ = (1/8)Σ_k Ω̂_k (temporal-twist Fourier sum, Z(e = 0) = (1/8)Σ_k Z(k), each Z(k) > 0) is a projector commuting with H,
    so F = Tr(P₀ …) keeps #209's positive structure (the twisted ensembles are not individually reflection-positive; positivity comes from P₀). It
    removes the single-torelon thermal states and their string excitations, exactly the D23 term; two-torelon e = 0 states and glueball states
    remain. It is not the registered trace (Dot: the actual e = 0 vs unprojected periodic trace must match);
  - an anisotropic ring T = κP (κ ≥ 2) multiplies every thermal weight by e^{−E(κ − 1)P} relative to T = P. It is not the registered isotropic torus.
- Modified target, stated exactly (proposal): (Wκ) the registered insertion and filter on the κ-anisotropic torus (optionally with P₀), with
  watchpoints in the window n + b ≤ P/2, and #210's ordered limit (mesh, then P → ∞ with T = κP). Its limit is the registered G_∞ only under extra inputs
  (C): (A8a_κ) convergence along the κ-tori, (U) the infinite-volume limit is independent of torus shape, phase-average weights included (#64's limit
  is a phase mixture along extracted p_k), mesh convergence at fixed κ-period (#64's family hypotheses cover only hypercubic tori), and a choice of
  β(N, p). Given those, X22–X24's chain applies to the limit.
  Telescoping (Wκ) ⇒ G bound is V (log-convexity survives pointwise limits).
- Which part of R remains, asymptotically in P (C, extends X23):
  - e ≠ 0 torelons: weight ~e^{−σκP²}; negligible against the vacuum term e^{−ΔP/2} for large P under confinement; removed exactly by P₀.
  - e = 0 pieces: a pair (n, k), both excited, carries e^{−(T−s)E_n − sE_k}|⟨n|D|k⟩|² ≤ e^{−Tm}·(…) (the e^{sE_n} from the long arm is cancelled by e^{−sE_k};
    k = 0 is the cosh backward partner, harmless for s ≤ T/2; exactly degenerate pairs are killed by the filter). With P³ momentum states, against
    e^{−Δs} at s = P/2 they are subdominant if Δ < 2κm (sufficient; necessity would need nonzero filtered matrix elements).
  - On the REGISTERED hypercubic torus (κ = 1) this is X23's condition Δ < 2m. Since Δ_sel ≤ 2m (X17, C under (ISO), (FFA), Lorentz), strictness is the
    extra input: at Δ = 2m polynomial factors decide (thermal ~P³ vs threshold (E − 2m)^{5/2}). The T₂ channel needs a level below the two-particle
    threshold; lattice SU(2): m(2⁺⁺)/m(0⁺⁺) ≈ 1.4–1.5 (N, literature).
  - For κ ≥ 2 the condition follows from Δ ≤ 2m (still X17's C inputs) and m > 0: no strictness input.
- So: (RTC)'s large-P content on the registered torus reduces to [gap] + [a T₂ level below 2m] (C, N for the second). The small-P regime is where
  torelon thermal terms dominate (D23); that is a finite-period effect that matters for uniformity in P, not for the limit. On the κ ≥ 2 torus the
  strictness input drops out. Neither version removes the gap, of course.
- What is lost (C): (i) the registered object itself (both devices change it; P₀ changes the trace sector at every finite P); (ii) finite-mesh
  certifiability: a lattice proof gives finite-a bounds, so uniformity in a, (RTC) or (CR-T), is still needed at each period; moving the mesh
  limit inside only shifts that into #64's convergence; (iii) the finite thermal trace input (UV-Z) of X9 is still used, and #64 does not assume it.
- Tests (C): free Maxwell has an infinite zero-mode trace; after normalizing the zero modes, (Wκ) fails at large P (pair gap 4π/P), as it must.
  Compact 4D U(1) Coulomb phase: discrete spectrum at each P, fails as P grows (photon pairs), correct. 3D U(1): gapped only at fixed lattice β
  (Göpfert–Mack); in the continuum the mass vanishes in units of e², so (Wκ) fails there; the test is meaningful only at fixed β.
- Not huge.

## 1. Thermal weights (C)
- Pair (n, k) weight e^{−(T−s)E_n − sE_k}|⟨n|D|k⟩|² with T = κP and the long arm T − s (up to 2b). n, k ≠ 0 ⇒ both energies ≥ m ⇒ weight ≤ e^{−Tm}.
  k = 0 is the backward vacuum partner. Against the vacuum term e^{−Δs} at s = P/2: Δ < 2κm (sufficient).
- Numbers at β 2.3, P√σ = 2.2 (N): e^{−3.7·2.2} ≈ 2.9e−4 for the glueball, e^{−0.64·6} ≈ 0.02 for the torelon (same units), relative to T = P.
- P₀ (V/C): Z(k) > 0 because the twisted Wilson weight is positive; P₀ commutes with H and with the contractible-stencil D, so the projected trace is a positive
  spectral sum. One torelon has e ≠ 0, two have e = 0.

## 2. For the board
- WITHDRAWN: X27 first draft's "period = temporal circle at fixed box"; #64/#210's torus is isotropic, so X23 stands.
- On the registered (hypercubic) torus thermal pieces are intrinsic. P₀ (removes the D23 torelon terms) and T = κP (κ ≥ 2) both change the registered object; they have
  the same limit G_∞ only under (A8a_κ), shape-independence (U) and mesh limits on κ-tori (C). Asymptotically, the e = 0 glueball thermal pieces are subdominant iff Δ < 2κm: on the registered torus (κ = 1) that needs a T₂ level below the
  two-particle threshold (lattice: 2⁺⁺ at ≈ 1.4 m, N), on κ ≥ 2 nothing beyond the gap. (RTC)'s finite-mesh uniformity part is not removed by either device.
