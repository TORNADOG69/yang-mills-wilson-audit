# R7: reconstructed leading-frame .0032 bound

Status: analytic refinement proved conditional on precisely the archive arithmetic/implementation and preceding inequalities in 2026-12-23-r7-beta1-leading-4edge-spatial-covariance-gram.md. No tail or isotropic seed proof. This reconstructs the previously unsaved candidate; the earlier .00812874 was an entrywise estimate.

Use one 4×4 spatial plane as a time slice of the spatial 3D theory. In prior note the normalized positive transfer R has vacuum ψ and h4<.000000710, h3<.0000245. Reference u=√M/√z_s has overlap 1−|⟨ψ,u⟩|²<.00063. Choose phase so overlap nonnegative; then ||ψ−u||²=2(1−√(1−.00063))<.000632. On the 16 plaquettes of that plane write f_i=χ₁(P_i)−c with c the common reference mean ∈[.480,.482]. Define maps B,D:R^{16}→L²(Haar physical) by columns f_i u, f_i(ψ−u), respectively. The exact 2D calculations in prior note imply ||B*B||op<.889 (Gershgorin: diagonal<.888 and offdiagonal<1e−7), and ||B*B||HS<3.552001 (16 diagonal terms ≤.888², 240 offdiag ≤1e−14). Meanwhile
 ||D||HS²≤16(2.482)²(.000632)<(.2496)²,
 and ||B||op<.943 since .943²=.889249.
 
## Same-plane covariance
Vacuum covariance matrix is C_v=(B+D)*Qψ(B+D), Qψ=I−|ψ⟩⟨ψ|. Since orthogonal projection is contractive and Loewner order on positive matrices implies monotone HS norm, 
 ||C_v||HS≤||(B+D)*(B+D)||HS
 ≤||B*B||HS+2||B||op||D||HS+||D||HS²
 <3.552001+2(.943)(.2496)+(.2496)².
The actual finite-period4 single-slice law differs from vacuum by TV≤h4. For every covariance entry using reference-centered f_i with sup≤2.482, expectation of f_i f_j differs by ≤2h4(2.482)², and product of means differs by ≤4h4(2.482)², by product-difference identity. Thus entry difference ≤6h4(2.482)²<.0000263, full 16×16 HS difference <.00043. Hence actual one-plane covariance HS² is
 <[3.552001+2(.943)(.2496)+(.2496)²+.00043]²<16.692.
This bound includes diagonal and ordered distinct pairs, counted across twelve planes.

## Adjacent perpendicular pairs
For G a temporal plaquette in chosen transfer direction, normalized derivative insertion B_G≥0, ||B_G||≤2.5, ⟨ψ,B_G ψ⟩≤(1+h4)δ, δ<.0075 (prior note). For all 16 plaquettes F_i of one adjacent endpoint plane, the vacuum covariance vector is (Qψ(B+D))* B_G ψ. Its squared norm is ≤(.943+.2496)²||Qψ B_G ψ||²≤(.943+.2496)²(2.5)(.0075)(1+h4). For each entry finite trace remainder ≤4·2.5 h3 and centering correction ≤4 h4 δ, together <.000246; common normalization factor ≤1. The vector norm correction ≤4(.000246). Thus sum of squared covariances over all 16 F_i <[(.943+.2496)√(2.5×.0075×(1+.000000710))+4×.000246]²<.0272. This applies for each G, each of two perpendicular F orientations, and each of two endpoint planes (768 groups of ordered pairs). No independence of F_i under actual Gibbs has been assumed.

## Total leading normalized weighted HS²
Other entrywise bounds in prior note unchanged: parallel distinct planes .034 (32 per F), opposite .0021 (16 per F), distant perpendicular .0047 (64 per F). Winding block per row 1.105²+15*.034²; cross winding parity zero. Thus leading block
 E_L < (.2402)^8 [12(16.692)+768(.0272)+192(32(.034)^2+16(.0021)^2+64(.0047)^2)+48((1.105)^2+15(.034)^2)] < .0032.
Final expression evaluates ~.0031916154. All inequalities can be verified with decimal rationals after squaring nonnegative sides; e.g. the adjacent-perpendicular square-root term is bounded using √(2.5*.0075*(1+.000000710))<.1370.
With actual higher-spin four-edge tail E_S<.0000262 and improved allowable total .01202 from 2026-12-24-r7-purity-normalized-rayleigh-margin.md, the PSD three-block inequality makes E_R<.00229 sufficient for the remaining networks. This E_R is still open.

Independent audit: conditional PASS, same archive dependencies and no direct replay. Exact rational frame inequality and counts confirmed.

