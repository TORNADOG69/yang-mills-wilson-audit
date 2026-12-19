# Abelian control for the shear target: free Maxwell / U(1) meets the structural inputs and fails the target

Labels: **PROVED** (argument here, exact arithmetic), **CHECKED** (script + output in abelian_20261220), **STANDARD** (cited),
**GUESS**. Scripts: `ab_continuum.py` (.out), `ab_lattice.py` (`ab_lattice_h0.out`, `ab_lattice_h15.out`, `ab_lattice_mp.out`),
`ab_labels.py` (.out). Run each with `OMP_NUM_THREADS=1 python3 -I <script> [args]`; stdlib + numpy + mpmath only.

## 0. Models
- (M0) **Noncompact U(1) lattice gauge theory**, action (β/2)Σ_p θ_p², θ_p = lattice curl of real link angles. Exactly Gaussian,
  gauge invariant, reflection positive with a positive transfer (STANDARD, Osterwalder–Seiler 1978 method; Gaussian case
  elementary). For gauge-invariant observables it is free lattice Maxwell at every β. This is the clean exact counterexample.
- (M1) **Compact U(1) Wilson/Villain, β > β_c.** Coulomb phase, massless photon (STANDARD: Guth 1980; Fröhlich–Spencer 1982).
  Its spin-wave part at β → ∞ is (M0). That the composite source below has the same power-law reading in (M1) is a GUESS
  (expected: the IR fixed point is free Maxwell with a renormalized charge; ratios R(n) do not see the charge).
- (M2) SU(2) at β → ∞ at fixed lattice distance is three copies of (M0) to leading order, and q(B) → Σ_a T_12^a. GUESS
  (leading-order perturbation theory; torus flat-connection zero modes not treated). Used only in §4.

## 1. The abelian #64 source. PROVED / CHECKED
With B_ij = F_ij (abelian jet), q(B) = F_10F_20 + F_13F_23 = Σ_α F_1αF_2α = **T_12**, the Maxwell shear stress
(the trace term vanishes since δ_12 = 0). So #64's J_12-candidate is literally the stress component in the abelian case.
- Character η = ε_1ε_2 on sign changes, +1 on swaps (12),(03): holds (each term picks up ε_1ε_2; (03) swaps the two terms). CHECKED
  (`ab_labels.py`: η-space on quadratics in F is 1-dim, spanned by F01F02 + F13F23).
- Real, gauge invariant, odd under x_1 → −x_1, even under time reflection (F_0i → −F_0i twice per term). PROVED.
- One-point mean exactly zero at finite periodic volume (x_1-reflection). CHECKED on the N⁴ torus: |⟨T⟩| ≤ 7.4e−20 for N = 8…48.
- D0 = B(0) > 0: B(0) = 4.9471e−4 in units D(x) = 1/x² (§2). G(b) > 0. PROVED (and forced by RP since T|0⟩ ≠ 0).
- **Multiplicity one fails as literally stated** (CHECKED, `ab_labels.py`): on degree-4 abelian raw labels the η-space is
  Cq ⊕ (linear second-jet labels ∂∂F): dim 2 off-shell (45-dim jet space), dim 1 on the 30-dim on-shell jet space, so one
  C-odd one-photon label survives. Adjoining charge conjugation F → −F (a symmetry of U(1), inner and trivial in SU(2)) restores
  "η-space = Cq". In SU(2) the linear labels are adjoint, not color singlets, which is what removes them. No gap content.

## 2. The ordered-limit reading in free Maxwell. PROVED (exact rationals), CHECKED
Wick: W(x) = ⟨T_12(x)T_12(0)⟩ = Σ_{α,β∈{0,3}} [G_{1α,1β}G_{2α,2β} + G_{1α,2β}G_{2α,1β}], G_{μν,ρσ} = −[δ_νσ∂_μ∂_ρ − …]x^{−2}.
CHECKED: W·x⁸ / I_{12,12}(x) = 64.000000000000 at 8 random points (conformal form, I_{12,12} = (I_11I_22 + I_12²)/2).
Smear (#64): h = mass-one radial bump about 2e_0, support radius 1/4; I used h ∝ (1 − 16r²)³₊. Center distance t = n + 4.
Spherical-mean identity in 4D, ∫h f = Σ_k μ_k Δ^k f(0)/(k!(k+1)!), μ_k = ∫h(|y|/2)^{2k}, applied twice, and
Δ^m W(te_0) = c_m t^{−8−2m} with c_m exact rationals (homogeneity), give the **exact convergent series**

  B(n) = Σ_{m≥0} a_m (n+4)^{−8−2m},   a_0 = W(e_0) = 32, a_1 = 20/3, a_2 = 299/252, a_3 = 365/1792, …

(|a_m|4^{−2m} ≤ 5.8e−9 for m ≥ 5; 41 terms used; series vs. spectral integral agree to 12 digits). a_0 = 32 for **every**
radial mass-one h (μ_0 = 1), so the leading behaviour does not depend on #64's particular bump.
Ordered limit (M0): at fixed physical period the mesh limit of lattice Maxwell correlators is the continuum torus correlator,
and the period limit is the infinite-volume one (STANDARD: convergence of lattice Green functions, images decay). The
registered factors a_N^{−4}t_N^{−2}c_{N,p} cancel in R(n) = B(n)/B(0).

**Spectral measure.** t^{−s} = ∫E^{s−1}e^{−tE}dE/Γ(s) gives B(n) = ∫ e^{−nE} ρ(E) dE with
ρ(E) = e^{−4E} Σ_m a_m E^{7+2m}/(7+2m)! ~ (32/7!) E⁷ as E → 0. CHECKED ρ > 0 on E ∈ [0.1, 30] (RP consistency).
ν-mass of E ∈ (0, m) relative to B(0): 1.5e−16 (m = 0.01), 1.1e−8 (0.1), 0.051 (1). Positive for every m > 0: **ν has no gap**.
This is the #216 control law (E⁵e^{−4E}) realized by an actual RP gauge theory, with exponent 7.

**Filtered watchpoint ratios** (G(n) = B(n−b)+B(n+b)−2B(n) ∝ #210's ordered limit of F/B(0); `ab_continuum.out`):

| b | u = b+kb | G(u+b)/G(u) | (t/(t+b))^10 | #214 bound (3) |
|---|---|---|---|---|
| 1 | 2 | 0.1991 | 0.2141 | 0.6635 |
| 1 | 10 | 0.4985 | 0.5016 | 0.8032 |
| 1 | 100 | 0.90873 | 0.90874 | 0.9665 |
| 1 | 1000 | 0.990094 | 0.990094 | 0.996404 |
| 1 | 5000 | 0.998004 | 0.998004 | 0.999276 |
| 2 | 100 | 0.82645 | 0.82656 | 0.9355 |
| 2 | 10000 | 0.998003 | 0.998003 | 0.999276 |

t¹⁰G(u)/(72b²a_0) → 1 (1.0009 at u = 100, 1.0000001 at 10⁴), so G(u+b)/G(u) = 1 − 10b/(u+4) + O(u^{−2}) → 1.
#214's power-law bound holds (exponent 10 ≥ 29/4), as it must: those bounds are compatible with a gapless theory.

**Proposition AB (PROVED for (M0); GUESS for (M1)).** For every b ≥ 1 and every q < 1, #210's sufficient hypothesis fails.
Proof: if it held, #210's telescoping gives G(b+kb) ≤ q^k G(b) for all k. But G(b+kb) ≥ c(kb)^{−10} from the series:
numerically log(G(b+kb)/G(b))/k = −1.13, −0.31, −0.053, −0.0076, −0.00099 at k = 10, 10², 10³, 10⁴, 10⁵ (b = 1), → 0.
Equivalently (Prop EQ) ν charges (e^{−m}, 1) for all m. Also #64 (6) fails: R(n) = (32/B(0))(n+4)^{−8}(1+O(n^{−2})). ∎

**Finite period, fixed mesh (CHECKED, exact Wick by FFT, isotropic N⁴ torus, side = period).** Lattice clover T_12,
h = one site (h0) or radius-1.5 bump (h15). F > 0 and log-convex on every row (#209/#210 identities hold). Latest pre-midpoint
ratio F(H)/F(H−b), H = N/2:

| N | 8 | 16 | 24 | 32 | 40 | 48 |
|---|---|---|---|---|---|---|
| b=1, h0 | 0.083 | 0.432 | 0.700 | 0.819 | 0.880 | 0.915 |
| b=2, h0 | – | 0.044 | 0.271 | 0.474 | 0.614 | 0.709 |
| b=1, h15 | – | 0.366 | 0.683 | 0.813 | 0.877 | 0.913 |

Fixed-u ratios converge in N (b=1, u=7: 0.2201, 0.21994, 0.21989 at N = 32, 40, 48), so the rise is the late-watchpoint effect,
not a finite-size artefact. Lemma MP's quantity F(H)/B(H) (b=1): 0.82, 0.31, 0.16, 0.10, 0.071 at N = 16…48, ≈ 18/N² → 0, so
Lemma MP / Theorem SQ certificates degrade exactly as they must.

## 3. Inputs of the shear chain, checked against U(1)/Maxwell
H = holds for (M0) [and (M1) where marked], F = fails.

| input | U(1)/Maxwell | label |
|---|---|---|
| Reflection positivity, positive self-adjoint transfer, ‖K‖ = 1 normalization | H (M0, M1) | STANDARD |
| Wilson-type local action; isotropic torus; ordered mesh→period limits exist | H (M0); M1 limit GUESS | STANDARD/GUESS |
| #209 identity, F ≥ 0; #210 log-convexity, finite-circle remainder; #207, Lemma TR, Prop SW, Lemma MP, Thm SQ as inequalities | H (general identities) | PROVED (CHECKED on lattice) |
| #64 source: real, gauge invariant, η-character, x_1-odd, θ-even, mean zero, D0 > 0, G(b) > 0, positive-energy weight | H | PROVED/CHECKED §1–2 |
| #64 multiplicity-one η-line through degree 4 | F as stated; H with charge conjugation | CHECKED |
| #55/#64 (1) m_12 = m_11, m_12/2 ≤ m ≤ m_12; identity (2) | H trivially (all thresholds 0) | GUESS (#55's hypotheses not re-read) |
| O(1/β) plaquette action deficit, exponential (Gaussian) moments | H (M0, M1) | STANDARD |
| #214/#216 power-law/additive bounds | H (exponent 10 ≥ 29/4) | CHECKED |
| strong-coupling (CE), Theorem SC | H only at small β (U(1) confines there); F at weak coupling, as for SU(2) | STANDARD |
| free-field crossing pairing FF1 | pairing exists, bound vacuous (needs mass m > 0) | PROVED |
| one-particle dominance (Follow-up 6) | F: T_12 is C-even, no one-photon line; two-photon threshold 0 | PROVED |
| #229 cross-odds screening given capped shell data Y | expected H for compact U(1) (local soft-cap/Hessian argument, group-agnostic) | GUESS |
| #230 good-run ladder contraction | expected H (1D pinned chains contract) | GUESS |
| #231 temporal blind spot, filter cancellation | H (structural) | PROVED there |
| **#64 (6) R(n) ≤ Ke^{−Mn}** | **F** | PROVED |
| **#209 fixed-rate decay of normalized filtered correlation** | **F** | PROVED |
| **#210 uniform q < 1 at late aligned watchpoints (= target)** | **F** | PROVED |
| **Prop SW: ω_δ ≤ 1 − c; Lemma MP: F(H)/B(H) ≥ c** | **F** (ratio ~ 18/N²) | CHECKED |
| **#225 band fraction μ_u([M,D]) ≥ Ae^{−γℓ}, γ < M** | **F** (the u-tilted measure ∝ E⁹e^{−uE} concentrates at E ≈ 9/u) | PROVED from ρ ~ E⁷ |
| **#227 cross term X/E ≥ c; #207 floor r ≥ 1 + η** | **F** (both force a uniform q < 1) | PROVED via #227/#207 |
| **#229 relative decay averaged over wall data Y; #230 forecast term Cov(E[F∣𝓔],E[G∣𝓔])** | **F**: the photon rides in the Y-marginal / spectator history | PROVED that something must fail; where exactly: GUESS |

## 4. Where an SU(2) proof must spend nonabelian information
1. Every structural input in the chain (positivity, transfer identities, log-convexity, source symmetries, mean zero, D0 > 0,
   local action bounds, exponential moments, and plausibly the local screening estimates of #229/#230) holds in a gapless RP
   abelian gauge theory with the same source. **None of them, alone or together, can imply the target.** PROVED for (M0).
2. The inputs that fail for U(1) are exactly the open quantitative ones: #64 (6), #209's rate, #210's q, the small-Δ fraction
   of Prop SW (equivalently F(H)/B(H) of Lemma MP), #225's band fraction, #227's cross term, #207's floor, and the
   wall-data / spectator terms of #229/#230. They are all forms of "ν has a gap" (Prop EQ). The abelian test does not
   distinguish among them: each is where the nonabelian content has to enter, not a route around it.
3. The only nonabelian features the current chain uses are color-singlet multiplicity one (§1, no gap content) and SU(2)
   constants in #230 (local contraction, no gap content). GUESS (from (M2)): any estimate that is uniform in β ≥ β_0 at fixed
   lattice separations also holds for lattice Maxwell in the β → ∞ limit, hence cannot give q < 1 at late lattice watchpoints.
   So the information must be **scale-dependent**: the growth of the effective coupling from the lattice scale to the physical
   unit along #64's mesh sequence (asymptotic freedom), or nonperturbative compact-nonabelian disorder that U(1)'s dilute
   monopoles do not supply. A proof that is local at one scale in the weak-coupling regime treats SU(2) as U(1)³ and fails.

## 5. Status
PROVED: q = T_12, Prop AB (free Maxwell / noncompact U(1) meets every structural input and violates #210's hypothesis and
#64 (6) for every q < 1, b ≥ 1). CHECKED: exact series, positive spectral density ∝ E⁷, lattice tori to N = 48.
STANDARD: RP, lattice-to-continuum convergence for free fields, massless photon in compact U(1). GUESS: compact U(1) composite
reading, #229/#230 estimates holding for U(1), the (M2) uniform-in-β remark. Not a disproof of anything for SU(2).
