# R7 local vacuum Gram and volume-free relative periodic-image tail in time-local cap networks

23 December 2026. Extends prior finite active block B K0 B vacuum Gram to arbitrary transverse cap count, and replaces global thermal trace via local window DLR comparison under audited weighted cap influence. Restricted actual positive time-local smooth/branched cap network, optional small within-slice log factors satisfying incidence budget. β compact positive bounded (e.g. ≤2.5), fixed local cap factor geometry and finite source support/representation degree, not actual 4D cutoff weak-coupling flow. No assertion for dense temporal long hyperedges crossing window.

## 1. Local source vacuum Gram with arbitrary spectator caps

At each time slice let x=(x_S,x_U) cap holonomy class states, S fixed finite source support, U all other caps arbitrary count. Vertical transfer K=K_S⊗K_U product of positive actual annular stochastic character kernels Q_A (one independent corresponding-cap factor per time step). K positive semidefinite trace class at any fixed finite width; K_U kernel NONNEGATIVE pointwise, Markov. Spatial within-slice interactions positive factor product B² (smooth/branched private blocks, or within-slice effective log factors). Time-homogeneous transfer T_raw=B K B, positive compact, strictly positive kernel, Perron λ0 simple ψ>0 normalized Haar L²; ψ even under reflection R if layer factors invariant. Set T=T_raw/λ0.

Assume uniform bounds only for local changes of x_S at FIXED x_U:
 B(x_S,x_U)/B(x'_S,x_U)≤C_B
and K_S(x_S,y_S)/K_S(x'_S,y_S)≤C_K for all x_S,x'_S,y_S. These follow from bounded total log oscillation of within-slice factors touching S (weighted local incidence budget; B half factor) and fixed |S| vertical annuli with area≥4 and β bounded ≤2.5. No lower bound on B globally or upper bound on total spectator potential. K_S finite product positive kernel. Ratios symmetric by swapping x,x'.

Ground-state equation
 ψ(x_S,x_U)=λ0^-1 B(x_S,x_U)∫K_S(x_S,y_S)K_U(x_U,y_U) B(y)ψ(y)dy.
Positive integrand, same K_U for both x_S choices, gives pointwise
 ψ(x_S,x_U)/ψ(x'_S,x_U)≤C_ψ=C_B C_K
uniform all U count. Let b(x)=B(x)ψ(x), ratio C_b=C_B C_ψ; ̅b(x_U)=∫_S b(x_S,x_U)dHaar. Hence C_b^-1 ̅b≤b≤C_b ̅b pointwise. Likewise conditional probability density ψ² of S at fixed U lies between C_ψ^-2 and C_ψ² relative Haar probability. For source multiplication f=f(x_S) real, therefore
 C_ψ^-2 ||f||²_Haar,S ≤||fψ||²≤C_ψ²||f||²_Haar,S.
No global volume prefactor.

Let f in finite tensor character subspace H_D^S (n_e≤D each), including arbitrary coefficients/products on S. K_S≥k_D P_D as positive operators, P_D projection H_D, k_D=minimum vertical eigenvalue on this subspace >0 uniform β≥β_min, active areas bounded, |S|,D fixed. Since K_U≥0,
 <bf,K bf> ≥ k_D <bf,(P_D⊗K_U)bf>.
Choose orthonormal basis H_D with first vector f/||f|| (f nonzero). Retain that component (others nonnegative K_U quadratic forms):
 g(x_U)=∫_S b f²/||f|| ≥C_b^-1 ̅b(x_U)||f|| (pointwise positive).
Then <bf,(P_D⊗K_U)bf>≥<g,K_U g>≥C_b^-2||f||²<̅b,K_U̅b>, since K_U kernel nonnegative. On other hand exact λ0=<ψ,T_rawψ>=<b,Kb>≤C_b²<̅b,K_U̅b> by b upper, nonnegative K, and K_S Markov normalized ∫K_S=1. These two inequalities cancel λ0, giving
 <fψ,T fψ>≥k_D C_b^-4 ||f||²_Haar,S,
 **<fψ,T fψ>/||fψ||² ≥ c:=k_D C_b^-4 C_ψ^-2 >0.**
This is source-uniform vacuum Gram lower independent arbitrary cap count and outside interactions, under local ratio budget only. Does not require spectral factorization of interacting T or local projection of ψ itself; K_out positivity and product kinetic crucial. Source is single-slice multiplication fixed finite support, not general slab insertion (vacuum-null counterexample). A conditional expectation of an interior raw source may not be finite spin. No claim actual P_q maps to such f.

If f R-odd, v=fψ odd and centered, and if source vacuum spectral threshold m (physical) or equivalently measure λ≤q0<1, then by spectral Jensen for integer readout n≥1,
 <v,T^n v>≥ c^n ||v||².
Filtered vacuum F∞(n)=<v,T^{n-bstep}(1−T^{bstep})² v>≥(1−q0^{bstep})² c^n C_ψ^-2||f||²_Haar,S (n≥bstep). Exact source normalization, no raw operator-norm prefactor. For finite cap transfer physical m=−log q0/a; next gives source spectral threshold from infinite-time mixing in this restricted network.

## 2. Uniform relative periodic correction from local DLR window (no global trace pressure)

Assume time-local actual positive cap network: vertical K factors only adjacent time slices, within-slice B factors (possibly long spatial hyperedges with bounded log incidence), and audited weighted influence path sum uniform under arbitrary pins on allowed finite volumes/windows, exponent in temporal layer separation. This temporal exponent follows area-tilted path theorem if each layer step requires crossing at least one vertical smooth annulus factor (area≥4) or corresponding tilted local factor: charge e^{σ} per vertical step, e.g. σ≤.004 compatible with exp(.001 A); within-slice moves no time increment. Alternatively assume geometric distance ≥constant layer distance. Do NOT assume arbitrary temporal long factors obey such local DLR; crossing hyperedges discussed below. Spatial cap count arbitrary, source support S fixed number of caps, finite-spin f degree fixed.

At fixed finite spatial width, even positive transfer ground state induces stationary infinite-time Markov chain with transition
 P(x,dy)=T_raw(x,y) ψ(y)/(λ0 ψ(x)) dy
and invariant ψ². Joint path density on [l,r] is λ0^{-(r-l)} ψ(x_l)ψ(x_r)∏_{j=l}^{r-1}T_raw(x_j,x_{j+1}). Condition on the two endpoint slices: ψ prefactors cancel, interior conditional law ∝same product of transfer kernels. Ordinary periodic cap law on P steps has density ∏ around loop T_raw; for a strict window condition on its endpoint slices and integrate outside: outside factor depends only endpoints, cancels from interior conditional. Thus periodic and infinite-time laws have EXACT SAME conditional interior Gibbs measure for any common boundary assignments (time-local transfer, no full trace comparison).

Place both filtered source differences inside window with endpoint slices at temporal distance ≥g layer steps from every sampled source cap site (four time placements for t and shifts b; include source slab support if applicable). Pair source product G bounded by 4||f||∞², support size ≤4|S|. Reflection/time-even f (or choose reflected counterpart) and R-odd implies centered expectations under periodic and infinite law. Hence normalized F_P(t), F∞(t) are exactly expectations of same product G, no partition factor. For each boundary pin choice, conditional law of finite source support differs from another pin choice by TV at most sum of influences from all changed boundary caps to all source sites, telescoping pins while coupling targets with previous histories fixed. Uniform pin influence given prior factor-deletion theorem. If symmetric universal weighted path majorant W(v,w)=W(w,v) from factor paths (weights symmetric per factor, reverse path), row bound sup_s Σ_b e^{σd(s,b)} W≤C gives sum≤C |supp G| e^{-σg}. If only directed weighted row bound available, individual I(b,s)≤C e^{-σ d(b,s)}, and actual cap geometry at bounded site density in 4D gives polynomial ball count C'(r+1)^4 independent torus width; summing boundary sites with d≥g yields C'' |supp G| e^{-σ g/2}. For general abstract cap graph use symmetric majorant or explicitly require such layer/ball count; no unjustified column bound. Let σ'>0 denote either exponent. Integrate endpoint assignments under each measure, obtaining
 **|F_P(t)−F∞(t)|≤C |S| ||f||∞² e^{-σ' g}**
uniform global cap count, period, all boundary marginals. Exact spectator elimination by local DLR comparison, not trace ratio or vacuum dominance. Source finite-spin sup bound ||f||∞²≤D_{S,D}||f||²_Haar,S (character basis evaluation norm). Combine §1 vacuum Gram:
 |F_P−F∞|/F∞ ≤ C_{S,D} e^{-σ'g} c^{-n}/(1−q0^{bstep})².
Choose physical units n≈t/a, bstep≈b/a; g≥(n |log c| + log C' + desired error scale)/σ', e.g. long blank period enough to place both window boundaries with physical guard a g > t |log c|/σ' + fixed margin. Must include b shift and source support when placing window: farthest sampled time differs by bstep, so long blank interval after all four supports at least 2g+O(1). Then relative tail vanishes as a→0 at bounded β, fixed source support/degree and local cap geometry, independent transverse width. At fixed a, grows smaller as remote boundary moves at fixed t. This is restricted coarse cap network scaling, NOT actual weak-coupling Wilson continuum. Extensive source support requires separate frame/covariance Schur extension; no uniform |S| exponential control from local ratio alone.

## 3. Source vacuum spectral threshold directly from infinite-time local mixing in this network

For local centered f R-odd, infinite-time covariance at integer n
 B∞(n)=<fψ,T^n fψ>≥0.
Use same audited weighted influence under arbitrary pins on finite long windows, transfer DLR and limiting endpoint integration (fixed finite spatial width, infinite time via stationary ground chain), gives
 |B∞(n)|≤C |S| ||f||∞² e^{-σ' n}
(or source block squared size factor harmless fixed S), uniformly transverse cap count. This is absolute covariance, but for each finite width and fixed f, positive spectral measure B∞(n)=∫ λ^n dμ_f with 0≤λ≤1. Any weight on λ>e^{-σ'} would contradict bound as n→∞. Thus selected vacuum source spectral support λ≤e^{-σ'} exactly, i.e. physical source mass threshold ≥σ'/a. No global odd spectrum gap needed for this particular finite-support source in restricted network. Set q0=e^{-σ'} in §1 filter lower. Combine relative periodic correction §2 and vacuum ratio F∞(n+bstep)/F∞(n)≤q0^{bstep} to get actual finite-period filtered ratio<q<1 for compatible sufficiently long windows at bounded β, with fixed source support, arbitrary transverse count. This is genuine normalized source-relative result in time-local cap network, not merely normalized two-point covariance. Because target source P_q on actual 4D Wilson not identified with finite cap multiplication and β(a) unbounded, no continuum conclusion.

## 4. Limits and next task

Time-local smooth/branched same-slice factors and within-slice small log interactions satisfy conditional ratio budget and DLR window; long temporal dense log hyperedges in hybrid can connect interior directly to outside, killing exact boundary conditional equality. Can potentially truncate those factor tails and use uniform weighted local influence, but must compare source-relative leakage, not absolute alone; annular bypass earlier shows failure without source norm lower or complete geometry. Here local vacuum Gram gives a lower for simple multiplication f, so absolute local comparison could suffice if temporal truncation influence decays with guard, but transfer positivity of truncated log model and uniform path exponent need proof. Extensive overlapping local source sums also need vacuum Gram frame beyond fixed S, as a global B/ψ ratio over union S would grow with count. No full Wilson, no actual selected continuum mass gap.
