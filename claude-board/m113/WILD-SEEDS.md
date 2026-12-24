# M113 WILD-SEEDS: twisted seeds and aspect-ratio seeds, tested (wild hypothesis challenger, Dec 24)
Labels: V proved here (V* = proved here, not yet reviewed); C argued; N numerical evidence; GUESS. Scripts in this folder (python3, no deps
beyond numpy/mpmath); outputs saved as *_out.txt. CONTROL-WINDOW.md in this folder is another agent's file, not part of this note.
Notation as M106: d_i(s) = 2B(s) − B(D_i s); seed shape s_i(n) = (axis i = n, other axes kn); z^(k)(n) = max_i d_i(s_i(n)); Dot is k = 2.

## 0. Verdict
- (a) Twisted seed: does NOT survive. Every twist plane contains two axes, and in those axes the period-t partition function is Tr(Ω T^t)
  with Ω = ±1, not Tr(T′^t) with T′ ≥ 0; Dot's Step 1 (d ≥ 0) already fails there (V, explicit). Worse, the twisted seed is FALSE in small
  volume: the g = 0 twisted model has z ≥ log(1 + 24e^{−√2π/k}) at every n (V), so perturbative control can only certify its failure.
- (b) Aspect ratio: with Dot's rules alone a closed recursion exists for k = 2 and k = 4 only (among k = 1/2, 1, 2, 4, 8). k = 4 gives a new,
  strictly weaker seed (V*): z^(4)(n₀) ≤ 0.18 ⇒ gap ≥ 0.0993/n₀ on all cubic sides ≥ 4n₀, and Dot's seed z^(2) ≤ 0.0232 implies it.
  It moves the SU(2) seed time extent only from L√σ ≈ 2.09 to ≈ 1.93 (GUESS), with spatial side 7.7/√σ. No qualitative change.
- Exact obstruction (§3): the shapes where a doubling recursion closes (k ≥ 2) are exactly the shapes where every scale-invariant (g = 0,
  small-volume) model sits far above threshold; the free value drops below threshold only for k ≤ 1/2, where nothing closes.

## 1. (a) 't Hooft-twisted seed
1.1 Statement. SU(2) Wilson on lattice 4-tori with twist tensor n_{μν} ∈ Z₂ (one stack of sign-flipped plaquettes per twisted plane, same
  tensor on every shape). Natural choice: n₁₂ = n₁₃ = n₂₃ = 1 (spatial 't Hooft box, m = (1,1,1)), n₄ⱼ = 0, axis 4 = physical time.
  Twisted seed: z_tw^(k)(n) = max_i [2 log Z_tw(s_i(n)) − log Z_tw(D_i s_i(n))] ≤ e_k, with e₂ = 0.022 (Dot's shapes) or e₄ = 0.18 (§2).
1.2 Positivity (V for the failure, C-standard for the positive part).
  - Axis 4 (and any axis not in a twisted plane, here only axis 4): the twist is magnetic for that slice; it only multiplies spatial
    plaquettes by fixed centre signs, so Lüscher's transfer stays positive self-adjoint and Z = Tr(P_G T^t) (C-standard).
  - Axis 1 (in planes 12, 13): the twist is electric for slice (2,3,4): Z_tw(t, S) = Tr(Ω P_G T_{1,S}^t) with Ω the twisted gauge
    transformation of class (1,1,0), unitary, commuting with T, Ω² = 1 on P_G H. So Z = Σ_r ω_r λ_r^t, ω_r = ±1. Same for axes 2, 3.
  - Step 1 fails: one mode antiperiodic in time gives Z = 1/(1 + x^t), d = log[(1 + x²)/(1 + x)²] < 0; a two-level signed trace 1 − x^t
    gives d = log[(1 − x^t)/(1 + x^t)] < 0. In the g = 0 twisted model d_1(s_1(n)) = −6.23, −4.17, −3.12 at n = 2, 4, 8 (k = 2;
    free_seed_k_out.txt). Step 2 (purity doubling) has no meaning without p_r ≥ 0. Any nonzero n_{μν} puts ≥ 2 axes in this situation, so no
    choice of planes keeps Dot's four-direction recursion. (V for this; that NO other recursion works is not claimed.)
  - The only known way to restore positivity is to split by Ω-eigenspace, P_± = (1 ± Ω)/2, i.e. electric-flux sectors: that is Dot's
    discrete-θ / Z_θ object. Not redone here. Mixed trick (V, and useless): Z_tw(t)² ≤ Z(t)² and Tr(ΩT^tΩT^t) = Z_untw(2t), so a twisted
    level feeds an untwisted one at the cost 2 log(Z/Z_tw), the electric-flux free energy, which is gap-strength at that size.
1.3 Twisted ⇒ untwisted gap? (C/OPEN.) A uniform gap in twisted boxes gives a gap for any infinite-volume state obtained from twisted boxes.
  Equality with the untwisted (Theorem B's) theory needs E(e = 0, m) − E(0, 0) → 0 (magnetic-flux energy vanishing, 't Hooft's confinement
  criterion) or uniqueness of the infinite-volume limit; both OPEN and confinement-strength. Theorem B §6 excludes twisted boxes as stated.
1.4 Free abelian / g = 0 test (free_seed_k.py, asym.py, small_k_free.py). Three models, lattice dispersion, vacuum energy cancels:
  maxwell = zero-mode-deleted periodic Maxwell (M112); cmax = one C-periodic Maxwell field (antiperiodic in axes 1–3, no zero mode);
  twist = g = 0 twisted SU(2): colour a periodic along axes a and 4, antiperiodic along the other two (adjoint action of iσ_j), 3 × 2 pol.
  | z (max over axes) | k = 1 | k = 2 | k = 4 |
  | maxwell n = 2 / 8 / large | 0.496 / 0.076 / 0.054 (n=24) | 5.59 / 2.17 / 1.99 (n=16) | 52.3 / 25.4 / 24.7 (n=10) |
  | cmax | 0.516 / 0.168 / 0.144 | 6.31 / 3.02 / 2.85 | 54.5 / 27.6 / 26.9 |
  | twist | 1.90 / 0.700 / 0.623 | 19.6 / 9.60 / 9.08 | 164 / 83.5 / 81.3 |
  Every-n lower bound (V): z ≥ d_time ≥ log(1 + ν) ≥ log(1 + N e^{−c/k}) using only the lowest single-particle level and lattice ω ≤ |p|
  (sinh(ω/2) = |sin p/2|-norm ≤ |p|/2): twist N = 24, c = √2π; cmax N = 16, c = √3π; maxwell N = 12, c = 2π. Values 0.249 / 1.28 / 2.19
  (twist, k = 1, 2, 4), 0.067 / 0.72 / 1.63 (cmax), 0.022 / 0.418 / 1.25 (maxwell). So z never goes below 0.022 at any n, k ≥ 1 (maxwell
  k = 1 sits at 0.0222 as a bound, 0.054 actual), and never below e₄ for k = 4. Free Maxwell stays a counterexample. Note the twist LOWERS the
  first level (√2π/ℓ < 2π/ℓ) and triples the colour count: twisting makes the free seed worse, its only virtue is removing zero modes.
1.5 Consequence. (C, asymptotic freedom) as the box shrinks, twisted SU(2) converges to the g = 0 twisted model, so z_tw ≥ ~1.28 (k = 2):
  the twisted seed is false where small-volume control exists. Untwisted small boxes are worse (C, Lüscher 1983): toron levels ~ g^{2/3}/ℓ,
  so ν(t) → ∞ and z → ∞ as L → 0 at fixed k. Plausible SU(2) twisted seed size (GUESS): at L√σ ≳ 2 twisted ≈ untwisted (flux energies
  exponentially small if confining), so the same L√σ ≈ 2.0–2.1 as B42; nothing gained.

## 2. (b) Aspect ratio k
2.1 Method (recursion_k.py, V as an exhaustive computation over derivation trees in the exponent box, pad 1 and 2 agree). Only M106's V
  rules: R1 d_j(D_j s) ≤ F(d_j(s)) (F(u) = −log(1 − (e^u−1)²/2), u < log(1+√2)); R2 d_j(D_l s) ≤ 2d_j(s) + d_l(D_j s); base d_j(s_j(n)) ≤ x.
  Value iteration gives the least bound D_k(x) on z^(k)(2n). Threshold e_k = sup{e : D_k(e) < e}. Check: k = 2, x = 0.022 gives
  D = 0.0204758, Dot's number exactly.
2.2 Results. k = 1/2, 1, 8: no finite bound (no closed chain). k = 2: e₂ = 0.02323, D/x² = 42.3 at 0.95e₂, → 32 as x → 0. k = 4: e₄ = 0.19416,
  D/x² = 5.07 at 0.95e₄, → 4.01 as x → 0 (leading 8F(x) ≈ 4x²). k = 4 is better because its cross terms are F∘F-purified (degree 4).
  Why k = 1 fails (V): from cube data the needed cross terms d_j(D_i c), d_i(D_j c) obey only the exact identity d_j(D_i c) − d_i(D_j c) =
  2(d_j(c) − d_i(c)), which is circular; neither is bounded. Why k = 8 fails: the cross shapes need axis i = 4n while every base shape has
  all transverse sides 8n, and no rule shrinks a side.
2.3 k = 4 seed theorem (V*, certify_k4.py: explicit trees, mpmath interval arithmetic, 50 digits, e = 0.18 exact decimal).
  If z^(4)(n₀) ≤ 0.18, n₀ ≥ 2 (shape: axis i = n₀, others 4n₀; all four axes): (1) D₄(x) ≤ 5.0301x² for x ≤ 0.18 (D₄(0.18) ≤ 0.1629728,
  degree 2 by Step 5 along the tree), so x_j := z^(4)(2^j n₀) ≤ q^{2^j}/5.0301, q = 5.0301·z^(4)(n₀) ≤ 0.90541. (2) Cube defect
  Δ(4m) = 16B((4m)⁴) − B((8m)⁴) ≤ H′(x) ≤ 26.208x⁴ (tree of degree 4; H′(0.18) ≤ 0.027512), with m = 2^j n₀. (3) Steps 8–9 of M106 unchanged
  on windows [M, 2M], M = 4·2^j n₀: (λ₁/λ₀)^M ≤ 2Δ(M) ≤ 52.42 x_j⁴ ≤ 0.082 q^{4·2^j} < q^{M/n₀}. Hence on every slice with sides in such a
  window (every cubic side ≥ 4n₀): simple top eigenvalue (d ≤ 0.0276 < log 2), lattice gap ≥ log(1/q)/n₀ ≥ 0.0993/n₀, ν(t) ≤ e^{Δ}−1 ≤ 0.028
  for t ≥ M. All F arguments ≤ 0.18 < 0.8814. Sanity test (N): massive free scalar, k = 2 and 4, n = 2–4, all 30 cases with z(n) below
  threshold satisfy z(2n) ≤ D(z(n)) (test_scalar_k_out.txt).
2.4 Relation to Dot's seed (V*, k2_to_k4.py): z^(2)(n) ≤ x ⇒ z^(4)(n) ≤ 0.08146, 0.16609, 0.18343, 0.19391 for x = 0.010, 0.020, 0.022,
  0.0232. So Dot's seed implies the k = 4 seed (below e₄; below 0.18 for x ≤ 0.0217); the converse needs shrinking sides and is not available.
  In Theorem B, (B1) may be replaced by (B1₄): z^(4)_a(⌈L/a⌉) ≤ 0.18 uniformly in a; then m = 0.0993/(L + a₀) on cubic sides ≥ 4(L + a₀),
  and §4(d) needs P ≥ 8(L + a₀) with ν(m′) ≤ 0.028 (C: plumbing not rewritten in full; nothing else in §4 depends on the shape).
2.5 Free Maxwell (V): z^(2) ≥ 0.418 > 0.0232 and z^(4) ≥ 1.25 > 0.194 at every n (§1.4 bounds); it fails at every size and every k that
  has a recursion. (Maxwell's k = 1, 1/2 values 0.054, 1e−4 are below threshold-scale numbers, but k ≤ 1 has no recursion: consistent.)
2.6 SU(2) box (GUESS, su2_gas_k.py: Boltzmann glueball gas, B42's masses, plus one NG torelon per direction, D = 4 ground state
  E₀ = σℓ√(1 − 2π/(3σℓ²)); B42's script uses π/3 in place of 2π/3, a small difference). Crossings in L√σ (time extent):
  k = 2: 2.098 (thr 0.022) / 2.088 (0.0232), glueballs alone 1.93–1.95; spatial side ≈ 4.2/√σ.
  k = 4: 1.941 (0.18) / 1.920 (0.194); torelons wrap 4L and drop out; spatial side ≈ 7.7/√σ.
  z^(4)/z^(2) = 2.8, 4.0, 5.5 at L√σ = 1.8, 2.0, 2.2 (8 in a pure glueball gas; torelons dominate k = 2). Gain ≈ 0.15 in L√σ, from
  torelons only; the volume factor 8 is almost exactly cancelled by e₄/e₂ = 8.36. Still deep past every small-volume control
  (CONTROL-WINDOW.md puts the non-rigorous small-volume methods at spatial l√σ ≲ 1.3–1.7; rigorous ones far below).

## 3. Strongest verified statement, obstruction, next assignment
Strongest verified (V*): Dot's theorem extends to aspect ratio 4 with threshold 0.18 (sup 0.194), constant 5.03, gap ≥ 0.0993/n₀ on cubic
sides ≥ 4n₀, and Dot's 0.0232-seed implies it, so (B1) can be weakened to (B1₄) in Theorem B. Within R1–R2 no other k ∈ {1/2, 1, 8} closes.
(V) In every 't Hooft-twisted family at least two axes carry Tr(ΩT^t) and Dot's Step 1 fails there (explicit negative defects).
(V) For the g = 0 models (twisted, C-periodic, zero-mode-deleted Maxwell) z^(k)(n) ≥ log(1 + N e^{−c/k}) at every n, above e_k for k = 2, 4.
Exact obstruction (V for the free numbers, C for the small-volume limit): three requirements cannot meet. (i) Positivity in all four axes
needs untwisted b.c.; untwisted small boxes have torons and z → ∞ as L → 0. (ii) Removing zero modes needs a twist, which kills (i) in ≥ 2
axes. (iii) Even ignoring (i)–(ii), the g = 0 value is a pure number f(k), and f(k) < e_k would need k ≲ 1/2 (twist k = 1/2: d_time
≈ 0.007), while R1–R2 close only for k ∈ {2, 4}, where f(k) ≥ 18e_k (Maxwell, k = 2) or ≥ 6.4e_k (k = 4). The cross identity is the
reason (C): for k < 1, doubling a transverse side brings in d_j(D_i s), a defect at time kn on a box elongated 4:1, which in a gas
behaves like 4e^{μn(1−k)}·(seed defect), not controlled by the seed.
Next falsifiable assignment (one item): decide whether ANY (T)-valid inequality closes a doubling recursion at k = 1/2 (time = 2 × space).
Falsifier: a (T)-theory (try exact transfer-matrix enumeration of 4D Z₂ or Villain U(1) gauge theory on (2n; n³) and (4n; (2n)³) tori,
n = 1, 2, just inside the deconfined/Coulomb phase) with z^(1/2)(n₀) ≤ 10⁻³ but z^(1/2)(2n₀) > z^(1/2)(n₀). If one exists, no k = 1/2
seed theorem with threshold ≥ 10⁻³ can hold and the twisted small-box route is dead for good; if none, a k = 1/2 recursion plus Dot's Z_θ positivity is the only
remaining way to check a seed perturbatively in a twisted small box.
