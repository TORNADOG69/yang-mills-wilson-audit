# Repaired SO(3) topology and center-flux sector reduction

Actual finite isotropic SU(2) Wilson torus, fixed physical period P, mesh a, L=log(1/a). Use the accepted two-sided logarithmic band cL≤beta≤CL (pinned upstream RG/History.lean lines 79,218, Lattice/Scale.lean line115, Gauge/Casimir.lean slopeConstant_pos lines174–176, plus terminal represented-bare identification as in #244). This is a cutoff reduction under the stated hypotheses; not a proof of sector equality or mass gap. Independent audit passed.

## 1. Unnormalized twisted rough tails

For any b in H²(T⁴,Z2), choose standard coclosed negative sheets tau_b on mu-nu plaquettes at fixed mu and nu coordinates, repeated in the other coordinates. Write t_p=ReTr U_p/2 and d_p^b=1−tau_b(p)t_p. Let Z_b(s) be the partition after deterministic weakening s_p≤beta of the twisted physical deficit coupling. Extend #36's Schatten argument: for chosen time axis mu, twist components involving mu are seams represented by a unitary spatial flat-center cocycle U_g, while remaining spatial sheets are static in time and enter positive M_t. Spatial M_t, positive convolution K_t and gauge projection commute with U_g. Move all relevant seams to a single trace insertion. Trace Hölder drops U_g at operator norm one, positive temporal comparison pays the temporal Haar ratios, and the spatial sources are replicated slice-by-slice exactly as #36, with the remaining static twists. Repeat in subsequent time axes until twists and source orientations exhausted. This is successive Schatten comparison, not multiplication of unrelated Loewner inequalities in a noncommuting trace. For ALL 64 classes we obtain

    Z_b(s)/Z_0(0) ≤ prod_p z(beta−s_p)/z(beta) ≤ prod_p(1−s_p/beta)^(-3/2).

In particular Z_b≤Z_0. A rough adjoint face |t_p|<u_* implies twisted deficit≥1−u_* for either sign. Joint Markov with s_p=theta beta yields unnormalized twisted mass of k prescribed rough faces ≤Z_0 [C_theta exp(−theta (1−u_*) beta)]^k. Existing actual squared-mark tails provide the corresponding ordinary marked control (or extend the density-cap bound to the original conditional interior law); increase volume prefactors and fixed thresholds when needed. No division by tiny Z_b is involved.

## 2. Good adjoint event and repairs

Fix alpha<pi/3, u_*=cos(alpha/2), and rough SO(3) face iff |t_p|<u_*. Use fixed-radius plaquette adjacency large enough to contain incidence of adjacent dual edges. The number of rooted connected sets of k faces is ≤C_P a^-4 Delta^{2k}. Joint tail bounds imply each wholly rough connected component has size ≤k_c except on o(Z_0) unnormalized bad mass for each b, by selecting sufficiently large fixed k_c using beta≥cL. After k_c and a fixed repair radius K are chosen, fix a small rho>0. Union over connected sets S of k faces and witness subsets of ceil(rho k) rough faces, ≤2^k choices. The event some S of k≥k_0 has at least rho rough fraction has total bad mass relative Z_0 ≤C_P a^-4 Σ_{k≥k_0}[C exp(−c' beta rho)]^k=o(1) with fixed large k_0. For the marked density cap e^{9L}, a^-13 prefactor can be absorbed by choosing larger fixed thresholds. The order k_c,K,rho,k_0 avoids circular choice.

For arbitrary SU(2) link lifts, let sigma_p=sign(t_p), u_p=|t_p|. Trace-zero faces are Haar-null. Six-face cube Bianchi and principal quaternion angles ≤alpha/2 show δsigma can be nontrivial only adjacent to a rough face: six such small factors cannot multiply to −I. The dual δsigma is a closed Z2 1-cycle. Each connected component is contained in a bounded rough-cluster neighborhood, is separately closed, and fits in a fixed embedded contractible cubical box of radius K. Fill it with a dual 2-chain in that box (H1=0), choosing deterministic fillings per component using fixed local boxes; XOR the fills, giving eta_* with δeta_*=δsigma. Every support face lies within K of rough faces. Alternative fillings within the specified local boxes differ by globally nullhomologous dual 2-cycles. Changes of link lifts change sigma by coboundary only. Thus repaired w=[sigma eta_*]∈H²(T⁴,Z2) is closed and independent of lift choices and these prescribed local fillings.

For any large connected dual surface gamma, its fixed K-neighborhood is connected in an expanded fixed-radius plaquette adjacency, size≤C_K|gamma|. Filling-face density λ on gamma would require ≥λ|gamma|/C_K distinct rough witnesses in N_K, rough fraction≥λ/C_K². Choose rho<λ/C_K²; then every sufficiently large connected gamma has at most λ fraction filled faces and at most rho rough fraction. For λ=u_*/8, choosing rho smaller gives

    Σ_{p in gamma} u_p eta_*(p) ≥ [u_*(1−rho−λ)−λ]|gamma|≥c''|gamma|.

This is on the common good adjoint event; no assumption every plaquette is admissible.

## 3. Conditional center gas comparison

For twist b and edge signs s, raw signed deficit factors eta=tau_b sigma δs have δeta=δsigma. Closed ζ=eta eta_* has class b+w. Every compatible ζ has the same edge-lift multiplicity. The conditional twisted partition is the common constant times W(Ubar) Z_(b+w)(Ubar), where

    W=exp(beta Σ_p u_p eta_*(p)),
    Z_j=sum_{closed ζ of class j} prod_{p:ζ_p=-1} exp(−2 beta u_p eta_*(p)).

Some local defect factors exceed one, so a global low-temperature smallness assumption is invalid. In the positive unrestricted gas of all closed dual surfaces, a nonzero total homology requires a connected closed dual component gamma of nonzero homology, with size≥A_min (minimum dual coordinate two-torus area, of order a^-2 for fixed extents). Deleting a specified exact connected component is injective and the probability of its occurrence is ≤its activity ≤exp(−c beta |gamma|) by the large-set density estimate. Count such components by rooted lattice animals. Uniformly on good adjoint backgrounds, unrestricted probability of nonzero class ≤δ_a=C N exp(−c' beta A_min), and Z_j/Z_0(center gas)≤δ_a/(1−δ_a) for j≠0. This does not restrict favorable small components.

Define J_w=int_{good repaired class w} W(Ubar) Z_0(center gas) dUbar. With common Haar/lift normalization C_lattice,

    J_b ≤ Z_b^good/C_lattice ≤ J_b+2δ_a Σ_w J_w.

From Z_b≤Z_0(actual) each J_w≤Z_0(actual)/C_lattice. Bad masses are o(Z_0(actual)) uniformly b by Section 1–2, and δ_a is superpolynomial. Thus the actual partitions obey

    Z_b=C_lattice J_b+o(Z_0(actual)),
    Z_b/Z_0(actual)=J_b/J_0+o(1).

All estimates are at fixed physical extents before removing cutoff, with constants allowed to depend on the extents/band. This is a genuine reduction of the temporal-spatial electric-flux suppression question to continuous repaired-sector free energies J_g/J_0→1, not their equality. Distinct repaired classes cannot be identified by only local good-background link changes with unchanged components (the changed repairs and signs lie in a bounded enlarged local neighborhood, so their closed difference is homologically trivial). The marked shear needs its own source-relative control even if flux suppression is established. No uniform Wilson shear contraction or mass gap is proved.
