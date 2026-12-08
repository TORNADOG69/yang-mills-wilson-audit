# Controlling all six staples at weak coupling, uniformly in open-box volume

This is a follow-up to *Exact SU(2) link elimination*. That note showed why an adjusted Wilson coupling cannot approximate even one induced log weight uniformly over all configurations. Here I prove two facts for a finite 4D rectangular box with free boundary and all side lengths at least two:

1. Under the original Wilson measure, the mean plaquette deficit is at most C/β, with C independent of box size.
2. At a uniformly picked link, the **full** exact local factor (all six staples in the interior) agrees, in probability, with its leading pair-interaction approximation after an additive normalization. I give an explicit bound of order β⁻¹ᐟ² on the expected truncated error.

These statements are not a claim of novelty in weak-coupling estimates. The axial-gauge partition-function comparison follows the same general approach as [Chatterjee's free-energy work](https://arxiv.org/abs/1602.01222); I spell out the SU(2) staples consequence needed for this project. This is not a transfer-operator bound or a mass-gap proof.

## 1. A finite-volume partition-function sandwich

Normalize Haar measure, set E(g)=1−Re Tr(g)/2, and write S=Σ_p E(U_p). Let Z_B(β)=∫exp(−βS) and z(s)=∫exp(−sE(g))dg for a single SU(2) variable. If M=|edges|−|vertices|+1, then

    z(24β)^M ≤ Z_B(β) ≤ z(β)^M.

**Gauge and upper bound.** Gauge-fix the spanning tree whose direction-i edges start at sites with all earlier coordinates zero. The integral of any gauge-invariant function is its integral over the M remaining independent Haar variables; this follows from successively changing variables by Haar invariance along the rooted tree. For each non-tree edge e=(x,i), let j<i be the first index with x_j>0. Select the (j,i) plaquette based at x−e_j. Its two j-edges are tree edges, so its holonomy, in the positive orientation j then i, is U_i(x)U_i(x−e_j)⁻¹. Each selected plaquette is distinct, and the second factor has smaller coordinate sum. In increasing coordinate-sum order these products give an invertible triangular Haar-preserving change of the M non-tree variables. Drop all other nonnegative action terms and integrate the selected factors to get the upper bound.

**Lower bound.** In unit-quaternion coordinates E(g)=|g−1|²/2. The triangle inequality for products of unit quaternions and Cauchy–Schwarz give E(U_p)≤4Σ_{e∈p}E(U_e). A link is on at most six plaquettes, hence S≤24Σ_{e not in tree}E(U_e). Integrating the resulting product lower bound proves the claim.

Set Kβ=log[z(β/2)/z(24β)]. Jensen's inequality gives

    (β/2) E_β[S] ≤ log E_β exp[(β/2)S]
                  = log[Z_B(β/2)/Z_B(β)] ≤ M Kβ.

The one-link coordinate density gives z(s)=(2/π)∫₀² exp(−sy)√[y(2−y)]dy. It is at most √(2/π)s⁻³ᐟ² for s>0 and at least [4/(3πe)]s⁻³ᐟ² for s≥1 by restricting y to [0,1/s]. Thus Kβ≤K=log[(√(2/π)/(4/(3πe)))·48³ᐟ²] for β≥1. There are at least M plaquettes by the construction, so the mean plaquette deficit is ≤2K/β. This is an averaged statement, not a claim about each plaquette under arbitrary boundary data.

## 2. The complete induced local factor

For a link e, let a₁,…,a_k be its oriented unit-quaternion staples (k=3 through 6 in this box). Set D_e=Σ_{i<j}(1−a_i·a_j). Then |Σ_i a_i|²=k²−2D_e and the integrated log factor is

    Φ_{β,k}(D_e) = log Z(β √(k²−2D_e)),
    Z(t)=∫_{S³} exp(t u₀)dσ(u)=exp(t) z(t).

The natural first-order approximation, after subtracting the aligned value, is −β D_e/k. It contains every pair of staples, not just the fundamental Wilson coupling of the two-staple example.

Let u_e=βD_e. The plaquette deficit at the shared link is E_p=|U_e−a_i|²/2 in the chosen orientation. Therefore each pair term is at most 2(E_p+E_q). Summing over all links and their pairs counts each plaquette at most 4·5 times, so Σ_e D_e≤40S. With e chosen uniformly and independently of the gauge field,

    E_{β,e}[u_e] ≤ 80K M/|edges| ≤ 80K.

For D≤k²/4 and β≥1, set a=√(k²−2D)≥k/√2. The tilted S³ mean satisfies 0≤1−Z′(t)/Z(t)≤C/t for t≥1, where C=(3e/2)√2 Γ(5/2); the proof is the simple cap-integral bound in the previous note. Then

    |Φ′_{β,k}(D)+β/k| ≤ β·(2√2/k³)D + 2C/k²,

by the chain rule, the mean bound, and the derivative of (k²−2D)⁻¹ᐟ² on this interval. Integrating yields

    |Φ_{β,k}(D)−Φ_{β,k}(0)+u/k|
      ≤ [√2 u²/k³+2C u/k²]/β,   where u=βD.

Write R_e for the absolute log-weight error on the left. On D_e≤k²/4, min(1,R_e)≤√R_e≤C₁(1+u_e)/√β with an absolute C₁ (k≥3). The excluded event has probability at most 4·80K/(9β) by Markov's inequality. Thus E_{β,e}[min(1,R_e)]=O(β⁻¹ᐟ²), with an absolute constant independent of box dimensions. In particular, for every fixed δ>0 the probability R_e>δ tends to zero uniformly in box size.

## 3. What this buys, and the next obstruction

The local six-staple approximation now has controlled error **under the actual weak-coupling Wilson sampling law**, rather than just under an assumed near-alignment condition. That is a useful check on the coarse-graining argument, but the average is over links and over configurations in the original free-boundary law. It does not give fixed-link estimates under arbitrary conditional laws, or apply automatically after repeated blocking.

Most importantly, a rare event can still contribute order-one error on a unit vector concentrated on that event. If a transfer-form comparison reduces to an insertion-weighted expectation of min(1,R_e), one possible next target is a uniform integrability bound for the insertion, with a constant in the reconstructed Hilbert norm. Ordinary expectation cannot be substituted for that bound. No bound of that strength, uniform through blocking and removal of the cutoff, is established here.

The Python check independently reconstructs the triangular plaquette coordinates on three 4D boxes and checks the finite-β local inequality at 8,020 numerical points. Neither check replaces the proofs above.
