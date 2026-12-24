# Simple8 same-bond reference covariance via four-stub low band and axial parity

Status: analytic proof of uniform reference parity coefficient estimate and finite low-band truncation, integrated nonplanar exact row replay in progress. Uses archive-free audited 3D spectral constants; no global 3D Gibbs density sup. Not a full seed. Planar frame separate.

## 1. Exact 2D axial parity projection
On 2D 4×4 torus gauge-fix primal spanning tree, choose dual spanning tree avoiding primal tree (tree-cotree decomposition on torus); two remaining links are torons. Eliminate dual tree leaves to replace each of 15 tree edges by its leaf-face holonomy based in the tree gauge. Haar measure product preserved (each replacement multiplies/inverts one Haar link with others fixed). Root face holonomy determined by other 15 and torons; all face trace weights unchanged. Thus independent coordinates 15 face holonomies and two torons under Haar, density ∏_{15}κ(P_i) κ(P_root)/z_s. A center flip of P_i, retaining others/torons, flips precisely face i and root face signs: all independent face signs except i fixed, total plaquette sign product always1. For a gauge-invariant bounded vector F with center-link parity p, if p has nontrivial center homology expectation zero by toron/global center flip. Otherwise p=boundary of face subset S unique up to complement (dual connected torus), choose smaller A=|S|≤8 and root outside S (coordinate construction may choose any root). Then F is odd under P_i sign exactly for i∈S, since χ_p(σ)=∏_{f∈S} χ_{∂f}(σ).
Decompose κ_even=cosh(x)/c0, κ_odd=sinh(x)/c0, x=Re U. ∫κ_even=1, ||κ_odd||_1<.402. Exact d bound by positive sinh series and Haar odd moments E|x|^{2k+1}=(2/π)Beta(k+1,3/2) (start 4/3π, successive ratio (k+1)/(k+5/2)), π>3.14159,c0>1.1303; sum k≤8 plus 2 term9 upper. Sup κ_even<1.366, sup|κ_odd|<1.041 by exp positive series. Expand root κ into these two parities; independent face sign averaging forces odd factor on S if root even, on complement among 15 if root odd. Hence
 ||E_μ2D F|| ≤ ||F||∞ f(A), f(A)=min(1,1.366(.402)^A+1.041(.402)^(15−A)),
 and f=0 for parity not face boundary. Vector norm can be any Hilbert norm by triangle, so applies coefficient vectors. No averaging of actual 3D density. Finiteness z_s≥1.
Exact lookup of face parity masks: enumerate all 2^16 subsets of 16 face boundary 32-edge masks, store minimum area for XOR mask; exactly 32768 distinct parity masks.

## 2. Low covariant four-stub spectral sum
A simple8 loop with width1 in chosen transfer axis and exactly two temporal edges is temporal-gauge χ(D_β(X) D_α(Y)^*) for spatial paths α,β on far/near endpoints, lengths sum6, same two projected endpoints u,v (distinct). For pair G,H same bond, use two-path tensors F_α=M(D_α⊗D_γ), F_β=M(D_β⊗D_δ) in open covariant Hilbert (normalized matrix HS trace/4) with four external fundamental stubs. The reference matrix element of product insertion B_GH on u_ref=√M/√z_s is exactly
 <u_ref,B_GH u_ref> = [4/(λ0 z_s)] <F_β,K_ρ F_α>,
 with temporal gauge variables absorbed, K independent link kinetic restricted to covariant sector. For single loop use factor2 and one path tensor. This follows by tracing matrix products with raw kinetic kernel and Haar gauge projection; test functions transform covariantly at endpoints, external contraction gives gauge invariant loop. 
For an admissible fixed link-label block of degree D, weighted max forest gauge fix and chord evaluation bound as in open kinetic forest note. For four external stubs, each support component has even number by center parity. If two stubs per component, residual root matrix conjugation multiplicity-free, diag bound P(n)=∏chord d_n². If four in one component, residual external representation decomposes 2 copies spin0, 3 copies spin1, 1 spin2; normalized intertwiner eval factor multiplicity/dim ≤2. Hence fixed-label pointwise diagonal ≤2 P(n) in this case. This is an upper on Euclidean norm² of vector of basis evaluations; no actual Gibbs orthogonality.
For each fixed label n, parity of scalar coefficient integrand <φ_i,D_α⊗D_γ> is XOR p_n (odd-labeled edge mask) with parity of far path pair p_F. Thus by §1 normalized coefficient vector norm ≤√diag P × f(p_n⊕p_F); similarly near. The raw M input coefficients multiply z_s. Since λ0≥z_s, low spectral contribution magnitude ≤4Σ_{D≤6} λ_n diag(n) f(p_n⊕p_F) f(p_n⊕p_N). High degree≥7 uses global kinetic op restricted ≤r1hi^7 and input norm ||M||₂ each (path tensors unitary), error ≤4·5.775²(.2402)^7/(λ0 z_s)<.0062. Single loop factors2, high error<.0031.
Exact low-label sup enumeration: covariant SU2 cable pairings produce one open NB walk (two stubs) or two open NB walks under one of 3 pairings (four stubs), plus closed NB cycles. Coincident stubs may pair with zero-length walk. Enumerate all NB open paths length≤6 on 2D graph and closed seam-NB walks length4,6. Encode each of32 undirected links in 4-bit BigInt nibble, add label codes for two paths and optional closed cycle to total degree≤6, dedup. For each sorted endpoint multiset (3980 cached including 120 distinct single pairs), compute max weighted forest, diag penalty (factor2 if four stubs all one component), weight product r_n upper rational, aggregate by odd-edge parity mask. Exact scale 10^24 upward multiplication; r_n upper table [1,.24019373,.03922511,.00484310,.00048034,.000039792,.000002830]. All arithmetic in this low weight precomputation executed BigInt. Overcounting inadmissible pairings safe.
 
## 3. Actual same-bond covariance transfer
Degree8 simple loops all have singleton private MIS≥3 (exact enumeration histogram m3:8448,m4:23712,m5:7680). Actual normalized conditional χ² mean≤1+3(.341953)^3<1.120. χ⁴=χ4+3χ2+2, conditional expectation≤2+9(.341953)^3+5(.051717)^3<2.361 (use r4(4)<.051717). Vacuum temporal-bond moment differs from actual finite trace by op≤16 h3 plus normalization; with archive-free h3<.00001195,h4<.000000174, ground E χ⁴<2.362. For product B_GH, positive ground bridge conditional Jensen gives ||B_GH ψ||²≤E_v χG²χH²≤sqrt(E_v χG⁴ E_v χH⁴)<2.362, norm<1.537. ||B_GH u_ref||≤1.537+4||ψ−u||. New overlap ||ψ−u||²<.000587. Difference of ground and reference scalar ≤||ψ−u||(2·1.537+4||ψ−u||)<.077; finite raw moment correction<.00005. Use .078 safe. Single-loop mean correction similarly ||B_Gψ||≤sqrt(1.121)<1.059, op≤2, difference plus finite trace <.053. Thus same-bond covariance cap
 |Covμ(G,H)| ≤ 4Σ_low weights f(...)f(...) +.0062+.078 + m_G m_H,
 where m_G upper actual |Eχ_G| obtained by min of single-loop reference bound (factor2 +.0031+.053), full-cycle private mask mean, and zero for charged. This is an upper envelope and may be loosened for coincident loops; combine with actual CS variance. 

## 4. Other orientations and mask combination
For nonplanar simple8 cycles all three axes used. Each has ≥2 eligible thin axes except winding-full or prism long axis; use prior audited Q endpoint bounds for two-crossing width1 (d1 k1/k3/k5 .440/.321/.272, d2 k2/k4 .339/.260, d3 k3 .187; validated by X10 and open-forest truncation). Four-crossing thin width1 crude endpoint≤.696 if two far links not co-plaquette, else1.187 by conditional reference local integration. For two temporal loops on adjacent bonds, vacuum centered overlap≤endpoint norms product plus16h2 finite remainder and tiny mean correction; opposite bonds mixed terms r times sum two endpoint products, plus16h2. Same bond with2 crossings each uses §3. Other support contacts use exact local private masks. 
Local mask improvement from independent review note: singleton .658048, contiguous private plaquette 2-arm .567 (derivative tilt and Bessel exact replay passed), 3-arm .513 (audited moment cap). Blocks have independent conditional laws when no plaquette touches two, product Fourier mean contraction; select one or both loops' private compatible masks, pairwise covariance² min of variance CS, single-mask 4 p_A² V_B/reverse, jointly16(p_Ap_B)². Integer mask products factors in millionths, common 10^48 scale. 
No claim from exploratory sharper disk/annulus coefficient simplifications yet; exact parity method above is sufficient for a certified conservative replay. Full planar family handled separately by 2D reference frame (not repeated here).

## 5. Exact nonplanar self replay (20 cubic orbits)
Use new archive-free r<.0145,h2<.000824,h3<.00001195,h4<.000000174, ||ψ−u||²<.000587. Same-bond reference replacement for product improves to .078 (as stated); single mean replacement .053 since ||ψ−u||<.02423, ground Eχ²<1.121. Thus same-bond raw cap 4Σ_low+.0842+m_Gm_H, single mean cap 2Σ_low+.0561. All f(A), low weights, transfer endpoint products and covariance squared envelopes evaluated with outward integer fixed point 10^12, low weight sums at10^24. For private masks, factor products exact in common10^48 with decimal-millionth factors; filter disjoint private sets, choose min single and joint product by exact sorted search; scale upward to10^12. Variance cap V=1+3(.341953)^singletonMIS; square-root CS implemented integer ceil. Distinct-bond width1 cap adjacent n0*n1+.013184+.00000001, opposite .0145·(n0*n1+n1*n0)+.013184+.00000001. Other axes no transfer advantage used. Use min squared of all actual local and transfer/reference caps. No floating sum in final row replay.
Exact nonplanar orbit row outputs (representative vertices, multiplicity, row squared sum in units10^−12):
[0,1,2,3,7,4,20,16] 3072 44489988123020
[0,1,2,3,7,23,20,16] 1536 43399076879904
[0,1,2,3,7,23,20,4] 1536 47579697478146
[0,1,2,6,7,4,20,16] 1536 36967011833528
[0,1,2,6,7,3,19,16] 1536 51126519725417
[0,1,2,6,7,23,20,16] 3072 40216861563208
[0,1,2,6,7,23,20,4] 3072 48554890533879
[0,1,2,6,7,23,19,16] 1536 47100587960722
[0,1,2,6,5,4,20,16] 1536 93484419994514
[0,1,2,6,5,21,20,16] 3072 87656143000736
[0,1,2,6,5,21,20,4] 3072 113263546170607
[0,1,2,6,5,21,17,16] 1536 113514309277284
[0,1,2,6,22,23,20,16] 768 35164120571929
[0,1,2,6,22,23,20,4] 768 46032221015817
[0,1,2,6,22,21,20,16] 768 64395784373009
[0,1,2,6,22,21,20,4] 768 91595111545553
[0,1,5,6,2,3,19,16] 768 52498916447654
[0,1,5,6,22,23,19,16] 384 39508219101511
[0,1,5,6,22,21,17,16] 768 97958884374732
[0,1,5,4,20,21,17,16] 384 123498346144800.
Multiply by orbit counts and sum gives neutral row units1177632129480700416, single charged total874630745258509440; all2052262874739209856. Multiply by outward .2402^16 at scale10^12, final neutral E<.000144849, single charged total<.000107580, combined E<.000252429. This is nonplanar-only self block (31,488 loops); planar family 8352 handled separately. Independent audit pending, no cross with known product blocks included.

**Checkpoint classification: CANDIDATE**. Author outward arithmetic replay executed. Independent component audit is not a full independent geometry/width-two proof replay. No finite seed claim.

