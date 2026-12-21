# Iterated temporal-local ladder screening and removal of temporal fixed posterior

21 December 2026. Original finite isotropic SU(2) Wilson measure mu on four-dimensional periodic lattice, fixed physical period/extents, mesh a→0, pinned c L<=beta<=C L, L=log(1/a). Uses verified #230 conditional interacting-pair ladder and #36 joint rough-face bounds. Actual registered source F, or ANY bounded gauge-invariant observable on a nonwrapping temporal slab with positive physical margins to original raw spatial cuts C; may have whole-torus spatial support. Polynomial sup and positive polynomial baseline N=||P_C F||² when making relative estimates. Center F. This is a reduction to auxiliary slow modes, NOT physical transfer gap or proof that those modes cannot exist.

## 1. Original-law packed ladder screening and rough witnesses

Pack separated pairs of opposite parallel spatial links of one plaquette, copied across all times, with no spatial plaquette connecting different pairs. Freeze ALL temporal links and remaining spatial links E. Actual conditional Wilson paths independent across active ladders, each with three frozen unary spatial staples, linked rung and two temporal track neighbors. Orthogonal transports quaternion interactions as #230. Good exterior intervals require unary lengths≥2.98 and transport axis discrepancy≤.02. If actual neighboring unary witness plaquettes have deficits≤u0=10^-6, sum length≥3(1-u0)>2.98 and axis angle to q≤atan(sqrt(2u0)/(1-u0))<.0015; tiny rung/temporal witness gives angle<.0015, triangle total<.0045. Thus every exterior-good failure forces at least one actual rough witness in fixed list with bounded overlap; witnesses need not be E-measurable. By #36 probability of any m distinct rough faces ≤(C exp(-c beta))^m.

Choose ell=ceil(C_0 log beta) large fixed C_0. The audited #230 projective diameter C beta θ^ell+C ell exp(-c beta) on a good interval (including stated fixed endpoint padding) is ≤Δ_0 fixed, uniform arbitrary endpoint pins/weights; Birkhoff contraction τ=tanh(Δ_0/4)<1. Other positive intervals nonexpansive. For guard length t≫ell tile disjoint windows with padding. If half fail, at least c t/ell distinct rough faces among O(t) list; combinatorial cost exp(O((t/ell)log ell)), so ordinary E-bad probability ≤exp(-c' beta t/ell). For t≥c/a, superpoly after union over polynomially many ladders. On E-good guards, endpoint influence across each guard in projective distance ≤C τ^(c t/ell); first good window bounds initial arbitrary endpoints. Incoming left/right weights multiply, normalize eliminates constant ratios. For any feasible pins, source-window path marginal TV ≤C τ^(c t/ell). Uniform over pins and ordinary bad-E probability bound; no claim all exteriors good.

Given E and raw cut C, paths stay independent because C pins each ladder separately (other parts E-measurable). Product path source-slab TV to conditional on E alone ≤sum of individual ladder TV; applies even when F couples all ladders and all spatial positions. Bounded F and ordinary bad E give ||E[F|C,E]−E[F|E]||₂ superpoly times ||F||inf. Thus conditional projections under ORIGINAL μ satisfy

    ||P_C(I−P_E)F||₂=O(a^M)

for all fixed M with polynomial sup and separated slab. This does not integrate out the action or assume alternative exteriors independent.

## 2. Locality under repeated original-law projections

For bounded slab F, enlarge its temporal support by r_a=ceil(L² log(2+L)) lattice steps on each side plus fixed padding/interaction margin. Reference each active ladder inside expanded interval with arbitrary fixed pins at artificial endpoints. True conditional law given all E is mixture of actual outer pins; on E-good buffers #230 projective comparison uniform each pin to reference source marginal. t=r_a, ell=O(log L), so good contraction exp(-c L²), bad probability exp(-c L³) superpoly, union over polynomial ladders harmless. Let L_E F reference expectation using only expanded slab E, probability averaging gives sup nonincreasing. Then

    ||P_E F−L_E F||₂≤||F||inf superpoly(a).

Can average reference over independent Haar endpoint pins (same uniform comparison), making L_E F exactly gauge invariant when F gauge invariant. No differentiability or additive decomposition required. Uniformity holds if expanded source remains positively guarded from actual cuts.

Fix finite family admissible separated ladder packings E_i, each freezes temporal links, and A=(1/m) sum P_Ei, positive selfadjoint contraction. Define F^(0)=F, F^(j+1)=average_i L_Ei F^(j), each sup≤||F||inf, support expands per step r_a plus fixed margin. For polynomial k with k r_a=o(a^-1) (or sufficiently small fixed fraction of guard), iterates remain positively physically buffered. Contraction telescoping gives ||F^(j)−A^j F||₂≤j||F||inf superpoly(a); §1−2 give ||P_C F^(j+1)−P_C F^(j)||₂≤||F||inf superpoly. Consequently

    ||P_C A^k F−P_C F||₂=O(a^M) for every fixed M.

Only original law conditional projections iterated; no repeated assumption after elimination of fields.

## 3. Actual temporal-only posterior negligible (separate exact result)

Let T_hist be all temporal links. Gauge invariance of F and μ imply its conditional expectation given T_hist is invariant under independent periodic site-chain gauges: spatial Haar integral with temporal data fixed changes by same gauges, denominator positive. At each spatial site x, temporal-link sequence transforms by g_t U_t g_(t+1)^-1; gauge all but last to identity. Hence full orbit classified by separate conjugacy class of Polyakov product P_x=prod_t U_0(x,t). Thus E[F|T_hist]=E[F|{Tr P_x}_x]. No independence of ordinary P_x distribution presumed.

Choose a proper coloring of periodic nearest-neighbor spatial graph of degree6 using Q<=7 colors (odd side lengths allowed). In a complementary interval of ≥c/a times outside actual F's entire temporal support and stencil padding, select temporal outgoing link at site x precisely when t mod Q equals color(x). Each line gets m_x≥c'/a selected links. No Wilson plaquette shares two active links: temporal-spatial plaquette has temporal neighbors at same starting time, different colors, spatial plaquette none. Hence conditional full exterior D (includes F) yields independent shifted SU2 vMF active links with concentration κ≤6 beta. Frozen interspersed factors in each P_x are deterministic in D. Distinct P_x independent given D (not unconditionally).

Central normalized vMF fκ(q)=exp(κ t(q))/zκ has sup≤C(1+κ)^(3/2) by Haar thermal cap and L² center norm ≤C(1+beta)^(3/4). Mean-zero convolution PW multiplier norm ≤r1(6 beta)=I2/I1≤1−c/(1+beta): ratios decreasing in label, increasing in concentration; radial IBP κ E(1−t²)=3E t and 1−t²≤2(1−t) give r1≤2κ/(2κ+3). Arbitrary left/right translates and fixed inserted factors unitary, preserving constants. Center first and last active densities, constant cross terms vanish. Intervening m−2 centered contraction and last L²×L² convolution Cauchy gives UNIFORM in D

    ||rho_{x,D}−1||inf ≤C(1+beta)^(3/2) exp[−c m_x/(1+beta)].

Multiply over O(a^-3) independent conditional P_x, use log(1±error) bounds:

    exp(−delta_a) ≤ joint Polyakov density relative product Haar ≤exp(delta_a),
    delta_a≤C_P a^-3(1+beta)^(3/2) exp[−c_P/(a(1+beta))].

This is joint uniform ratio for entire family, not a finite-loop estimate or typical exterior. F D-measurable. Bayes E[F|P=p]=E_D[F rho_D(p)]/E_D[rho_D(p)], hence |E[F|P]-EF|≤C||F||inf delta_a; conditioning on traces preserves. Pinned logarithmic beta gives superpoly. Thus centered slab gauge-invariant F has ||P_T_hist F||₂=O(a^M) for every fixed M under polynomial source bounds. No modification of Wilson law, no physical transfer contraction.

## 4. Actual registered nontrivial auxiliary slow-mode necessity

If pack family covers every spatial link then common inactive coordinates exactly T_hist; e.g. assign to each spatial link an opposite partner in plaquette (another spatial direction); candidate pair conflict graph bounded degree, proper finite coloring yields separated pair families covering every spatial link. For finite full-product Haar law, intersection of L² coordinate sigma-fields equals L²(common coordinates) by commuting product-coordinate projections; strictly positive Wilson density is equivalent to product Haar, so same measurability including null completions. Since A average of orthogonal projections, <g,(I−A)g>=average ||g−P_Ei g||²; fixed subspace intersection =L²(T_hist). Section3 removes its centered source projection superpolynomially. Every coordinate projection commutes gauge action (subset invariant, measure invariant), thus spectral source weight lies in gauge-invariant subspace, not gauge orbit modes.

From §2, ||A^k F||²≥N−o(N). δ=C L/k∈(0,1) with C large enough for polynomial source upper, N lower. Spectral theorem 0≤A≤1 gives ||A^kF||²≤||1_[1−δ,1](A)F||²+exp(−2kδ)||F||². Remove negligible A=1 term above:

    ||1_[1−δ,1)(A)F||² ≥ N−o(N).

For k small fixed fraction a^-1/r_a, δ=O(a L³ log L). This is a necessary true slow auxiliary spectral component conditional on positive polynomial reflected reading, not a physical transfer-Hamiltonian gap estimate.

Simpler full-cover variant: add one P_sp=E[·|all SPATIAL links] to averaging family. Since raw cuts are spatial link observations, P_C P_sp=P_C exactly. Given all spatial links, temporal Wilson interactions in separate starting-time slabs are independent (each temporal plaquette uses temporal links at SAME starting t, and adjacent spatial slices); integrating temporal links of bounded slab F therefore enlarges spatial temporal support by at most one slice, sup nonincreasing. P_sp is an exact local approximant, so same iterated survival applies to enlarged family. Its common retained coordinates empty if spatial packing covers all spatial links; constants sole exact fixed. Center F, spectral near-1 weight as above without separate T_hist argument. The temporal-only screening theorem remains an independent result for original spatial-only sampler.

## 5. What is not proved

These operators are auxiliary conditional averages on all-time spatial histories (and optional temporal slabs), not physical temporal transfer. The necessity is compatible with slow auxiliary collective dynamics: even a free massive Gaussian local spatial-line heatbath has low physical momentum damping O(a²) per local color update; k of order a^-1/polylog need not relax those modes. Need actual registered-source-specific accelerated relaxation or a different dynamical physical comparison. No proof of such mixing, no uniform late-time D(u+b)<=qD(u), q<1. Fixed physical periods/extents and pinned beta only. Independently audited good-window geometry, ordinary rough witness union, conditional product TV, iterative locality/telescoping, full temporal holonomy density, gauge quotient and spectral projection. Keep as draft, no merge.
