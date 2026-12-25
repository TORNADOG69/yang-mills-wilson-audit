# Odd 3³ finite seed: 2D charged bridge for complete leading winding3 frame

Dec 25, 2026. **Proved conditional finite argument, exact author integer replay PASS; independent analytic/replay requested.** Separate root diagonal staple guard required. No full finite seed or continuum claim.

## A. Positive transfer and mixed aspect
The normalized positive Wilson kinetic convolution on raw spatial links has eigenvalues r_n(β)=I_{n+1}(β)/I_1(β)>0; it commutes with the gauge projector. Sandwiching with positive spatial weight gives positive transfer on every rectangular period, including odd periods, and Z(t,S)=Tr T_S^t for integer t. No even geometrical reflection plane is needed for this operator identity. Exact first-cross cancellation from h2 on transverse 3³ gives u1=(k/2)log(1+h2) upper, then ordinary binary escort. The chain (2,3,4,6,9,18) at h2≤.007 has exact terminal .010398131452<.0232 (check_r7_odd3_mixed_aspect_h2_007.js); stronger root chain h2≤.0085 separately checked. These are fixed β=1 seeds only if actual full HS² bound works. Marked positive normalized one-plaquette derivative gives Eχ1≥2r1(1), hence Rayleigh lower L≥1+81·4r1^6>1.06221783577 on 3³. The 4³ radial-neighbor self-consistency does not automatically hold on 3³ because opposite parallel links at offsets ±1 can share a plaquette.

## B. Exact 2D density and diagonal bound
Use the 2D spatial side-3 torus (9 vertices,18 links,9 plaquettes) in a 3D transfer direction. Let μ be normalized β1 Wilson density relative to Haar. Write G_e=√μ K_e √μ on each of the four Z₂² center sectors; in neutral G_0=|u><u|+R_0, u=√μ, ||u||=1, R_0 PSD (nonconstant kinetic spin networks). For any positive kinetic subblock K', 
Tr(√μ K'√μ)^2 = ∫ μ(U)μ(V)|K'(U,V)|² dUdV ≤ ∫ μ(U)^2 (K'^2)(U,U)dU
by symmetry and AM-GM. The measure with density ∝ μ² is exactly 2D Wilson β2. Character expansion and Haar orthogonality on each plaquette edge forces a single representation label on the connected torus; dimensions multiply d_n^{V−E+F}=1. Thus Z2(β)=c0(β)^9 Σ_n r_n(β)^9, c0(β)=2I1(β)/β, and D2=∫μ²=Z2(2)/Z2(1)^2. Exact outward Bessel sums give D2≤7.190502954491.

The projected kinetic diagonal (with squared kinetic weights) for edge labels n_e is ∏ d_{n_e}r_{n_e}^{2} times
 ∫∏_e χ_{n_e}(U_e^{-1}g_x U_e g_y^{-1}) ∏_v dg_v.
This nonnegative diagonal vanishes unless the positive-label support has no degree1 vertex and odd-label edges form a cycle parity subgraph. Charge is the parity of those edges crossing the two periodic cuts. Ignore other triangle/admissibility constraints only as an upper relaxation.

Collapse degree2 support vertices using the character convolution identity, ∫ χ_n(A g)χ_m(g^{-1}B)dg=δ_nm χ_n(AB)/d_n; the edge weight on a collapsed path of length l is d_n r_n^{2l}. A pure cycle components closes with Schur orthogonality to exactly χ_n(P)^2 r_n^{2l}; bound by d_n² except the *whole support a single fundamental pure cycle*: then χ1²=1+χ2 and E_{β=2}χ1²≤1+3 r2(4)^k. k=3 for winding3 collinear links (all independent conditional on exterior), k=1 otherwise. Do not multiply unconditional moments across disconnected components. For nonloop reduced paths, process junction Haar variables in any order. Apply Hölder to remaining incident factors with p_e=max(endpoint degrees), where Σ_incident 1/p_e≤1. The conditional L^p Haar character norm is independent of the other endpoint, since the argument is a Haar translate/conjugate. Thus each nonloop edge can be removed with its L^p norm when its first endpoint is integrated. χ_n L² norm=1, L⁴=d_n^1/4 by SU2 tensor product multiplicity, L³≤d_n^1/6 by interpolation. Selfloops at a reduced junction use sup d_n; their degree counts only make the Hölder reciprocal budget more conservative. Result: per reduced nonloop edge/path coefficient d_n^{1+α} r_n^{2l}, α=1/6 or 1/4; self-loop coefficient d_n² r_n^{2l}. This is a positive bound on the actual projected diagonal, not a mistaken replacement by Haar trace.

Enumerate all 2^18 supports with no degree1, their collapsed paths and all GF2 parity cycles contained in them. Exact census 30,550 supports, 1,024 parity cycles, 738,645 support-parity pairs. For each path sum over labels with the specified parity. Bessel interval arithmetic uses Q=10^60, 40 positive terms and twice next-term tail (ratio<1/2 thereafter); r_n(β)≤(β/2)^n/(n+1)! by direct term comparison of I_{n+1}/I1. Labels n>12 bounded by twice first factorial envelope for both parities (n≥13 ratio<1/2 in d_n² r_n^{2l}). Roots outward exact. Multiplying positive per-path coefficients relaxes all omitted junction restrictions safely. For neutral R0 omit the empty support; for charged high also exclude n1 on single winding3 cycle, not subtracting two upper bounds. Exact guard:
- μ₂ expected pin diagonal upper neutral nonconstant .000207335264, each single .000669323609, double .000008607866.
- Tr R0²≤.001490844824; each Tr G_x²≤.004812773381; Tr G_xz²≤.000061894880.
- ||R0||≤.038611459742; charged high-only HS² ≤.000173487339, op≤.013171459243; double op≤.007867329879.

## C. Charged rank compression and exact 2D winding overlap
In the 2D Wilson torus along either transfer direction, spatial one-dimensional side3 circle has gauge-invariant class-function basis χ_n with kinetic eigen r_n^3 and no spatial plaquettes. Multiplication by χ1 shifts n→n±1, omitting n−1 at n=0. Thus same-line Eχ1²≤d=1+Σ_{n≥1}r_n^9, and distinct parallel winding line Eχ1(P)χ1(P')≤c=Σ_{n≥0}(r_n^6 r_{n+1}^3+r_{n+1}^6 r_n^3) (denominator Σ r_n^9≥1 omitted). Both shifts of one/two times are identical by trace symmetry. Exact d≤1.000002661062, c≤.014049544529.

There are three leading winding3 mode functions in a single charge sector of the 2D slice. Their weighted sample frame op is ≤r1³(d+2c) by positive Schur row bound, so full charged operator η_x≤.027418381829 (lead .014246922586 plus high .013171459243). For O multiplication by one such χ1, center toggles fixed charge x, ||O||≤2, and b=⟨Ou,G_x Ou⟩≤r1³(d²+2c²)+η_high d≤.027034541214.

## D. Actual period3 winding correlation in 3D
For two parallel lines at different transverse coordinates choose one transverse direction in which they differ as time; separation on period3 is one or two, and trace cyclically swaps insertions. On spatial 2D slice the two insertion functions O_A,O_B toggle charge x. The normalized covariance equals correlation because each mean is zero by center flip. The period3 numerator is the sum over e of Tr(G_e² O_A G_{e+x} O_B), bounded via HS Cauchy for G_{e+x}^{1/2} O_A G_e and corresponding B. Both O_A,O_B have same bounds by translations; no sign needed.

For O_A=O_B=O and e=0,
 Tr(G0² O Gx O)=||Gx^1/2 O G0||HS²≤(√b+2√η_x||R0||HS)².
For e=x, split G0=uu*+R0:
 Tr(Gx² O G0 O)≤η_x b+4||R0|| Tr Gx².
For e=z or xz use 4η_{e+x}Tr G_e². Divide by Tr G³≥λ0³≥(1+9·4r1_lo^6)^3 (spatial 2D plaquette Rayleigh). Exact numerator components first .031402956644, reverse .001484556197; final correlation upper .032369778226 for *any distinct parallel winding3 lines* of same charge on 3³.
The 3³ spatial slice has 9 winding3 loops per axis, 72 ordered distinct per charge; three pure single charges only, distinct charge covariances vanish. Weight per squared covariance r1^6. Exact total D3 offdiagonal HS²≤.000043461342. Combining separately audited root diagonal .005931752668 would give D3 self HS²≤.005975214010. No disconnected, mixed higher-spin or D3 cross-family estimate implied. Full odd 3³ HS² seed remains OPEN.

Source: check_r7_odd3_winding2d_charged_bridge.js; result r7_odd3_winding2d_charged_bridge_results.json (all output quantities except counts encoded in units 10^-12, L0lo rounded DOWN). Exact author replay PASS, independent review requested.
Independent analytical review and exact full geometry/guard replay PASS: support30550, parity1024, pairs738645; all numerical output agrees. When combining rounded quantities use strictly outward D3 self HS² ≤.005975214011, not rounding down to .005975214010. No full seed claim.
