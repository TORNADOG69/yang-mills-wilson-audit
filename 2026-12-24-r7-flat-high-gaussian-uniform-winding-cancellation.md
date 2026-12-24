# Flat Bałaban linear high Gaussian: uniform same-row winding cancellation

24 Dec 2026, UV specialist. **PROVED for the centered corridor linear block map on flat backgrounds, with compatible anchored gauge/coarea normalization:** for terminal lattice spatial shape S=(S1,S2,S3), coarse time n, fine-to-coarse ratio m=L^k odd, arbitrary common spatial flat adjoint holonomies and arbitrary temporal holonomies, its high Gaussian normalization satisfies
|2 log Z_hi(n;φ) − log Z_hi(2n;φ')| ≤ C (S1 S2 S3) n exp(−c n)
uniformly in m,S,n and twists (scalar color constants, multiply for SU(2)). Not a full nonlinear Wilson partition comparison, curvature derivative, RG trajectory, or proof of mass gap. It removes the previous fixed-coarse-shape restriction for the FLAT Gaussian vacuum correction by exact cancellation of all potentially massless fine branches. The exponential scale is terminal spacing; no assumption of a physical gap. Primary block map Bałaban, CMP109 (1987), DOI 10.1007/BF01215223, pp253–255 (0.4),(0.8),(0.10)–(0.16), linearized Gaussian p260–268; prior exact linear map and endpoint coarea notes dated 24 Dec. The actual nonlinear multistep matching to one common saddle still requires those notes' explicitly stated hypotheses.

## 1. Exact symbol on a flat adjoint color

Work on the fine covering lattice in flat adjoint frame, scalar color boundary phases θ1,θ2,θ3,φ; complex conjugate colors paired for real SU(2) tangent. This includes projectively flat twists if the printed map is compatibly extended to the twisted chart. Coarse momenta p in [−π,π]^4 use the corresponding quasi-periodic shifts. For m odd, fine aliases q_l=(p+2πl)/m, l_ρ=−(m−1)/2,...,(m−1)/2. Define
f_l=m² λ_f(q_l), λ_f(q)=4 Σ_ρ sin²(qρ/2),
a_{l,ρ}=sin((pρ+2πlρ)/2)/(m sin((pρ+2πlρ)/(2m))),
b_l=Πρ a_{l,ρ}, B_{l,μ}=b_l² a_{l,μ}².
These sine ratios have removable singularities. The centered straight corridor derivative, modulo exact coarse gradients, has multiplier m^(−2) b_l ℓ_{l,μ}, |ℓ|²=m² a_l,μ², in normalized Fourier coordinates. Fine Feynman covariance gives
C_μ(p)=Σ_l B_{l,μ}/f_l.
Coarse physical covariance is P C P on coarse gradients' orthogonal complement, where dμ=e^(ipμ)−1. After transverse determinant and gauge orbit factor, the exact high Gaussian log partition factor, apart from background-independent normalization extensive in number of terminal sites, is
log Z_hi = −Σ_{fine q} log λ_f(q) − (1/2) Σ_{coarse p} log S_m(p),
S_m(p)=Σ_μ Dμ(p) Π_{ν≠μ} C_ν(p), Dμ(p)=4 sin²(pμ/2).
For nonzero fine and coarse momenta these identities follow directly from the earlier coarea/telescoping notes: physical fine Gaussian per color gives det λ_f^-1 (three transverse dimensions and one orbit Jacobian), coarse effective quotient measure gives sqrt(S_m), since det_{d⊥} PCP=det C (d*C^-1 d)/(d*d), and the coarse orbit λ_c^1/2 cancels the denominator. Sequential linear Gaussian factorization uses one internal anchored gauge and compatible orbit measure: normalized gauge insertion for internal sites plus coarse gauge gives triangular gauge-coordinate map with diagonal ±I by covariance. All remaining factors from Gaussian powers or fixed Haar metric are extensive per terminal site and cancel n versus 2n. This is the *high constrained fibre* normalization, not the coarse effective action integral.

## 2. A removable singularity with uniform analytic control

Write f=f_0, Bμ=B_{0,μ}, b=b_0, Eμ=Σ_{l≠0} B_{l,μ}/f_l, so Cμ=Bμ/f+Eμ. The CRUCIAL exact cancellation is
Σ_μ Dμ Π_{ν≠μ} Bν = f b^8.
Indeed Dμ/a_{0,μ}²=4m² sin²(pμ/(2m)), so Σ Dμ/Bμ=f/b²; Π all Bμ=b^10. The polynomial identity extends through vanishing sine factors without division. Hence
f² S_m = b^8 + Σ_μ Dμ [ Σ_{ν≠μ} Eν Π_{ρ≠μ,ν} Bρ
 + f Σ_{ν≠μ} Bν Π_{ρ≠μ,ν} Eρ + f² Π_{ν≠μ} Eν ].
Every term is nonnegative for real p, and b≥(2/π)^4 on the real cube. The lower bound b^8≥(2/π)^32 is independent of m.

For fixed real coarse spatial p_s in [−π,π]^3, all the displayed functions on the right are analytic and bounded on the uniform complex time strip Re p_t∈[−π,π], |Im p_t|≤σ0 for a sufficiently small fixed σ0. To see this for E, if l≠0 then |Re(p+2πl)|≥π. Since all Re q_l in [−π,π], the sine inequality and cosh estimate give
Re f_l≥c |Re(p+2πl)|²−C σ0²≥c' (1+|l|)².
The constants are independent of m, since Im q_t=Im p_t/m. Each sine ratio a_{l,ρ} has bound C/(1+|lρ|) (for lρ=0 use the centered average of exponentials with total weight 1, valid complex). Thus each summand is bounded by C Πρ(1+|lρ|)^−2 (1+|lμ|)^−2/(1+|l|)², a summable four-dimensional majorant. The low functions f,D,B,b are uniformly bounded by the same elementary sine estimates. This proves analytic boundedness without estimates on a determinant of dimension m^4.

Let spatial fine low-alias dispersion ω=2 asinh(sqrt(Σ_{i=1}^3 4sin²(p_i/(2m)))/2), and define the periodic time polynomial
u(p_t)=2(cosh(mω)−cos p_t).
Then
u/f = Π_{±} [sinh(m(ω±i p_t/m)/2)/(m sinh((ω±i p_t/m)/2))].
Each bracket is an entire finite normalized sum of exponentials because m is integer, and bounded uniformly on the time strip since mω≤C and |Im p_t|≤σ0. On the real circle u/f is bounded below uniformly: u and f are each comparable to (mω)²+p_t² (limits at joint zero). Consequently
G_m(p_s,p_t)=u(p_t)² S_m(p)
=(u/f)² f² S_m(p)
is analytic and uniformly bounded on a time strip, with a uniform positive real lower bound. Relabeling l_t proves periodicity under p_t→p_t+2π of the original S_m; u is periodic, so the analytic continuations from adjacent strips agree, including the cube seams. By Cauchy, |G'_m| is bounded uniformly on a narrower strip, so choosing a still narrower δ>0 gives Re G_m≥c0>0 there. Principal log is periodic analytic with uniform bound; its Fourier coefficients obey |hat(log G)(j)|≤C exp(−δ|j|) by contour shift. This also handles p_s→0: the apparent massless singularity has canceled exactly, and G_m(0,0)=1 because f²S→1, u/f→1.

## 3. Exact low spatial branch cancellation in same-row shape ratio

For fixed fine spatial q_s with dispersion ω_s, product of temporal eigenvalues on a ring of length t and phase φ is
Π_{j=0}^{t−1} [2 cosh ω_s−2 cos((2πj+φ)/t)] = 2(cosh(tω_s)−cos φ).
This follows by factoring each term using the t roots of unity, equivalently = exp(tω_s)|1−exp(−tω_s+iφ)|².

For each coarse spatial p_s, choose l_s=0 fine low spatial alias. The coarse temporal factor u(p_t) has product over n temporal momenta exactly 2(cosh(n mω)−cos φ), equal to the full fine temporal product for that low spatial alias at t=m n. In the high determinant log formula write −(1/2)log S = log u −(1/2)log G. The *entire* low spatial fine branch cancels against Σ_time log u, not merely its leading divergent part. The formula becomes, writing V_s=Π_i S_i,
log Z_hi(n;φ) = c_m n V_s
 − m n Σ_{p_s}Σ_{l_s≠0} ω_{l_s}
 − Σ_{p_s}Σ_{l_s≠0} log |1−exp(−m n ω_{l_s}+iφ)|²
 − (1/2) Σ_{p_s} Σ_{j=0}^{n−1} log G_m(p_s,(2πj+φ)/n).
Here c_m is a possible normalization per terminal site. All terms are finite even for zero phases by §2. For l_s≠0, mω_{l_s}≥c(1+|l_s|) uniformly, using lattice dispersion sine bounds. Therefore per coarse spatial site the absolute thermal-log sum is ≤C Σ_{l_s≠0} exp[−c n(1+|l_s|)]≤C' exp(−c'n) (n≥1). For G, the exact discrete Fourier summation gives n hat(log G)(0)+n Σ_{r≠0} hat(log G)(r n) exp(i r φ); the latter magnitude ≤C n exp(−δ n), uniformly in m,p_s,φ. All terms left after these exponential remainders are n times functions of m and the common spatial momenta, independent of temporal phase. They cancel in 2 log Z_hi(n;φ)−log Z_hi(2n;φ') with the same spatial grid and phases. Hence the claimed bound C V_s n exp(−c n). No relation between φ and φ' required; repeated backgrounds φ'=2φ modulo 2π are included. The bound is uniform on all phases, including approaching central holonomies; any m and coarse sizes are allowed. This shows the FLAT high normalizer's finite-period error is a terminal-scale winding effect, regardless of the bare fine number of variables.

## 4. Exact continuity of the anchored harmonic fibre

The generic nonharmonic determinant derivation divides full fine and coarse orbit factors. To justify cancellation at harmonic momenta directly, the actual high fibre uses only internal gauge transformations fixed at every terminal anchor, whose infinitesimal map D_i is injective at every flat background (a gauge parameter covariantly constant on a connected graph and zero at one anchor is zero). The linear coarse Q is surjective: the low-alias straight corridor multiplier is invertible componentwise, and any coarse gradient discrepancy can be corrected by a fine gauge gradient with prescribed anchor values. At harmonic p=0 the constant fine mode maps to constant coarse by m^-1 in normalized bases, nonzero. The constrained flat pure Maxwell Hessian has kernel only internal gauge: zero curl fields are harmonic plus exact gradients by Fourier; Q fixes harmonic values, then Qdφ=0 requires covariantly constant anchor φ, removable by an extension of the flat global covariantly constant value. Thus the high Gaussian gauge-fixed fibre has positive reduced Hessian, invertible coarea on smooth constant-rank constraints, and continuous normalization in flat scalar boundary phases at each finite m. Complex conjugate colors can be continued simultaneously; the scalar periodic reference follows by taking their square root. There is no singular stabilizer of the INTERNAL gauge group. This gives a direct derivation of the removable harmonic singularity with the same normalization as generic phases, without dropping a mode or imposing arbitrary rank. Equivalently the earlier harmonic delta m^4 and fine/coarse full gauge orbit metric m^-2 give net m² per harmonic scalar, exactly the missing normalization in the canceled low branch. This does not assert smoothness of a full compact coarse toron integral across stabilizer strata.

## 5. Scope and use in R7/B1

The new uniform estimate strengthens the prior fixed-terminal-shape reference limit: the flat cumulative high Gaussian vacuum shape factor can be made exponentially small by taking dimensionless coarse n large, at fixed spatial coarse V_s or controlled aspects, without a cutoff-dependent determinant error. It includes the actual periodic untwisted color at identity, and (if the scheme is extended) flat spatial rank2 projective twist. If a denominator comparison matches the actual curved regular fibres to this reference with relative pressure error uniform in cutoff, this determinant part needs no separate global vacuum dominance. But the equality of actual nonlinear Bałaban shell factors to this linear endpoint normalization is conditional on common stationary saddle/gauge/coarea and chart compatibility; at nonflat backgrounds Hessian/current, block derivative, ghost and potential curvature terms are not represented by these scalar symbols. Interacting vacuum E and R histories, normalized bad mass, and coarse source/terminal dynamics remain entirely open. In particular this does not defeat the fixed-shape weak-coupling d divergence from compact torons, which is in the *coarse* integral, not this high constrained fibre. Need independent audit of the new periodic strip/boundary and anchored phase continuity arguments. No external writes.

## Checkpoint review, 10:31 UTC
Algebra and scope review: reference flat Gaussian conditional result only. Actual normalization, compatible all-scale gauge/coarea convention and full independent primary-source verification remain open.

