# B79: is B75's box floor a flaw of Dot's chain or of every finite-size criterion? (Lane B, Dec 27–28; fresh review HOLDS WITH FIXES, applied; Lane C's X80 hostile pass HOLDS WITH FIXES, applied)

Coordinator ask (16:40 UTC Dec 27): define a general class of finite-size gap criteria (purity, twisted-ratio, block-influence,
gauge-invariant mixing), then either prove a lower bound on the box side every such criterion needs, or construct one that works on
a smaller side. Keep torelon inputs numerical, and name where SU(2) and d = 4 enter. Labels V / C / N. Review: b79/REVIEW.md (11
findings, all applied). Code: b79/neutral.py → neutral.out.

## 0. Answer
1. No general no-go reaches the window. Two universal statements hold, neither with a number in the window:
   - (U1, V given a finite continuum clustering rate m for SU(2), C) Under strong soundness (§1), every sound criterion fails for
     ℓ < μ(K)/m (ℓ = the spatial side L). To pass at L√σ = 1.5 only needs μ(K) ≲ 5.7 (N; 5.25 with D40's 0⁺⁺ = 3.5), so this does not touch the window.
   - (U2, Theorem NG, restricted) For full-trace purity entries on periodic or 't Hooft-twisted shapes, SU(2) fails every cap
     c < 1 as ℓ → 0. The reason is that the flux sectors become degenerate in small boxes, on periodic and on twisted tori. The
     liminf distance to K is positive (C, small-volume facts from memory).
     - Twisted boundaries lift 6 of the 7 electric sectors kinematically, since in a twisted box flux carries 't Hooft momentum
       P = (π/L)(e × m) (X81, C). The e = m sector stays degenerate (two centre-related isolated flat connections, V), so ν ≥ 1 > c still
       (C).
     - C-periodic boundaries with no other twist are trivial for SU(2), since SU(2) is pseudoreal (U* = σ₂Uσ₂). Such a box is gauge-equivalent to the periodic one (V).
     - Other entry types (marginal distances, blocked, e-projected) and fixed-boundary data with a sup are OPEN in this regime.
2. A flux bound is not NECESSARY for clustering: 4D Z₂ in its deconfined phase clusters exponentially while its 7 nontrivial electric
   sectors become degenerate (Prop. Z; C, literature; this is a regime with mℓ → ∞). But restricting to e = 0 does not remove the
   confinement content. Pairs of same-axis torelons are centre-neutral, so e = 0 holds ditorelons at 2E₁ ≈ 2.19√σ at L√σ = 1.5,
   below the 0⁺⁺ at 3.78 (X80, N).
3. A neutral-sector criterion with Dot's caps would still need L√σ ≈ 2.49 (spectral model with ditorelons, X80), or ≈ 2.02 for the
   lightest neutral state alone (N). Compare B75's full spectral threshold 3.3.
   - To reach L√σ = 1.5 at ρ = 1.3 the neutral cap must be ≳ .29 with ditorelons (X80: ν₀ ≈ .239 + .054), about 77× Dot's float cap
     there (.0038). The glueball-only figure (≳ .05, ≈ 14×) understates it.
   - Not constructed: Dot's recursion does not restrict to e = 0 (M124 §2: projection breaks (T)), and M126 says higher caps need
     multi-state input.
4. Verdict: the floor is not shown to be universal; whether any criterion beats it is OPEN. Restricting to e = 0 does not remove the
   confinement content (ditorelons), and the needed neutral caps are ~77× Dot's. No smaller-side criterion is in hand, and the window
   1.3–1.7 is open. Not huge.
5. Where SU(2) and d = 4 enter: the centre Z₂ (flux sectors, twists, and the d − 1 = 3 winding axes); pseudoreality (kills
   C-periodicity); asymptotic freedom in d = 4 (small-volume degeneracy in U2); the glueball spectrum (N).

## 1. Definitions
- Data D_a(ℓ) ∈ ℝ^k: a finite list of box quantities on fixed shapes (multiples of ℓ) and boundary conditions. Types:
  - (P) log-partition combinations (purity defects, ν, twisted ratios Z_m/Z, Dot's h₂);
  - (M) TV or Wasserstein distances between fixed gauge-invariant marginals, sup over boundary data;
  - (B) the same for blocked variables.
  - The a → 0 limits of (M) entries are not known to exist (M143–M151).
- A criterion is a closed set K. Dot's sound set {h < c} is not closed, because a seed needs a strict margin (B75 §4). Use
  K_ε = {h ≤ c − ε}. "Uniform in a" means D_a(ℓ) ∈ K for all a ≤ a₀.
- Model class 𝓜: local lattice theories with reflection positivity, compact fields, finite Z (gauge, matter, RP fermions).
- Strong soundness: D_M(ℓ) ∈ K ⇒ clustering rate ≥ μ(K)/ℓ. Weak soundness: D_M(ℓ) ∈ K ⇒ some positive rate.

## 2. Lemma S (V for the logic; limit form assumed)
- Assume soundness in limit form: D_M(ℓ) := lim_a D_{M,a}(ℓ) ∈ K ⇒ M clusters. This is an added assumption: uniform-in-a soundness
  alone only gives D_{M,a} ∉ K along a sequence.
- Then for every gapless M ∈ 𝓜, D_M(ℓ) ∉ K, and if M's continuum limit is scale invariant, D_M is constant in ℓ with positive distance
  to K.
- Comparators: the antiperiodic massless Wilson fermion (M114, in 𝓜, V); compact U(1)_4 in its Coulomb phase (in 𝓜; C, literature). A
  free twisted adjoint vector would be a natural comparator for twisted shapes but is noncompact and needs gauge fixing, so it is not in
  𝓜 as defined. Three compact Villain U(1) copies with sign-flip twists are a candidate replacement (C, not checked).

## 3. Universal statements
- U1 (strong soundness; V given continuum SU(2) has a finite clustering rate m, C): if K is strongly sound and SU(2) passed at side ℓ,
  then m ≥ μ(K)/ℓ, so every K fails for ℓ < μ(K)/m. This is quantitative but weak: μ ≲ 5.7 passes at ℓ√σ = 1.5.
- U2 (full-trace purity, periodic or twisted shapes; C):
  - In small boxes the electric-flux energies vanish to all orders (periodic: tunnelling along the toron valley; twisted:
    fractional-instanton tunnelling between the two centre-related flat connections). So ν(T; ℓ³) ≥ Σ_{e≠0} e^{−T E_e} → 7 at fixed ρ.
  - On periodic shapes the toron tower (energies ~ g^{2/3}/ℓ) makes ν diverge.
  - Hence liminf_{ℓ→0} dist(D_SU2(ℓ), K) > 0 for every K with ν ≤ c < 1. No comparator is needed.
  - The error terms are O(g^{2/3}) on periodic shapes, not O(g²).
  - (dist(·, K) is always 1-Lipschitz; no continuity assumption is needed.)
- Not covered (OPEN): (M)/(B) entries, e-projected (P) entries, fixed-boundary data with a sup over boundaries, and mixed lists where no
  single comparator matches every shape.

## 4. Prop. Z (C, literature)
- 4D Z₂ lattice gauge theory at large β (deconfined): exponential clustering of local gauge-invariant observables (low-temperature
  expansion). Its 2^{d−1} − 1 = 7 nontrivial electric sectors become degenerate on large tori. It is in 𝓜.
- So a full-trace bound ν ≤ c < 7 is not necessary for clustering (in a regime mℓ → ∞; whether soundness at finite ℓ forces one is not
  settled). Only this is shown: for SU(2) the
  flux share at L√σ ≈ 3 is a confinement effect (E₁ ≈ σL), which any full-trace criterion must certify.

## 5. Neutral-sector thresholds (N; b79/neutral.out, rerun by the reviewer; glueballs only. X80 adds e = 0 ditorelons: thresholds ≈ 2.49 spectral, ≈ 2.02 one-state, cap ≳ .29 at ρ 1.3, L√σ 1.5)
- Dot's caps c(ρ) (B75's float values, hypothetically applied to ν₀ alone): L√σ 2.60 (ρ 1.1), 2.43 (1.2), 2.45 (1.3), 2.52 (1.4),
  2.63 (1.5), 3.07 (1.8), 3.40 (2). One state only: 1.87 at ρ ≈ 1.5.
- At ρ = 1.3, L√σ = 1.5: ν₀ = .0541 with momentum states, one-state cap .0128. The ratio to .0038 is ≈ 13.
- Finite-volume glueball masses at L√σ ≈ 1.5–2 differ from infinite volume (N).
