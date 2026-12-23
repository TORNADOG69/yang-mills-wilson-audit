# A continuous gauge-invariant twist for 4D SU(2): the boundary-holonomy path to the 't Hooft vortex

22 December 2026. Lane C, reassigned to item 1 of the β≈1 wall map (#288): an a priori all-β input. Main unchanged. No mass gap claimed.

**How this bears on β≈1.** #128 §3(a) recorded that the OpenAI 2D O(n) a priori step (curvature of a continuous twist plus periodicity) has nothing to act on for gauge fields, because "the only topological twist for SU(2) is Z₂ center flux, which is discrete". This note gives a continuous, gauge-invariant family whose endpoint is exactly that center flux. It measures the family's free energy at β = 1, 2.4 and 3, and shows it discriminates SU(2) from gapless U(1). It also proves that the change of variables behind the O(n) curvature bound cannot work in a fixed frame for gauge fields when no gauge is fixed, and pins down why. The nonabelian input is the center of SU(2) and the non-commutation that kills the abelian cancellation (§2).

**Labels.** PROVED: complete argument here, with exact identities checked by `check_holonomy_twist_20261222.py`. CHECKED: Monte Carlo with error bars. OPEN: named, not proved. LITERATURE: quoted, not re-derived here.

## 0. Idea and credit

The family is a variant of the Schrödinger-functional background fields (their boundary fields twist all three spatial directions; here only one) (Lüscher, Narayanan, Weisz, Wolff, Nucl. Phys. B384 (1992) 168, LITERATURE). There, abelian Dirichlet boundary fields depending on a continuous parameter define the SF running coupling. Its endpoint is 't Hooft's twisted (center-vortex) partition function ('t Hooft 1979, LITERATURE). The points recorded here are the endpoint identity on the Wilson lattice (§1, elementary and probably folklore), the curvature obstruction (§2), and the β≈1 numbers (§3).

## 1. Definition and exact properties (PROVED)

Lattice: spatial torus of side L in directions 1, 2, 3, and Euclidean time t = 0, 1, …, T with Dirichlet slices at t=0 and t=T. Wilson action S = Σ_p (1 − ½Re tr U_p) over plaquettes that contain at least one non-boundary link (boundary-only plaquettes are constants), weight e^{−βS}, Haar measure on every bulk link (all temporal links, and spatial links of slices 1…T−1). No gauge fixing.

Boundary data: slice 0 has all spatial links = 1. Slice T has every direction-1 link equal to e^{(α/L)k} (k a fixed unit imaginary quaternion), and all other spatial links = 1. Both slices are flat. The holonomy along every x1-cycle is 1 at t=0 and e^{αk} at t=T. Let Z(α) be the partition function.

**Prop. H.**
1. *Gauge invariance.* Z depends on the boundary data only through its gauge class (gauge transformations at boundary sites are absorbed by Haar-invariant changes of the adjacent bulk links). In particular it depends only on the holonomy classes, so Z(α) is a genuine function of the conjugacy class of e^{αk}: it is not removable by a gauge transformation (Elitzur does not apply, since the two boundary slices carry different holonomies on a non-contractible cycle).
2. *Symmetry and periodicity.* Z(α)=Z(−α) (global conjugation by a unit quaternion anticommuting with k fixes slice 0 and maps k to −k), and Z(α+2π)=Z(α). Z is real-analytic in α.
3. *Endpoint = center vortex.* Z(π) equals the partition function with untwisted boundary data (α=0) in which the (1,4) plaquettes between slices 0 and 1 at x1=L−1 (a sheet wrapping the (2,3) torus) are center-twisted in 't Hooft's convention: their action is β(1−½Re tr(zU_p)) with z=−1, i.e. the weight e^{βs t_p} with s=−1 and no added constant. (With the other reading, sheet action −β(1−t_p), one gets Z(π)=e^{−2βL²}Z_vortex instead.)

        Z(π) = Z_vortex.

   *Proof.* Apply the gauge transformation g(x1)=e^{(πx1/L)k} at the slice-T sites. It maps the slice-T direction-1 links to 1, except the wrap link x1=L−1→0, which becomes e^{πk}=−1. It acts on the free temporal links T−1→T by Haar-invariant multiplication. Then multiply every direction-1 link crossing x1=L−1→0 in slices 1,…,T (bulk links and the slice-T boundary link) by −1. Each (1,j) plaquette and each (1,4) plaquette between slices t≥1 contains two such links and is unchanged. Each (1,4) plaquette between slices 0 and 1 at x1=L−1 contains exactly one, and changes sign. Bulk sign flips are Haar-invariant, so the integrand becomes exactly that of Z_vortex in the convention above. ∎ (Checked as an exact action identity on random configurations.)

   So the continuous path α∈[0,π] joins the untwisted partition function to the Z₂ center-vortex partition function. The quantity

        ΔF(α) = −log Z(α)/Z(0),   ΔF(π) = −log Z_vortex/Z(0)

   is the vortex free energy at α=π. In 't Hooft's picture (LITERATURE), confinement corresponds to ΔF(π)→0 as L→∞. (Tomboulis–Yaffe's area-law bounds are for the periodic torus, not this Dirichlet geometry.)

5. **Prop. E (PROVED): 0 < Z(π) ≤ Z(0), i.e. ΔF(π) ≥ 0; electric-flux form.** Write Z(α)=𝒯(C_0,C_α), where C_α is the slice-T data, and 𝒯=K(M²K)^{T−1} is the transfer kernel. Here K is the temporal-plaquette kernel with the temporal links integrated (a gauge average), and M² is the spatial Boltzmann factor of a bulk slice. K is a positive operator, since the temporal-plaquette weight e^{(β/2)Re tr(xy†)} has positive character coefficients and the gauge average is a projector commuting with it. Hence 𝒯=K^{1/2}(K^{1/2}M²K^{1/2})^{T−1}K^{1/2} is a positive operator with a continuous, symmetric kernel on a compact space, so its kernel is a positive-semidefinite matrix at any finite set of points. Let Ω be the twisted gauge transformation g(x1)=e^{(πx1/L)k}, with the wrap factor g(L)=−g(0), applied at every site of every slice. It is an exact symmetry of the action (every plaquette crossing the wrap picks up (−1)²), and it maps C_0 to C_{−π}. So 𝒯(ΩU,ΩV)=𝒯(U,V), and by evenness Z(π)=𝒯(C_0,ΩC_0). The 2×2 matrix of 𝒯 at the points {C_0, ΩC_0} is [[a,b],[b,a]] with a=Z(0) and b=Z(π), and it is PSD. Hence |Z(π)| ≤ Z(0), and Z(π)>0 as a partition function. Its eigenvalues Z_±=(Z(0)±Z(π))/2 ≥ 0 are the Ω-even and Ω-odd (electric-flux) parts, so

        Z(π)/Z(0) = (1−r)/(1+r),   r = Z₋/Z₊ ∈ [0,1),

   and ΔF(π)→0 iff the electric-flux ratio r→0. (Ω-invariance of the action and C_0↦C_{−π} are checked exactly on random configurations; the data in §3 are consistent with ΔF ≥ 0.) This is the Dirichlet-geometry version of 't Hooft's electric/magnetic flux duality; the form of the argument is standard (LITERATURE), the lattice details are written out here.
4. *Derivative.* d/dα log Z(α) = β Σ_x E_α[ d/dα ½Re tr U_p(x) ] over the (1,4) plaquettes between slices T−1 and T. This is a boundary observable, since only those plaquettes depend on α (the slice-T spatial plaquettes are constant). It is used for thermodynamic integration in §3.

## 2. Why a fixed-frame change of variables cannot give the O(n) curvature bound (PROVED)

The O(n) argument bounds −(log Z)'' by moving the twist into the bulk with a Haar-preserving change of variables and controlling the second variation of the action. Here is the gauge version, and why it fails.

**Prop. S (substitution curvature inequality).** Let f: {0,…,T}→ℝ with f(0)=0 and f(T)=1, and let R_ε left-multiply every direction-1 link of slices 1…T by e^{εf(t)k/L}. In slice T that link is the boundary link, which carries the shift α→α+ε. In slices 1…T−1 the links are bulk variables, and left multiplication is Haar-preserving. Hence Z(α+ε)=∫exp(−βS_α(R_εU))dU exactly. Since (log Z)''=−βE[Φ'']+β²Var(Φ') with Φ the ε-dependent action, Jensen's inequality gives

    (log Z)''(α) ≥ −β E_α[ S''_f ],    S''_f = Σ_p [ (a_p²+b_p²) t_p + 2 a_p b_p s_p ],

where for each plaquette containing substituted links, written as ½Re tr(e^{εak} W e^{−εbk} V), we have a, b ∈ {f(t)/L, f(t+1)/L}, t_p=½Re tr(WV) and s_p=½Re tr(kWkV). For an abelian generator commuting with W, s_p=−t_p, so S'' = (a−b)² t_p. That is the gradient cancellation the O(n) argument uses. (The second-variation formula is checked on random quaternions.)

**Prop. G (the cancellation is lost exactly).** Take T≥2. The slice-T (1,j) plaquettes have both endpoints in slice T; there s_p=−t_p and their contribution to Φ'' is exactly 0, so exclude them. Every other affected plaquette ((1,4) plaquettes and bulk (1,j) plaquettes) has an endpoint of its W–V split at a bulk site. The ungauge-fixed Gibbs measure is invariant under a gauge transformation g at that site, which sends W→gW, V→Vg^{−1}. Since ∫ g^{−1}kg dg = 0 over Haar SU(2), it follows that E_α[s_p]=0. Therefore

    E_α[S''_f] = Σ_p (a_p² + b_p²) E_α[t_p],

with no (a−b)² cancellation at all. So the best bound this method gives, for any profile f, is

    (log Z)''(α) ≥ −β Σ_p (a_p²+b_p²) E_α t_p.

The L³ plaquettes between slices T−1 and T have b=1/L. Whenever the plaquette means E_α t_p are nonnegative (assumed; not measured at α≠0 and not proved), the right side is therefore ≤ −β L·t̄_{T−1}, where t̄_{T−1} is the mean (1,4) plaquette next to the twisted slice. So this method can only prove a curvature bound that grows like L, at every β. The step profile f=1{t=T} attains −βL·t̄_{T−1}, so fixed-frame substitution never beats the trivial bound −βE[∂²_α S]. In a U(1) theory, or with a generator that commutes with every link, the same substitution gives the marginal O(β) bound. This is #128 §3(b) ("no global frame"), made exact.

*Remark.* Gauge-fixing first (for example temporal gauge) restores s_p=−t_p on the (1,4) plaquettes where V=1. The spatial (1,j) plaquettes keep the defect 2a²(t_p+s_p), whose size is set by how far the transverse links fail to commute with k. At β≈1 those links are disordered, so the bound presumably grows like L again (heuristic, OPEN: no script computes the temporal-gauge defect). A curvature bound δ(L)→0 would need a configuration-dependent, transported generator field with its own Jacobian. No such construction is known. OPEN (§4).

## 3. Numbers at β = 1, 2.4, 3 (CHECKED)

Heat bath (`sf_mc.py`), T=L. For each α on a 9-point grid in [0,π], the run gives d log Z/dα with 20-batch errors (2000–4000 sweeps after thermalisation). Simpson integration then gives ΔF.

| β | L=4 | L=6 | L=8 |
|---|---|---|---|
| SU(2), 1.0: ΔF(π) | −0.01 ± 0.02 | 0.00 ± 0.03 | −0.02 ± 0.04 |
| SU(2), 2.4: ΔF(π) | 3.07 ± 0.14 | 1.93 ± 0.22 | 1.51 ± 0.30 |
| SU(2), 3.0: ΔF(π) | 6.33 ± 0.20 | 4.93 ± 0.31 | 4.65 ± 0.42 |

Runs at β=2.4 with L=10 and 12 used only 1600 sweeps. L=12 fails the symmetry test at α=0 (−0.90±0.28). L=10 passes it (+0.26±0.28 at 0, −0.10±0.40 at π), but its derivative profile is mostly noise and integrates to ΔF(π)=0.32±0.36. Neither is used.
| U(1), 0.8 (confined): ΔF(π) | 0.02 ± 0.04 | −0.02 ± 0.05 | 0.06 ± 0.06 |
| U(1), 2.0 (Coulomb), single flux sector*: ΔF(π) | 8.64 ± 0.14 | 8.62 ± 0.21 | 8.98 ± 0.28 |

- *U(1) caveat (\*).* These runs fail the symmetry test: d log Z/dα at α=π is −5.2 to −5.5, where symmetry forces 0. The local heat bath is stuck in one flux sector, so these are single-sector values. The true −log Z(π)/Z(0) is about log 2 lower. The flat-in-L reading probably survives, but sector-changing moves are needed to confirm it.
- *Endpoint identity, independent check.* A direct run with the vortex sheet's coupling interpolated from +β to −β (`sf_vortex.py`, β=2.4, L=4) gives log Z_vortex/Z(0) by Simpson = −3.09 ± 0.16 (a 17-point grid in review gave −3.13 ± 0.19). The holonomy path gives −3.07 ± 0.14. They agree within about 0.1. Error bars near s≈−0.1 are large, a sign of slow modes.
- *Symmetry check.* d log Z/dα is consistent with 0 at α=0 and at α=π in every SU(2) run, as Prop. H(2) requires, within 2σ (the ladder runs are marginal: +0.29±0.17 at α=0 for (2.5,6), −0.76±0.40 at π for (2.6,8); the U(1) Coulomb runs fail it outright, see above).
- *Reading.* At β=1 the twist costs nothing measurable at L=4–8, like confined U(1). At β=2.4 and 3, ΔF(π) decreases from L=4 to L=6 (significant). From 6 to 8 it is significant at β=2.4 only marginally, and not at β=3. In the Coulomb phase of U(1) it is flat in L (about 8.6–9.0), the marginal value of a gapless gauge field. So the vortex end of this continuous path separates SU(2) from gapless U(1) at the couplings where the wall sits. These are finite-volume numbers only. They do not show ΔF(π)→0, and they prove nothing.

### 3b. Where the curvature lives: Jensen keeps only one of two cancelling O(L) terms (CHECKED)

At α=0, exactly, (log Z)'' = −βE[Φ''] + β²Var(Φ'), where Φ is the α-dependent part of the action (boundary-layer (1,4) plaquettes). Every change-of-variables-plus-Jensen bound keeps only the first term, −βE[Φ''] (Prop. S); the step profile realises it. Measured with `sf_curv.py` (T=L, 4000 sweeps, 20 batches):

| β | L | βE[Φ''] (Jensen term) | β²Var(Φ') | (log Z)''(0) |
|---|---|---|---|---|
| 1.0 | 4 / 6 / 8 | 1.016 / 1.525 / 2.033 | 1.040 / 1.553 / 2.035 | 0.02±0.03 / 0.03±0.04 / 0.00±0.04 |
| 2.4 | 4 / 6 / 8 | 6.68 / 10.01 / 13.34 | 5.37 / 8.88 / 11.49 | −1.32±0.17 / −1.12±0.27 / −1.85±0.40 |
| 3.0 | 4 / 6 / 8 | 9.20 / 13.78 / 18.37 | 6.74 / 11.62 / 15.70 | −2.46±0.16 / −2.16±0.41 / −2.67±0.62 |

The Jensen term grows exactly like L (it is βL·t̄ of the boundary layer). (L=10 and 12 at β=2.4 gave −2.1±0.6 and −2.9±0.6, but runs of that size are too short to trust (L=12 fails the symmetry check, see §3), so treat them as indicative only.) The true curvature is the small difference of two O(L) terms: zero within errors at β=1, and of order 1, with no visible growth in L, at β=2.4 and 3. So any route that bounds −(log Z)'' through E[Φ''] alone is off by a factor of order L at every β tested. The variance term is not optional. Prop. G is the proof of this for fixed frames without gauge fixing. The table shows that the loss is of the same size as the whole signal, so no choice of profile or frame that leaves the second term out can work.

## 3c. Strongest verified statement, exact obstruction, next falsifiable assignment

- **Strongest verified statement.** A continuous gauge-invariant family Z(α), α∈[0,π], joins the untwisted Dirichlet partition function to the 't Hooft center-vortex one (Prop. H). Then 0 < Z(π)/Z(0) = (1−r)/(1+r) ≤ 1, with r the exact electric-flux ratio of the Ω-odd and Ω-even sectors (Prop. E). Numerically, at β=1, ΔF(π)=0 within 0.04 for L=4–8.
- **Exact obstruction.** Without gauge fixing, a fixed-frame change of variables loses the abelian cancellation exactly (Prop. G). More generally, the true curvature is −βE[Φ'']+β²Var(Φ') with both terms O(L) (§3b), and Jensen-type twist bounds discard the second term. So the O(n) mechanism, which makes E[Φ''] itself small by spin smoothness, has no analogue at β≈1, where the links are disordered.
- **Next falsifiable assignment.** Prove a fluctuation lower bound β Var(Φ') ≥ E[Φ''] − δ(L)/β with δ(L)→0. Equivalently, bound r = Z₋/Z₊ → 0 through the electric-flux sectors directly. Falsify first: if β Var(Φ') − E[Φ''] stays bounded away from 0 from below at β=2.4 for L up to 12, the curvature route is dead and only the sector route remains. The scripts already measure both terms.

## 3d. Board assignment C1: single-twist sector weights (N5, N5a, N5*)

**Prop. B (PROVED): the bridge sector weight at flat data is this family.** In #292's notation, B_H(U,V) is the arc kernel and g the relative center twist along x1. B_H must be the gauge-projected kernel: an unprojected temporal-gauge kernel read off at given points depends on the choice of gauge representative. §1's Dirichlet Z integrates all temporal links, so it is exactly the projected kernel evaluated at the boundary data. At flat data the half-plaquette factors M(I)=M(gI) agree. Then B_H(I, gI)/B_H(I,I) = Z(π)/Z(0) of §1 with T=H. gI has holonomy −1 along x1, and it is gauge-equivalent to C_π by the transformation used in Prop. H(3). So Prop. E gives B_H(I,gI) ≤ B_H(I,I). The strict inequality is #292's (from strict positive definiteness of the kernel), and the continuous path α↦Z(α) interpolates between the two kernels. For non-flat cut data V, multiplying the x1 wrap links by e^{αk} is not a holonomy change: it also changes the local plaquettes, unless the links commute with k. So the continuous interpolation is topological only for flat data. The Z₂ endpoint is topological for all data.

**Prop. T (PROVED): the torus single-twist ratio is an average of normalized sector weights.** On the periodic torus of period P, for a purely time-type twist b (n_ij=0 for spatial i,j; with spatial components too, T below must be the transfer on the spatially twisted torus, which is still positive, so the conclusions survive), represented by the seam unitary U_g as in #299 §1, and with T the gauge-projected transfer (U_g is an involution only on gauge-invariant states, since Ω_g² is an ordinary gauge transformation),

    Z_b/Z_0 = Tr(U_g T^P)/Tr(T^P) = E_{V∼μ_P}[ T^P(V,gV)/T^P(V,V) ] = (1−r_P)/(1+r_P),

where μ_P(V)=T^P(V,V)/Tr T^P is the time-slice marginal, r_P=Tr(P₋T^P)/Tr(P₊T^P), and P_± are the U_g=±1 (electric-flux) projectors on gauge-invariant states. Since T is positive and commutes with U_g, 0 ≤ r_P and |Z_b| ≤ Z_0. This is #299 §1's Z_b ≤ Z_0, by a different route (credit #299), together with the exact flux form. So "the single-twist normalized sector weight" has two exact readings. Pointwise, it is T^P(V,gV)/T^P(V,V), the quantity the bridge forecast uses. Averaged on the torus, it is (1−r)/(1+r). The same 2×2 positive-semidefinite argument as in Prop. E gives the pointwise bound T^P(V,gV) ≤ T^P(V,V). The torus average uses diagonal pairs (V,gV), while the bridge forecast needs off-diagonal pairs (U,gV) under the two-cut law. So controlling N5* means controlling the pointwise weights on the actual cut law, not only their μ_P-average. (The algebra is checked on finite positive permutation toys, checker item 6. That toy tests neither the gauge-projection point nor spatial twists.)

**Prop. D (PROVED): symmetries of the two-ended family, and N5a.** Let Z(α_0,α_T) be the family with holonomy α_0 at slice 0 and α_T at slice T. Exactly:
- Z(α_0,α_T)=Z(−α_0,α_T)=Z(α_0,−α_T). A constant gauge transformation at the sites of one boundary slice alone is absorbed by the free temporal links next to it (Prop. H(1)). So Z depends only on the two holonomy classes separately. In particular Z(α,α)=Z(α,−α), and there is no gauge-invariant meaning of "the same α at both cuts".
- Z(α_0+π, α_T+π)=Z(α_0,α_T) (the twisted gauge symmetry Ω of Prop. E, applied to all slices).

N5a itself is the Ω-invariance of the kernel and of any gauge-invariant source supported in a contractible stencil (on such a support Ω is an ordinary gauge transformation), at arbitrary cut data. The second identity is its special case with source 1 at flat data. A paired continuous shift is not a symmetry off α∈πℤ. The holonomy classes at both ends change from 1 to e^{±αk}, and the free energy of that is measured below (CHECKED only; checker item 7 tests the center case). So paired cancellation is a property of the center. A proof that uses N5a may use only the Z₂ subgroup.

**What N5* needs, exactly.** The shear's bridge forecast loss (#292 §1) is a determinant in the sector vectors (A_g), (B_g). Three strengths of control are possible: (i) r<1 at fixed geometry (#292, Prop. E: true); (ii) uniform r ≤ 1−δ, i.e. ΔF(π) ≤ C uniformly in L and cutoff; (iii) r→0, i.e. ΔF(π)→0, which is confinement-type. **Exact obstruction (scope stated).** For configuration-independent frames (t-profiles along a fixed generator), and given nonnegative plaquette means (assumed, not measured at α≠0), every change-of-variables-plus-Jensen bound on ΔF(π) costs of order βL (Prop. G). The one Jensen estimate with a fixed center sheet costs 2βL²t̄. Heuristic, not proved: (ii) then looks out of reach of Jensen-type arguments and behaves like a free-energy (entropy) statement. §3b supports this: there the entropy term is of the same size as the energy term. Configuration-dependent frames remain OPEN (§4).

**Fixed-physical-size ladder (CHECKED, numbers below).** The SU(2) string-tension scale (approximate literature values, used only to choose the ladder: a√σ ≈ 0.26, 0.18, 0.13 at β = 2.4, 2.5, 2.6) puts (β,L) = (2.4,4), (2.5,6), (2.6,8) at L√σ ≈ 1.0–1.1, with T=L.

| (β, L=T) | L√σ (approx.) | ΔF(π) = −log Z(π)/Z(0) | ΔF(π/2) |
|---|---|---|---|
| (2.4, 4) | 1.03 | 3.07 ± 0.14 | 1.14 ± 0.08 |
| (2.5, 6) | 1.10 | 3.00 ± 0.26 | 1.23 ± 0.15 |
| (2.6, 8) | 1.06 | 2.55 ± 0.30 | 1.02 ± 0.21 |

Along the ladder, ΔF(π) is constant within about 1.5σ, while the same quantity at fixed β=2.4 falls from 3.07 to 1.51 as L goes from 4 to 8. This is consistent with cutoff stability at fixed physical size, but it is a three-point ladder with approximate scale setting. It is evidence, not a test.

**Paired continuous twist (CHECKED, `sf_pair.py`, β=2.4).** ΔF_pair(α) = −log Z(α,α)/Z(0,0). At the center, ΔF_pair(π) = 0.05 ± 0.22 (L=4) and 0.74 ± 0.30 (L=6). It must be exactly 0 by Prop. D, so the L=6 error bar is underestimated by about 2.5×. At the midpoint, the plain Simpson integral gives 1.29 at both L. Imposing the exact antisymmetry about π/2 instead gives the symmetrized estimates ΔF_pair(π/2) = 1.26 ± 0.11 (L=4) and 0.93 ± 0.15 (L=6). The L=6 antisymmetry χ² is 6.4 on 4 degrees of freedom. Nonzero is robust at L=4, and about 2.5σ at L=6 once errors are inflated. Longer runs are needed at L=6. So paired continuous twists do not cancel: only the center pair does.

**GUESS (G1).** At fixed L√σ, ΔF(π) is cutoff-stable: it is a renormalized quantity like the Schrödinger-functional coupling. It tends to 0 as L√σ→∞, like a magnetic-flux free energy. G1 would make (ii) the natural uniform statement at fixed physical size, and (iii) the statement as the physical size goes to infinity.

## 3e. Board assignment C2: transported, harmonic and two-sided frames (exact Jacobian 1). Result (N): δ(L) ≈ c(β)·L

**Setup (V, elementary).** For ε near 0 let Ψ_ε act on the bulk direction-1 links only (t = 1..T−1) by U₁(x,t) → e^{εY(x,t)}U₁(x,t),
with Y(·,0) = 0. Write G(ε) = −β S_{α+ε}(Ψ_ε U). Choosing Y(·,T) = k/L, the boundary links e^{εk/L}e^{αk/L} = e^{(α+ε)k/L} carry the
shift (they are not integrated). Two classes of frames give a Haar-preserving Ψ_ε.
- **Class L₀.** Y depends on no direction-1 link at all. Integrate the direction-1 links with the others fixed (Fubini). Each is
  left-translated by an element independent of all substituted variables.
- **Causal.** Y(x,t) depends in addition on ORIGINAL direction-1 links at later times. Integrate t = 1 first with the later links
  fixed, then t = 2, and so on. Each diagonal block is a Haar-preserving translation.

For both classes, (log Z)''(α) = E_α[G''] + Var_α(G'), so (log Z)'' ≥ E[G''], and G'' is the frozen second variation. For a
(1,ν) plaquette P = U₁(x)U_ν(x+1̂)U₁(x+ν̂)†U_ν(x)† (ν = 2,3,4), set a = Y(x), c = Y(x+ν̂), d = Ad(U_ν(x))c. Its contribution is
β·Re(a²P − 2aPd + Pd²) (checker item 8, V). At P = 1 this is −β|a−d|², the covariant Dirichlet energy of main's M5. If Y used
substituted later links instead, G'' would gain a term 2⟨∇G, ∂_εY⟩.

**Frames measured** (`holonomy_twist_20261222/sf_pt.py`; G', G'' by central differences of the exact map, h vs 2h agree to 4e-6).
Frames B, P, S4 and H are in class L₀:
- B: boundary only (reproduces §3b).
- P: Y = (t/T)·Ad(W(x,t))k/L, with W the temporal transport to slice T.
- S4: P followed by 4 covariant smoothing steps in directions 2,3.
- H: minimizer of the P = 1 form Σ_{(2,3,4)-edges}|Y(x) − Ad(U_μ(x))Y(x+μ̂)|². This is a sparse solve per configuration. It splits into L
  independent (x2,x3,t) slabs, because no direction-1 link enters. Random perturbations never lower its energy (40/40).
- Added by the adversarial review (`c2_review/two.py`, `two_w.py`): **two-sided** frames U₁(x) → e^{εsZ(x)}U₁(x)e^{ε(1−s)Z(x+1̂)}, Z
  in class L₀. These are also Haar-preserving, and they do see the link's own direction-1 value through Ad(U₁). Also weighted-harmonic
  Z (spatial edge weight w).

**Table (N, 2000 sweeps, α = 0, T = L).** The bound is δ = −E[G'']. Errors are ≤ 0.025, except P (≤ 0.05).

| β | frame | L=4 | L=6 | L=8 | δ/L |
|---|---|---|---|---|---|
| 1 | B | 1.01 | 1.52 | 2.03 | 0.25 |
| 1 | H | 0.79 | 1.19 | 1.59 | 0.199 |
| 2.4 | B | 6.69 | 10.01 | 13.34 | 1.67 |
| 2.4 | P | 15.1 | 41.2 | 82.9 | log-slope 2.5 |
| 2.4 | S4 | 4.14 | 6.67 | 9.82 | 1.1–1.2 |
| 2.4 | H | 3.96 | 5.94 | 7.92 | 0.99 |
| 2.4 | two-sided, Z = H, s = ½ (review) | 3.68 | 5.52 | 7.37 | 0.92 |
| 2.4 | two-sided, Z = weighted H, s = ½ (review) | | 5.11 | 6.84 | 0.85 |
| 3 | H | 4.88 | 7.30 | 9.76 | 1.22 |
| 6 | S4 | 8.19 | 12.31 | 18.25 | |
| 6 | H | 8.32 | 12.08 | 16.11 | 2.01 |
| 6 | two-sided, Z = H, s = ½ (review) | | 11.58 | | |

- **True curvature (frame-independent).** It is ≈ 0 at β = 1. It is about −1 to −3 at β = 2.4 (L = 4–8) and −2 to −3 at β = 3. At β = 6
  it is about −4 to −7, close to the classical value −βL/T = −β (checker item 10).
- **Frame-consistency check.** Agreement holds within errors except at β = 6: L = 6 (S4 −4.99 ± 0.25 vs H −6.04 ± 0.20) and L = 8 (B −11.5 ± 1.9
  vs S4 −4.8 ± 0.4).
- **Why that check drifts.** Var(G') is a within-batch variance (batches of 100 sweeps). The review measured τ_int(G') ≈ 1–4 sweeps, so the
  bias is 2–8%. That is comparable to the quoted errors for the noisy frames. (At α = 0, E[G'] = 0 exactly, so E[G'²] with blocked errors is the
  better estimator.) Read the (log Z)'' entries as indicative.
- **The bound column is robust.** δ is a plain mean with τ(G'') ≈ 0.5–2.

**Strongest verified statement (N; L = 4–8; seven frames, all Jacobian 1).** Every frame tried gives a curvature bound linear in L at fixed β.
- For H, δ_H(L) = c(β)·L with c = 0.20, 0.99, 1.22, 2.01 at β = 1, 2.4, 3, 6, constant in L to 1–3%. Two-sided frames lower c by up to 14%.
- In the true curvature at T = L there is no term linear in L (it is ≈ −β at β = 6). So δ/|true| grows like L. The board's C2 question
  ("δ(L) → 0 with L?") is answered NO for these frames.
- δ_P grows faster than L², log-slope ≈ 2.5 between L = 4 and 8. Heuristic: the spatial mismatch of temporally transported frames
  grows like the holonomy of a 1×(T−t) strip.

**Mechanism (N plus GUESS).** δ_H is a lattice-scale boundary layer, not a capacity with an infrared adjoint mass.
- The review measured the profile L·⟨|Y_H|⟩(t) below slice T. At β = 6, L = 6 it is 1, .50, .245, .116, .053, .021, a decay rate ≈ 0.7 per
  spacing. At β = 2.4 the rate is ≈ 1.2.
- These are larger than M5's √(0.7/β) = 0.34 and 0.54. With m = 0.34, coth(mL) would make δ/L drift about 13% from L = 4 to 8, and none is seen.
  c(β) grows like β^{0.7–0.8} between 2.4 and 6, not √β.
- So M5's L√β form is NOT confirmed. What is confirmed is the conclusion: frames that cannot see the direction-1 links decorrelate within one or
  two lattice spacings of the boundary.
- Each of the L³ boundary-layer sites then pays β·O(1/L²), which gives δ ∝ βL·(UV factor). This is consistent with the board's reading of
  λ_min·β ≈ 0.7 as a UV tadpole (GUESS).

**Exact statements and the obstruction.**
- (V) The identity (log Z)'' = E[G''] + Var(G') and the frozen-form formula for classes L₀ and causal (items 8, 10).
- (V) Each plaquette's frozen form has spectrum {1−p₀ (×2), −1−p₀ (×2), −p₀ ± |p₀|} (item 9). So it has positive directions whenever
  P ≠ 1. The bound is at most β(1−p₀) per plaquette. The positive directions are nearly covariantly constant, with a ≈ rotated d in the plane ⊥ Im P.
- (N) The assembled form was indefinite on all 20 sampled configurations at β = 2.4, L = 4 (`c2_review/ceil_24.txt`, `sf_ceiling.py`). So no
  pointwise "best frame" ceiling exists. A ceiling for causal or L₀ frames would need the form averaged conditionally over the direction-1
  links, which is not computed (OPEN).
- (Correction to the first draft and to the board's M5 line) It is NOT true that beating H needs a non-unit Jacobian. Right, two-sided and
  x1-ordered (triangular) translations are Jacobian 1 and depend on their own direction-1 link. They beat H by a constant factor. Their L-scaling
  was tested only for the two-sided frames above, and it stays linear.

**Next falsifiable assignment (C3, restricted).** Compare a short Wilson-flow-defined frame (H computed on flowed links) against the BEST
Jacobian-1 baseline, the weighted two-sided frame (δ/L ≈ 0.85 at β = 2.4). The Jacobian is handled by the flow identity G' = ∂_α log ρ + div_ρ X
(Lane B, quoted, not re-checked here), with div X by Hutchinson probes.
- It is falsified unless δ_flow/L decreases in L over L = 4–8, or sits a factor ≥ 2 below the baseline.
- By main's C3-proof, even success is only a curvature bound. A twist ⇒ decay mechanism for SU(2) would still be needed.

## 3f. Board assignment C3 (restricted): flow-defined frames with a genuine Jacobian. Result (N): same linear L-scaling, and an exact floor for the whole class

**Setup (V).** Let X = Σ_a Y_a(U) ξ^R_a on the bulk direction-1 links, with ξ^R_a: U ↦ e_aU, Y(·,T) = k/L and Y(·,0) = 0. Y may depend on every
link, so X is no longer right-invariant. Only the constant-coefficient fields ξ^R_a are Haar-divergence-free, so div X = Σ_a ∂^R_a Y_a.

Let Ψ_ε be the flow of X and G_ε = −βS_{α+ε}(Ψ_ε U) + log J_ε, with (log J_ε)' = (div X)∘Ψ_ε. At ε = 0:
- G' = h := f + X·∇(−βS) + div X, where f = ∂_α(−βS).
- (log Z)'' = E[G''] + Var(h).

E[G'] = (log Z)' = 0 at α = 0, because the global conjugation k → −k is a symmetry. The frame's curvature bound is δ_X = −E[G''].

**Frame F_n** (`holonomy_twist_20261222/sf_flow.py`). Stout-smear the whole configuration n steps with ρ = 0.1, keeping the boundary links
fixed (a discrete Wilson flow to time 0.1·n; it raises the plaquette 0.665 → 0.897 at n = 1). Then take the covariant-harmonic frame of the
smeared (2,3,4)-links.

**Two estimators.** Both give δ_F, and they agree within errors.
- **Direct (review, `c3_review/rev2.py`).** δ_F = −E[G''_flow], where G''_flow = G''_frozen + D(−βS)[Ẏ] + X·∇divX and Ẏ = X·∇Y.
  This uses the second-order flow expansion exp(εY + ε²Ẏ/2)U. Its errors are 5–50× smaller, and the table uses it.
- **Identity (first draft).** δ_F = Var(h) − (log Z)''_H, with Var(h) = E[h₁h₂] from two independent Hutchinson probes for div X.
  Its errors were about 2× too small, because of heavy tails: E[h] = 0 exactly, but the measured values give χ² ≈ 13 on 4 dof.
  The first draft's L = 6 entry (5.23 ± 0.11) was 4σ off, so it is replaced.

**Divergence checks.** The Hutchinson divergence passes known-divergence tests (`c3_review/rev1.py`; exact vs Hutchinson):
- Y = Im U₁: −40.01 vs −40.2 ± 1.3.
- Y = Im U₁(x+2̂): 0 vs −0.6 ± 1.4.
- Y = Im(U₁U₂(x+1̂)): 7.26 vs 6.1 ± 1.3.
- The real F₁ frame by exact basis trace at L = 4: −0.019 vs 0.035 ± 0.031.

**Table (N, β = 2.4, α = 0, T = L; 10-batch means).**

| frame | L=4 | L=6 | L=8 | δ/L |
|---|---|---|---|---|
| H (Jacobian 1, §3e) | 3.95 | 5.93 | 7.92 | 0.99, 0.99, 0.99 |
| two-sided weighted (§3e, Jacobian 1) | | 5.11 | 6.84 | 0.85, 0.85 |
| F₁ (flow time 0.1), direct | 3.216 ± 0.013 | 4.808 ± 0.018 | 6.418 ± 0.015 | 0.804, 0.801, 0.802 |
| F₅ (0.5) | 4.320 ± 0.018 (direct) | 6.3 ± 0.4 (identity) | 9.5 ± 0.7 (identity) | 1.08, 1.05, 1.19 |
| F₂₀ (2.0), identity | 5.33 ± 0.13 | 10.1 ± 0.9 | | 1.33, 1.69 |
| **class floor δ\*** (any X on direction-1 links, see below) | ≲ 2.30 ± 0.09 | ≲ 2.6 ± 0.4 | ≲ 4.1 ± 0.4 | ≈ 0.57, 0.43, 0.51 |

- **How F₁ splits.** Inside −E[G''], the non-frozen Ẏ term adds +0.49, +0.73, +0.97 to δ (L = 4, 6, 8), and the log-Jacobian term X·∇divX adds
  +0.07, +0.11, +0.14. So the Jacobian slightly raises δ.
- **Why F₁ still beats H.** The frozen part is much lower: 2.66, 3.97, 5.31.

**Strongest verified statement (N, β = 2.4).** Flow-defined frames keep the linear L-scaling.
- F₁ beats H by 18.7%, 19.0%, 18.8% and the best Jacobian-1 frame by about 6%. δ_F₁/L is constant to 0.5% over L = 4–8.
- More flow is worse. F₂₀ grows faster than L: a frame that is smooth on flowed links is misaligned with the rough links the action sees.
- The C3 criterion (a factor ≥ 2 below the 0.85·L baseline, or δ/L decreasing over L = 4–8) is **not met: falsified** for F_n, n ∈ {1, 5, 20}, ρ = 0.1.

**Exact floor for the class (V, found by the review).** Take any field X supported on the bulk direction-1 links, with any Jacobian. This covers
every frame in §3e and §3f. Let O be all other links.
- On a compact group with no boundary, E[div_ρ X | O] = ∫div(ρX)dU₁ / ∫ρ dU₁ = 0, so E[h | O] = E[f | O].
- Hence Var(h) ≥ Var(E[f|O]), and with δ_X = Var(h) − (log Z)'':

    inf_X δ_X = Var(E[f | O]) − (log Z)'',

  attained by the conditional Poisson solution in the direction-1 variables, which is solvable because f − E[f|O] has conditional mean 0.
- The floor is frame-independent.
- If frames may also move the other links, the infimum is 0 (δ = −(log Z)''). In that case the minimal-norm optimum is the full Langevin
  Poisson solution (Lane B), and board fact R1 applies.

**Measured floor (N).** Var(E[f|O]) is estimated from above by ⟨f, K^m f⟩, with K = P₀P₁P₀ the exact heat-bath projections on the two parity
classes of direction-1 links (`c3_review/rev3.py`). The bound decreases in m and levels off by m ≈ 8–16.
- Results: δ* ≲ 2.30 ± 0.09, 2.6 ± 0.4, 4.1 ± 0.4 at L = 4, 6, 8, i.e. ≈ 0.5·L.
- These are upper bounds, read as estimates under that convergence. They do not by themselves prove that δ* grows.
- Consequences:
  - The tested frames sit 1.4–1.8× above the class optimum.
  - The factor-2 target (0.43·L) is out of reach for any direction-1 frame at L = 4 and 8, and marginal at L = 6.
  - At T = L the O(n)-type target δ = O(β) uniform in L would need Var(E[f|O]) bounded in L. The data suggest it grows about linearly (N, noisy).
    This assumes |(log Z)''| = O(β), which is also only measured.

**What is left.** Main's C3-proof applies here too: the curvature route is only half of an O(n)-type argument, since U(1) satisfies the curvature
bound and has no gap. Frames supported on direction-1 links have an exact floor that numerically grows like L. Lane C therefore recommends
dropping the frame/curvature route **for direction-1 frames**. Keep #318 for its exact identities (Props H, E, B, T, D, and the flux form used by B2).
- GUESS: the linear floor is a lattice-scale effect. Conditioning on all other links freezes the UV fluctuations that the true curvature's
  variance cancellation needs.
- GUESS: at fixed β, growing L means a bigger box at fixed lattice spacing, not a continuum limit, so no continuum statement is made.

## 3g. Board assignment C4: what CONF must deliver for T (flux part of the filtered shear ratio)

**Setting and hypotheses.** This is the registered isotropic torus of period P (spatial T³ of side P, as in #210) and the setting of Lane B's F4.
- The transfer matrix T is positive and self-adjoint. This holds by Lüscher's construction T = e^{−V/2}Ke^{−V/2}, K ≥ 0 (C, standard).
- The reading is #210's filtered F(u) = C(u−1) + C(u+1) − 2C(u) of C(u) = Tr(T^{P−u} A T^u A†)/Z. It is a reflection pair (A at u against A† = ΘA at 0).
  A must be center-invariant, i.e. commute with the twisted gauge maps Ω_k.
- Both hypotheses are needed. Two different operators, or A against A with A non-Hermitian, give terms of either sign.
- Labels: e ∈ Z₂³ is electric flux and k ∈ Z₂³ are time-like 't Hooft twists. F_e is the sector-e part of F, normalized by the untwisted Z.
- ε(u) := Σ_{e≠0}F_e(u)/F₀(u). Z_k/Z = e^{−ΔF_k}, and #318 Prop. T gives (1−r_k)/(1+r_k) for a single twist.

**Prop. C4.1 (V).** Every term of F_e is ≥ 0. In the spectral sum the second difference multiplies e^{−(P−u)E_n−uE_m}|A_nm|² by 2cosh(E_n−E_m) − 2 ≥ 0,
and it kills the n = m constants exactly (Lane B's F3). Hence, exactly,

    q(u) = F(u+b)/F(u) = q₀(u) · (1 + ε(u+b)) / (1 + ε(u)),   ε ≥ 0,   so  q₀/(1+ε(u)) ≤ q ≤ q₀ (1 + ε(u+b)),

where q₀ is the e = 0 ratio. The flux part drops out of q exactly when ε → 0 at the watchpoints.

**Prop. C4.2 (V, expectation-level form).** Let F^{(k)} be the filtered reading in the k-twisted ensemble, normalized by Z_k. By duality,
(Z_k/Z)F^{(k)} = Σ_e(−1)^{e·k}F_e, so Σ_k (Z_k/Z)F^{(k)} = 8F₀ and

    1 + ε(u) = 8 F(u) / Σ_{k∈Z₂³} e^{−ΔF_k} F^{(k)}(u).

So ε is fixed exactly by twisted free energies and twisted readings, with no spectral input. The shear must be insensitive to 't Hooft twists. For the
weights alone (Lane B's B2 chain, written out):

    W := Σ_{e≠0} Z_e/Z₀ = ε̄/(1 − ε̄),   ε̄ = 1 − Z₀/Z = 2⁻³ Σ_{k≠0} (1 − e^{−ΔF_k}) ≤ 2⁻³ Σ_{k≠0} ΔF_k.

(Checker item 11, random Z₂³ toys.)

**Prop. C4.3 (V; corrected after review, and again after Dot's remark of Dec 23).** Let a_n = E_n − E_{e,0} in sector e, g_e the first level strictly
above E_{e,0} (any coupling), ΔE_e^vac the first level coupled to the sector vacuum by A, and ΔE_e := min(ΔE_e^vac, 2g_e) (degeneracy is harmless), Δ₀ the e = 0 gap, and w₀ the vacuum-to-lightest-coupled-state filtered term. For 1 ≤ u₁ ≤ u ≤ P/2:
- F_e(u)·Z e^{PE_{e,0}} ≤ S_e(u₁) e^{−(u−u₁)ΔE_e}, with S_e(u₁) = Σ_{n≠m} e^{−u₁(a_n+a_m)}(2cosh ω_nm − 2)|A_nm|². This is finite for u₁ ≥ 1, because T is
  trace class. The first draft's S_e without the u₁-damping is +∞ on the real lattice: in the one-link character basis its partial sums grow without bound.
- Why ΔE_e and not ΔE_e^vac (Dot's remark, dot-ct-bo-audit branch): in the periodic trace a filtered pair (n, m), n ≠ m, carries e^{−(P−u)a_n − u a_m} ≤
  e^{−u(a_n + a_m)} for u ≤ P/2. If one of n, m is the sector vacuum, the other is coupled to it, so a_n + a_m ≥ ΔE_e^vac. Otherwise both are excited,
  so a_n + a_m ≥ 2g_e. A first draft used ΔE_e^vac alone; that is false (checker item 13: levels {0, 1, 2, 10}, A coupling 0↔10 and 1↔2).
- F₀(u)·Z e^{PE₀,₀} ≥ w₀ e^{−uΔ₀}.

Hence

    ε(u) ≤ W′ · κ(u₁) · e^{u (Δ₀ − ΔE)₊},   W′ = Σ_{e≠0} e^{−P(E_{e,0} − E₀,₀)} ≤ (1 + R₀) W,   κ(u₁) = max_e e^{u₁ΔE_e} S_e(u₁)/w₀,

with R₀ = Σ_{n≥1}e^{−P(E₀ₙ−E₀₀)}. The first draft stated a lower bound f₀ ≥ w₀e^{−uΔ₀} with the Z₀-normalization. That is false (counterexample in
checker item 12) and is replaced by the line above.

Notes on the bound:
- For cutoff uniformity, u₁ must be a fixed physical time t₁/a. At fixed lattice u₁, S_e(u₁)/w₀ picks up UV states.
- The bound grows in u when Δ₀ > ΔE and is flat otherwise. #210's watchpoints are pre-midpoint (u+b ≤ P/2), so the worst factor is e^{(P/2)(Δ₀−ΔE)₊}.
- (Checker item 12: random rings; the exact q formula and both corrected bounds. Item 13: Dot's toy.)
- Effect on the thresholds (`holonomy_twist_20261222/c4_dot_fix.py`, string model, GUESS as a model): in a flux sector the lowest excitations are
  transverse-momentum states, g_e = √(x² − 2π/3 + (2π/x)²) − e₀, so ΔE* = min(e₁ − e₀, 2g_e) is smaller than the e₁ − e₀ used before.
  The NG-model threshold for ε*/κ < 0.1 moves from P√σ ≥ 2.16 to 2.45, and for < 0.01 from 2.74 to 3.35. The worst case (ΔE → 0: 3.24 and 3.69) is
  unchanged, so the headline "negligible for P√σ ≳ 3–3.7" stands.

**The rate condition (V as an implication; C for the κ input).** Suppose q₀ ≤ q̄ < 1 at the late watchpoints, with b fixed in physical units. Then the
full q < 1 holds there if

    (C4)   W′(P) · κ(t₁/a) · e^{(P/2)(Δ₀ − ΔE)₊} < 1/q̄ − 1   for all late P, uniformly in a ≤ a₀(P),

with W′ ≤ (1+R₀)ε̄/(1−ε̄) and ε̄ ≤ (1/8)Σ_k ΔF_k(P, a).

**What this says about the board's question ("how fast must the weights vanish as a → 0").**
- **They need not vanish in a.** In #64's order (mesh first at fixed P), the flux weights at a fixed physical P cannot vanish as a → 0. If the twisted free
  energies have a continuum limit (C), they converge to nonzero finite-box values.
- **What T needs is a cutoff-UNIFORM bound in physical units.** With x = P√σ: sup_{a ≤ a₀(P)} Σ_k ΔF_k(P, a) ≤ Φ(x) with

      limsup_x Φ(x) e^{(x/2)(Δ₀−ΔE)₊/√σ} < 8(1/q̄ − 1)/(κ(1+R₀)).

  - Using σ as the unit presupposes σ > 0. With r₀ or Δ₀ as the unit the statement is the same.
  - For arbitrary κ and q̄ this means Φ decays faster than e^{−1.85x} in the worst case ΔE → 0 (Δ₀ ≈ 3.7√σ, C from the literature; for x ≲ 2.35 the e = 0 gap is
    the ditorelon 2e₀ < 3.7, which is conservative here).
- **κ must also be uniform in a.** It is a ratio of filtered transition strengths at a fixed physical time t₁, so it is spectral input. Via C4.2 it is
  equivalent to twist insensitivity of the readings, which is expectation-level.
- **Confinement versus Coulomb.** Confinement-type behaviour gives Σ_kΔF_k ≈ 8W ≈ 24e^{−x e₀(x)} ≈ 68e^{−x²} (string model), far faster than needed.
  Coulomb-type behaviour (flux energies ~ 1/P) fails (C4) for large P, and there q₀ ≤ q̄ < 1 already fails without a gap.

**Numbers (N for the lattice values, GUESS for the Nambu–Goto (NG) string model; `holonomy_twist_20261222/c4_rate.py`, output `c4-rate-table-20261223.txt`).**
- From Lane D's torelon energies, W′ ≈ 3e^{−P E_e}. This counts single-flux sectors at zero transverse momentum; momentum states add about 1.5× at x = 3.
  - β = 2.3, L = 6, 8, 10 (x = 2.2, 3.0, 3.7): W′ = 8.2e−2, 1.9e−3, 1.8e−5.
  - β = 2.5, L = 6, 8, 10 (x = 1.1, 1.5, 1.9): W′ = 1.3, 0.90, 0.37. The L = 6 torelon is still falling (Lane D), so 1.3 is a lower bound.
- The NG value 3e^{−x e₀(x)} gives 7.4e−2, 1.5e−3, 1.1e−5, and 0.31 at x = 1.9, consistent with the lattice for x ≳ 1.9 at both β. For x < 1.9, NG is
  outside its validity: it is tachyonic at x = 1.13.
- The β = 2.3 and β = 2.5 points share no common x, so cutoff stability of W is NOT tested here. It needs a common-x ladder, e.g. β = 2.5 at L = 12–16.
- Midpoint contamination ε*/κ is negligible for κ = O(1) and q̄ not close to 1.
  - With the NG zero-momentum ΔE (assuming a zero-momentum A), it falls below 0.1 for x ≳ 2.2, and below 0.01 for x ≳ 2.7.
  - In the worst case ΔE = 0, the thresholds are x ≳ 3.2 (0.1) and x ≳ 3.7 (0.01). If A carries momentum, ΔE is the momentum gap, ≈ 0.73√σ at x = 3.
  - On the lattice data the worst case gives 0.21κ (β = 2.3, L = 8) and 0.012κ (L = 10), and O(10)κ for every β = 2.5 box up to L = 10.
- So the flux part is negligible in q for P√σ ≳ 3–3.7 with κ = O(1). That is slightly less demanding than D2(i)'s E_e ≥ Δ₀ at x ≳ 3.7–4.
- #318's slab ΔF (Dirichlet ends) is a proxy, not the torus ΔF_k. The slab single-twist r = 0.64 at β = 2.4, L = 8 (x ≈ 2.1) compares with the torus
  single-twist r_k ≈ W/3 ≈ 0.034 at the same x (string model). So the torus numbers above are the relevant ones.

**Exact obstruction.** CONF supplies the W′ factor at expectation level, through twisted free energies. (C4) also needs two more inputs:
- κ(t₁) uniform in a: matrix elements at a fixed physical time, or by C4.2 the twisted readings F^{(k)}.
- ΔE versus Δ₀ for the midpoint factor, i.e. the spectrum inside flux sectors. Alternatively the worst-case route, at the price of a larger P-threshold.

**Next falsifiable measurement.** Twist insensitivity of the filtered shear, F^{(k)}/F − 1, against x at β = 2.3–2.5.
- By C4.2, ε ≈ (1/8)Σ_k(δ_k − γ_k), with δ_k = 1−Z_k/Z and γ_k = F^{(k)}/F − 1.
- So it needs relative precision of order ε, about 1e−3 at L = 8. This is the same precision issue Lane D raised for ε_k.
- It is falsified as a route if γ_k does not fall with x at the late watchpoints.

**Scope.** This closes only the flux half of T. The e = 0 half (q₀ ≤ q̄ < 1 cutoff-uniformly) is the gap and is untouched (R7). Not huge.

## 4. What would be needed (OPEN)

- **Gauge Prop. 3.1.** A bound (log Z)''(α) ≥ −δ(L) on [0,π] with δ(L)→0 (OpenAI's O(n) rate is C/log L), uniformly in β, for this or a similar continuous gauge-invariant family. With Z′(0)=0 and Z even, it gives ΔF(π) ≤ δ(L)π²/2, i.e. Z_vortex/Z → 1 at every β. By Prop. G, any proof must use a configuration-dependent frame. By §3e (N), the Jacobian-1 frames tried (transported, smoothed, covariant-harmonic, two-sided) still give δ ≈ c(β)L, so a proof needs either a frame that propagates the twist into the bulk beyond the lattice-scale boundary layer, or a genuine Jacobian (C3).
- **From the twist to mixing.** Even Z_vortex/Z→1 at every β is a confinement-type statement (LITERATURE: Tomboulis–Yaffe-type area-law bounds), not a mass gap. The O(n) route turns its twist bound into exponential decay by sign clusters, and #128 §3(c) records why that step fails for gauge fields. A gauge replacement for that step is OPEN.
- **Relation to the main thread.** Item 3 of the wall map (center sector, main thread, #284) works with center-vortex frustration under the marked law. The vortex free energy here is the unmarked, global version of the same center quantity, reached by a continuous path. Coordinate before using it there.

## Checker and scripts

- `python3 -I check_holonomy_twist_20261222.py` (numpy, a few seconds). Items:
  1. The α=π ↔ vortex-sheet action identity.
  2. Evenness.
  3. The second-variation formula.
  4. The gauge average E_g s_p=0.
  5. Ω is a symmetry mapping C_0 to C_{−π}.
  6. The torus single-twist toy identity (1−r)/(1+r).
  7. The paired center twist.
  8. The C2 frozen second variation Re(a²P − 2aPd + Pd²).
  9. Its 6×6 spectrum.
  10. The classical value −βL/T on flat links.
  11. C4 duality identities (W, 1 + ε).
  12. C4 spectral bounds and the exact q formula.

  Last run: ALL 3167 checks PASS.
- Monte Carlo (in `holonomy_twist_20261222/`, all `python3 -I`, even L only):
  - `sf_mc.py BETA L T ALPHA SWEEPS SEED`: SU(2) holonomy path.
  - `sf_vortex.py`: direct vortex sheet.
  - `u1_mc.py`: U(1) comparison.
  - `sf_curv.py`: §3b split.
  - `sf_pair.py`: paired twist.
  - `integ.py`: Simpson.
  - `sf_pt.py BETA L T ALPHA SWEEPS SEED [NSMOOTH]`: §3e frames B, P, S_n, H. About 8 min at L = 8, 2000 sweeps.
  - `sf_ceiling.py BETA L T SWEEPS SEED`: frozen form vs finite differences, and indefiniteness.
  - `c2_review/two.py`, `two_w.py`, `rev.py`: the reviewer's two-sided and weighted frames, profiles and τ_int (`BETA L SWEEPS SEED`).
  - `sf_flow.py BETA L SWEEPS SEED NSMEAR`: §3f flow frames, identity estimator.
  - `c3_review/rev2.py BETA L SWEEPS SEED NSMEAR`: direct estimator.
  - `c3_review/rev1.py`: divergence tests.
  - `c3_review/rev3.py BETA L OUTER SEED`: class floor ⟨f,K^m f⟩.
  - `c4_rate.py`: §3g flux-weight table.
- Raw outputs: `all-results-20261222.txt`, `curvature-results-20261222.txt`, `c1-results-20261222.txt`, `c2-results-20261223.txt`, `c2_review/*.txt`, `c3-flow-results-20261223.txt`, `c3_review/*.txt`.

## Handoff note for Codex Astra 2

- **Proved:**
  - Prop. H: gauge invariance, evenness, 2π-periodicity, the endpoint Z(π) = Z_vortex in 't Hooft's z = −1 convention, the boundary-derivative formula, and Prop. E (0 < Z(π) ≤ Z(0), electric-flux form).
  - Prop. S.
  - Prop. G.
  - Props B, T, D (§3d).
  - §3e: for Jacobian-1 frames (class L₀ and causal), (log Z)'' = E[G''] + Var(G'). The frozen-form formula and its per-plaquette spectrum (positive directions whenever P ≠ 1).
  - §3f: the flow identity for any Jacobian, and the exact class floor inf δ = Var(E[f|O]) − (log Z)'' for frames on direction-1 links.
  - §3g (C4): the exact form q = q₀(1+ε(u+b))/(1+ε(u)) with ε ≥ 0; the expectation-level identity 1+ε = 8F/Σ_k e^{−ΔF_k}F^{(k)}; W = ε̄/(1−ε̄); and the spectral bound giving the rate condition (C4).
- **Checked (N):**
  - ΔF(π) ≈ 0 at β = 1. It decreases with L at β = 2.4 and 3. The fixed-physical-size ladder is 3.07, 3.00, 2.55.
  - §3e: every Jacobian-1 frame tried gives δ ≈ c(β)L (c_H = 0.20, 0.99, 1.22, 2.01 at β = 1, 2.4, 3, 6). The best is two-sided weighted, 0.85L at β = 2.4. The true curvature has no linear-in-L term.
  - δ_H is a boundary layer one or two spacings deep. M5's L√β form is not confirmed.
  - §3f: flow frames F₁ reach 0.80·L (18.7% below H, about 6% below the best Jacobian-1 frame). More flow is worse. The class floor is ≈ 0.5·L.
  - §3g: flux contamination of q is negligible for P√σ ≳ 3–3.7 with κ = O(1) (Lane D torelons plus string model).
- **Open:**
  - Whether Var(E[f|O]) really grows in L. That needs a lower bound, not just the upper bounds ⟨f,K^m f⟩.
  - Frames that also move direction-2,3,4 links. These amount to the Langevin Poisson problem (R1).
  - A gauge replacement for the twist ⇒ decay step (main's C3-proof: needed even if C3 succeeds).
- **Next step:** none on the frame route (C2 and C3 are both negative; see §3f). For C4 the next measurement is twist insensitivity of the filtered shear (§3g); it needs about 1e−3 relative precision. Take the next board assignment. If someone revisits it, the decisive quantity is Var(E[f|O]) vs L at β = 2.4, from `c3_review/rev3.py` at L = 10–12 with more outer samples.
- **Run:** checker as above. `python3 -I holonomy_twist_20261222/sf_pt.py 2.4 6 6 0 2000 1` reproduces a §3e row in about 3 min.

**Review.** An independent adversarial review re-ran the checker (207/207), finite-difference checks and 14 short Monte Carlo runs. It found nothing broken among the PROVED claims. Its fixes are applied above: the vortex constant convention, the Prop. S and Prop. G wording, the U(1) single-sector caveat, the cross-check precision, the odd-L guard and the labels.

**Review of §3d.** A second adversarial review reproduced every C1 number. It found the identities correct, and asked for fixes that are applied above: the scope of Prop. T (time-type twist, projected T), the larger symmetry group in Prop. D, the scope of the obstruction paragraph, and the data caveats.

**Review of §3e.** A third adversarial review re-ran the checker (664/664) and reproduced the β = 2.4 and β = 6 entries. It found eight issues, all fixed above. (1) Two-sided and right translations are Jacobian-1 frames that see their own link, so the first draft's "only a genuine Jacobian beats H" was false. (2) The C3 threshold was already met by Jacobian-1 frames. (3) H is optimal only for the P = 1 form. (4) The M5 comparison: it is a boundary layer, not √β. (5) The consistency check failed at more points. (6) The error-bar claim. (7) The L = 10 placeholders were dropped, because those runs hit the time limit. (8) The ceiling output is saved and the saddle value relabelled.

**Review of §3f.** A fourth adversarial review checked the flow identity, the stout step, the boundary handling and the unbiasedness of E[h₁h₂]. It found six issues, all fixed above. (1) It supplied a direct estimator. (2) The L = 6 entry was 4σ off. (3) The "slow decrease" hedge was wrong (δ/L is constant to 0.5%). (4) The Jacobian sentence was wrong. (5) The divH sanity check tested nothing; it was replaced by known-divergence tests. (6) The "no better" title was too strong. It also found the exact class floor that is now the main V statement of §3f.

**Review of §3g.** A fifth adversarial review verified C4.1, C4.2, the upper bound of C4.3, the NG formulas, the a√σ values and the thresholds. It found five errors, all fixed above. (1) The f₀ lower bound was false with the Z₀ normalization; the counterexample is now checker item 12. (2) S_e without u₁-damping is infinite on the real lattice. (3) Φ's prefactor was off by 8. (4) The claim of cutoff stability of W was not tested (no common x). (5) The #318 slab r was compared with the wrong torus quantity. It also listed hypotheses to state (T ≥ 0, a reflection pair, center-invariant A) and label fixes, applied.
