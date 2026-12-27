# X73/c: adversarial review of Astra's PhysicalCells and FullCircle (@9149217)

## Summary

- **FullCircle: HOLDS WITH FIXES (C).** Algebra and Schatten estimate correct; the arity-P/2 use of Converges is legitimate. Fixes are hypothesis listing and wording, none fatal.
- **PhysicalCells: HOLDS WITH FIXES.** The exact part is correct: Pythagoras, the exact averaged diagonal and the passage through the ordered limits (C). The quantitative rate O_k((t−b)^−k) and its boxed coefficient rest on ed425af. That file is not available here, so the rate is N. The boxed constant is also WRONG as stated for a general smearing profile, though it can be fixed (§P4).

Labels: V verbatim or derived line by line; C holds given listed inputs; N not verifiable here. Lean read locally at 319ecd52.

---

## FullCircle

**F1. Statement.** Fix u, b, τ = 1 (or aligned 1/integer), 4|P large, Π = VV* gauge-compatible, ρ = Tr((I−Π)K_P)/Z_P, α = min(1, Pρ/τ). Then |B_c(v) − B_reg(v)| ≤ E_v = 2C_P(a)^{4/P}Σ_j α^{t_j/P} with C_P = Tr X^{P/2}/Z_P, and F_c(u) = Z_P⁻¹Tr(T^sD_cT^ℓD_c*), D_c = [T^b, X_c]. If ρ → 0 at fixed P, then e_u/F_reg(u) → 0 (mesh, then P).

Pinned: Converges (public_limit, V); #64/X55 dictionary with X* = X (C); #210 eventual positivity (C, per X54).

EXTRA inputs:
- (a) **ρ → 0 at fixed P as the mesh goes to zero.** This is imported from GaussianErase or BoxErase through SourceRetention. Not audited here. For τ → 0 one needs Pρ/τ → 0.
- (b) **The touching-slab, whole-circle dictionary.** X55's (H3) assumes disjoint slabs inside a window shorter than P. FullCircle's sewing argument is correct on standard Lüscher/Osterwalder–Seiler facts (C), unformalized.
- (c) **4|P along o.per.** This is inherited from X55 (H2). LatticeAndScale has no divisibility clause (V). Results hold only on extracted periods with 4|P. If m = P/2 were odd, Tr X^m ≠ ‖X‖_m^m.

**F2. Order of limits.** The order is u, b, τ fixed, then P fixed, then mesh → 0, then P → ∞. C_P's (possibly astronomical) P-dependence is harmless only because it is used at fixed P, where α^{t_j/P} → 0. No swap; nothing is uniform in P or along diagonals, as the file itself says.

**F3. Is the object the actual reading?**
- Tr(X^{P/2})/Z_P actually **equals** the smear with test ∏h(x_k − c_k) at finite mesh, so it is O_P(1) because that smear converges. The status should say "equals", not "bounded by".
- Converges is an Accepted field (public_limit, AcceptanceSpec:47). It is ∀ n, v, t, gives the mesh limit at every suitable p and needs `suitable` only eventually (V). The arity-P/2 test (bumps of radius 1/4 at odd times up to ±(P/2−1)) is suitable for every later period, and its disjoint bumps lie in `separated n` (V). The arity is fixed per P; no all-arity uniformity is needed. Legitimate.
- Caveat: X must be the family's token insertion (or a finite combination), with κ inside it (X55's convention caution).
- "Exactly its commutator with the compressed shear": verified; expanding Tr(T^s(T^bX−XT^b)T^ℓ(XT^b−T^bX)) gives B_c(u+b)+B_c(u−b)−2B_c(u) with matching arms (D_c ≠ V*[K_b,X]V, as the file says).

**F4. My derivation of the load-bearing step.**
- ⟨i,Qi⟩ ≥ u_i(1−r_i)². Jensen then gives ⟨i,Qⁿi⟩ ≥ u_iⁿ(1−2nr_i), hence Tr(K_{P−w}Qⁿ) ≥ (1−2nρ)Z_P.
- Hölder gives a lower bound on the midpoint. Clarkson–McCarthy (p = P/w ≥ 2) then gives ‖Qⁿ−K_w‖_p ≤ 2Z^{1/p}min(1, Pρ/τ)^{1/p}. Also ‖Qⁿ‖_p ≤ Z^{1/p} by trace Jensen for x^m.
- Telescoping over at most three slots of length ≤ P/2: the Hölder exponents are 2·(2/P) + Σt_j/P = 1. Also ‖X‖²_{P/2}·Z^{−4/P} = C_P^{4/P}. So E_v is exact as written.

Breaks tried: non-commuting Π, K (covered); normalization (one Perron convention throughout); hidden P-dependence (only in C_P^{4/P}, used at fixed P). mine/test_fc.py: 5,520 random non-commuting cases, max |B−B_c|/E_v = 0.23.

**F5. Checker.** check_full_circle.py passes (1,150 slot, 126 commutator checks): slot arithmetic and the commutator identity in one 3×3 example. It does **not** test the accumulation and Hölder bound, the arity-P/2 dictionary or Converges.

**F6. Verdict: HOLDS WITH FIXES (C).**
Fixes: (1) ρ → 0 at fixed P as an explicit imported hypothesis; (2) touching-slab dictionary labelled C, extending X55; (3) 4|P along the extraction; (4) "bounded by" → "equals the smear"; (5) fix X's normalization convention. No strict ratio or spatial coarsening, as Astra states.

---

## PhysicalCells

**P1. Statement and hypotheses.**
- (i) Pushforward of the unnormalized weight to k³ moments per cell plus coarse links: an exact measure identity, mass-preserving and associative. True (V); nothing is proved from it.
- (ii) F_reg(u) − F_k(u) = n⁻¹Σ_z‖((I−L)A)_z‖² ≥ 0, and over nested L it equals the sum of squared successive differences (V).
- (iii) F_k converges in the ordered limits to the continuum cell integral (C).
- (iv) In the ordered limit, 0 ≤ 1 − G_k/G ≤ ε_k(t) = [G(t₀−η)/G(t₀)]·C(2k+7,k)·[3/(4η(t−b))]^k.
- (v) Ratio sandwich (V, given (iv)).

Pinned inputs: Converges at arity 2 and #210 positivity (G(t₀) > 0).

EXTRA inputs, taken from ed425af ("separated convergence and stress-shell inputs"), unverifiable here (N):
- (a) an ordered joint (E, p) spectral law with spatial translates acting by e^{ip·z} (X54 could not locate unitary transverse translation);
- (b) a Källén–Lehmann shell decomposition (tensor, cone, phase: spin 2, spin 0, null; E ≥ |p|; densities r^α dE, α ∈ {1,3,5}; X54: compact shell law UNREACHABLE);
- (c) the shell bound (t/(t+b))^{29/4}, used only in the converse remark.
- "Separated convergence" is redundant: Converges supplies it.
- Consistency check I did: m⁴r + (2/3)m²r³ + (4/45)r⁵ equals 2m⁴·r times the angular average of the massive spin-2 projector component Π_{12,12} = ½ + (p₁²+p₂²)/(2m²) + (2/3)p₁²p₂²/m⁴. Consistent (C).

**P2. Order of limits.** The order is u, b, k fixed, then mesh, then P. Uniformity over the compact family of translated bump pairs is legitimate:
finite-mesh smears are continuous forms on the Fréchet space C_c^∞(K) (K compact, time-separated, inside the chart for late P); Banach–Steinhaus gives uniform convergence on compacts, inner limits are continuous, the outer limit goes the same way; Riemann sums and Grams (D ≥ k) converge.

The bound in (iv) is uniform in t ≥ t₀ only after the limits. At finite rings it holds per fixed u, with thresholds depending on u and δ, as stated. No swap.

**P3. Is the object the actual reading?** "The averaged unprojected diagonal equals the registered reading exactly" holds (C). Fine-anchor translations leave the Wilson law invariant and shift the whole smear and stencil; L commutes with the linear A-map and has real coefficients, so (LX)_z is Hermitian, D* = −D, and F_k is a genuine signed second difference. F_k is a cell-projected re-smearing of the same two-point function, not a coarse effective theory (as the file says).

**P4. My derivation and the break.**
Pythagoras and nesting hold (coarser polynomial ranges sit inside finer ones in the same ℓ²). Taylor: ‖(I−L)e_p‖² ≤ ((√3r/2)^k/k!)². Integration by parts for the pure density e^{−TE}U r^{α+2j}E^q dE is correct: boundary terms vanish (r = 0 at E = m), EU′ ≤ 2U ⇔ x ≤ eˣ−1, r² ≤ E², coefficient α+2j+q+2, product (α+2k+2)!/(α+k+2)!, maximal at α = 5. Tilting and exp-series are correct (t₀−η = b+4, u = b eligible), and the constants match the box (C(2k+7,k) ≤ 128·4^k). Numerically, for pure densities the max LHS/RHS is 0.97 (near-sharp at m = 0).

**Break.** The file says "the radial profile enters the invariant mass weights". For a compact 4D bump the spectral weight |ĥ(E,p)|² varies with E along a fixed-m shell, so it is not a weight on m alone. Integration by parts then picks up a W′ term, which the stated coefficients do not absorb.

Test (mine/test_ibp.py): a spatial profile r⁴e^{−r²}, i.e. a mean-zero smear, violates the boxed inequality by a factor 2.23. A ball-type profile with nonzero integral passed in the tested range.

The rate survives with larger constants (effective α grows by the profile's vanishing order); the explicit coefficient does not.

Fixes, any one of:
- assume the profile weight is nonincreasing in E on every shell (then W′ ≤ 0 only helps);
- make the constant depend on the profile's order of vanishing at r = 0;
- show that ed425af's filtered reading has an E-independent profile on each shell.

Also check the time-smearing factor is monotone (depends on the bump's sign, not seen).

**P5. Checker.** check_physical_cells.py passes (112 nested projections, 300 recursions, 103,500 alias checks). It tests (ii) exactly but in 1D, and the constants' arithmetic only, not the integration-by-parts inequality, the shell input or the profile. The alias checks belong to CellAverages.

**P6. Verdict: HOLDS WITH FIXES.**
(i)–(iii), (v): C ((ii) V). (iv): N (rests on ed425af); its boxed constant WRONG as stated for general profiles, fix as above. STATUS should call the explicit O_k((t−b)^−k) coefficient conditional on ed425af's shell law plus a profile hypothesis; its "two independent analytic reviews" cannot be checked here.

Files: run/ (checker copies, `python3 -I`), mine/test_fc.py, mine/test_ibp.py.
