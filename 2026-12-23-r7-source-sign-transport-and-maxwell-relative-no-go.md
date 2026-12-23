# R7 source-sign transport and exact registered-shear Maxwell relative-no-go

23 December 2026. Actual registered #55/#64/#210 target uses fixed local q shear section, mass-one compact radial smear, temporal filter F(t)=B(t−b)+B(t+b)−2B(t), same-period near/far forecast. New exact source-adaptive alternative to accepted MH, and gapless Gaussian benchmark showing no choice of adaptive proposal can beat actual source norm saturation. No assumption selected Wilson limit is Maxwell.

## 1. Pair positive and negative source excess, not arbitrary cut pairs

Actual near source h(A), outer O, inner I, conditional law π_o(A), k_A(I)=law(I|A,O) (Markov gives A suffices), ν_o(I)=∫π_o k_A. For each o set f(A)=h(A)−E[h|O=o], conditional centered, V_o=Eπ f². If V_o=0 trivial. Let m_o=E f_+=E f_->0; define probability μ_o^±(dA)=f_±(A)π_o(dA)/m_o, positive/negative actual source excess. Mixed inner laws q_o^±=∫ μ_o^± k_A. Exact conditional score identity
 E[f|O=o,I] = m_o (q_o^+(I)−q_o^−(I))/ν_o(I).
Thus explained variance E_o=||E[f|o,I]||²_{L²(ν_o)}=m_o² ||E_{μ+} K_A−E_{μ−} K_A||²_{L²(ν_o)}, K_A=k_A/ν_o (density ratio as function of I). D_far=E_o V_o and D_ext=E_o[V_o−E_o] exactly by law total variance (E over O distinguished from E_o notation).

For ANY coupling γ_o between positive and negative excess laws, Jensen/triangle in this actual Hilbert space gives
 **E_o ≤ m_o² E_{γ_o} ||K_A−K_A′||²_{L²(ν_o)}**
(or sharper squared mean norm). This is source-sign transport sufficient criterion: construct one coupling per O with expectation ≤q D_far when averaged, then D_ext≥(1−q)D_far. No requirement proposal stationary, no outer MH acceptance or separate source response capture: positive/negative source weighting supplies it. But transport cost is actual conditional likelihood difference normalized by ν_o, not merely raw fields. Need pair coupling respecting O fixed; global reflection changes O and cannot be used without further argument. Conditional distributions smooth positive finite-lattice ensure norms finite; no uniform density-ratio bound presumed. For path A_s between pair, triangle derivative uses inner score weighted by k_A²/ν_o (not ordinary Fisher J alone), explicit additional likelihood factor. Could use source-conditioned hidden fibers to match spectators; no such actual Wilson coupling proved.

Hellinger variant: if conditional |f|≤M_o, then q_o^±≤(M_o/m_o)ν_o. Hence
 E_o ≤4 m_o M_o ||√q_o^+−√q_o^-||² ≤4m_o M_o E_γ H²(k_A,k_A′).
First bound (q+−q−)²=(√q+−√q−)²(√q++√q−)²≤4(M_o/m_o)ν_o H integrand. Second by joint convexity of squared Hellinger under mixture coupling. Thus a source-relative L∞/L1 normalization or truncation can convert conditional Hellinger transport to variance loss. No uniform bound M_o/√V_o; physical normalized source tails essential. Direct Hilbert ratio criterion avoids bounded-mark normalization but uses stronger likelihood norm. This alternative can exploit positive/negative shear sectors independently of raw one-link variance.

## 2. Exact source tilt as selected tangent information

Actual finite-lattice S0 centered raw smeared/filtered source, bounded at each fixed lattice. For any real ε with |ε| ||S0||∞≤1, positive probability μ_ε=(1+ε S0)μ. For any observation σ-field B, marginal density relative actual μ_B exactly 1+ε h_B, h_B=E[S0|B]. Therefore χ²(μ_{ε,B}||μ_B)=ε²||h_B||², exact no higher-order expansion. With ± tilts, Hellinger squared between marginals =2E[1−√(1−ε²h_B²)] in [ε²||h_B||²,2ε²||h_B||²], and relative asymptotic ε→0 fixed geometry. Hence source-relative near/far contraction is EXACT χ² data-processing ratio for this particular source perturbation; no generic contraction on all possible perturbations needed. A Wilson-specific mechanism could show loss of this selected anisotropic/source tilt under physical coarse-graining; mere covariance decay vs bare source norm not equivalent. Linear tilt works for arbitrary actual P_q with sign changes, unlike unproved monotonicity of shear/rotated metric deformations. ε may depend mesh/period but cancels ratio; no need stable bare derivative normalization.

## 3. Gapless free Maxwell benchmark with actual q geometry and filter

Take continuum Euclidean free Maxwell in 4D, 3 independent colors (abelian Gaussian limit), normalized Feynman-gauge A covariance δ_μν/(4π²|x|²). Gauge-invariant field strength contractions independent gauge choice. Let q_F=Σ_a(F10^a F20^a+F13^a F23^a). This is the linearized continuum version of actual #64 q_B with B_ij=−F_ij/2 in radial convention, hence q_B=q_F/4; common scale irrelevant. Normal-ordered or centered product; offdiagonal components mean zero by symmetry. At separated x=t e0, set D_{μν}=−∂_μ∂_ν(1/(4π²|x|²)). D00=−6/(4π² t⁴), Dii=2/(4π² t⁴), mixed zero. Field-strength contractions
 <F_{i0}^a(x) F_{j0}^b(0)>=−δ_ab δ_ij/(π² t⁴),
 <F_{i3}^a(x) F_{j3}^b(0)>=+δ_ab δ_ij/(π² t⁴), i,j=1,2,
 cross electric-magnetic zero there. Wick gives exactly
 <q_F(t e0) q_F(0)>=6/(π⁴ t⁸)
(2 terms times3 colors; cross polarization terms vanish, electric sign squared positive). q_B scale would divide coefficient by16. This is genuine stress-shear free-field benchmark, not an arbitrary scalar observable. Time reflection even for q (both electric factors odd).

Use #55 compact smooth radial mass-one bump b_0 centered at insertion point; separation t large relative bump diameter. Smear both endpoints, reflected first; radial symmetry makes offset means zero. Separated q covariance homogeneous degree −8 smooth away origin, all derivatives bounded by C_k |x|^{-8−k}. Taylor in compact offsets, first-order integrated term zero, gives
 C(t)=c t^-8+O(t^-10), C^{(k)}(t)=c(-1)^k(8)_k t^{-8−k}+O(t^-10−k)
for fixed k, c positive as above. Fixed positive physical shift b (different from bump notation), filter
 F(t)=C(t−b)+C(t+b)−2C(t)=∫_{−b}^b(b−|s|) C''(t+s) ds
 =72 c b² t^-10+O(t^-12).
Odd s correction cancels; derivative similarly F'=−720 c b² t^-11+O(t^-13). Hence
 **F(t+b)/F(t)=1−10b/t+55 b²/t²+O(t^-3)→1.**
This uses actual fixed localized radial profile, not spatially extensive zero-momentum stress (different power). Centered positive norm of temporal difference: in infinite-time free reflection-positive Gaussian Maxwell physical quotient, time-slice Markov transfer for transverse modes; q time-even. For smeared source at positive height r sufficiently far from cut, difference S_r−S_{r+b} has reflected norm² C(2r)+C(2r+2b)−2C(2r+b)=F(2r+b). Moving cut further by b/2 (or readout spacing accordingly) gives F(t+b) as nested projection norm², up to fixed origin offsets. Thus actual SAME-GAUSSIAN-MEASURE forecast loss D_far=F(t)−F(t+b) has D_far/F→0 at late physical t. No finite-period midpoint artifact; infinite-time or ordered large-period benchmark. Can also phrase entirely as continuum filtered spectral norm on OS space.

## 4. No adaptive proposal can create uniform capture in this gapless benchmark

For any proposal P_o on near A reversible/stationary for actual π_o, accepted outer source difference W_o=E_{π_o P_o}(h'−h)²≤4 Var_{π_o}h (Markov contraction, or Cauchy; acceptance min only decreases). No restrictions on locality, path geometry, adaptive dependence, nonlinear map, collective updates or source-sign choice. Hence W/F≤4 D_far/F→0 for Maxwell at late physical scales with fixed collar. This is stronger than earlier Gaussian raw local shifts obstruction: even optimally source-normalized accepted transport cannot give fixed fraction when physical source decay is genuinely absent. For sign-transport §1, if target compares D_ext to fixed near F, necessarily D_ext≤D_far→0; if compares only D_ext/D_far, relative success cannot repair missing near-to-far loss. Similarly χ² selected tangent contraction ratio tends1, exact.

Weak-coupling interpretation: classical radial q jet and perturbative free Gaussian correlation do not by themselves produce uniform physical exponent. If a claimed Wilson comparison to Maxwell controlled the actual F ratio multiplicatively with error tending0 on an unbounded sequence of late physical separations in ordered mesh/period limits, it would force those ratios→1 rather than q<1. Same for sufficiently small additive error normalized by F. Such uniform late comparison is NOT known and would be incompatible with a proven positive mass gap; perturbative Gaussian estimates can hold on microscopic/short physical scales without this issue. Nonperturbative running/crossover must create actual source-weighted spectral departure from low-frequency Maxwell power law, not simply sharpen Gaussian local constants. No assertion selected family Gaussian or gapless, and no counterexample to Wilson conjecture.

Next target: Wilson-specific mechanism that forces selected source low-energy spectral measure to vanish below fixed physical threshold, or yields uniform source-sign transport information loss in a way that explicitly departs from this Gaussian soft tail. Relative normalization cannot be bypassed by increasing adaptive proposal complexity alone.
