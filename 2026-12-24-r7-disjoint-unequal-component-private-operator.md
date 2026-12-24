# Actual disjoint 4+simple8 and 6+6 product covariance operator: private-arm improvement
24 December 2026 13:17 UTC. Exact self replays PASS; independent analytic and exact review requested. Same actual disjoint product rows as previous two proofs; **replace**, never add old caps. Finite β=1 4³, no seed or continuum claim.

## 1. Weighted private-arm product operator lemma
Let real component features a_i,b_j on common actual Wilson probability space and permitted row pairs (i,j) with vertex-disjoint supports. Let each b_j have an independent private link mask contained in its own support, such that conditional expectation E[b_j² | complement mask] ≤ v_j, and v_j>0. All a_i with permitted pair (i,j) are measurable on that complement. Suppose raw linear Gram of a_i is bounded by η_a I. For arbitrary coefficient matrix T on permitted pairs, set G_j=Σ_i T_ij a_i, with T_ij=0 on forbidden pairs. Pointwise weighted Cauchy gives
  (Σ_j b_j G_j)² ≤ (Σ_j v_j) Σ_j b_j²G_j²/v_j.
Condition each summand independently on complement of b_j's private mask, and use the linear operator bound E G_j²≤η_a Σ_i |T_ij|². Hence raw product Gram operator ≤(Σ_j v_j)η_a. Centering only decreases PSD. This uses genuinely disjoint row sets, not a full Cartesian product with overlapping supports. Either arm may be b_j; take the better bound. If identical component families and unordered distinct pairs, raw ordered duplicated frame gives operator divided by2 (same sample features occur exactly twice).
For fundamental trace χ_B, independent noncoplaquette private mask k_B implies v_B=1+3r2(4)^k_B by χ²=1+χ₂ and operator norm of each spin1 conditional mean. All constants below are from earlier independently audited inputs; checker uses rhi=.24025, rlo=.24019, r2(4)≤.341953.

## 2. Raw simple8 quadratic trace, exact actual geometry
For ordered simple8 cycle pair B,D in the same charge, choose deterministic maximum coplaquette-independent masks S_B,S_D by exhaustively enumerating the 256 subsets. Remove edges of S_B which are in D full support and vice versa. Remaining private sets are internally independent. Cross conflict graph bipartite; maximum compatible union size k equals total remaining count minus maximum matching (Kőnig). A maximum matching by standard augmenting path algorithm exactly computes k. On that compatible union, each selected link belongs to only one cycle; conditional spin1 attenuation bounds |E χ₂(B)χ₂(D)|≤9r2^k, also |E χ₂(B)|≤3r2^{k_B}, |E χ₂(D)|≤3r2^{k_D}. Therefore
  E χ_B² χ_D² ≤ 1+3r2^{k_B}+3r2^{k_D}+9r2^k.
This remains valid even if B,D share edges (removed from joint mask), or B=D (k=0).
Enumerate 39,840 simple8 loops and 35 cubic translation/reflection/permutation orbit reps; for each representative B, enumerate every D of the same charge. Bounds valid for physical pair transformed back to rep; orbit weight gives exact total over B,D without requiring chosen masks equivariant. Class Hamming weight1 or2 divide by3 because charge directions permute by cubic symmetry (the actual trace is equal; summing upper bounds then dividing remains an upper bound). Exact all ordered pair counts neutral175509504, all singles185905152, all doubles2952192. Exact outward arithmetic units10^-12 yields per-charge trace caps
  T2_0 ≤215004505.664752; T2_1 ≤67980657.700887; T2_2 ≤1108426.545574.
These replace Cauchy fourth trace T_s² in earlier F48 QP self proof. Standalone checker check_r7_simple8_quadratic_trace_private_masks.js self replay ≈7 s.

## 3. Actual F48 residual self and operator
Reuse previous F48 decomposition: P residual Q=r^6 centered(g_A χ_B), g_A=χ_A−c0, mean-copy L=r²c0 Y_B with Y_B=r^4 centered χ_B, winding residual QW=r^6 centered(W_A χ_B). Inputs c0=2r1, |E g_A|≤.004808, centered η_g≤1.517, ordered centered quadratic g operator45.51, raw W axis linear η≤1.26, fourth overlap M4_W≤3134, all actual finite law.
A) QP prior cross-frame proof E_QP≤r^24(√45.51 sqrt(T2_s)+M_P M_B)^2, where T2_s above is raw quadratic trace, and M_P/M_B unchanged prior raw second tensor HS caps.
B) Q*L exact collapse uses G_B=Σ_{A disjoint B,P}g_A; all G_B measurable on complement private B mask. Replace previous E[G_B² χ_B²]≤4 E G_B² by v_B E G_B². Under prior incidence nmax=140/135, G²≤1.517 nmax+(.004808 nmax)². Thus direct ||Q*L||HS²≤η8_s r^16 c0²·Σ_B v_B·G², replacing 4N_B. Old L self/incidence unchanged.
C) For each winding axis d paired with B charge s⊕d, full Cartesian raw product frame dominates restricted centered sample Gram. On two independent replicas define overlaps O_W=Σ_A W_A(U) W_A(V), O_B=Σ_B χ_B(U)χ_B(V). Its raw covariance HS² bound equals r^24 E[O_W² O_B²]. Cauchy ≤r^24 sqrt(E O_W^4 E O_B^4); E O_W^4≤3134 and |O_B|≤4N_B, E O_B²≤M_B², so ≤r^24 sqrt(3134)·4N_B·M_B. Sum the HS norms over wind axes, then square, taking min with earlier QW bound. No axis independence assumed.
D) Operator QP ≤r^12·Σ_B v_B·(1.517+192(.004808)^2) by §1. Axis W residual op ≤r^12·Σ_B v_B·1.26. L op unchanged; add QP/L feature-map norm square (triangle), then stack axis group operators. All raw-to-centered and row restrictions PSD.
Exact checker check_r7_disjoint_unequal_component_private_operator.js outward replay:
   charge0 E=.000132893109208122 upper, η=.005382087157923082;
   each single E=.000048913553222549, η=.003194890857793076;
   each double E=.000009633614883706, η=.001097418504854178;
   triple E=.000000279172056304, η=.000142420231841508.
Total E <.000308813786, replaces old .000748158. Prior direct F48×P4 .000626840 unchanged in this checker; use min with fresh generic based on improved self and subsequent cross estimates.

## 4. Actual F66 self/operator improvement by same lemma
Raw simple6 neutral linear op≤71.12+42.61=113.73, charged each axis≤7.136. Neutral count1408 joint private mask at least2, charged count384 at least4 (prior audited degree6 fundamental moments). Let V0=1408(1+3r2²), V1=384(1+3r2⁴). Use §1 and unordered identical-family duplication:
  η0≤r^12(V0·113.73/2+3V1·7.136/2),
  η1≤r^12 min(V0·7.136,V1·113.73),
  η2≤r^12 V1·7.136.
Exact replay η0=.004157662721502281, η1=.000501889231472512, η2=.000105488605470469, versus old .01246/.00310/.000406. Previous exact direct P/C masks gave raw actual variance trace caps 1341561.117932,499394.299284,96546.529672; multiply r^12, then E≤η Tr C because C PSD. Exact replay:
  E0=.000206262593592881, E1=.000009268558899386, E2=.000000376619649666, total E<.000235198130.
This strictly replaces old .000703640 actual self. No change to row normalization or count; generic self-based cross estimates now much lower. Existing explicit direct cross caps remain valid but should be re-minimized, including new η in scalar incidence rank correction. No other D12 class covered. The new lemma also applies to higher disjoint component products when a genuine raw operator of the previous disjoint product frame is available.