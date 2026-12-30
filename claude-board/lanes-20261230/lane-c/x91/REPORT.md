```
CRITERION X91 (gauge-invariant Dobrushin–Shlosman block criterion; proof V; finite volume, every boundary condition)
Block: vertex cube X={0..L-1}^4; resampled links E' = links touching X (|E'|=4L^3(L+1)); boundary dX = other links sharing a plaquette with E' (|dX|=24L^2(L+1)); gauge freedom h in SU(2)^X.
Influence: k(z,y) = sup over tau,tau' in SU(2)^dX differing only at y of E_c[dist(U_z,(hU')_z)]/dist(tau_y,tau'_y), for ONE measurable family c of couplings (U,U',h) of gamma_X(.|tau), gamma_X(.|tau'); dist = geodesic on SU(2).
Hypothesis: alpha_lam = max over link orientations of [1/(L^3(L+1))] * sum_{z in E' of that orientation} sum_{y in dX} k(z,y) e^{lam |z-y|_inf} <= 1 for some lam>0 (at lam=0, with cube symmetry: mean total influence per boundary link kappa < L/6).
Conclusion: every finite Lambda, every eta,eta', every gauge-invariant f: |gamma_Lambda^eta(f)-gamma_Lambda^eta'(f)| <= pi sum_e Lip_e(f) e^{-lam(d(e,Lambda^c)-L)}; one gauge-invariant Gibbs state; |Cov(f,G)| <= pi ||G|| sum_e Lip_e(f) e^{-lam(d(e,B)-L)} for G in F_B. NOT given: analyticity, strong mixing.
Needed side (M214 amplitudes read as per-link influence, N/C): L = 2 (beta 1), 4 (1.5), ~12 (2); if true influence is 4x M214's: 5, 15, 45. The certificate is an upper bound on k, sup over tau.
```

# X91: X87's side 150 vs M214's 3–4, and a criterion with better constants (Lane C, Dec 30)

Labels: V verified here, C conditional, N numerical, G guess. Scripts (python3 -I): geom91.py, decomp91.py, kappa91.py, kappa91b.py, with .out files.

## Summary

- **Criterion (V):** above: a block Dobrushin–Shlosman condition whose block resamples every link touching a vertex cube, with re-gauging at every cube vertex. The constant is linear, κ̄ < L/6 (κ̄ = mean total influence of one boundary link): no ε(d), no 3m margin, no shape union.
- **Conclusion:** weak mixing in every finite volume, uniform over boundary conditions, so uniqueness and exponential decay of gauge-invariant correlations. It does not give analyticity.
- **Needed L (N/C):** with M214's amplitudes read as per-link influences, L = 2 at β = 1, 4 at β = 1.5 and about 12 at β = 2 (7–8 if the β = 2 tail rate is 2.5–3).
- **The 150 → 3–4 gap:** the rate input (ln 3 → 3) takes 147 to 48; OP's ε(4) another 48 → 15. Genuine: the sup over boundaries and the surface sum of influence (here compared with the volume).
- **Nothing huge.** The wall is now the bound on k at β ≥ 1.

## 1. Decomposing X87's 150 (decomp91.out; N for the arithmetic, C for the classification)

ln(1/ε(4)) = 27.9, made of 18.4 from [3(2^{d+1}+1)]^{−d}, 5.5 from 2^{−2d} and 4.0 from e^{−4}. Each e^{−a} costs a/γ in slab width and 3a/γ in side.

| Scenario (X87's X(m), a₁ = .035) | m | Side |
|---|---|---|
| X87: ε(4), rate ln 3 | 49 | 147 |
| rate 3.0 (M214), ε(4) | 16 | 48 |
| rate 3.4, ε(4) | 14 | 42 |
| rate 3.0, drop e^{−4} | 15 | 45 |
| rate 3.0, also drop 2^{−8} | 13 | 39 |
| rate 3.0, target 1 (no OP constants) | 5 | 15 |
| same, face count (3m)³ → m³ | 3 | 9 |

How each factor classifies:

- **Rate ln 3 vs 3:** an input (D42's conservative bound), not an artefact.
- **[3(2^{d+1}+1)]^{−d}, 2^{−2d}, e^{−4} (artefacts).** They come from polymer counting in OP's expansion of log Z. They are needed for analyticity in some form, but not for uniqueness or decay. Theorem 1 has none of them.
- **The 3m cube around an m-slab (artefact of OP's geometry):** a factor 3 in side. DS-type criteria use the block itself.
- **2^{27} unions of m-cubes:** needed only for all-shapes strong mixing (analyticity). A sup, so it does not change m, only the certification work.
- **Sup over boundaries (genuine).** Theorem 1 keeps it.
- **Cross-term count 4(3m)³ times transverse sums (genuine in relative form).** OP must push the face-to-face sum below a fixed ε. Theorem 1 compares the surface sum with the volume (|E'|/|∂X| = L/6, geom91), so L enters linearly, not through log(1/ε)/γ.

## 2. Theorem 1 and proof (V)

**Setting.** Wilson specification γ on SU(2) links; dist bi-invariant geodesic (diameter π); (gU)_{xy} = g_x U_{xy} g_y^{−1}; X, E', ∂X, k, α_λ as in the box; n_o = L³(L+1) links per orientation; d = ℓ∞ midpoint distance.

**No single boundary change is pure gauge (V).** A plaquette has two links at each vertex, so every outside vertex carrying a relevant link carries at least two; a one-link change of τ is never a gauge move of the block data. So D42 review2 / M207's pure-gauge term (≈ 1.5 per perpendicular link) is absent; a coherent rotation at an outside vertex is absorbed by the global g below.

**Theorem 1.** Assume α_λ ≤ 1 for some λ > 0 (then α₀ < 1). Then the conclusions in the box hold.

**Proof.**

1. **Setup.** Fix a finite Λ and boundary data η, η'. Let 𝒯 = {t : E'_{X+t} ⊂ Λ}. Run a continuous-time chain on triples (U, U', g) with U = η and U' = η' off Λ, g ≡ 1 at time 0, and (U, U') any coupling of γ_Λ^η and γ_Λ^{η'}. Each t ∈ 𝒯 rings at rate 1.
2. **One update.** At a ring of t, put W = gU'. List the links y₁…y_r of ∂X_t where U ≠ W. Interpolate the boundary data one link at a time, b₀ = U|∂ → … → b_r = W|∂. Glue the hypothesis couplings of γ_{X_t}(·|b_{i−1}) and γ_{X_t}(·|b_i) into (Z₀, …, Z_r) with gauge maps h_i (gluing lemma, compact metric spaces). Then set U ← Z₀ and U' ← g^{−1}Z_r on E'_t, and g ← h₁⋯h_r g.
3. **Marginals are stationary.** The specification is covariant: γ_X(g·|g b) = g_*γ_X(·|b). So given the whole past, U'_{E'_t} has law γ_{X_t}(·|U'_{out}). Hence U and U' are each block heat-bath chains, and (U_s, U'_s) couples γ_Λ^η and γ_Λ^{η'} at every time s.
4. **Locality.** The map h acts only at vertices of X_t, and all their links lie in E'_t. So agreement outside E'_t never changes.
5. **Per-link triangle inequality.** By bi-invariance, dist(Z₀, h₁⋯h_r Z_r)_z ≤ Σ_i dist(Z_{i−1}, h_i Z_i)_z. So the new expected distance at z is at most Σ_i k(z−t, y_i−t)·dist(U_{y_i}, W_{y_i}).
6. **Differential inequality.** Let ρ_s(x) = E dist(U_x, (gU')_x), and S = Λ^c ∪ {x : d(x, Λ^c) ≤ L}. For x ∉ S, all n_o blocks containing x lie in 𝒯 (diam_∞ E'_X = L). So dρ(x)/ds ≤ −n_o ρ(x) + n_o(Pρ)(x), where (Pρ)(x) = n_o^{−1} Σ_{t∋x} Σ_y k(x−t, y−t) ρ(y). On S, ρ ≤ π.
7. **Barrier.** Set ψ = π on S and ψ = π e^{−λ d(x,S)} off S. Then ψ(y) ≤ π e^{−λ(d(x,S) − d(x,y))}, so Pψ ≤ α_λ ψ ≤ ψ off S.
8. **Gronwall.** u = ρ − ψ satisfies du/ds ≤ −n_o u + n_o Pu off S, with u ≤ 0 on S and u₀ ≤ π. Since ‖P‖_∞ ≤ α₀ < 1, Gronwall gives u_s⁺ ≤ π e^{−n_o(1−α₀)s}.
9. **Conclusion for finite volumes.** For gauge-invariant f, |f(U) − f(U')| = |f(U) − f(gU')| ≤ Σ_{e∈A} Lip_e(f) dist(U_e, (gU')_e). Let s → ∞, and use d(x, S) ≥ d(x, Λ^c) − L.
10. **Uniqueness, covariance.** DLR: μ(f) = ∫ γ_Λ^η(f) dμ(η); for Cov apply 9 on Λ_n \ B, n → ∞. ∎

**Remarks.**

- The discrete metric gives a Hamming version; it is worse here (finite rotations give O(1) TV near y).
- Block disagreement percolation (van den Berg–Maes) would need the sup of TV over arbitrary boundary pairs, ≈ 1 at β ≥ 1; path coupling needs only one-link differences.

**Open (precise).**

- **Strong mixing.** Boundaries that differ only on Δ ⊂ ∂Λ would need a row bound below 1 for links near ∂Λ, using only blocks inside Λ. It is a finite LP over depth-dependent block rates (C), not implied by α_λ ≤ 1 (the near-face influence does not shrink with L).
- **Analyticity** needs strong mixing on unions of cubes and then X87's Proposition (C). In d = 4, weak mixing ⇒ strong mixing is not known.

## 3. Needed L at β = 1, 1.5, 2 (kappa91b.out; N/C)

**κ_∞.** Every boundary link sees at most the half-space set of resampled links. So Σ_y κ(y) ≤ |∂X| κ_∞, and L > 6κ_∞ suffices. κ_∞ = Σ_{z∈E'} k(z, y) is computed in the half-space, with M214's RMS plaquette response per unit Lie parameter (bins .5/1.0/1.5, tail extrapolated with M214's rate).

**Lower bound κ_lb.** F = (1/6) Σ_p ±½tr U_p is 1-Lipschitz per link, so κ̄ ≥ Σ_p r_p/6. This assumes Haar-boundary RMS is at most the sup over boundaries.

| β | κ_lb | κ (literal, r applied per link) | 4× literal | L: lb / literal / 4× |
|---|---|---|---|---|
| 1.0 | .026 | .195 | .78 | 1 / 2 / 5 |
| 1.2 | .044 | .331 | 1.32 | 1 / 2 / 8 |
| 1.5 | .083 | .614 | 2.46 | 1 / 4 / 15 |
| 2.0 | .301 | 1.85 | 7.41 | 2 / 12 / 45 |

At β = 2 a tail rate of 2.5 or 3.0 instead of 1.8 gives L = 8 or 7 (literal).

**Caveats.**

- M214: Haar boundary, one observable, small boxes, different geometry. The 4× column is a G for sup over τ plus the best Lipschitz observable.
- Shells at d = 1–2.5 (23, 72, 187 links) dominate κ: an amplitude c at d ≈ 1 gives κ ≈ 10c, L = 7 at c = .1, 19 at c = .3 (kappa91.out). M214's d ≈ 1 data suggest c ≲ .02 at Haar boundaries (G).

## For Lane F / main

- Use the box as the exact finite-scale target: certify k(z, y) on one cube of side L = 3–5 at β ≤ 1.5, sup over τ ∈ SU(2)^{∂X}, by an explicit coupling with gauge map h.
- This gives uniqueness and decay, not analyticity. Analyticity needs the strong-mixing face condition in §2 as well.
- X87's side 150 is OP's constants plus a conservative rate, not a requirement of the problem.
