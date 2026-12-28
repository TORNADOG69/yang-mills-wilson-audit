# X77 (draft v2): (UV0) for the Wilson theory is equivalent to a doubling bound on two periodic tori (Lane C, Dec 27 2026)
Labels V / C / N / GUESS. Setting: 4D SU(2) Wilson action S = β Σ_p (1 − ½ tr U_p), normalized Haar, spatial torus of fixed physical side ℓ
(N_s = ℓ/a sites), time extent s = n a, β = β(a). T_a = transfer matrix on the gauge-invariant space: positive, self-adjoint, trace class
(OS reflection positivity; compact group), top eigenvalue λ0 simple (Jentzsch / Perron–Frobenius for a positivity-improving kernel).
Z_a(V × s) = Tr T_a^{s/a} (periodic in time). D44's quantity:
  G_a(s) = log Tr (T_a/λ0)^{s/a} = log Z_a(V × s) − (s/a) log λ0 ≥ 0, convex, nonincreasing in s, → 0 as s → ∞.
(UV0): sup_{a ≤ a0} G_a(s0) < ∞ for ONE physical s0.

## 1. Lemma (V): (UV0) ⇔ (DBL)
For every s > 0 and every a:
  G_a(s) ≤ D_a(s) := 2 log Z_a(V × s) − log Z_a(V × 2s) ≤ 2 G_a(s).
Proof. D_a(s) = 2G_a(s) − G_a(2s) because the vacuum terms (s/a) log λ0 cancel exactly (2·s − 2s = 0). Then G_a(2s) ≥ 0 gives D ≤ 2G, and
G_a(2s) ≤ G_a(s) (nonincreasing) gives D ≥ G. ∎ More generally, for any s, t > 0: G(s) ≤ log Z(V×s) + log Z(V×t) − log Z(V×(s+t)) ≤ G(s) + G(t)
(same proof; equivalently Tr T^{n+m} ≤ λ0^n Tr T^m).
Corollary. (UV0) holds iff for one physical s0: sup_a [2 log Z_a(V × s0) − log Z_a(V × 2s0)] < ∞. And D ≥ 0 always (Hölder / RP:
Tr T^{2n} ≤ (Tr T^n)²).
What this buys over D44 §2: no spectral quantity and no limit s → ∞ is needed; only two fixed physical PERIODIC tori, V × s0 and V × 2s0
(e.g. ℓ⁴ and ℓ³ × 2ℓ). The extensive vacuum energy cancels exactly, so any UV stability bound of the form
  (UVS2) |log Z_a(Λ) + e_a |Λ| | ≤ E   for Λ ∈ {V × s0, V × 2s0}, with one a-dependent counterterm e_a and E independent of a,
gives (UV0) with sup_a G_a(s0) ≤ 3E. (UVS2) is a Bałaban-type statement for periodic tori; its exact form in Bałaban's 4D papers is
UNVERIFIED (X75: CMP 109/116/122 not opened). It is weaker than D44's "for all s ≥ s0".

## 2. The quantity is a physical, UV-finite one (C)
G_a(s) = s · V · p_a(T = 1/s), the vacuum-subtracted thermal pressure. For free massless gluons (2 polarizations × 3 colours), at s ≪ ℓ,
G ≈ (π²/15)(ℓ/s)³ ... (Stefan–Boltzmann, 6 bosonic dof × π²/90 × (ℓ/s)³), finite as a → 0; at s0 = ℓ it is O(1) (C, finite-volume
corrections not computed). D_a(s0) is the analogue, with the same time-doubling form, of the seed quantity z of (B1) (there the doubling is
in all four directions and the bound needed is 0.022; here any finite bound suffices).

## 3. What does NOT suffice (V logic, C comparator)
Positivity, RP, convexity and chessboard estimates hold for any positive transfer family. Toy: T_a with ground state plus N(a) exactly
degenerate excited levels at fixed physical energy E: G_a(s0) = log(1 + N(a) e^{−E s0}) → ∞ if N(a) → ∞, with every structural property
intact. So a proof of (UV0) must use a Weyl-type count of Wilson states below a physical energy, uniformly in a (a UV / density-of-states
statement at the actual coupling β(a)). (C: the toy is not a local gauge theory; a local counterexample is open.)
The thermodynamic-integration identity G_a(s) = ∫_0^{β(a)} N_p [ε_0(β′) − ε_T(β′)] dβ′ (G = 0 at β = 0 for normalized Haar; Feynman–Hellmann;
ε_0 = plaquette density in the Perron state) is exact (V) but only re-expresses G: it does not reduce (UV0), and it is not a crossover statement
(the integrand at β′ is ∂_{β′} G at fixed lattice size; only its integral to β(a) matters).

## 4. Where SU(2) and d = 4 enter (M157)
Lemma 1 is structural (any compact group, any d). (UV0) itself is TRUE for free Maxwell and (C) compact U(1)₄ at weak coupling (finite photon
pressure), so (UV0) passes no filter and is not gap-strength; its proof for SU(2) needs the d = 4 UV control (asymptotic freedom, marginal coupling)
only to get (UVS2) at the actual β(a).

## 5. Verdict (draft)
Proved (V): (UV0) ⇔ (DBL) with G ≤ D ≤ 2G; (UVS2) on two fixed physical periodic tori ⇒ (UV0) with constant 3E ⇒ (D44) C± ≤ exp(24 d E / P) − 1
→ 0. Not proved: (UVS2) itself (Bałaban-type, unverified at source). No crossover or gap input is needed for (UV0).

## Review (fresh hostile reviewer, REVIEW.md, rev/r1.py): HOLDS WITH FIXES. These override the text above.
1. Hypotheses: T ≥ 0 as an operator (plain Wilson action, Lüscher 1977), trace class, Z = trace over ALL of H_inv (every electric-flux sector,
   no twist), λ0 = top eigenvalue. Simplicity of λ0 is NOT used (a degenerate top adds log(mult)); T ≥ 0 IS used (spectrum {1, −0.9} gives
   G < 0). The Perron vacuum is in the e = 0 sector; weak-coupling flux near-degeneracy adds at most log 8 (C). 20,000 random spectra, 0 violations.
2. Lattice rounding: n0 = ⌈s0/a⌉, 2n0, and a⌊P/2a⌋ ≥ s0 (free by monotonicity).
3. (UVS2) with a V-dependent e_a is EQUIVALENT to (UV0) (take e_a = −log λ0/(aV)). The real content is that a LOCAL counterterm works.
4. Zero-mode / normalization trap: a Bałaban-type normalization that drops or gauge-fixes zero modes carries log(ℓ/a) terms surviving in D
   with coefficient c (2D massless lattice scalar, zero mode dropped: D = −1.38 → −4.84 for N = 8 → 256; compact zero mode: D → 0.354).
   (UVS2) needs a normalization that is exactly extensive up to O(1) with the compact toron/holonomy moduli integrated exactly.
5. Geometry UNVERIFIED for Bałaban: one torus is anisotropic (ℓ³ × 2ℓ), and his RG needs sides divisible by L^K.
6. §2: at s0 = ℓ (small torus) G is toron-dominated, ~ log(1/g(ℓ)) (C): finite at fixed ℓ, not "O(1)"; SB value (π²/15)(ℓ/s)³ only for s ≪ ℓ.
   §3: drop "chessboard" (undefined for an abstract T). §4: free Maxwell FAILS (noncompact holonomy zero modes make Tr T^n = ∞); use compact
   U(1)₄ at weak coupling (C). Filter conclusion unchanged.
7. Notation: D44's d is the temporal separation; in D44's bound C± ≤ exp(24 d E/P) − 1, d is that separation, not the dimension.
Final verdict: (UV0) ⇔ (DBL) (V); (UVS2) on two fixed physical periodic tori with a local counterterm ⇒ (UV0) ⇒ D44's C± → 0. (UVS2) open
(Bałaban-type, unverified at source; zero-mode normalization trap). No gap or crossover input needed for (UV0).
