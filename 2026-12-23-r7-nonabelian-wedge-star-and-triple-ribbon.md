# Non-Abelian alternating private-star positive norm and triple-ribbon neutral propagation

## Actual full local star block
Use exact conditional seven-link SU2 star at one μ-link U: six transported private opposite-link staples S_i independent vMF given U and frozen outside h_i, each density exp β <U+h_i,S_i>, |h_i|≤5. The unit quaternion fields U,S_i all transform identically by left/right gauge rotations at central endpoints, which are proper O4 rotations. Define f=det_R4(U,S_i,S_j,S_k) for three distinct leaves. It is gauge invariant, odd under interchange of any two selected leaves, and identically zero for a common Abelian U1 subgroup (all quaternions in a real 2-plane). Nonzero generically in SU2. This is NOT the registered scalar shear source. After choosing three geometrically symmetric spatial directions, it is odd under lattice exchange of two such axes on isotropic periodic lattice, so mean zero there; otherwise second-moment contraction below remains valid.

Conditional on U,h, put v_a=U+h_a, t_a=β|v_a|, e_a=v_a/|v_a|, u_a=P_{U⊥}e_a, r_a=r(t_a)=I2/I1, λ_a=r_a/t_a (limit1/4), c_a=1−4λ_a≥0, a_a=1−3λ_a=r_a²+r'(t_a). Projected leaf X_a=P_{U⊥} S_a∈R³ has mean r_a u_a and second moment M_a=λ_a I_3+c_a u_a u_a^T (standard radial vMF Hessian/covariance identity).
Multilinearity and conditional independence:
 E[f|U,h]=∏(r_a/|U+h_a|) det(U,h_i,h_j,h_k).
All shared central U terms vanish in determinant. Equivalently normalized projected exterior orientation times ∏ r_a |P⊥h_a|/|U+h_a|≤∏ r_a, with zero if projected vector degenerate. This is a signed orientation map on whole staple sums, no expanding 5³ individual terms.

## Stronger positive source-relative norm by mixed discriminant
Let D=det_3(u_1,u_2,u_3), identification of U⊥ orientation via first U slot. Exact determinant squared moment (Levi-Civita contraction of independent second moments):
 E[f²|U,h] =6λ1λ2λ3 +2Σ_{i<j}λi λj c_k |u_k|² +Σ_i λ_i c_j c_k |u_j∧u_k|² + c1 c2 c3 D².
All terms nonnegative, unlike signed support expansion. |u_i|≤1 implies |u_k|²≥D², |u_j∧u_k|²≥D², 1≥D². Thus
 |E f|²/E f² ≤ ∏ r_i²/[∏ a_i + Σ_{i<j} λ_i λ_j a_k +2λ1λ2λ3]
 = (∏ κ_i)/[1+Σ_{i<j}(λ_i/a_i)(λ_j/a_j)+2∏(λ_i/a_i)],
κ_i=r_i²/(r_i²+r'(t_i)).
Zero D handled trivially. This is stronger than product linear one-leaf canonical correlation ∏κ (which follows directly by tensorizing linear projection norms). It explicitly exploits determinant alternating channels rather than multiplying staple branches.

Uniform β≤2.5 implies t≤15. From Bessel-series ratio r(t)/t strictly decreasing; r strictly increasing (derivative variance). Concavity of r: r'' negative near0 by expansion r=t/4−t³/96+..., and at any zero r''=0 derivative r'''=6(tr'−r)/t³−2r'^2<0 (differentiate r'=1−3r/t−r²), so no first crossing to nonnegative. Thus r'(t)≥r'(15)>.00635, r(t)<.902, λ(t)≥r(15)/15>.060. Exact Bessel checker. κ≤.902²/(.902²+.00635), λ/a≥.06/.82. Ratio above <.961 uniformly. Conditional Jensen:
 E|E[f|frozen outside]|² ≤ E|E[f|U,outside]|² ≤.961 E f².
If mean-zero (e.g. isotropic axis swap), normalized covariance with any exterior observable ≤sqrt(.961). Genuine positive local block contraction without absolute support counts, no claim it composes: exterior h_a are sums of other staples and normalized orientation not automatically same source family.

The forecast E[f|outside] is O4 pseudoscalar in six frozen h vectors: any orthogonal reflection of all h flips it, partition invariant. If their rank≤3, there exists improper reflection fixing all h and forecast zero. At small h analytic expansion has first possible degree≥4 (no nonzero O4 pseudoscalar polynomial of lower degree; directly det(U,h_i,h_j,h_k) order3 times scalar weight, leading U Haar mean zero). This differs from scalar plaquette-difference source's Gram/quadratic response.

## Concrete repeated propagation: three Wilson ribbon chains
Consider actual positive Wilson submodel of three parallel 1×L ribbon pages: their internal rung links incident only to successive ribbon plaquettes; freeze side-boundary paths and all other variables, allow arbitrary jointly correlated far-end cap depending only on far rungs (and exterior), no coupling to left/inner rungs except the ribbon weights. Each ribbon chain has central convolution transfer Kβ(X,Y)=Wβ(X A Y^-1 B) with fixed side transports; left endpoints free Haar. K row/column stochastic (Haar normalization) and each Peter-Weyl degree preserved, multiplied by r_n and unitary transports. Thus conditional on far and exterior, independent near variables, each transfer of fundamental linear matrix =r^L fixed orthogonal transport of far variable. Compare 3 near quaternions at common endpoints by fixed gauge parallel paths (absorbed in transports) and fixed unit reference U from exterior. Then oriented f0=det(U,X01,X02,X03) forecast EXACT r^{3L} det(U,O1 X_L1,O2 X_L2,O3 X_L3). No support expansion, cap arbitrary joint, repeated signed alternating transfer.

For Haar reference near triple with fixed U, Var f0=3!·(1/4)^3=3/32. Each near conditional chain density relative Haar differs from1 uniformly ≤δ_L=Σ_{n≥2} d_n² r_n^L despite fixed twists (unitary transports). Hence actual conditional triple density lower≥(1−δ_L)^3, Var_actual f0≥(1−δ_L)^3·3/32 by variance inf and total variance, independent of cap and reference U. Conditional mean sup≤r^{3L}, so normalized Cov(f0, ANY exterior F) ≤r^{3L}/sqrt[(1−δ_L)^3·3/32]. At β2.5, L=4 exact δ<.279 and bound<.002. This is nonabelian alternating propagation (observable zero in U1), but restricted ribbon geometry; full Wilson interior links have other couplings, no claimed full-lattice consequence.

## Exchange-even center-neutral composite with exact triple-adjoint projection
On same near triple define g=∏_{i=1}^3(I−E_{Haar,i}) f0², the full three-variable ANOVA component. Each f0² quadratic in each quaternion, Haar trivial removed separately, hence each variable lies PURE degree-two spherical harmonics on S³ (Peter-Weyl spin1, irrep dimension3). Explicit for projected x_i=P⊥ X_i:
 g=f0²−(1/4)Σ_{i<j}|x_i∧x_j|²+(1/8)Σ_i|x_i|²−3/32.
Nonzero (orthonormal projected vectors gives17/32), exchange-even and separately center-even in each X_i and U, gauge invariant. Group-specific ANOVA of determinant² identicallyzero in Abelian U1. This is neutral scalar composite, not assumed overlap with actual stress shear. It cancels all spectator lower-order channels by exact orthogonal subtraction.

Haar norm: E f0²=3/32. E|x_i|⁴=5/8 (projection3 dimensions of S³); E|x_i∧x_j|⁴=5/24 (given x_i, plane projection of next vector onto 2D has squared norm fourth moment1/3). Conditional linear determinant fourth moment for S³ is |cofactor|⁴/8, so E f0⁴=5/192. Conditional pair mean squared=5/384; conditional singleton mean squared=5/512. Orthogonal full ANOVA norm
 Var_Haar g=5/192−3(5/384)+3(5/512)−9/1024=23/3072.
Sup |g|≤41/32 (positive terms ≤1+3/8−3/32, negative≥−3/4−3/32).

Through three independent ribbon chains under arbitrary joint far cap, pure degree-two on EACH variable gives exact forecast r_3(β)^{3L} g(O_i X_Li), with r_3=I3/I1 (dimension index n=3; earlier highest-weight2 convention). Same conditional density lower yields normalized exterior covariance ≤(41/32) r_3^{3L}/sqrt[(1−δ_L)^3·23/3072]. At β2.5 L4 exact bound <1e−7 (r3<.508*.372). This is an explicit exchange-even nonabelian neutral source projection with signed cancellations BEFORE summing support configurations, strong repeated contraction in a concrete submodel. General interacting pages or actual full-Wilson registered source may mix lower channels; unresolved.

Exact checker check_r7_nonabelian_wedge_star_and_ribbon.js verifies Bessel constants, .961 determinant norm, Haar moments/ANOVA norm and both β2.5 L4 normalized bounds.
Independent audit clarification: the analogous U(1)-specific ANOVA is zero because the determinant is identically zero before applying its own Haar projections. The same numerical SU(2)-ANOVA polynomial restricted to Abelian quaternion configurations need not be identically zero due to lower-term subtractions. Thus the nonabelian-specific comparison is a group-specific projected source, not an assertion about literal identical polynomial restrictions.
