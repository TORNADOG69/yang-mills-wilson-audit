# Fixed beta=1 4³ spatial Gibbs: leading four-edge weighted covariance Gram below .0082

23 December 2026. Actual three-dimensional spatial Wilson Gibbs law μ on 4³, used inside four-dimensional transfer. Conditional on the stated arithmetic/implementation hypotheses of Francescato's 3D Hexagon v2 certificate and archived data (not independently re-run here). This controls the entire leading electric degree 4 block of the covariance Gram; no cross/tail bound or purity seed yet.

Primary sources: https://hexagonmath.org/pdf/2612.00919v2, §6.1–6.3, §7.4; archived https://github.com/altair-veyr/su2-3d-lattice-gap/blob/main/full-band-corrected/out/chain_b1.00.json, chain_b1.10.json, fourbyfour_b1.00_K6_E12.json and code/chain.py in same directory. Read exact logged numbers from JSON and round conservatively below.

## 1. Actual short thermal traces on 4×4 slice in 3D theory

Normalize each plaquette by c0(β)=2I1(β)/β (discard e^−β constants). Let R=T_2D/λ0 on 4×4 spatial slice in the three-dimensional theory, all center sectors, positive with ground eigenvalue1. Let h_j=Tr R^j−1. Archive at β=1 gives P442≤1.025566 (center-averaged), short-axis imbalance ρ_short≤0.000004554, long-axis odd trace O422≤0.014034, λ0≥1.01247323. In 442 with time short2, neutral magnetic-zero block Y0=P442(1+ρ_short). For each of the two long-axis electric odd traces, read twist along that long axis (charge) with time transverse in 422 then double the transverse side2 to4. Positive charged transfer, fixed remaining slice, gives odd trace in 442 ≤O422² by sum eigenvalues squares ≤square of sum. Union of both charges bounds nonneutral contribution by 2O422². Hence ordinary normalized
 Z442≤1.025566(1+.000004554)+2(.014034)^2<1.025965.
Using the actual RHS or the safe 1.025965 gives h2<.000842. In particular spectral r=max excited eigenvalue <.03, h3≤h2^(3/2)<.0000245, h4≤h2²<.000000710, and λ0≤sqrt(Z442)<1.012900. This leverages genuine archived positive trace data, not inference of h2 from h4. The archived certificate is conditional on its stated (I1)–(I3), (N1) assumptions, including implementation correctness. Verify orientation of O422 as in chain.py and Hexagon §6.1 before use.

## 2. A sharper normalized plaquette mean and PSD centered temporal insertion

At isotropic β=1, let temporal-axis change of β raise both temporal plaquette planes simultaneously, keeping spatial plane fixed and c0 normalization per plaquette. For any orientation separately, normalized partition monotone in its β: choose one direction of that plane as time, use central kinetic coefficients r_n increasing in β and positive transfer order. The entire isotropic partition at 1.1 therefore bounds the anisotropic temporal-only change.

Let D(β_t) be normalized kinetic product on 4×4 gauge spin networks. For doubled-spin n≥1, ℓ_n'=d log r_n/dβ=n/β + I_{n+2}/I_{n+1}−r1. For u∈[1,1.1], ℓ_n'(u)≥n/1.1−.275≥.77 n for n≥2, since r1≤u/4. For n=1 use Riccati A'=1−3A/u−A² and upper A≤u/(1+sqrt(u²+9)) (proved in previous posterior note). Then ℓ_1'≥(sqrt(u²+9)−2)/u−A≥(sqrt10−2)/1.1−.275>.77. Also ℓ_n'(1)≤n, since adjacent Bessel ratios decrease in n (or direct ratio property, standard Turán; at n=0 derivative zero). Thus D'(u)≥.77 D'(1) in the common diagonal basis using D(u)≥D(1). In particular D'(1)≤(D(1.1)−D(1))/.077. Under spatial multiplier sandwich, same positive order. Derivative of Tr T^4 bounded by trace convexity along positive perturbation: for A,H PSD, Tr(A+H)^4−Tr A^4≥4Tr(A^3H) (Schatten norm convexity, or expand trace fourth power positive words). Hence derivative of normalized Z in temporal direction ≤[Znorm isotropic1.1−Znorm isotropic1]/.077.

At β=1.1 archive P442<1.043827, ρ_short<.000019521, R2_cube<.000000478 (ordinary/center projected minus1). Positive two-sector projection doubling gives P444≤P442²(1+ρ_short²), so Znorm444(1.1)<1.089576. At β=1 archive Znorm444≥λ0^4>1.05083. There are 128 temporal plaquettes. Isotropy gives
 δ := μ(χ_1(U_p))−2r1(1)
 = (2/128) ∂_{β_t} log Znorm|_1
 ≤2(1.089576−1.05083)/(.077·128·1.05083)<.0075.
Also δ≥0 by kinetic monotonicity. This avoids a raw isotropic secant with ordinary thermal background.

For any temporal plaquette p in the 3D theory, centered observable G'=χ_1(U_p)−2r1 gives one-step insertion B=2 M_spatial^1/2(∂_{β_e} K_G)M_spatial^1/2/λ0. Here β_e changes the one local temporal convolution factor and its c0 normalization; each r_n'≥0, so B≥0 in physical gauge Hilbert space. Differentiation of positive kernel gives absolute kernel bound |B(X,Y)|≤(2+2r1)R(X,Y), including gauge average. Therefore ||B||≤2.5. At period4,
 δ=Tr(R^3 B)/(1+h4), so B00=⟨ψ,Bψ⟩≤(1+h4)δ, ψ normalized vacuum.

## 3. Same-plane vacuum reference is close to exact 2D Wilson

Let M be normalized 2D spatial plaquette weight and z_s=∫M. In 2D torus 4×4, exact character partition z_s=Σ_{n≥0}r_n^{16}≥1. Reference state u=√M/√z_s. The Rayleigh quotient for 3D transfer satisfies
 ⟨u,T u⟩ = z_s Σ_a λ_a^kin |μ_2D φ_a|²
 ≥ 1 +16 r1^4 (2r1)^2 >1.0122888,
because normalized Haar spin network φ_a=χ_1(U_p) for each elementary plaquette, and μ_2D χ_1≥2r1 by nonnegative derivative of Σ r_n^{16} with common β. Bessel series gives .24019<r1<.2402, r2<.0393. Spectral bound r<.03 yields 1−|⟨ψ,u⟩|² ≤(λ0−Rayleigh)/[(1−r)λ0] <.00063 using λ0<1.012900 and λ0≥1.01247323. Thus configuration law |ψ|² has TV≤sqrt(.00063)<.026 relative to μ_2D, by pure-state Hellinger/CS. Finite 3D periodic one-slice marginal is convex mixture of vacuum density and other eigenstate densities, TV≤h4. Combined TV to μ_2D <.026001.

Exact 2D joint class functions on m plaquettes have character formula
 μ_2D ∏f_p = [Σ_n r_n^{16−m} ∏ a_{p,n}]/[Σ_n r_n^{16}], 
 a_{p,n}=d_n^-1 ∫κ_β f_p χ_n dHaar,
by 2D Haar contractions for each link, all plaquette labels equal. For m≤2 and f=χ1 or χ1², ||f||∞≤4, |a_{p,n}|≤||f||∞. Since r_n≤(.25)^n, all n≥1 terms are <constant·(.25)^{14}; same-plane pair covariance of distinct plaquettes under μ_2D ≤10^−7 in absolute value. One-plaquette mean c lies in [.480,.482], reference variance <.888 (Haar tilted Var=1+3r2−(2r1)^2<.8876, negligible correction). The two-dimensional winding loop H along one axis has zero mean by center symmetry and μ_2D χ1(H)^2≤1+10^−8: exact 1D character transfer eigenvalues r_n^4 across transverse rows, probability weights ∝r_n^{16}, multiplication χ1 χn=χ_{n+1}+χ_{n−1} except n=0. Thus second moment in n=0 is1, each n≥1 is at most2.

TV comparison bounds actual 3D vacuum Var χ_p≤.888+(.482+2)^2·.026<1.051; thermal correction with total TV yields finite-period variance <1.052. For winding loops variance≤1+10^−8+4·.026001<1.105. For two distinct plaquettes in same plane take f_c=f−c,g_c=g−c, c reference mean in [.480,.482]. Product range length ≤(2+.482)^2+(2+.482)(2−.480)<9.94. Difference in product expectations ≤9.94·.026001, mean shifts ≤4·.026001 each. Thus |Cov_μ(f,g)|≤10^−7+9.94·.026001+(4·.026001)^2<.270.

## 4. Separated spatial insertions and perpendicular contact

Two width-zero slice observables F,G at distinct levels in some transfer direction: vacuum-center them, ||F0||,||G0||≤4, vacuum variances ≤1.105 for the relevant elementary loops. Blank lengths t,s≥1, t+s=4. Spectral expansion of Tr(R^s F0 R^t G0): two mixed terms bounded by (r^t+r^s) sqrt(Var_v F Var_v G); doubly excited bounded by16 h4 via Schatten Hölder (Q R^s, Q R^t exponents 4/s,4/t). Finite mean correction ≤(4h4)^2. Thus covariance <.034 for separation1 or3, <.0021 for separation2.

Perpendicular plaquettes choose transfer normal to F plane, so G is temporal plaquette spanning one step. Center F by vacuum mean, ||F0||≤4, Var_v F≤1.051. G' insertion B from §2. If F lies on either endpoint slice of G, joint trace is Tr(R^3 F0 B) or reversed; vacuum term ≤sqrt(Var_v F ||B|| B00) by PSD and Cauchy, thermal remainder ≤4·2.5 h3. Subtract μF0 μG' correction ≤4h4 δ. Using δ<.0075, h3<.0000245,h4<.000000710 gives absolute covariance <.141.

If F is on either of the two remaining slices, blank lengths t,s≥1,t+s=3, hence {t,s}={1,2}. Mixed terms bounded by (r+r²) sqrt(Var_v F ||B|| B00) since F0ψ orthogonal to ψ and ||QBψ||²≤||B||B00. Double excited terms ≤10 h3 by Schatten Hölder. Mean correction same. Absolute covariance <.0047. All formulas use actual normalized temporal insertion, not a spatial multiplication replacement.

## 5. Count leading 4-edge block

On 4³ spatial slice no graph cycles of lengths<4. Gauge-invariant electric doubled-spin total4 requires all four edge labels fundamental on a simple four-cycle, unique degree2 intertwiner; these are exactly 192 elementary plaquettes (3 orientations×64 anchors) and 48 straight winding loops (3 axes×16 transverse positions). All Haar orthonormal, kinetic λ=r1^4. Other networks have electric degree≥6. Center symmetry: winding loops of different winding axis have zero covariance, and all winding loops zero covariance with contractible plaquettes.

For a plaquette F: 15 other plaquettes of same orientation and same plane; 32 on adjacent normal slices, 16 opposite normal slice; 128 perpendicular (64 adjacent to F slice in its normal transfer direction and 64 distant); diagonal one. Thus row sum covariance² at low block bounded by
 Prow=1.052²+15·.270²+32·.034²+16·.0021²+64·.141²+64·.0047².
For winding F: 15 other loops of same winding axis, each distinct transverse coordinate has some separation in a spatial transfer direction along which both width-zero; absolute covariance <.034. Others zero by center. Row sum ≤Wrow=1.105²+15·.034².
Therefore leading weighted Gram sum
 Σ_{a,b at degree4} λ_a λ_b |Cov_μ(φ_a,φ_b)|²
 ≤ (.2402)^8 [192 Prow+48 Wrow]
 < .0082
(the displayed rational expression is ≈.0081287383).
This is a numerical inequality of exact rational finite constants conditional on primary 3D certificate hypotheses. Required overall budget e^.011−1≈.01106, leaving only about .00293 for cross-low/high and high/high. No claim those remaining terms vanish: they include degree6 loops, branching and multi-component excitations; need separate genuinely normalized estimate. The four-dimensional purity seed is not established by this leading block alone.

