# Complementary BOX-BDY gluing theorem (not the M153 box computation)

Scope: sufficient implication for actual finite-range Gibbs specifications on raw link variables, including Wilson SU(2) at a fixed coupling. This neither proves the proposed β=1 box hypothesis nor promotes periodic transfer-trace certificates into boundary mixing. It does not address Claude's M153 direct numerical reviewer lane.

## 1. A precise one-box hypothesis which really glues

Let the link set be the infinite cubic lattice (dimension 4 for the Yang–Mills application), with raw link state space SU(2), product Haar reference and a finite-range plaquette Gibbs specification. For a finite block B of raw links, let γ_B^ξ be the actual Gibbs conditional distribution inside B with the exterior raw links fixed to ξ. Let ∂B be the finite set of outside raw links sharing an interaction term with B. Include all translates and, if needed for orientation symmetry, all cubic rotations of a chosen box in a family ℬ of block updates. Every edge i lies in c_i boxes, where c_i is finite and bounded below by c_min>0. For one outside raw-link change j∈∂B define

a(B,j) = sup_{ξ,ξ': differ only at j} W_{d_B}(γ_B^ξ,γ_B^ξ'),

where d_B(u,v)=Σ_{i∈B}1{u_i≠v_i} is **unnormalized** raw Hamming distance, and W is minimum expected cost over couplings. Exterior variables are held fixed in a common raw representative, not independently gauge-aligned on different blocks. Assume the decisive **summed** influence bound

q = sup_j [Σ_{B∈ℬ:j∈∂B}a(B,j)] / c_j < 1.

Here all boundary configurations are allowed, including arbitrary non-Abelian holonomies. In particular the influence must be uniform over all common exterior values. By telescoping a finite list of differing boundary raw links and the triangle inequality for W, arbitrary boundary changes admit a coupling with expected total disagreement ≤Σ_{j∈∂B}a(B,j)1{ξ_j≠ξ'_j}. The finite-dimensional Borel state space permits composition by regular conditional distributions; optimal couplings can be replaced by arbitrarily close measurable couplings. For Wilson finite box densities, raw Hamming cost is lower semicontinuous in the compact product space and the conditional densities vary continuously with fixed exterior; measurable selection of a minimum-cost coupling is available (see alternatively finite approximation plus limiting lower semicontinuity). No assumption of independent boundary holonomies.

If all blocks are translations of a symmetric shape and each a(B,j)≤a*, then the readily checkable sufficient q is a* c_boundary/c_inside. Under full orientation symmetry this ratio is |∂B|/|B| using raw links counted consistently. This explains when an unnormalized full-block W coefficient <1 can suffice for a large box. If the reported metric is normalized by |B|, multiply back before applying this criterion. If only whole-block total variation ≤ε is controlled, the crude bound is a(B,j)≤|B|ε, so ε<1/|∂B| suffices under orientation symmetry; simply ε<1 does not.

## 2. Direct proof of exponential spatial influence

Let Λ be any finite raw-link domain, with two exterior assignments ξ,ξ'. Run actual coupled continuous-time block heat-bath updates, each B⊂Λ in ℬ at unit rate; each marginal starts in its own stationary γ_Λ. Coupling on the block uses the above telescoped cost. Stationarity of each marginal follows from the specification; no mixing rate of the marginal dynamics is assumed. For target local support A⊂Λ, let w_i=exp(-α dist(i,A)). Let R bound dist(i,j) for every i∈B,j∈∂B, and choose α>0 such that e^{αR}q<1 (if q=0, choose any fixed α). For finite configurations X,Y define D_w=Σ_{i∈Λ}w_i1{X_i≠Y_i}. A block update kills all old disagreement in B and creates weighted expected disagreement ≤max_{i∈B}w_i Σ_{j∈∂B}a(B,j)1{X_j≠Y_j}.

Since max_{i∈B}w_i≤e^{αR}w_j, the sum of update drifts satisfies

d/dt E D_w ≤ -Σ_{i∈Λ}c_i^Λ w_i P(X_i≠Y_i)
 + e^{αR} Σ_j w_j P(X_j≠Y_j) Σ_{B⊂Λ:j∈∂B}a(B,j).

For j outside Λ the disagreement indicator means fixed boundary assignments, bounded by 1. Take I={j∈Λ: every B∈ℬ containing j lies in Λ}. For j∈I, c_j^Λ=c_j, so the coefficient is ≤-c_min(1-e^{αR}q)w_j. For Λ\I and outside j coupled to a block, drop negative terms and bound disagreement probability by 1. This collar K has width bounded by the chosen finite block range. Thus

d/dt E D_w ≤ -b E Σ_{j∈I} w_j 1{X_j≠Y_j} + e^{αR}q c_max Σ_{j∈K}w_j,
b=c_min(1-e^{αR}q)>0.

Use a time average on [0,T]. D_w≥0 and D_w(0)≤Σw_i<∞; as T→∞ the average expected interior weighted disagreement is at most (e^{αR}q c_max/b)Σ_{j∈K}w_j. This avoids asserting the coupling itself has a stationary joint law. Every time has the correct stationary marginals, so for bounded local F supported in A⊂I,

|γ_Λ^ξ F−γ_Λ^{ξ'}F| ≤ osc(F) liminf_T (1/T)∫_0^T E Σ_{i∈A}1{X_i≠Y_i} dt
≤ osc(F)(e^{αR}q c_max/b)|K| exp(-α dist(A,K)).

At q=0, the right side is 0 after averaging the transient. On lattice boxes, |K| grows polynomially in box diameter, hence this is exponential spatial mixing (absorb the polynomial into any smaller common α'). It applies to disconnected exterior boundary assignments without requiring their consistency in some larger periodic box. Finite periodic environments with A's box embedded away from seams are allowed via the same actual conditional specification.

For any infinite-volume DLR measure μ, choose Λ around A so that G is supported outside Λ. Then Eμ(F|exterior)=γ_Λ^ξ F, and

Cov_μ(F,G)=Eμ[(γ_Λ^ξ F−μF)(G−μG)].

The conditional range bound above gives exponential clustering, uniformly over DLR measures, for bounded local F,G. Similarly compare expectations of F under any two Gibbs measures by integrating arbitrary exterior conditionals and taking Λ→∞; the local product algebra determines the measure, so uniqueness follows in the raw specification. Gauge invariance can be imposed afterwards by restriction; no assumption of gauge fixing in the proof.

## 3. What a gauge-quotient certificate must additionally establish

If M153 uses a transport on gauge equivalence classes rather than raw Hamming, the above proof does NOT automatically apply. The needed replacement is a single global metric/pseudometric with (i) finite local decomposition or equivalent weighted path coupling, (ii) a consistent telescoping path of legal boundary changes, (iii) coupling costs measurable and compatible on overlapping block updates, (iv) control of the oscillation of every actual local gauge-invariant observable by disagreement in its support, and (v) a heat-bath step which removes old interior cost and creates at most the certified boundary influence in that same metric. A different locally optimized gauge for each block without a compatible lifting rule does not meet these hypotheses.

Simple counterexample to blockwise independent gauge alignment: take a cycle graph with SU(2) raw links. Assignment all I versus assignment one link −I and all others I. Any proper edge subset which is a tree can be matched exactly by independent vertex gauge transformations, yet the full cycle holonomy has trace +2 versus −2. Therefore local quotient distances zero on all proper trees do not imply zero discrepancy of the global registered Wilson loop. This is not a Wilson-model boundary-mixing counterexample; it demonstrates why compatible boundary gauges and observables are a necessary logical premise.

An inner-core marginal TV estimate is also not the full-block Hamming coupling cost: a heat-bath update changes every raw link in B, not just the measured core. Conversely updating only the core conditional on its complement uses a different Gibbs kernel. One must either supply the complete expected disagreement cost, or a separate overlapping-block coupling argument controlling unmeasured collars. Taking arbitrary boundary values at the outset is important but by itself does not repair these issues.

## 4. Explicit counterexample to naïve finite strict TV/mixing <1

Every finite box with bounded interaction energy admits a common reference-mass bound. If |H_B^ξ|≤M uniformly in ξ, then density dγ_B^ξ/dHaar_B ≥e^{-2M}. Consequently any two boundary-conditioned laws, and any interior marginals, have TV≤1−e^{-2M}<1. Thus a claim of *strict* finite-box TV less than one uniformly over all boundary values is automatic at every finite β and cannot imply uniqueness or clustering.

For an actual phase-coexistence counterexample to that logic use 2D ferromagnetic nearest-neighbor Ising at coupling J=2. Finite-volume conditionals are strictly positive and bounded energy, so satisfy the above property. Under plus boundary, if origin is negative, there is a Peierls contour surrounding it. Flip the enclosed spins: for a specified contour of length ℓ the Gibbs probability is ≤e^{-2Jℓ}. The number of surrounding contours of length ℓ is bounded, e.g. by 4ℓ3^{ℓ-1} by first intersection with a fixed ray and nonbacktracking continuation. Therefore P_+(σ_0=-1)≤Σ_{ℓ≥4}4ℓ3^{ℓ-1}e^{-4ℓ}<1/2 (use 3e^{-4}<1/16). Minus boundary reverses the sign; compactness gives inequivalent infinite-volume limiting Gibbs measures. The symmetric mixture has nondecaying long-distance spin covariance. Thus uniform finite-box strict TV<1 is compatible with phase coexistence. This is a counterexample to the logical implication, not a claim that SU(2) Wilson has these phases.

Likewise, a one-neighbor Ising influence for the single-site heat bath on square lattice is at most (1/2)tanh(2J)<1/2 even at large J, but there are four outside neighbors, so sum=2 tanh(2J)>1. Strictness of every local influence does not imply a contracting total.

## 5. Registered neutral observables, spectra and continuum quantifiers

At fixed lattice spacing/coupling the above covariance bound applies to any bounded local registered neutral gauge-invariant polynomial or finite support stencil, with support-specific prefactor. If a reflection-positive infinite-time (and, if desired, periodic finite-spatial) system has a positive selfadjoint transfer semigroup, then for each fixed local vacuum-centered observable F the time autocorrelation has positive spectral measure. An estimate |C_F(t)|≤C_F e^{-mt} for arbitrarily large t with common m>0 excludes spectral mass below m; the support-specific constant is harmless by positivity. If such local states are dense in the vacuum local physical Hilbert space, the fixed-lattice gap in that sector follows. This does not assert finite-volume trace bounds or nonlocal winding sectors outside that algebra.

A genuine physical continuum version needs further premises: at the actual accepted β(a,P), not just β=1, boxes of lattice ranges R_a with aR_a uniformly bounded, and summed influence q_a≤q_*<1 uniformly along the accepted trajectories and every legal boundary. Then α_a of order 1/R_a gives a positive common physical rate. If effective rather than raw Wilson boxes are used, their joint actual specification must satisfy the requisite locality and gluing under retained coarse/source fields; an approximate action or matching a few marginals is not enough.

For ordered finite-period continuum acceptance, a bare absolute covariance cap with a-dependent source norm is insufficient to pass limsup_a at fixed physical separation after normalization (e.g. registered V_s→0). Either show a uniform normalized source/conditional oscillation bound enabling the ordered limits, or prove a uniform fixed-physical spectral gap on the actual infinite-time vacuum family then use the exact normalized positive spectral-measure inequality C_a(t+s)≤e^{-ms}C_a(t) and an independently justified bridge from the accepted periodic observables to that vacuum family in the stated limit order. A spatial-period gap alone does not imply thermal trace suppression; exponentially many high states could defeat the trace. This is the existing B1 aspect/thermal issue, not solved by an absolute finite-box bound.

Therefore a valid M153 summed boundary influence box would be meaningful independent fixed-spacing progress. But it would not solve the missing β(a) continuum trajectory control, accepted-action/source identification, physical-scale uniformity or normalized periodic/transfer bridge by itself.

