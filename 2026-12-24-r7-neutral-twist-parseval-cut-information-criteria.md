# Actual neutral twist cancellation and cut-information certificate (proved conditional)
2026-12-24. Extends same-row neutral corrected purity criterion. Still no physical Wilson estimate; both new positive targets remain OPEN. All quantities at the actual β_{N,p}, same spatial cube P/a, auxiliary physical time t=t0=2a ceil(P/(4a)), so P/2≤t<P/2+2a. Exact transfer/center seam identity Z_g(t)=Tr(U_g T^{t/a}) for temporal-electric twists G=(Z₂)^3 required; no magnetic twists or rotation between axes.

## 1. Parseval cancellation removes intersector mixing using twists at only ONE time
Let k=|G|=8, Z(t)=Z_e(t)>0, r_g(t)=Z_g(t)/Z(t), Fourier sector traces z_χ(t)=k^-1 Σ_g χ(g)Z_g(t)≥0. Then normalized sector weights wχ=zχ/Z, w0≥1/k from positivity of twisted partitions and inclusion of identity. Sector purities ℘χ=zχ(2t)/zχ(t)^2 (omit zero sectors). Parseval and trace additivity give exact nonnegative defect
 Δ_sec(t)=k^-1Σ_g r_g(t)^2−Z(2t)/Z(t)^2
         =Σχ wχ(t)^2[1−℘χ(t)]≥0.
Thus for neutral d^0(t)=−log ℘_0(t),
 1−e^-d^0(t)≤Δ_sec(t)/w0(t)^2≤64 Δ_sec(t).
If Δ_sec≤c e^-ηP on eventual actual rows, then for late P d^0≤128c e^-ηP (−log(1−x)≤2x for x≤1/2). Apply same-row criterion for NG+NT and real-character rigidity/accepted arity4. This is a sufficient positive cancellation estimate using eight twist ratios at t and *only an untwisted partition ratio at 2t*, no twisted doubled-time ratios, no explicit charged-vacuum weights at 2t. All extraneous intersector low-state pair contributions cancel algebraically. Equivalent constrained two-copy expression:
 k^-1Σ_g Z_g(t)^2=Tr[(T^{t/a}⊗T^{t/a}) Π_equal_char], Π_equal_char=k^-1Σ_g U_g⊗U_g.
Tr(T^{2t/a}) is the corresponding diagonal-eigenstate sum. Their difference counts only distinct eigenvectors within same character (twice the unequal-pair wedge sum); it is not an arbitrary signed partition difference. No assertion yet of a Wilson diagram bound on this two-copy defect.

## 2. Positive actual projected two-cut information criterion (no tiny log difference subtraction)
Let K(x,z) denote integral kernel of Q0 T^{t/(2a)} on gauge-invariant cut configuration space with physical Haar measure, Q0=k^-1Σ_g U_g. K is symmetric PSD as operator and pointwise nonnegative (average of positive kernels), exact projection commuting transfer. Half-time integer ensured by choice of t; fractional Markov powers not used. If quotient Haar representation is used, K already averaged over gauge transformations. Define
 Z0(t)=Tr K²=∫ K(x,z)^2 dx dz,
 μ(x)=K²(x,x)/Z0(t),
 J(x,z)=K(x,z)^2/Z0(t),  ρχ? (notation below: ρ_x) = J(x,z)/μ(x).
By symmetry both marginals of J are μ. This is the positive two-cut law of two half cylinders, each with independent average over temporal center seams, and total projected partition equals exactly Z0(t) by projector idempotence; no artificial source or vacuum Ω. Density ρ_x(z)=K(x,z)^2/K²(x,x), defined where μ>0.
The normalized vectors v_x(z)=sqrt(ρ_x(z))=K(x,z)/sqrt(K²(x,x)) are unit. Then
 Tr K⁴/(Tr K²)^2 = ∫ μ(dx)μ(dy) <v_x,v_y>² = ℘_0(t).
Hence
 1−℘_0(t) = E_{μ×μ}[1−Aff(ρ_x,ρ_y)^2]
 ≤ E_{μ×μ}||v_x−v_y||²
 = 2 E_μ||v_x−E v||²
 ≤ 2 E_μ||v_x−sqrt(μ)||²
 ≤ 2 E_μ KL(ρ_x || μ)
 = 2 I_J(X;Z).
Proof: affinity is nonnegative ≤1; squared Hellinger with no half factor is 2(1−Aff), dominates 1−Aff². Variance minimized by mean vector. For probabilities KL≥−2log Aff≥2(1−Aff), including zero affinity/infinite KL. Therefore exp-small mutual information of actual projected antipodal cuts directly ensures d^0 exp-small (d^0≤4 I for late rows). This avoids cancellation-sensitive partition estimates and never assumes vacuum dominance, though the required estimate itself is dynamical and gap-strength in practice.

## 3. Physical-block conditional route
Partition the near cut coordinates into disjoint spatial blocks of fixed physical diameter (e.g. unit cube with deterministic boundary assignment; number O(P³), independent of a). Raw coordinates can be used even though kernels invariant under gauge and center; chain rule is measure-theoretic and does not require quotient coordinates. Exact I_J(X;Z)=Σ_B E[I(X_B;Z|X_<B)] with usual conditional distributions under the *same projected two-cut law*. A sufficient actual Wilson route is averaged conditional relative entropy ≤C exp(−κP) per physical block uniformly over accepted fine meshes, giving total ≤CP³ exp(−κP) and any η<κ. Requires physical-block—not each link—control to avoid divergent a^-3 count. No claim that existing conditional microscopic estimates give this physical separation mixing. This is an alternate concrete target, not assumed global Poincaré or an inferred source transport theorem.

Scope: no requirement of suppression of magnetic twists, no charged-vacuum dominance; near-degenerate electric sectors cancel in Parseval defect, or are projected directly in J. The exact row quantifier is sufficiently late extracted P and then fine mesh threshold depending on P, sufficient #210. t0>P/2 by <2a is harmless because high-energy thermal suppression uses P−t0>P/2−2a. None of the actual exp-small estimates is presently proved for the registered Wilson row. No continuum claim.

## 4. Quantitative subgroup certificate, quadratic seam error
Actual seam ratios obey 0≤r_g≤1 (positive twist partition and unitary character trace with positive transfer). Let H≤G be any subgroup, h=|H| and r=k/h. If r_g(t)≤ε_P for every g outside H, and ordinary unprojected purity p(t)=Z(2t)/Z(t)^2≥h/k−δ_P, then
 Δ_sec ≤ [h+(k−h)ε_P²]/k − (h/k−δ_P)=δ_P+(k−h)ε_P²/k.
Hence for k=8 and late periods d^0≤128[δ_P+(8−h)ε_P²/8]. No estimates of r_g inside H beyond ≤1, no doubled-time twisted partition. Exponentially small δ and ε suffice; seam ratio errors outside H enter quadratically. Full purity only needs rank-r threshold 1/r−δ (ordinary defect d as large as log r + O(δ)), not 0.978. This captures possible near-vacuum multiplicity over the annihilator of H; if full temporal twist ratios ≈1 so H=G, it reduces to ordinary near-purity and yields no relaxation advantage. It is an explicit conditional direct cancellation estimate on actual same-row Wilson data; verifying that row-wise δ,ε have required rates remains open.

Refined constant: p≤k^-1Σ r_g²≤k^-1Σ r_g=w0, so 1−℘_0≤Δ_sec/p² as well. Under subgroup certificate one may use denominator (h/k−δ_P)² rather than coarse 1/k² when positive.

Independent audit PASS conditional exact real-character Fourier, positive neutral projected two-cut kernel, Hellinger/KL and information chain, subgroup quadratic seam contribution, same-row even t0 and ordered limits. No actual exp-small MI/Parseval or neutral purity bound, no across-row coupling equality or projected all-axis bootstrap. No continuum result.

