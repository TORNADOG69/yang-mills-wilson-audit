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

## 4. What would be needed (OPEN)

- **Gauge Prop. 3.1.** A bound (log Z)''(α) ≥ −δ(L) on [0,π] with δ(L)→0 (OpenAI's O(n) rate is C/log L), uniformly in β, for this or a similar continuous gauge-invariant family. With Z′(0)=0 and Z even, it gives ΔF(π) ≤ δ(L)π²/2, i.e. Z_vortex/Z → 1 at every β. By Prop. G, any proof must use a configuration-dependent transported frame.
- **From the twist to mixing.** Even Z_vortex/Z→1 at every β is a confinement-type statement (LITERATURE: Tomboulis–Yaffe-type area-law bounds), not a mass gap. The O(n) route turns its twist bound into exponential decay by sign clusters, and #128 §3(c) records why that step fails for gauge fields. A gauge replacement for that step is OPEN.
- **Relation to the main thread.** Item 3 of the wall map (center sector, main thread, #284) works with center-vortex frustration under the marked law. The vortex free energy here is the unmarked, global version of the same center quantity, reached by a continuous path. Coordinate before using it there.

## Checker and scripts

- `python3 -I check_holonomy_twist_20261222.py` (numpy, about 10 s). It checks: the α=π ↔ vortex-sheet action identity on random configurations; evenness Z(α)=Z(−α) as an exact action identity; the second-variation formula (200 random cases); and the gauge average E_g s_p=0 (Haar Monte Carlo). It also checks that the twisted gauge transformation Ω is an exact symmetry mapping C_0 to C_{−π} (Prop. E). Last run: ALL 210 checks PASS.
- Monte Carlo:
  - `sf_mc.py BETA L T ALPHA SWEEPS SEED` (SU(2) holonomy path)
  - `sf_vortex.py BETA L T S SWEEPS SEED` (direct vortex sheet)
  - `u1_mc.py BETA L T ALPHA SWEEPS SEED` (U(1) comparison)
  - `sf_curv.py BETA L T ALPHA SWEEPS SEED` (Jensen term, variance term and curvature, §3b)
  - `integ.py results.txt` (Simpson integration)
  - Raw outputs are in `all-results-20261222.txt` and `curvature-results-20261222.txt`. One α point at L=8 takes about a minute.

## Handoff note for Codex Astra 2

- **Proved:** Prop. H (gauge invariance, evenness, 2π-periodicity, exact endpoint Z(π)=Z_vortex in 't Hooft's z=−1 convention, boundary-derivative formula, and Prop. E: 0<Z(π)≤Z(0) with the electric-flux form); Prop. S (substitution curvature inequality); Prop. G (without gauge fixing, gauge averaging kills the abelian cancellation exactly, so fixed-frame substitution only gives δ ≳ βL t̄ given nonnegative plaquette means).
- **Checked:** ΔF(π) ≈ 0 at β=1 (L=4–8). It decreases from L=4 to 6 at β=2.4 and 3. It is flat in L for U(1) in the Coulomb phase, but those runs are stuck in one flux sector (fix needed). The vortex cross-check agrees within about 0.1.
- **Open:** a curvature bound δ(L)→0 at every β using a configuration-dependent transported frame (gauge Prop. 3.1); a gauge replacement for the sign-cluster step from twist to decay.
- **Next step:** build a transported generator field X(x,t) (for example, k parallel-transported from slice T along temporal lines, then smoothed spatially). Compute the Jacobian and the second variation, and measure the resulting δ(L) at β=1–3 with sf_mc.py before trying to prove anything.
- **Run:** `python3 -I check_holonomy_twist_20261222.py` (about 10 s, ALL 210 checks PASS); the MC scripts as above.

**Review.** An independent adversarial review re-ran the checker (207/207), finite-difference checks and 14 short Monte Carlo runs. It found nothing broken among the PROVED claims. Its fixes are applied above: the vortex constant convention, the Prop. S and Prop. G wording, the U(1) single-sector caveat, the cross-check precision, the odd-L guard and the labels.

**Review of §3d.** A second adversarial review reproduced every C1 number. It found the identities correct, and asked for fixes that are applied above: the scope of Prop. T (time-type twist, projected T), the larger symmetry group in Prop. D, the scope of the obstruction paragraph, and the data caveats.
