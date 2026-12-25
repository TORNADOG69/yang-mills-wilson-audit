# REVIEW-M120 (adversarial, fresh; Dec 25). Verdict: HOLD WITH FIXES
Read: DRAFT-M120.md; Dot's branch research/dot-ir-r7-20261223 (odd-three-cube, mixed-aspect, binary-escort x2, sharper-purity-threshold
(source of .0232/43.04/74), same-row cofinal audit, odd3 independent audit); CONDITIONAL-THEOREM-B.md, M113, M117, X58, BOARD (M72b, M98,
M114, B61). Own arithmetic in /tmp (scipy Bessel, exact Gaussian Maxwell trace). Headline (a β = 1 certificate is not Theorem B's (B1);
the crossover remains) survives. Several numbers and two attributions are wrong; one structural point is missing.

## Per claim
1. §0(i) Dot's results, fixed β = 1, plumbing: OK. Constants: FIX.
   - The 4³ gap constant log(1/.51648)/48 belongs to the mixed-aspect chain 3,4,6,...,48,96, whose input is z(3,4) ≤ .0047 (⇐ E ≤ .03096),
     NOT to the cap h3 ≤ .00453. The h3 ≤ .00453 chain (cross-cancellation, ...,68,136) ends at z2(68) = .023064575 > .022, so q = 43.04·z
     = .9927 and gap ≥ log(1/q)/68 ≈ 1.1e−4, on sides ≥ 136. 3³: h2 ≤ .0087 gives z(83,166) = .01267, gap ≥ .0073 (sides ≥ 166); h2 ≤ .00875
     gives z(240,480) = .01821, gap ≥ .0010 (sides ≥ 480).
   - .0232 (C_z = 43.04, C_H = 74) is Dot's exact-rational certificate (sharper-purity note, Dec 24 11:23 UTC); q = C_z·z(n₀) by the θ²
     homogeneity. Our board certifies only .022 (M106, Theorem B), and M113 §3(c) still calls .0232 uncertified; nobody here replayed it.
     The 4³ mixed chain and both 3³ chains end below .022 and need no .0232; the h3 ≤ .00453 chain does. Say so.
   - Audit status: .0087 independently replayed; .00875 is "author exact extension" (B66 pending).
2. "(B1) at one mesh a₁ = a(β = 1)": OK, sharpen (FIX).
   - (B1)'s seed sits at n₀ = Dot's terminal size (48 / 68 / 83 / 240), not at 3 or 4: L = n₀a₁, L√σ ≈ 57–290 (C), so Theorem B's m is
     ~1e−3√σ. 2-line plumbing: (B1) as stated needs z ≤ .022 at ⌈L/a⌉ (M111's (B1-min) form).
   - Coupling tolerance (D34 / Dot's cofinal note, |Δz| ≤ 192n⁴|Δβ|): at n₀ = 48 a registered row must have |β − 1| ≲ 1e−8 (n₀ = 240:
     ~6e−12). "Near 1" is not enough; the certificate covers one coupling.
   - §1: state that it gives NOTHING for (B1_ev) (Theorem B′: all a ≤ a₁(P), the fine end) or Dot's cofinal B1 (cofinal N → ∞). "n-small end
     of one row" is right but too soft.
3. §0(ii) a(β = 1)√σ ≈ 1.2: number OK, derivation FIX, window comparison REFUTED as attributed.
   - Leading strong coupling is σa² = −log u, u = I₂(β)/I₁(β) = .24019 at β = 1 (Dot's own r_lo): 1.426, a√σ ≈ 1.19; −log(β/4) = 1.386 is
     its small-β approximation. First correction (recalled, −4u⁴) gives 1.413. Label C/N (series not proved convergent at β = 1); ±20% is
     generous.
   - "as M113 found for the 4³ seed": M113 never treats Dot's 4³ box; its window concerns continuum/fine-lattice small-volume boxes and
     its seed row is the (B1) box (L√σ ≈ 2, side 4.0–4.6). A β = 1 lattice box has a "physical" size only if β = 1 Wilson is identified with
     a block of the fine theory, which is (iii). Comparing 3a(β = 1) with the window is a category mix. Relabel GUESS, or replace by item 6.
4. §0(iii) TERM-a at l = a(β = 1) and |L| ≥ 81: FIX (|L| ≥ 81 REFUTED).
   - l√σ ≈ 1.19 is forced IF the marginal matches β = 1 Wilson (string tension consistency): OK as C.
   - X58/M117's TERM is stated for z on (n_c, 2n_c³)/(2n_c)⁴. With S_ref = β = 1 Wilson, (TERM-b) = Dot's certificate's output at
     n_c = 48/68/83/240, so |L| = 16n_c⁴ = 8.5e7 / 3.4e8 / 7.6e8 / 5.3e10 and ε ≲ margin/|L| ≈ 1e−10 (4³ mixed, margin .010) to 7e−14
     (3³ .00875, margin .0038). The "81" is the plaquette/link count of 3³, not a site count of any torus used.
   - Alternative reading (input-level matching of h2 on 2×3³ = 54 sites, or h3 on 3×4³ = 192 sites, plus λ₀, i.e. the infinite 3³/4³
     cylinder per slice; the per-site constant cancels since log(1+h_j) = log Z(j) − j log λ₀): a NEW statement, not X58's TERM. Name it
     and label C.
   - M72b is misquoted: it measured only the adjoint projection |β_A| ≤ 0.06 (scheme-dependent sign), not rectangle terms. Sharper
     support from M72b's own numbers (my arithmetic, N/C): at l√σ ≈ 1.48 the projected β_F is .744 (w = .25) / 1.099 (w = .5); single-
     plaquette strong coupling then gives σl² ≈ 1.70 / 1.34 against the actual 2.19 (22–39% low), and the two schemes differ by 0.35 in β_F.
     So the single-plaquette projection misses O(10%) of the long-distance content near l√σ ≈ 1.2–1.5. The GUESS stands, better grounded.
5. §2 falsifier: conclusion OK, argument FIX.
   - Contraposition through z ≥ 1.83 needs a (T) model, and M98's Maxwell value excludes k = 0, which M114 says is not RP. Check the caps
     directly (V, exact Gaussian trace, k = 0 excluded, 2 polarizations): lattice Maxwell h2(3³, t = 2) = 1.886 vs .00875; h3(4³, t = 3) =
     0.658 vs .00453. At any scale ℓ (box 2ℓ×(3ℓ)³), h2 ≥ 12e^{−4π/3} = .182, since ω_lat ≤ 2π/N; 4³ shape: h3 ≥ 12e^{−3π/2} = .108.
     Fermion: not computed. Drop "by the z-values in M114".
6. Missing structural point (FIX; V as logic given Dot's lemmas, C plumbing). Dot's chain lemmas need only a positive transfer in every axis
   and one coupling on all rectangles, so they apply verbatim to the FINE theory at each a, with all chain sides multiplied by ℓ = ⌈ℓ_phys/a⌉
   and T = T_a^ℓ. This gives a reshaped seed, like M113's aspect-4 (B1₄): (B1_mix) h2 of T_a^ℓ on (3ℓ)³ at time 2ℓ ≤ .0087 for all a ≤ a₀ ⇒
   z_a(83ℓ) ≤ .0127 ⇒ (B1), with no reference matching. This, not 3a(β = 1), is the box to compare with M113's window. GUESS (torelon +
   Lüscher term + glueball gas): it needs ℓ√σ ≈ 1.05, i.e. spatial ≈ 3.1/√σ, time ≈ 2.1/√σ (4³ form similar: spatial ≈ 3.1/√σ). That is
   smaller than (B1)'s 4.0–4.6 but still about 2× past the femto-universe edge 1.3–1.7. Uniformity in a is still the crossover.
7. §3 second bullet: REFUTED in X58's form (the 3³ chains end at n₀ = 83/240 > 48, so |L| GROWS ×9 to ×625). Only the input-level reading
   shrinks it (54 vs 192 sites). Rewrite.
8. §0(iv) "genuine new lattice theorem beyond rigorous strong-coupling methods ... β* ≈ 0.10 (B61)": FIX wording, keep conditional.
   B61's published thresholds: Shen–Zhu–Zhu gap β < 0.083 (our normalization β = 4/g²); Cao–Nissim–Sheffield area law only, β < 0.167;
   Osterwalder–Seiler no number. 0.102 is Lane B's own, incomplete (needs an unproved counting lemma). Unaudited preprints in Dot's notes:
   Park, tanh β < 1/14; hexagon 2612.00919, 3D β ≤ 1.8 (not 4D); Shen 2611.39042, anisotropic only. From recall, no web, nothing past
   mid-2026: I know of no rigorous isotropic 4D SU(2) Wilson gap at β = 1. Caveats to print: (a) in Re Tr normalization β = 1 reads 0.5;
   (b) β = 1 is still physically strong coupling (σa² ≈ 1.4, far from the β ≈ 2.2 scaling region), and Monte Carlo already shows a gap
   there (N). So the result would be new mathematics at a fixed coupling, not new physics, and only once the whole finite certificate
   (D-families + omitted-frame budget) is verified.

## Fixes (for the draft)
F1 Split the two 4³ chains: z(3,4) ≤ .0047 ⇒ gap log(1/.51648)/48; h3 ≤ .00453 ⇒ z2(68) = .02306, gap ≈ 1.1e−4/n, needs Dot's .0232
   (not replayed here; M113 §3(c)). Add the 3³ gap constants and the replay status of .0087 vs .00875.
F2 In (i)/§1, give (B1)'s n₀ = terminal size, L√σ ≈ 57–290; the β-tolerance 192n₀⁴|Δβ| (~1e−8); "nothing for (B1_ev)/cofinal B1".
F3 (ii): σa² = −log(I₂/I₁) = 1.426, a√σ ≈ 1.19 (C/N). Delete "as M113 found for the 4³ seed"; mark the window comparison as conditional
   on (iii), or replace it by F5.
F4 (iii): use X58's |L| = 16n_c⁴ at n_c = terminal size (8.5e7–5.3e10; ε ~ 1e−10–1e−13), or name the input-level variant (54/192 sites +
   λ₀ cylinder) as a new C statement. Remove "81" and the "2·…" fragment. M72b → |β_A| ≤ 0.06 plus the σl² mismatch of item 4.
F5 Add (B1_mix) (item 6) as the fine-theory use of Dot's criterion, with its GUESS box (~3.1/√σ spatial). "Only route" then reads: only
   route for the β = 1 CERTIFICATE.
F6 §2: direct cap failures (Maxwell h2 = 1.886, h3 = 0.658; scale-free lower bounds .182/.108); drop the M114 z citation.
F7 §3: fix the |L| direction (item 7).
F8 (iv): published 0.083 (gap) / 0.167 (area law), 0.102 is ours and incomplete; add the normalization and strong-coupling-physics caveats;
   label the literature statement as recalled (B61 + Dot's notes, no web).
