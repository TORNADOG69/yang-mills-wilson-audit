# B25: one-step fiber mixing (SCM-s) in the window β ≈ 1.5–2.5. Abelian control, simulations, and where the nonabelian input cannot go

Lane B, Dec 23 2026 (system clock ~20:30 UTC). Coordinator queue item 4. Labels: V proved, C checked numerically, G guess, N negative.
Files: `b25/` (`abelian_fiber_floor.py`, `influence_su2.py`, `influence_u1.py`, `analyze_inf.py`, `fiber_mc.py`, raw `.npz`, logs).

## v2 (Dec 24, ~01:10 UTC): corrections after Lane C's review C-B25. This section supersedes §0 and the §4 table where they differ.

ERRATUM (05:42 UTC Dec 24, from main's M89 b2, agreed): for noncompact U(1) the fiber MEAN is affine in unbounded boundary data. So
uniformity over boundary data holds for the COVARIANCE only. The boundary-influence (DS) form |E_ξ f − E_ξ′ f| ≤ C‖f‖e^{−τd} fails for unbounded ξ.
Prop U is V only in covariance form, for one step, on the full lattice. Read every "uniformly over boundary data" in §0 and §3 as
covariance-form.

I agree with every item in C-B25 and apply all of them:
- (C-B25 1) X2's (SCM-s) is the sup-norm form. For a Gaussian fiber, the covariance decay of §3 converts to the sup-norm form by
  Gebelein's maximal-correlation inequality: |Cov(f, g)| ≤ ρ(F_A, F_B)‖f‖₂‖g‖₂, where ρ = the maximal correlation of the σ-fields of
  the supports A, B. For Gaussian fields this equals the largest canonical correlation, ≤ C|A||B| sup|K(x, y)| over x ∈ A, y ∈ B, with the
  support-size constant.
- (C-B25 2) Labels for Prop U:
  - V for ONE step on the full lattice or torus: the Bloch zero-mode argument plus Combes–Thomas.
  - The floor value 0.7085 is a grid scan, so C.
  - The domain- and hole-uniform version is C. "Compression keeps the floor" does not by itself give the gauge-fixed law on a domain Λ,
    since G G* compressed ≠ G_Λ G_Λ*. The floor of d*d + G_Λ G_Λ* has to be proved directly; not done here.
  - "At every scale" is C/G: at j ≥ 2 the effective Gaussian kernel is nonlocal.
  - Noncompact U(1) sits outside X2's compact-group setting.
  - Wording softened: nonabelian input is NOT REQUIRED in one-step (SCM-s) at typical coarse data, and that step is not U(1)-testable
    there. An SU(2) proof may still use curvature (Ric = 2).
- (C-B25 4a, 4b) Numerics:
  - The fold was mis-indexed: plaquettes based at t = 11 touch the frozen links. The corrected table below is ONE-SIDED, t = 1..5 with
    distance = t, and all runs are at their final statistics (`analyze_inf2.py`).
- (C-B25 4c, 4d) Wording:
  - "Uniform-in-V looks TRUE" is withdrawn. It becomes: typical-boundary decay is fast; frustrated V is weaker at β = 2.5, about like the
    full theory.
  - One observable and one boundary pair do not measure the DS supremum.
- (C-B25 5, 6) The obstruction claim is restricted to single-site and pointwise criteria (plus B9's link-metric block DS). Finite-box DS is
  configuration-uniform and remains a route, but only in block-tree gauge-fixed or quotient coordinates, with certified sup bounds: GUESS.
  The "same β for U(1)" TV statement was asserted, not computed: C at best.

### Corrected influence table (one-sided, distance t from the frozen slab; Δ = ⟨½tr U_p⟩_thermal slab − ⟨½tr U_p⟩_Haar slab)

| run | n | Δ(1) | Δ(2) | Δ(3) | Δ(4) | ratio 1→2 | ratio 2→3 |
|---|---|---|---|---|---|---|---|
| SU(2) fiber typical β=1.5 | 2000 | 0.00256(18) | 0.00034(14) | 0.00026(13) | 0.0001(2) | 7.5 | (noise) |
| SU(2) fiber typical β=2.0 | 2000 | 0.01411(24) | 0.00078(30) | −0.00005(21) | −0.0001(3) | 18 | (noise) |
| SU(2) fiber frust β=2.0 | 2000 | 0.00559(23) | 0.00005(20) | 0.0003(2) | 0.0002(2) | >20 | (noise) |
| SU(2) fiber hot β=2.0 | 2000 | 0.00722(25) | 0.00034(17) | 0.0004(3) | −0.0002(4) | 21 | (noise) |
| SU(2) full β=2.0 | 2000 | 0.01521(27) | 0.00192(29) | 0.00010(24) | −0.0002(2) | 7.9 | (noise) |
| SU(2) fiber typical β=2.5 | 2000 | 0.02842(18) | 0.00251(17) | 0.00030(20) | −0.0001(2) | 11.3 | ~8 |
| SU(2) fiber frust β=2.5 | 2000 | 0.01887(28) | 0.00230(27) | 0.00058(24) | 0.0001(3) | 8.2 | 4.0 |
| SU(2) full β=2.5 | 2000 | 0.03228(22) | 0.00471(17) | 0.00083(21) | 0.00027(20) | 6.8 | 5.7 |
| SU(2) fiber typical β=4.0 | 1500 | 0.02056(9) | 0.00102(9) | 0.00014(12) | 0.0000(1) | 20 | ~7 |
| SU(2) fiber typical β=6.0 | 1500 | 0.01878(6) | 0.00091(5) | 0.00010(6) | 0.0000(1) | 21 | ~9 |
| U(1) fiber typical β=1.1 | 3000 | 0.05110(45) | 0.00459(18) | 0.00077(16) | 0.00065(16) | 11 | 6 |
| U(1) fiber typical β=1.5 | 3000 | 0.02116(12) | 0.00075(12) | 0.00013(9) | −0.0002(1) | 28 | ~6 |
| U(1) full β=1.5 (Coulomb) | 3000 | 0.02119(12) | 0.00099(11) | 0.00010(10) | 0.0000(1) | 21 | ~10 |
| U(1) fiber typical β=4.0 | 3000 | 0.01484(5) | 0.00052(3) | 0.00008(4) | 0.00011(4) | 29 | ~7 |

Reading (C):
- Every typical-V fiber decays fast, about a factor 10–20 per spacing.
- At β = 2.5 the frustrated V decays about like the full SU(2) theory (ratio 4.0 at 2→3, against 5.7). That is weaker than typical V,
  as C-B25 says.
- The massless U(1) full theory looks just as fast in this probe. So the energy probe cannot see massless modes; see the next table.

### Linear single-photon probe, compact U(1) (`influence_u1_lin.py`)

The B slab is the A slab plus ε sin(k x₁), with ε = 0.5 and k = 2π/12, on the direction-3 links. The measured quantity is the k-mode of
sin θ₁₃ per slice, which couples linearly to one transverse photon.

| run | Δ(1) | Δ(2) | Δ(3) | Δ(4) | Δ(5) | mean ratio/spacing |
|---|---|---|---|---|---|---|
| full β=1.5 | −0.0619 | −0.0376 | −0.0229 | −0.0147 | −0.0104 | 1.6 (rate 0.47 ≈ photon energy 2 asinh sin(π/12) = 0.51) |
| full β=4.0 | −0.0722 | −0.0439 | −0.0270 | −0.0176 | −0.0128 | 1.6 |
| fiber typical β=1.5 | −0.0381 | −0.0105 | −0.0057 | −0.0016 | −0.0008 | 2.6, alternating 3.6/1.9 (period-2 block structure) |
| fiber typical β=4.0 | −0.0453 | −0.0125 | −0.0060 | −0.0017 | −0.0009 | 2.6, alternating 3.6/2.0 |

Errors are at most 5e−4. Reading (C):
- The linear probe separates massless from massive cleanly. The full theory decays at the photon energy.
- The fiber decays at rate ≈ 0.96 per fine spacing (≈ 1.9 per coarse spacing), and the rate is the same at β = 1.5 (compact, Coulomb
  phase) and β = 4.0 (near Gaussian). That is what Prop U predicts: a β-independent fiber rate.
- So the compact Coulomb-phase U(1) fiber at TYPICAL coarse data passes (SCM-s) numerically. This is the §4b test C-B25 asked for.

### New (N, under test): frustrated and random coarse data in the compact U(1) fiber

- With frustrated V (every coarse plaquette flux π) or Haar-random V, the U(1) energy influence does not decay. It changes sign, and
  Δ(4) = −0.0044(4) for frust and −0.0020(3) for hot at β = 1.5. A 6000-sweep repeat gives the same.
- Null test (`influence_u1_null.py`, IDENTICAL slabs, independent bulk starts): typical V gives 0 within errors at every t. Frust and hot V
  give Δ ≠ 0 at 5–10σ, at t = 2–5.
- So with large-field V the two chains do not converge to one state within 3000 sweeps. This is either very slow mixing or a non-unique
  fiber Gibbs state.
- Mechanism (G): a coarse flux π splits into four fine fluxes of +π/4 or −π/4, two degenerate chiralities per coarse plaquette, coupled
  between neighbours. That is an Ising-like chirality order, as in the fully frustrated XY model.
- Running: a direct chirality order and overlap test (`chirality_u1.py`), and the same null test for SU(2) (`influence_su2_null.py`,
  frust and hot at β = 2.0, 2.5).
- If confirmed, uniform-over-large-field-V (SCM-s) is FALSE for compact U(1). That vindicates M50's weakening to (SCM-sf′) + (LF):
  large-field V must be holes, not boundary data for mixing. If SU(2) shows no such order, the large-field-V part of uniform (SCM-s) is
  where U(1) and SU(2) differ, which would put a nonabelian difference back inside the uniform version of (SCM-s).

### Chirality test, compact U(1) fiber, frustrated V (`chirality_u1.py`, 12⁴ periodic, two independent chains, 3000 sweeps; N)

χ(X, μν) = Σ sin θ_p over the four fine plaquettes of coarse plaquette (X, μν). C(r) is the correlation of χ at coarse distance r
along a perpendicular axis, normalised by ⟨χ²⟩. q is the overlap of the two chains.

| V, β | C(1) | C(2) | C(3) | q (second half) |
|---|---|---|---|---|
| frust, 1.1 | −0.007 | 0.001 | 0.000 | 0.001 |
| frust, 1.5 | −0.19 | +0.50 | −0.18 | 0.11, still rising |
| frust, 2.5 | −0.19 | +0.11 | −0.05 | 0.003 |
| typical, 1.5 | +0.05 | −0.01 | 0.00 | 0.94 (q is large because V fixes the coarse flux, so it is not order) |

- At β = 1.5 the staggered chirality correlation does not decay out to the largest coarse distance (r = 3 on a 6⁴ coarse lattice). The
  overlap of the two chains keeps growing, i.e. they are coarsening.
- β = 2.5 looks more disordered than β = 1.5. That is most likely frozen dynamics, not equilibrium.
- Reading (N, L = 12 only): the compact U(1) fiber at flux-π coarse data has staggered chiral order at β ≈ 1.5. So uniform-over-
  large-field-V (SCM-s) very likely FAILS for compact U(1). That fits M50: large-field V have to be holes.

### SU(2) null tests (identical slabs, independent bulk starts; `influence_su2_null.py`), n ≈ 1000–1200 so far

| V, β | Δ(1) | Δ(2) | Δ(3) | Δ(4) |
|---|---|---|---|---|
| frust, 2.0 | −0.0001(3) | −0.0003(3) | −0.0002(3) | +0.0002(3) |
| frust, 2.5 | −0.0006(4) | −0.0010(4) | −0.0006(4) | 0.0000(3) |
| hot, 2.0 | −0.0007(4) | −0.0006(3) | +0.0004(4) | 0.0000(3) |
| hot, 2.5 | −0.0005(3) | −0.0002(2) | −0.0001(3) | +0.0002(3) |

- Everything is within 2σ except frust β = 2.5 at t = 2 (2.7σ). Compare compact U(1), which fails the same test at 5–10σ.
- Reading (C): no sign of fiber non-uniqueness for SU(2) at frustrated or random V in the window.
- Mechanism guess (G): in SU(2) the two U(1) chiralities (fine rotations of ±π/4 about a fixed axis) are joined continuously by turning the
  axis, so the discrete degeneracy that orders in U(1) is absent. V's own structure breaks the residual rotation, so no Goldstone mode
  is expected either.
- If this holds up, uniform-over-large-field-V fiber mixing is a place where SU(2) and compact U(1) behave differently. The
  Gaussian-control statement (Prop U, typical V) is unaffected.
- Running: frust β = 4.0, 6.0 null tests and the frust β = 4.0 influence run, to see whether the SU(2) frustrated fiber stays unique at
  weak coupling.

### SU(2) frustrated V at weak coupling (added 05:38 UTC Dec 24; n = 2000 each; C)
| run | Δ(1) | Δ(2) | Δ(3) | Δ(4) | Δ(5) |
|---|---|---|---|---|---|
| null, frust β = 4.0 | −0.00005(13) | −0.00005(12) | −0.00003(8) | −0.00002(8) | −0.00004(10) |
| null, frust β = 6.0 | +0.00008(9) | +0.00002(11) | −0.00001(7) | −0.00014(9) | +0.00003(11) |
| influence, frust β = 4.0 | 0.01079(10) | 0.00022(9) | 0.00028(11) | −0.00012(11) | 0.00002(9) |
- The early 4–6σ points at β = 6 (n = 201) were equilibration. At full statistics both nulls are within 1.6σ of 0.
- The frustrated-V influence at β = 4 falls about fiftyfold from t = 1 to t = 2.
- So for this frustrated V (V₀ = 1, V_i = ±iσ_i, NOT center-valued) the SU(2) fiber shows no non-uniqueness and no slow decay up to β = 6.
  Compact U(1) orders at the corresponding flux-π V.
- This does not test main's M89 guess (O(3) axis order at large β). That guess is for CENTER-VALUED V, where the fiber has an exact global
  SO(3). My V breaks that symmetry, which is my own reason for expecting no Goldstone mode (§ SU(2) null tests). Lane D's D26 is the right
  test for M89.

### Note on the domain-uniform version of Prop U (C-B25 2, analysis only)

- On a domain Λ with frozen exterior, the kernel of d*d on free ker B is LARGER than range G_Λ in the abelian theory. It also contains
  dψ with ψ constant on each frozen component and on the coarse sites of Λ. Abelian gauge transformations that are constant on a frozen
  component leave its links fixed, so these are true symmetries of the fiber, invisible to da.
- So the right quotient is by this enlarged group. The floor on that quotient needs a relative Poincaré (Gaffney-type) inequality with
  shape-independent constants. Not proved here; label stays C.
- In SU(2), constant gauge on a frozen component conjugates its links and is NOT a symmetry, so the nonabelian fiber has no such extra
  zero modes. This is another (structural, G) point where large-field and hole data treat the two theories differently.

## 0. Summary

1. Lane C's Lemma PF (X11) holds (V, re-derived, and implemented as the sampler here; the block constraint is kept to 1e−15).
   In d = 4 the effective field has 12 staples (6 + 6), not 8; X11's 8 is the d = 3 count.
2. Prop U (V). For Gaussian (noncompact) 4D U(1) with the pivot block map, the one-step fiber satisfies (SCM-s) and M50's (SCM-sf′):
   - at every β;
   - uniformly over coarse data V, boundary data, hole sets and frozen data;
   - with a β-independent rate.
   That theory has no mass gap. So in Theorem X2 (Lane C), U(1) satisfies the fiber-mixing hypothesis at every scale, and the hypothesis
   that fails for U(1) is the coarse action entering Prop. A′'s region, i.e. (H).
   - Consequence 1: (SCM-s) is abelian-blind. Testing an argument for (SCM-s) against U(1) cannot falsify it, so the coordinator's U(1)
     test is passed vacuously at this step.
   - Consequence 2: nonabelian input is not needed in (SCM-s), and cannot be placed there. It must sit in (H), which the board already
     marks false for 4D U(1).
3. Simulations (C). The SU(2) fiber at β = 1.5, 2.0, 2.5 mixes fast. A change of the boundary slab shrinks about tenfold per fine
   lattice spacing (rate ≈ 2.3). This holds for typical, maximally frustrated (every coarse plaquette = −1) and Haar-random coarse data.
   The full theory's influence has a longer tail at β = 2.5, as it should. So uniform-in-V (SCM-s) looks TRUE in the window, with
   ξ_fiber ≈ 0.4 fine spacings.
4. Obstruction (V/N). Every configuration-uniform criterion fails in the window for compact U(1) at the same β as for SU(2), because of
   rare anti-aligned single-link configurations, not because of any correlation length. This covers single-site Dobrushin (X11: row sum
   ≥ 17.2), pointwise Bakry–Émery (diagonal Hessian ≥ −β·|M| with |M| ≤ 12), and B9's link-metric block DS. The β→∞ route (Prop U plus
   small-field perturbation, #118/#150) needs β in the 10^30s. So no analytic route on the board reaches (SCM-s) in the window. The only
   proof route is a finite-box certified criterion (Dobrushin–Shlosman on boxes, or a computer-assisted coupling), costed by Lane C (X11)
   as beyond reach. Recommendation: carry (SCM-s) in the window as a clearly labelled numerically supported hypothesis (C), and put all
   nonabelian effort into (H).

Not huge. Nothing here claims or refutes the gap.

## 1. What (SCM-s) asks

From X2 (Theorem X2) and M50 (SCM-sf′):
- The fiber measure μ_j(·|V_j) is the law of the fine links given the coarse links, for one b = 2 pivot block step at the running coupling.
- Condition: |Cov_{μ_j,Λ}(f, g)| ≤ C e^{−τ₁ d(f,g)} ‖∇f‖‖∇g‖, for local gauge-invariant f, g and every Λ.
- Uniformity: over boundary data on ∂Λ, over coarse data V_j (including large-field V_j), and, in the (SCM-sf′) form, over hole sets
  and frozen data on holes.
- The window is β_j ≈ 1.5–2.5. Lemma T reduces the pull-back exactly to this.

## 2. Lemma PF (Lane C, X11): review

- Setting: straight pivot map V = U₁U₂, U₂ = U₁⁻¹V, with Haar measure on U₁. The Jacobian is 1, since δ(U₁U₂V⁻¹)dU₁dU₂ → dU₁.
- Single-link law: U₁ ∝ exp((β/2) tr(U₁M)), with M = S₁ + (V S₂)^†. Here S₁ and S₂ are the staple sums of U₁ and of the pivot.
- In quaternion form: ½tr(U₂S₂) = U₁ · (V S₂)‾ (Euclidean dot product on ℝ⁴), and ½tr(U₁S₁) = U₁ · S̄₁. Adding gives M̄ = S̄₁ + V S₂,
  i.e. M = S₁ + conj(V S₂), as coded in `influence_su2.py`.
- Partition function: with k = |M|, ∫ e^{βk a₀}(2/π)√(1−a₀²) da₀ = 2I₁(βk)/(βk). ✓
- In d = 4 each of the two links has 2(d−1) = 6 plaquettes, so M is a sum of 12 SU(2) elements and |M| ≤ 12. X11's "8-staple field" is
  correct for its d = 3 testbed.
- Implementation check: after every sweep, max |U₁U₂ − V| = 6.7e−16 (logs).
- Verdict: V. Lemma PF is what makes the simulations in §4 exact heat baths on the fiber.

## 3. Prop U: the Gaussian abelian fiber mixes, uniformly, at every β (V)

Setting:
- Noncompact U(1): a_ℓ ∈ ℝ on the links of ℤ⁴ (or a torus), weight exp(−(β/2)Σ_p (da)_p²).
- Block map: V(X, μ) = a(2X, μ) + a(2X+μ, μ), with b = 2.
- The fiber conditions on V. The fiber gauge group consists of the gauge transformations φ with φ(2X) = 0, since these leave V fixed.

Proposition U. Let f, g be local gauge-invariant observables. Then:
- |Cov_fib(f, g)| ≤ C e^{−m d(f,g)} ‖∇f‖_∞ ‖∇g‖_∞ (derivative form, as in SCM-s).
- m > 0 and C do not depend on β, V, the domain Λ, the boundary data, hole sets or the frozen data.
- β only scales C by 1/β.

Proof.
1. **Gaussian conditioning.** Conditioning a Gaussian on linear constraints (B a = V) and on Dirichlet data (boundary, holes) gives a
   Gaussian. Its mean is affine in (V, data), and its covariance does not depend on (V, data). So uniformity over V and data is automatic
   once the covariance decays.
2. **Local gauge fixing.** Set Q = d*d + G G* on ker B, where G is the fiber gauge generator: (Gφ)(x, μ) = φ(x+μ) − φ(x), with φ = 0 at
   coarse sites.
   - Gauge directions satisfy B(Gφ) = 0.
   - The two terms are block-diagonal across range G ⊕ (range G)^⊥ inside ker B: d vanishes on range G, and G* vanishes on its complement.
   - So the law of da is the same under Q as under the gauge-invariant fiber law, and Cov(da, da) = d Q⁻¹ d*.
   - Parametrizing ker B locally (a(pivot) = V − a(path1)) makes Q a finite-range operator on free coordinates.
3. **No zero mode at any momentum.** Use the Bloch reduction on the 2⁴ cell and coarse momentum q. Suppose a ∈ ker B with da = 0 and
   G*a = 0.
   - For q ≠ 0, twisted cohomology on the torus is trivial, so a = dφ with φ Bloch. Then B a = 0 forces φ(2X+2e_μ) = φ(2X), so
     (e^{iq_μ} − 1)φ̂(0) = 0. Some q_μ ≠ 0, hence φ = 0 at coarse sites. So a ∈ range G, and with G*a = 0 this gives a = 0.
   - For q = 0, a = dφ + c with c constant. Then B a = 2c, so c = 0. Then dφ = d(φ − φ(0)) ∈ range G, so a = 0.
   - So Q(q) > 0 for every q. Q(q) is continuous on the compact Brillouin zone, so Q ≥ c > 0 uniformly.
   - Numerically (C, `abelian_fiber_floor.py`, 45-dimensional quotient per cell): the gauge-invariant part d*d on (range G)^⊥ ∩ ker B
     has minimum 0.7085, at q = 0, on 7⁴ and 10⁴ grids. It is 2.0 at q = (π,0,0,0) and 8.0 at (π,π,π,π).
4. **Combes–Thomas.** Q has finite range R and norm ≤ ‖Q‖, so |Q⁻¹(x, y)| ≤ (2/c) e^{−m|x−y|} with m ≍ c/(R‖Q‖) (standard).
   - Uniform over domains and holes: compressing a positive operator to a subspace keeps its floor (Lemma LW of #148 is this fact). So
     every Dirichlet and hole version has floor ≥ c, and the same bound holds.
5. **From covariance to observables.** For a Gaussian measure, Cov(f, g) = ∫₀¹ E⟨∇f(x), C ∇g(y_t)⟩ dt with interpolated copies.
   Restricted to gauge-invariant f, g, only d C d* enters. Step 4 then gives the bound. ∎

Corollary (V, given X2's statement). In Theorem X2's chain for noncompact U(1):
- (SCM-s) and (SCM-sf′) hold at every scale and every β.
- The theory is massless: the free photon has a power-law plaquette correlator.
- Theorem X2 is V given its hypotheses, so one of its other hypotheses fails for U(1). It is the coarse action entering Prop. A′'s
  region. The Gaussian flow keeps the theory Gaussian and never reaches strong coupling, which is (H).
- So in X2's decomposition, (SCM-s) is abelian-blind and the whole U(1)-falsifiable content is in (H).

Caveats:
- Prop U is for the noncompact (Gaussian) theory.
- Compact U(1) in the Coulomb phase is also massless, but its fiber is not Gaussian. §4 tests it numerically.
- Prop U says nothing about SU(2) in the window. It only says that a correct argument for (SCM-s) owes U(1) nothing.

## 4. Simulations: boundary influence on the fiber (C)

Protocol (`influence_su2.py`, `influence_u1.py`):
- Lattice 12⁴, periodic, b = 2 pivot block map.
- The coarse data V come from an equilibrated full-theory configuration ("typical"), or are set by hand:
  - "frust": every coarse plaquette = −1, using V₀ = 1 and V_i(X) = (−1)^{X₀} iσ_i;
  - "hot": Haar-random V;
  - "cold": V = 1.
- All links based at x₀ = 0 are frozen. Run A keeps the thermal slab. Run B gets a Haar-random slab that still respects the constraint.
  Both runs use the same V and Lemma PF heat baths elsewhere.
- Output: Δ(t) = ⟨½tr U_p⟩_A(t) − ⟨½tr U_p⟩_B(t), averaged over space and orientations, folded t ↔ 12 − t. Errors come from 20 bins.
- Δ(t) is exactly the boundary influence that a DS-type bound must control.

SU(2) (2000 measurement sweeps each unless marked; "full" = ordinary Wilson theory, no fiber constraint):

| run | Δ(0) | Δ(1) | Δ(2) | Δ(3) | Δ(4) |
|---|---|---|---|---|---|
| fiber typical β=1.5 (201) | 0.1806 | 0.00750(35) | 0.0002(4) | 0.0002(3) | −0.0002(5) |
| fiber typical β=2.0 | 0.2826 | 0.02967(12) | 0.00191(17) | 0.00002(18) | −0.0001(3) |
| fiber frust β=2.0 | 0.1670 | 0.01460(18) | 0.0000(1) | 0.0001(2) | 0.0001(2) |
| fiber hot β=2.0 (201) | 0.1742 | 0.01608(46) | 0.0011(6) | 0.0005(6) | −0.0002(5) |
| full β=2.0 (1201) | 0.2901 | 0.03113(24) | 0.00264(26) | 0.00032(21) | 0.0001(2) |
| fiber typical β=2.5 | 0.3980 | 0.06386(13) | 0.00588(14) | 0.00076(16) | 0.0000(1) |
| fiber frust β=2.5 | 0.2558 | 0.04115(16) | 0.00299(15) | 0.00078(25) | 0.0000(2) |
| full β=2.5 (1201) | 0.4101 | 0.06666(20) | 0.00820(22) | 0.00191(14) | 0.00079(18) |

Reading:
- In the fiber, successive ratios are ≈ 10 per fine spacing at β = 2.0–2.5: rate ≈ 2.3, ξ_fiber ≈ 0.43.
- Frustrated and random coarse data are no worse than typical data. Frustrated is slightly better at distance 1, because the fine field
  is pinned harder.
- The full theory has a visibly longer tail at β = 2.5: Δ(3)/Δ(2) = 0.23, against 0.13 in the fiber. Δ(4) is 0.0008 in the full theory
  and 0.0000 in the fiber. This is consistent with fixing the coarse links removing the slow (glueball-scale) modes.
- So (SCM-s), uniform over these V, holds empirically with large room, at L = 12. The influence test is far below the lattice size, so
  finite-size effects are small for the fiber. The full-theory tail at distance 4–6 includes torus effects.
- Caveat (G): three choices of V are not "all V". Large-field hole configurations are not tested.
- Caveat (found by the U(1) control, §4b): the plaquette-ENERGY influence is a weak probe. In the massless compact U(1) Coulomb phase
  (β = 1.5) it also dies tenfold per spacing, because a photon couples to the energy only quadratically. So these numbers show that the
  SU(2) fiber has no slow mode coupling LINEARLY to plaquette energies. For SU(2) that covers every local gauge-invariant observable at
  leading order, since all of them are class functions of contractible holonomies. They do not by themselves exclude a slow mode with
  small energy overlap. The linear single-photon probe in §4b is the test that can tell massless from massive.

U(1), compact Wilson action, and large-β SU(2) controls: §4b (filled in when the runs finish).

## 5. The precise obstruction

(a) Configuration-uniform criteria fail at the same β for U(1) as for SU(2). That fails the coordinator's test in the useful direction:
    such criteria cannot be using nonabelian input, and their failure is not about correlation length.
- Single-site Dobrushin (X11): influence per neighbour ≥ 0.859 at β = 3 in d = 3, row sum ≥ 17.2. The same order holds for the compact
  U(1) von Mises kernel, since its TV influence at field βk ~ 2–6 is O(1).
- Pointwise Bakry–Émery on the fiber: the single-link Hessian of −β k U·W on S³ is β k (U·W) g, so the worst case is −βk ≥ −12β. Against
  Ric(SU(2)) = 2 this needs β ≲ 1/6. On U(1) the circle has no Ricci curvature, so it is worse. B4 shows that even the typical-configuration
  quotient BE is negative at β = 0.5.
- B9 link-metric block DS: capped at β ≈ 0.25–0.3.
- All three fail because of rare anti-aligned links, which have weight e^{−O(β)} but enter sup-over-boundary criteria at full strength.
  The true fiber influence (§4) is about 10⁻¹ per spacing.

(b) Typical-field (small-field) routes reduce to Prop U plus perturbation. Each costs the large-field problem: our #118/#150 chain gives
    the small-field covariance decay at β ≳ 10^31.

(c) So in the window no analytic route on the board gives (SCM-s). A proof needs a finite-volume certified criterion:
- Dobrushin–Shlosman on a box Λ₀ of a few blocks, with certified sup-over-boundary box marginals; or
- a computer-assisted coupling in the style of disagreement percolation, but with box-level, not site-level, disagreement probabilities.
- Lane C (X11) costs the first at j_max ≥ 5 as beyond the contractions on the board (G).
- §4 suggests the box needs to be small, since ξ_fiber ≈ 0.4 fine spacings. A 2-block box (4 fine spacings) has influence ~10⁻⁴ for
  typical boundaries. The obstacle is the sup over boundary data, not the box size.

(d) What this means for the program. (SCM-s) in the window is (i) true by every numerical test we have, (ii) abelian-blind (Prop U), and
    (iii) unproved for a reason that has nothing to do with Yang–Mills (worst-case boundary data in a compact-spin specification).
- It belongs with "certified finite-box mixing" tasks, which are hard but not conceptually open.
- The conceptually open, nonabelian, U(1)-falsifiable content of Arrow 5 is (H) alone.
- Suggest main record Arrow 5 as: (H) OPEN, nonabelian; (SCM-s) in window C, abelian-blind, proof route = certified finite-box DS.

## 6. Handoff

- For main: the board line for Arrow 5 (§5d), and Prop U as the U(1) placement result.
- For Lane C: the d = 4 staple count in Lemma PF (12, not 8). The influence data suggest a 2-block DS box would suffice if the
  sup-over-boundary could be certified.
- For Dot, on return: nothing here touches R7 or the filtered shear. The (H) statement is where your strong-coupling expansions meet the RG.
- Reproduce:
  - `python3 -I b25/abelian_fiber_floor.py 7` (~1 min);
  - `python3 -I b25/influence_su2.py 12 2.0 300 2000 31 typical out.npz` (~20 min), then `python3 b25/analyze_inf.py out.npz`.
