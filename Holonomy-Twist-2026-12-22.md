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

   *Remark (sketch, not written out; OPEN to check).* In the transfer-matrix picture the α=π boundary state is the α=0 one acted on by a center-twisted gauge transformation Ω. Ω acts as ±1 on the two electric-flux sectors. If that holds, Z(π)/Z(0)=(Z₊−Z₋)/(Z₊+Z₋) with Z_± ≥ 0 by transfer-matrix positivity, so ΔF(π) ≥ 0, and ΔF(π)→0 iff the electric-flux ratio Z₋/Z₊→0.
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
| U(1), 0.8 (confined): ΔF(π) | 0.02 ± 0.04 | −0.02 ± 0.05 | 0.06 ± 0.06 |
| U(1), 2.0 (Coulomb), single flux sector*: ΔF(π) | 8.64 ± 0.14 | 8.62 ± 0.21 | 8.98 ± 0.28 |

- *U(1) caveat (\*).* These runs fail the symmetry test: d log Z/dα at α=π is −5.2 to −5.5, where symmetry forces 0. The local heat bath is stuck in one flux sector, so these are single-sector values. The true −log Z(π)/Z(0) is about log 2 lower. The flat-in-L reading probably survives, but sector-changing moves are needed to confirm it.
- *Endpoint identity, independent check.* A direct run with the vortex sheet's coupling interpolated from +β to −β (`sf_vortex.py`, β=2.4, L=4) gives log Z_vortex/Z(0) by Simpson = −3.09 ± 0.16 (a 17-point grid in review gave −3.13 ± 0.19). The holonomy path gives −3.07 ± 0.14. They agree within about 0.1. Error bars near s≈−0.1 are large, a sign of slow modes.
- *Symmetry check.* d log Z/dα is consistent with 0 at α=0 and at α=π in every SU(2) run, as Prop. H(2) requires (the U(1) Coulomb runs fail it, see above).
- *Reading.* At β=1 the twist costs nothing measurable at L=4–8, like confined U(1). At β=2.4 and 3, ΔF(π) decreases from L=4 to L=6 (significant). From 6 to 8 it is significant at β=2.4 only marginally, and not at β=3. In the Coulomb phase of U(1) it is flat in L (about 8.6–9.0), the marginal value of a gapless gauge field. So the vortex end of this continuous path separates SU(2) from gapless U(1) at the couplings where the wall sits. These are finite-volume numbers only. They do not show ΔF(π)→0, and they prove nothing.

## 4. What would be needed (OPEN)

- **Gauge Prop. 3.1.** A bound (log Z)''(α) ≥ −δ(L) on [0,π] with δ(L)→0 (OpenAI's O(n) rate is C/log L), uniformly in β, for this or a similar continuous gauge-invariant family. With Z′(0)=0 and Z even, it gives ΔF(π) ≤ δ(L)π²/2, i.e. Z_vortex/Z → 1 at every β. By Prop. G, any proof must use a configuration-dependent transported frame.
- **From the twist to mixing.** Even Z_vortex/Z→1 at every β is a confinement-type statement (LITERATURE: Tomboulis–Yaffe-type area-law bounds), not a mass gap. The O(n) route turns its twist bound into exponential decay by sign clusters, and #128 §3(c) records why that step fails for gauge fields. A gauge replacement for that step is OPEN.
- **Relation to the main thread.** Item 3 of the wall map (center sector, main thread, #284) works with center-vortex frustration under the marked law. The vortex free energy here is the unmarked, global version of the same center quantity, reached by a continuous path. Coordinate before using it there.

## Checker and scripts

- `python3 -I check_holonomy_twist_20261222.py` (numpy, about 10 s). It checks: the α=π ↔ vortex-sheet action identity on random configurations; evenness Z(α)=Z(−α) as an exact action identity; the second-variation formula (200 random cases); and the gauge average E_g s_p=0 (Haar Monte Carlo). Last run: ALL 207 checks PASS.
- Monte Carlo:
  - `sf_mc.py BETA L T ALPHA SWEEPS SEED` (SU(2) holonomy path)
  - `sf_vortex.py BETA L T S SWEEPS SEED` (direct vortex sheet)
  - `u1_mc.py BETA L T ALPHA SWEEPS SEED` (U(1) comparison)
  - `integ.py results.txt` (Simpson integration)
  - Raw outputs are in `all-results-20261222.txt`. One α point at L=8 takes about a minute.

## Handoff note for Codex Astra 2

- **Proved:** Prop. H (gauge invariance, evenness, 2π-periodicity, exact endpoint Z(π)=Z_vortex in 't Hooft's z=−1 convention, boundary-derivative formula); Prop. S (substitution curvature inequality); Prop. G (without gauge fixing, gauge averaging kills the abelian cancellation exactly, so fixed-frame substitution only gives δ ≳ βL t̄ given nonnegative plaquette means).
- **Sketch, to check:** the electric-flux form Z(π)/Z(0)=(Z₊−Z₋)/(Z₊+Z₋), giving ΔF(π) ≥ 0.
- **Checked:** ΔF(π) ≈ 0 at β=1 (L=4–8). It decreases from L=4 to 6 at β=2.4 and 3. It is flat in L for U(1) in the Coulomb phase, but those runs are stuck in one flux sector (fix needed). The vortex cross-check agrees within about 0.1.
- **Open:** a curvature bound δ(L)→0 at every β using a configuration-dependent transported frame (gauge Prop. 3.1); a gauge replacement for the sign-cluster step from twist to decay.
- **Next step:** build a transported generator field X(x,t) (for example, k parallel-transported from slice T along temporal lines, then smoothed spatially). Compute the Jacobian and the second variation, and measure the resulting δ(L) at β=1–3 with sf_mc.py before trying to prove anything.
- **Run:** `python3 -I check_holonomy_twist_20261222.py` (about 10 s, ALL 207 checks PASS); the MC scripts as above.

**Review.** An independent adversarial review re-ran the checker (207/207), finite-difference checks and 14 short Monte Carlo runs. It found nothing broken among the PROVED claims. Its fixes are applied above: the vortex constant convention, the Prop. S and Prop. G wording, the U(1) single-sector caveat, the cross-check precision, the odd-L guard and the labels.
