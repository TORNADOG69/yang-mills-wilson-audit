# One-loop correction to the flat comb Hessian: Ward-invariant, but not signed-permutation covariant
Dec 16, 2026. Separate research lane following [#180](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/180)–[#184](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/184). Not a repo-wide fact-check, and not a mass-gap claim.

**Result.** For the exact factor-two comb block spin of #78/#92 in the centered comb chart of #164, I computed the complete order-g² (one-loop, order β⁰) correction Σ(k) to the flat blocked Wilson Hessian, with every Haar, pivot, lift, chart and coarse-only contribution at that order, and checked it two independent ways.

1. **Requested coefficient.** Along momentum axis 1, transverse entry 22: Σ₂₂(te₁)/τ = −0.6381, −0.6974, −0.8113 at t = π/8, π/4, 3π/8 (τ = 4 sin²(t/2)), and −0.6275 at t = π/12. Extrapolated, **κ₁₂ = −0.619 ± 0.001** in the normalization where the classical part is βQ₁ with Q₁₂₂/τ → 1. So for this one plane the effective coupling after one step is β' = β + κ₁₂ = β − 0.619 (checked numerically, not interval-certified).
2. **Ward identity holds on the combined kernel.** The longitudinal entry Σ₁₁(te₁) is 1.2·10⁻⁵ at t = π/8, while its quartic and bubble parts are +130.24 and −130.24 separately (checked numerically; also proved below from exact gauge invariance).
3. **Signed-permutation covariance fails.** The same leading coefficient taken in the six coordinate planes is not one number. At t = π/8, Σ/τ is −0.477 (01), −0.538 (02), −0.573 (03), −0.638 (12), −0.674 (13), −0.732 (23). Swapping the roles of momentum and polarization inside the 12 plane changes it only at order τ² (−0.6381 vs −0.6399), as gauge invariance requires. An independent second chart (uncentered lift, same block spin) gives the same totals to 2·10⁻⁶ on planes 01 and 12, although its Haar term is 4.76 instead of 0.09. Reflection covariance fails too: the transverse off-diagonal Re Σ₂₃(te₁)/τ = −0.034 couples planes 12 and 13. Imaginary (parity-odd) parts vanish to the accuracy of the computation. So the degree-two term is a plane tensor, not κW: there is **no single κ** for this block map.
4. **Consequence for #181/#184 (precise obstruction).** #181's unique projection assumes signed-permutation covariance; the actual one-loop comb kernel does not have it. With any single κ, the subtracted remainder Σ − κW is of order |k|² on at least five of the six planes, so ±(Σ − κW) ≤ εW² fails near k = 0 for every ε. #184's injection hypothesis therefore cannot be met by the comb at order 1/β unless the running quadratic term is allowed to be a plane tensor (or the block spin is symmetrized).

Labels below: **proved**, **checked numerically** (double precision, convergence tested, no interval arithmetic), **guess**.

## 1. Setup and the formal coefficient

Fine sites x = 2b + r, r ∈ {0,1}⁴, axes 0..3. Per block: 15 comb-tree links (r_μ = 0 and r_ν = 0 for all ν > μ) set to 1, 4 pivots (r = e_m, direction m), 45 fiber links. Coarse link V(b,m) = exp(y(b,m)) is the normalized average of the 16 two-link paths Π_r = U(2b+r,m) U(2b+r+e_m,m) (tree gauge), so 16m = a + 2P with P the pivot. The plus root P = V(x − a′)/2, a′ = V⁻¹a, D = 4 − |a′_vec|², x = a′₀ + √D, has Jacobian det ∂V/∂P = 4√D/x³ (checked against finite differences to 2·10⁻¹⁵), so the pivot weight is x³/(4√D). Centered chart (#164): fiber link U = exp(u)B with B = V(b,i) on links with r_i = 1 and B = 1 otherwise. Haar density is (sin|u|/|u|)² per fiber link. Links are unit quaternions, S = Σ_p (1 − ½ tr U_p), g = β^(−1/2).

Write u = ℓ(y) + gξ, where ℓ(y) is the fiber minimizer (the tree lift; to first order ℓ̂(k) = −ĥ(k)⁻¹m̂(k)y). The reference Gaussian is dμ₀ ∝ e^(−½ξ·H₀ξ), H₀ = S_uu(0,0), the same for every y. Then

    βS(y, ℓ(y) + gξ) − log μ(y, ℓ(y) + gξ) = βS_cl(y) + ½ξ·H₀ξ + gP₁ + g²P₂ + O(g³),

where P₁ = ½ξ·(H(y) − H₀)ξ/g + (1/6)S⁽³⁾[ξ,ξ,ξ] and P₂ contains ½ξ·(H(y) − H₀)ξ at second order in y, (1/24)S⁽⁴⁾[ξ⁴], and −log μ at the lifted point (Haar ⅓|ℓ + gξ|² per fiber link, pivot Jacobian −3 log x + ½ log D). Here H(y) = S_uu(y, ℓ(y)) carries all background dependence: through V in the chart (B lift), through the pivot (a′ depends on V and on the fiber), and through the lift. With external field y = gη the order-g² connected term E₀[P₂] − ½Cov₀(P₁,P₁), at second order in η, is

    Σ[w,w̄] = ½ Tr G H''[w,w̄] − ½ Tr G H'[w] G H'[w̄] + (Haar)''[w,w̄] + (Jacobian)''[w,w̄],     G = H₀⁻¹,   (1)

where w = (ε, ℓ̂ε)e^(ik·b) is the lifted external wave and ' denotes the derivative along it. This is exactly the second derivative of Γ₁(y) = ½ log det H(y) − log μ(y, ℓ(y)) at y = 0.

**Every term at this order, and where it sits (proved).**
- *Quartic Wilson* (including pivot nonlinearity and chart terms): the first term of (1), since H'' contains S_uuyy, S_uuuy·ℓ and S_uuuu·ℓℓ along the lifted line.
- *Cubic pair*: the second term (the bubble), with H' = S_uuy·ε + S_uuu·ℓ.
- *Haar and pivot Jacobian*: the last two terms. Their linear terms in u vanish at the origin by global SO(3) color covariance, so the second-order lift ℓ₂ never enters.
- *Tadpoles* Cov₀(S⁽³⁾[w,w,ξ], S⁽³⁾[ξ,ξ,ξ]) and E₀ of linear-in-ξ measure terms: zero, since the only SO(3)-invariant trilinear form on adjoint vectors is the triple product and G is color-diagonal.
- *Second-order lift*: ℓ₂ is an SO(3)-covariant bilinear map, hence a cross product; for a single-color wave it is zero, so H'' is taken along the straight line (sw, sℓ₁).
- *Coarse-only terms*: the only coarse-only term is βS_cl(y) itself. The coarse Haar factor is the reference measure dV of the next step (Γ is defined relative to Haar), so it is not part of Σ.
- *Cutoff terms*: the second pivot root and the large-field region. #92 shows a flipped pivot costs at least 6β and #93 bounds the large-field cost, so in a fixed finite volume they are O(e^(−cβ)) and do not enter the formal coefficient at any order in g. They are not bounded volume-uniformly here.

**Formal versus controlled.** (Proved, fixed finite torus.) The fiber action has a unique nondegenerate minimizer at small field (positive symbol, min eigenvalue 0.117 on 200 random momenta; #84/#98/#151 for certified floors), so Laplace's method gives Γ(y) = βS_cl(y) + Γ₁(y) + O(1/β) uniformly for y in a small ball, with Γ₁ smooth. Hence Σ is a genuine coefficient of the asymptotic expansion **at fixed volume**. (Open.) A volume-uniform O(1/β) remainder for the quadratic kernel. That needs the one-step cluster expansion with insertions, the program of #91/#123/#145–#151, and is not done here.

**Gauge structure (proved).** In this chart the residual coarse gauge acts by Ad on u, ℓ(y) is covariant, and det H, the Haar density and x, D are invariant (checked numerically to 10⁻¹³). So each of the three groupings (loop, Haar, Jacobian) is a gauge-invariant function of y, and Σ(k)d(k) = 0 with d_ν = e^(ik_ν) − 1. The quartic and bubble terms separately are not invariant.

**Chart independence (proved).** Γ(V) = −log ∫ δ(V, blockspin(U)) e^(−βS(U)) dU does not depend on the chart; the chart only parametrizes the fiber. So the loop/Haar/Jacobian split is chart dependent, but Σ is a property of the block map.

## 2. How Σ was evaluated

- *Flat kernels*: rows of S_uu, S_uy, S_yy at the origin block by automatic differentiation of the exact chart action (JAX, float64). S_uu has 33 block offsets, integer multiples of ¼, color-diagonal, matching #80.
- *Vertices*: on a torus of length 16 or 24 along the momentum axis and 5 transversally, take the exact plane wave y = εe^(itb), u = ℓ̂(t)ε e^(itb) (real and imaginary parts), and differentiate the 135 origin rows of S_uu once (H') and twice (H'') along it. Kernels have range one block, so these are the infinite-volume kernels.
- *Loop integral*: per unit volume, ½∫tr G(p)R̂(p) − ½∫tr G(p)K(p−t)G(p−t)K̄(p) on an M⁴ grid. The grid sum is the exact M⁴-torus trace, and it converges like e^(−1.7M) because the fiber is massive (M = 6 → 8 changes the total by 1.3·10⁻³; M = 8 is used, error about 5·10⁻⁵).
- *Haar and Jacobian*: second derivatives of the exact measure along the same waves.

**Independent check (checked numerically).** On a 3⁴ coarse torus (10935 fiber coordinates) at t = 2π/3, ½ log det of the full dense fiber Hessian along the lifted waves, differentiated by Richardson finite differences, gives −6.5430331 per block; the kernel assembly on the same torus gives −6.5430328 (difference 2·10⁻⁷).

## 3. Numbers

Classical part: Q₁₂₂(te₁)/τ = 1 + O(τ) (1.0194 at t = π/8), Ward exact, polarizations 0, 2, 3 equal. Total one-loop Σ/τ (sum of the four pieces; M = 8):

| plane | wave (axis, pol) | t | quartic | bubble | Haar | Jacobian | Σ/τ |
|---|---|---|---|---|---|---|---|
| 01 | (1, 0) | π/12 | 226.25544 | −226.34417 | 0.03984 | 0.01707 | −0.4669 |
| 01 | (1, 0) | π/8 | 226.63740 | −226.83743 | 0.08921 | 0.03823 | −0.4767 |
| 01 | (1, 0), second chart | π/8 | 116.13664 | −121.00333 | 4.75588 | 0.03823 | −0.4767 |
| 02 | (0, 2) | π/8 | 76.59016 | −76.79951 | 0.08879 | 0.03860 | −0.5384 |
| 03 | (3, 0) | π/8 | 226.26153 | −226.47623 | 0.08921 | 0.03823 | −0.5731 |
| 12 | (1, 2) | π/12 | 76.31394 | −76.41361 | 0.03975 | 0.01715 | −0.6275 |
| 12 | (1, 2) | π/8 | 76.53316 | −76.75769 | 0.08879 | 0.03860 | −0.6381 |
| 12 | (2, 1) | π/8 | 130.66393 | −130.88880 | 0.08921 | 0.03823 | −0.6399 |
| 12 | (1, 2), second chart | π/8 | 46.69049 | −51.58169 | 4.75546 | 0.03860 | −0.6381 |
| 12 | (1, 2) | π/4 | 77.69804 | −78.60121 | 0.34064 | 0.15398 | −0.6974 |
| 12 | (1, 2) | 3π/8 | 79.48110 | −81.52897 | 0.70821 | 0.33805 | −0.8113 |
| 13 | (1, 3) | π/8 | 45.47885 | −45.70889 | 0.08879 | 0.03860 | −0.6743 |
| 23 | (3, 2) | π/8 | 76.48674 | −76.72559 | 0.08921 | 0.03823 | −0.7318 |

Haar and Jacobian fall into two classes by comb order (polarization index below or above the momentum axis), e.g. 0.0892128/0.0382341 versus 0.0887905/0.0385961 at t = π/8. The loop terms carry the plane dependence.

**Extrapolation.** Plane 12 (t = π/12, π/8, π/4, 3π/8): polynomial fits in τ of degree 1 to 3 on the two to four smallest momenta give −0.6190 to −0.6200 (a straight line through all four gives −0.613 and is discarded), so κ₁₂ = −0.619 ± 0.001. Plane 01 (t = π/12, π/8): linear extrapolation gives κ₀₁ ≈ −0.459. Both move by about +0.02 from their t = π/8 values. The other four planes were computed at t = π/8 only. Guess: their κ_P are their t = π/8 values plus about 0.02, so κ_P runs from about −0.46 (plane 01) to about −0.71 (plane 23), a spread of 0.25 against an extrapolation error of about 0.01.

**Sign and size.** All κ_P are negative, so β' < β: the coupling grows under blocking, as asymptotic freedom requires. The plane average (about −0.59 extrapolated) is not the universal asymptotic shift −(11/(3π²)) ln 2 ≈ −0.258 per factor-two step. That is no contradiction: the first step from the plain Wilson action carries scheme-dependent finite parts (lattice artefacts of the Wilson action and of this block map), and only the logarithmic part is universal. Guess: on later steps, with the coarse action no longer Wilson, the average moves toward −0.258; not tested here.

## 4. Ward identity and signed-permutation symmetry on the combined kernel

- **Ward (checked numerically).** Σ₁₁(te₁) at t = π/8: quartic +130.23688, bubble −130.23687, Haar 0, Jacobian 0 (exactly, since a longitudinal wave is pure gauge to first order and lifts to u = 0), total 1.2·10⁻⁵ at M = 8 (7.6·10⁻⁴ at M = 6), consistent with zero.
- **Within one plane (checked numerically).** F₁₂ is reached by (axis 1, pol 2) and (axis 2, pol 1). Gauge invariance forces the same order-τ coefficient. They give −0.63813 and −0.63991 at τ = 0.152, a difference of order τ².
- **Across planes (checked numerically).** The six planes give different order-τ coefficients (table). Ordered by the comb: 01 < 02 < 03 < 12 < 13 < 23 in magnitude (0.477, 0.538, 0.573, 0.638, 0.674, 0.732 at t = π/8). The Haar and Jacobian pieces take only two values, according to whether the polarization index is below or above the momentum axis, so the spread comes from the loop terms.
- **Off-diagonal and parity-odd entries.** Along te₁ the transverse polarizations are 0, 2, 3. Polarizations ε = e₂ + e₃ and ε = e₂ + ie₃ give Re Σ₂₃ = −0.0052 (Σ₂₃/τ = −0.034) and |Im Σ₂₃| ≤ 2·10⁻⁵ at t = π/8, the size of the Ward residual. Polarizations e₀ + e₂ and e₀ + ie₂ give both Re Σ₀₂ and Im Σ₀₂ below 10⁻⁶, although the Haar and Jacobian pieces separately have Re parts of about −0.006 and Im parts of about 6·10⁻⁴; the loop terms cancel them. A real Σ₂₃(te₁) is the plane coupling C₁₂,₁₃, which the reflection x₃ → −x₃ forbids, so reflection covariance fails as well as permutation covariance (checked numerically), while C₁₀,₁₂ vanishes. No parity-odd (imaginary, odd in k) term is visible at this precision, so as far as these numbers show the remainder after subtracting the full plane tensor C(0) is O(|k|⁴).
- **Second chart.** With B = 1 on every fiber link (an independent chart, with different Haar, lift and vertex terms), plane 01 gives total −0.0725803 against −0.0725786 centered, and plane 12 gives −0.0971502 against −0.0971495, while the Haar term changes from 0.089 to 4.756 and the quartic and bubble terms change by up to 110. Agreement to 2·10⁻⁶, which is the size of the M = 8 grid error (it differs between charts), checks chart independence and the whole assembly (checked numerically).

**Why (proved for the mechanism, guess for the size).** At linear order the comb map is a uniform straight-path average and intertwines signed permutations (#181 §2), which is why Q₁ is symmetric. The nonlinear block spin transports the 16 paths to the corner along the comb tree, which is ordered (axis 0 first, axis 3 last). At second order in the fluctuations these transports do not drop out, and the one-loop kernel sees the ordering. If the block spin is replaced by one that is equivariant under signed permutations (for example averaged over comb orderings and reflections), the pushforward of the invariant Wilson measure is covariant and #181's single κ exists (proved by change of variables; the pivot elimination for such a map is not worked out).

## 5. What a uniform subtracted-kernel bound would buy, and what is missing

**Single κ: impossible (proved from the numbers above, modulo their floating-point status).** For any real κ, on a plane P with κ_P ≠ κ, (Σ − κW) restricted to that plane is (κ_P − κ)τ + O(τ²) while W² = τ², so no constant ε gives ±(Σ − κW) ≤ εW².

**Plane-tensor subtraction (what would work).** Subtract K₂ = Σ_{P,P'} C_{PP'} F̄_P F_{P'} with C = C(0) the measured 6×6 plane tensor. Then:
- the remainder is O(|k|³) in general, and O(|k|⁴) if the parity-odd part (imaginary off-diagonal, odd in k) vanishes (Section 4 finds none at the 2·10⁻⁵ level along te₁);
- Σ is analytic in a strip (local vertices, exponentially decaying G), so if the remainder is O(|k|⁴) there is a finite C with ±(Σ − K₂) ≤ C W² for all real k, and with Σ/β as the injection this gives #184's hypothesis with ε₁ = C/β, κ replaced by the tensor (checked only on grids; a certified C needs interval arithmetic).

**What that buys toward #64 Eq. (6).** Eq. (6) asks for R(n_j) ≤ K e^(−M n_j) for the bare shear ratio in the continuum limit, at fixed physical separation, and by #64 it would give a mass gap m ≥ M/2. A uniform bound on the one-step subtracted kernel would give, at best, the following: along the weak-coupling part of the flow (β_j large), the quadratic part of the effective action stays comparable to an anisotropic Wilson form with running plane couplings β_{P,j+1} = β_{P,j} + C_{PP,j}, and the irrelevant remainders sum as in #184. That is ultraviolet stability of the Gaussian part. It gives no decay in n: R(n) is controlled by the infrared end of the flow (β of order one), where no expansion in g applies.

**Still missing for Eq. (6).**
1. A volume-uniform O(1/β) remainder for Σ: the non-Gaussian and large-field parts of one step with insertions (#145–#151 give one step at β ≥ 10^44.6 without the kernel).
2. Multi-step bookkeeping with tensor-valued running couplings. #184 tracks neither a changing overall coupling nor anisotropy. Guess: with the comb, plane differences grow by about 0.1–0.2 per step while β falls by about 0.26 per step, so the comb coarse actions become strongly anisotropic before β reaches order one; a symmetrized block map avoids this.
3. The infrared regime (β of order one) and the relative signed normalization of #64. Nothing here reaches it.

## 6. Reproduce

`check_wilson_one_loop_comb_kernel_20261216.py` (numpy, scipy, jax on CPU, float64):
- `quick` (about 2 minutes): chart constraint and gauge covariance, pivot Jacobian, flat kernel (33 offsets, quarter-integers, symbol floor), classical Ward identity and c₀ = 1. Prints PASS.
- `point AX N1 N "[pol]"` (15–25 minutes, about 4 GB): one row of the table, e.g. `point 1 16 1 "[0,0,1,0]"` for the requested 22 entry at t = π/8.
- `dense` (about 20 minutes): the brute-force ½ log det comparison on the 3⁴ torus.

Floating-point verification only. The numbers in Sections 3–4 are not certified bounds.
