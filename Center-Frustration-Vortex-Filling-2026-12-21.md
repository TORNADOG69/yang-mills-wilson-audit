# Center frustration: vortex filling replaces the √δ repair bound, given a joint face tail

21 December 2026. Track 1 of the Dec 21 spec. It builds on #283 §§2–3: the exact conditional center Ising law and
the spatial cochain repair bound. Labels: **PROVED**, **CHECKED** (script `check_vortex_filling_20261221.py`, about
20 s), **CONDITIONAL** (on the named hypothesis (JT)), **OPEN**. No mass-gap claim. Main is unchanged.

## 0. Result

#283 proves U_min/N_e <= C[1/m + mB/N_e]. With bad-face density δ = B/N_e, the best choice of m gives O(√δ + 1/L_min),
so a marked single-face bad probability of O(β⁻¹) only yields O(β⁻¹ᐟ²) center frustration. To reach O(β⁻¹), #283
asks for δ = O(β⁻²). This note shows:

1. **Lemma VF (PROVED).** Every vortex component C, meaning a connected component of the dual cycle of bad faces, with
   |C| < L_min (or diam_∞(C) < L_min/2 on even tori; review fix E1: on odd tori a winding line can pass the diameter test) can be filled by a set of at most 2|C|·diam_∞(C) <= |C|² bonds. So
   U_min <= Σ_short C 2|C| diam_∞(C) + C_283 [N_e/m + m B_long], where B_long counts bad faces in long components.
2. **Prop VS (PROVED, CHECKED).** Without cluster structure, √δ is sharp. Take a periodic array of straight vortex
   lines at spacing s. Then δ ≍ s⁻², and every center-sign assignment leaves U_min >= c·N_e/s ≍ c√δ·N_e with
   c → √3/6. A single-face bad probability alone therefore cannot beat O(β⁻¹ᐟ²).
3. **Corollary JT (CONDITIONAL).** Suppose that under the normalized marked law ν, every connected set A of k bad-face
   candidates satisfies ν(all of A bad) <= ρ^k (hypothesis JT). Then for λρ <= 1/2, with λ = 10e,
   E_ν U_min/N_e <= ρ/(1 − λρ)² + C[1/L_min + L_min² (λρ)^{L_min/2}/ρ].
   With ρ = O(β⁻¹) and L_min ≳ β (review fix E2: L_min >> log β only kills the exponential term; the 1/L_min term needs L_min ≳ β), the center part is **O(β⁻¹)**. This replaces #283's δ = O(β⁻²)
   requirement with a single-face O(β⁻¹) tail plus the joint tail (JT).

## 1. Setting (from #283 §2–3)

Fix the data of #283 §2. On the spatial torus T³ with sides L_i, the bond weights b_e satisfy |b_e| <= 1, with signs
α_e = sgn b_e. Write a ∈ C¹(T³; Z₂) for a_e = 1{α_e = −1}. Center signs σ act by a ↦ a + δσ, and
U(σ) = Σ_e |b_e| (a + δσ)_e <= |a + δσ|, so U_min <= W_min := min_σ |a + δσ|. The bad faces are f = δa ∈ C², and the
Bianchi identity δf = 0 says each cube has an even number of bad faces. Dually, f* is a Z₂ 1-cycle on the cube lattice,
and since f is a coboundary, f* is a boundary. A gauge change leaves the cohomology class of a, its winding signs,
fixed. A closed primal loop γ has a gauge-invariant holonomy Σ_{e∈γ} a_e.

## 2. Lemma VF (cone filling). PROVED

Let C be a connected component of f* with |C| < L_min (then C cannot wind and lifts to Z³; on even tori diam_∞(C) < L_min/2 also suffices, review fix E1). Lift C to Z³ near a base cube v₀ ∈ C. For each cube
y, let π_y be the ordered dual path from v₀ to y (coordinate 1, then 2, then 3). Each dual edge e = (u, w) of C,
in direction i, closes the loop ℓ_e = π_u + e + π_w⁻¹. The paths π_u and π_w agree in the coordinates below i, differ
by the one step e in coordinate i, and then make the same moves in the coordinates k > i. So ℓ_e bounds a ladder of
dual plaquettes, one for each trailing move. There are at most Σ_{k>i}|u_k − v₀_k| <= 2 diam_∞(C) of them. Every cube
of C has even degree, so Σ_e ℓ_e = C mod 2. The dual plaquettes are primal bonds. Hence the mod-2 sum c_C of the
ladders satisfies δc_C = 1_C and |c_C| <= 2|C| diam_∞(C) <= |C|², using diam_∞ <= |C|/2 for a closed loop. ∎
CHECKED: 1106 random components on a 16³ torus. In every case δc_C equals the component exactly, and the largest
value of |c_C| / (2|C| diam_∞) is 0.45.

**Theorem VF. PROVED.** Let c_short be the sum of c_C over components with diam_∞ < L_min/2. Then a − c_short has curl
f_long. Applying #283's box repair to it, and adding back c_short, gives for every 1 <= m <= L_min

    U_min <= Σ_{short C} 2|C| diam_∞(C) + C_283 [N_e/m + m B_long].

## 3. Prop VS (sharpness without cluster input). PROVED, CHECKED

On a torus with L₁ = L₂ divisible by 2s, place straight vortex lines along x₃ at (x₁, x₂) = (2is, js) and
((2i+1)s, js). Join each pair by Dirac strings, a_e = 1 on direction-2 bonds at x₂ = js with x₁ ∈ [2is, (2i+1)s).
The bad faces are exactly the line crossings: B = N_v/s² and δ = B/N_e = 1/(3s²). In each x₃-plane, take the squares
of half-side r = 1, …, ⌊(s−1)/2⌋ centred on each crossing. They are pairwise disjoint and each has odd holonomy. Since
holonomy is gauge invariant, every σ leaves an unsatisfied bond on each of them. With |b_e| = 1,

    U_min >= N_v ⌊(s−1)/2⌋ / s² ≍ N_e √δ · (√3/6).

CHECKED for s = 4 and 6: U_min/N_e >= 0.0208 and 0.0185, against √δ = 0.144 and 0.096. Every square has odd holonomy.
The Dirac strings give the matching upper bound of order N_e/s. So when ρ is only a single-face probability, the √δ
of #283 is sharp. A law concentrated on this pinned configuration (a conditional example, like #283 §4) has
single-face bad probability δ and frustration of order √δ.

## 4. Corollary JT (dilute vortex gas). CONDITIONAL on (JT)

(JT) For every connected set A of k dual edges (bad-face candidates), ν(every face of A is bad) <= ρ^k.
Each dual edge touches 10 others, so the number of connected k-sets through a given edge is at most λ^{k−1} with
λ = 10e. Since diam_∞ <= |C|/2,

    E_ν Σ_C 2|C| diam_∞(C) <= E_ν Σ_C |C|² = E_ν Σ_faces |C(face)| <= N_e Σ_k k λ^{k−1} ρ^k = N_e ρ/(1−λρ)².

A component with diam_∞ >= L_min/2 has at least L_min/2 edges. So E_ν B_long <= N_e Σ_{k >= L_min/2} k λ^{k−1} ρ^k.
Take m = L_min in Theorem VF. ∎
CHECKED (sanity, not a proof): with i.i.d. bond flips at rate p on a 20³ torus, the cone-fill frustration per bond is
0.0020, 0.0050 and 0.0101 for p = 0.002, 0.005 and 0.01. That is linear in p, while √δ = 0.089, 0.138 and 0.194.

**What (JT) needs (OPEN).** Each bad face has a witness: one of its six plaquettes (two spatial, four temporal) with
deficit above a fixed threshold, by #283 §3. A temporal plaquette witnesses at most 4 faces. So (JT) follows, with
ρ = 6 ρ_P^{1/4}, from a plaquette-level joint tail ν(∩_{p∈W} {d_p >= η²}) <= ρ_P^{|W|}. That route loses the exponent
1/4. A face-level joint tail would avoid the loss. Neither is proved for the marked law. The natural tool is a
chessboard (reflection-positivity) estimate, as in #121 for spanning paths in a time slab, but the mark |h|² is not
reflection-symmetric in general. The first-inward-layer marked tail of #283 also stays open: (JT) needs it at the
single-face level.

## 4b. Follow-up 1: what (JT) can and cannot be (Joint-Face-Tail-Chessboard-Entropy-2026-12-21.md)

- **(JT) as stated is false for general cut-only marks (PROVED, Props O1 and O2).**
  - A smooth cut-only mark can sit on bad cut plaquettes and make ν(A bad) = 1.
  - For any law, a temporal plaquette lies in four faces, so the upper-event (witness) version needs ρ >= P_plaq^{1/4}.
    The 1/4 loss is intrinsic to the witness route, not to (JT) on curl-bad faces (review fix E6).
  - CHECKED by heat bath: adjacent faces have P(pair)/P(face) ≈ 0.12 to 0.15.
- **Unmarked chessboard bound, Thm CB.** PROVED given standard reflection positivity and the chessboard inequality,
  on even tori. For any k-set A, μ(all of A bad) <= ρ_F^k with ρ_F = 2C₀β^{9/2}e^{−βε/8}, C₀ ≈ 4e8 and ε = 1 − cos η.
- **Marked transfer by relative entropy, Thm EN (PROVED).** With D = D(ν‖μ) = E_ν log(|h|²/‖h‖²), which depends only
  on the cut marginal,

      E_ν U_min/N_e <= C/m + 2C* m D/(N_e log(1/(λρ_F))) + (12/λ)√(λρ_F) + (exponentially small).

  So the mark costs an additive D·L_min/N_e, not a multiplicative one. If D = O(N_e/L_min²), the center part is
  O(1/L_min + β^{−N}) for every N (review fix E3: D = o(N_e/L_min) gives only o(1)).
- **Hölder form, Cor H (PROVED):** ν(A bad) <= M_q ρ_F^{k(1−1/q)} with M_q = ‖h‖²_{2q}/‖h‖²_2.
- **OPEN:** D(ν_C‖μ_C) = o(N_e/L_min), or M_q = O(1), for the actual registered forecast h = J/K. The crude constants
  need β of about 3.7e3 to 1.1e4 (review fix E4: 6η < π caps ε at 0.134).

## 4c. Follow-up 2: the mark entropy (Mark-Entropy-Bound-2026-12-21.md) and review fixes
- **h is bounded (PROVED).** The registered source is a bounded function inserted in the path integral, so
  h = J/K = E_μ[S | C] and |h| <= ‖S‖_∞ on every pair of cuts. The worry about small K on rare cuts arises only for
  kernel insertions, not for the registered scalar source.
- **Log-size bounds (PROVED).** D <= log(‖S‖²_∞/‖h‖²). Also D <= 2 log Λ₂ + log κ₄, with Λ₂ the contact/separated
  ratio of #282, so only its logarithm is needed.
- **Area-free bound (PROVED given (R1)).** On the isotropic ring P = L, ‖h‖² is a log-convex two-point function of
  the separation, so D <= c₀ + (L/2)·log(1/ρ₁), with ρ₁ the source's one-step temporal autocorrelation.
  (R1) is OPEN: ρ₁ >= e^{−o(L)} uniformly in β. CHECKED by heat bath: ρ₁ ≈ 0.02, flat for β = 4 to 32.
  Given (R1), D = O(L) = O(N_e/L²) up to o(1) in the exponent, which is exactly the size Thm EN needs.
- **Obstruction (PROVED, abstract).** A kernel insertion of the #282 §3 type gives D ≈ 2 log(1/(Hε)). That reaches
  cut-area size when ε = e^{−cN}. So the scalar-source structure is what makes D small.
- **Review (Review-PR284-2026-12-21.md).** Six errors were found, and none affects the main results. They are fixed
  in place:
  - E1: Lemma VF needs |C| < L_min, or even sides.
  - E2: the O(β⁻¹) center part needs L_min ≳ β.
  - E3: Thm EN needs D = O(N_e/L_min²).
  - E4: β₀ is about 3.7e3 to 1.1e4.
  - E5: a constant's range.
  - E6: the 1/4 loss is intrinsic only to the witness route.

## 4d. Follow-up 3: (R1) and the forecast derivative scale
- **(R1) (R1-Autocorrelation-2026-12-21.md).**
  - Lemma J (PROVED): on the ring of any period, ρ₁ >= exp(−ε), where ε is the source's energy relative to the vacuum.
    By log-convexity the first step is the steepest, so (R1) is a short-distance statement.
  - Free field (PROVED, linearized theory and mixtures over flat backgrounds): a degree-k source has
    ρ₁ >= e^{−k·arccosh 7} for every β, L and period; 0.0052 for the quadratic plaquette. CHECKED: the exact Gaussian
    value is 0.019 for L = 4 to 32, matching the SU(2) heat bath (0.019 to 0.020 at β = 4 to 32).
  - As stated, uniformly over all β > 0, (R1) is FALSE: strong coupling gives ρ₁ ~ (β/4)⁴ → 0, and exact 2+1D Z2 gives
    ρ₁ ~ e^{−4β} on every torus tried. So (R1) must be read for β >= β₁. For SU(2) a proof must use continuity of the
    group: a Gaussian approximation of the local two-slice law, uniform in L, is OPEN.
- **Forecast derivatives (Forecast-Derivatives-2026-12-21.md).**
  - PROVED, exact: X_i h = E[X_i S|C] + β Cov(h′, X_i t_p | C), with h′ the forecast one slice inward, so
    ‖∇_e h‖² <= β² (‖h′‖² − ‖h‖²). Thm D2 gives the j = 2 formula, at β⁴ scale.
  - PROVED but too weak: ‖∇h‖² <= 44β‖S‖²_∞ for L >= log β. In #283 it loses the factor ‖S‖²_∞/‖h‖².
  - What #283 needs: ‖X^j h‖² <= C β^j max(‖h‖², R_k). Naive absorption fails, since the coefficient 5/2 exceeds 1.
    Sufficient: (I1) innovation-marked force moments of order β^{−m}, and (I2) an O(1) relative one-step innovation.
    (I2) is proved for one cut only; both are OPEN for two antipodal cuts. A U(1) toy agrees (CHECKED, not proof).

## 4e. Follow-up 4: the two-slice route to (R1) cannot close (R1-Two-Slice-Route-2026-12-21.md)
- PROVED: 1 − ρ₁ = E(S₀ − S₁)²/(2 Var S) is an exact Dirichlet-form identity, so bounding the one-step increment is
  exactly as hard as (R1). In the Gaussian model, the Brascamp–Lieb/Poincaré increment bound for a degree-k source is k
  times the true value, giving only ρ₁ >= 1 − k(1 − ρ₁), which is vacuous for plaquette sources (k = 2, ρ₁ ≈ 0.019).
- PROVED, uniform in L: free energy 6β − 4.5 log β + O(1) on both sides, so ⟨d_p⟩ <= 5.63/β, and
  Var(d_p) >= 3.7e−3 β^{−2}(1 − 5.63/(β − 1.67)). Hence Mark-Entropy's c₀ <= 2 log β + 7 for sources with an exposed
  link (it was a GUESS).
- CHECKED (heat bath, 6⁴, β = 4, 8, 16): ρ₁ = 0.019 to 0.024.
- Better target (OPEN): spectral weight of S below a fixed energy Λ is >= c, uniformly in L, which gives ρ₁ >= c e^{−Λ}.

## 4f. Follow-up 5: low-energy spectral weight (Spectral-Weight-UV-2026-12-21.md); UV side parked
- PROVED: a lower bound on the source's spectral weight below Λ is equivalent to a lower bound on ρ₁, so there is no
  slack. The proved inputs plus one-link Bessel laws give nothing: Cov(S₀, S₁ | one link) = 0, since the supports are
  disjoint. Exact box reduction: ρ₁ >= 2 E Var(Y | outside box)/Var S − 1, with Y = (S₀ + S₁)/2 and a local numerator.
- CHECKED (Gaussian, exact): the local bound is 0.0072, 0.0170 and 0.0184 at box half-width 1, 2 and 3 (ρ_G = 0.0190).
- OPEN: Var(d_p) <= (1 + ε)·0.375/β² uniformly in L, with ε ≈ 1%. Given that and a local semiclassical step (GUESS),
  ρ₁ >= 0.013 and the weight below Λ = 6 is >= 0.011.
- This is a cutoff-uniformity input for D, not gap information. Under the Dec 21 focus (β ~ 1 wall and continuum
  limit, nonabelian input), the UV side of track 1 is parked here.

## 4g. Follow-up 6: what happens at the wall (from lane D's draft #287, CHECKED Monte Carlo, unmarked)
- **Exact weighted form (PROVED, one line, lane D).** U(σ) = Σ_e |b_e|(a + δσ)_e exactly, so
  U_min = min{Σ_e |b_e| c_e : δc = f, [c] = [a]}, a |b|-weighted minimal Dirac sheet. The bounds above replace |b_e|
  by 1, and that is where they are loose at the wall.
- **Weighted split (PROVED, lane D).** For η ∈ (0,1) and W = {|b_e| < η},
  U_min <= Σ_W |b_e| + U_min(G_S) and Σ_W |b_e| <= (η/(1 − η²)) Σ_e (1 − b_e²). The weak part is a folded deficit.
- **Numbers at the wall (CHECKED, 8³ to 16³).**
  - At β = 1, δ = 0.48, and vortex clusters percolate in spatial slices, so Lemma VF's cone fill is vacuous.
  - At β = 1, the center part is 27% of avg(1 − |t|), and the center Ising is not in its ground state (annealing gains
    30%).
  - From β ≈ 2.3 the center Ising is in its ground state and the center part is 6% (1% at β = 3). Percolation of
    vortex clusters in spatial slices stops between β = 2.0 and 2.3.
  - The strong-bond graph carries about 90% of the frustration. #283 §3's route via spatial plaquettes near +I fails
    for about 97% of faces at β = 2.3.
- **Reading.** Every smallness this track uses (dilute vortices, chessboard tails, spatial plaquettes near +I) holds
  only at large β. At β ~ 1 the center and folded deficits are O(1), so this lane cannot reach the wall by
  smallness, by design. Its role is cutoff-uniform small-field control in the continuum limit (mesh → 0 first,
  β → ∞ at the lattice scale). Under the Dec 21 focus, further work here should be the folded SO(3) part only where it
  bears on that limit. The wall itself needs the contraction, not small errors.

## 5. Status

- **Proved:** Lemma VF, Theorem VF, Prop VS.
- **Conditional on (JT):** center frustration of O(ρ + 1/L_min). (JT) itself fails for general marks (Follow-up 1).
- **Proved (Follow-up 1):** Thm CB, the unmarked chessboard joint tail, given standard RP; Thm EN, center frustration O(1/L_min + β^{−N}) plus a mark cost D·L_min/N_e.
- **Open:** (R1) for β >= β₁ (Gaussian two-slice approximation uniform in L; false at strong coupling and for Z2); the two-cut inputs (I1), (I2) for thermal-scale forecast derivatives; the marked folded tails and source
  derivative scale of #283 §1; the collective late shear response. No cutoff-uniform contraction and no mass gap.
