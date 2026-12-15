# A local effective action for the soft-cap Wilson center field

Dec 15, 2026. This is an exact one-step small-noise representation of the actual SU(2) Wilson induced center law. It does not prove center-field mixing or a mass gap. The expansion parameter is βr², not βr, because all one-link effects are integrated exactly.

## Exact decomposition

At fixed labels C, write U_e=C_e V_e. Bi-invariance and symmetry of the soft-cap kernel give independent prior ν_r(dV_e), supported at angular radius r. Thus the induced density relative to product Haar is Z^(-1) times the integral of e^(−S_W(CV)) over this product prior. For one face p, define
    R_p(C,V_p)=E_p(CV)−E_p(C)
               −Σ_(e in p) [E_p(C with only V_e)−E_p(C)].
Because it vanishes if at most one of those variables moves, |R_p|≤C r² uniformly in C,β,volume. An elementary proof uses the product of the four link matrices, substitute each factor by original plus difference, and retain only terms with ≥2 difference factors. An inverse-oriented factor has the same O(r) difference norm. No derivative of the center field itself is assumed small.

Define h_e(C,V_e)=β Σ_(p∋e)[E_p(C with only V_e)−E_p(C)] and m_e(C)=∫e^(−h_e) dν_r. These contain all possibly large O(βr) local forces. With independent tilted priors
    dν_(e,C)= e^(−h_e) dν_r/m_e(C),
the exact center density is
    Z^(-1) e^(−S_W(C)) ∏_e m_e(C) · Ξ(C),
    Ξ = E_(⊗ν_(e,C)) ∏_p [1+ (e^(−β R_p)−1)].

Each factor |e^(−β R_p)−1|≤ε:=e^(Cβr²)−1. Expand over selected plaquettes. Their connected components in the graph of plaquettes sharing a link factor under the independent tilted priors. A connected polymer γ therefore has activity
    z_γ(C)=E_(⊗ν_(e,C)) ∏_(p∈γ)(e^(−βR_p)−1),
    |z_γ(C)|≤ε^|γ|.
Two polymers are incompatible if their face supports share or neighbor a face in that graph. All conditions hold uniformly for arbitrary center fields, including fields with large plaquettes. This distinction is important: the small quantity is only the residual interaction of **two** cap variables, not the single link's full Gibbs tilt.

## Convergent local potentials

The plaquette adjacency graph has bounded degree Δ independent of the four-volume. The number of connected size-n polymers containing a fixed face is ≤Δ^(2(n−1)) via a depth-first walk. Consequently, for some absolute ε_0>0 and any ε≤ε_0,
    Σ_(γ' incompatible with γ) |z_(γ')| exp(2|γ'|) ≤ |γ|.
Indeed each such γ' contains a face in the closed Δ-neighborhood of a face of γ, and geometric summation bounds the result by (Δ+1)|γ| εe²/(1−Δ² ε e²). Choose ε_0 small enough. The abstract hard-core polymer expansion applied to the modified weights |z| exp(|γ|) then yields log Ξ as a convergent sum of connected-cluster potentials, with an absolute exp(total number of faces) summability penalty. In particular the sum of absolute weights of clusters meeting a given face and with spatial-temporal diameter at least d is ≤C ε e^(−c d), uniformly in the volume. For this last assertion one may root clusters at a polymer containing that face and sum the Kotecký–Preiss bound there; the union of an incompatibility-connected tuple is connected in the plaquette graph and diameter is bounded by its total size. Each z depends on centers on its own faces plus one bounded neighborhood (m_e and the tilted priors use staples touching e), so the actual potentials have the same conclusion with a fixed additive support padding.

All the factors are gauge covariant in intermediate variables and gauge invariant as functions of C after integration. Under gauge transformation at link endpoints, V_e is conjugated by the head-site gauge, leaving ν_r invariant; each individual energy term and each one-link insertion transforms accordingly. Thus the induced gauge-invariant effective action is exactly
    S_eff(C)=S_W(C) − Σ_e log m_e(C) − Σ_connected clusters potential(C)
(up to the same normalizer). It consists of the original Wilson term, explicit local staple corrections, and exponentially local polymer corrections. This statement controls locality, not decay of correlations. Weak local corrections cannot be assumed innocuous for the exponentially small physical lattice mass scale.

## Typical size of the one-link corrections

In exponential coordinates V=e^X, ||X||≤r, ν_r is symmetric under X↦−X. The one-link tilt is h_e(C,V)=g_e(C)·X+O(βr²) uniformly, where g_e is the actual product-metric Wilson force at C. Jensen or symmetry gives log E exp(−g_e·X)≥0, and the standard bounded centered variable estimate gives log E exp(−g_e·X)≤r²||g_e||²/2. Hence
    −Cβr² ≤ log m_e(C) ≤ Cβr² + C r²||g_e(C)||².
For C drawn from the actual center law, E||g_e(C)||²≤Cβ when r≤c/√β. Indeed the force is β times a sum of six transported imaginary plaquette parts; its squared norm is ≤ Cβ² times the sum of their energies. At U, mean energies are ≤C/β by the earlier axial partition comparison. Passing to C changes each face angle by ≤4r, so the expected squared angles, and hence energies, remain O(1/β). This bounds the expected absolute one-link correction by Cβr², not its extensive sum or its effect on the signed correlation.

The step can be made as small in its uniform polymer parameter as desired by taking r=c/√β with c sufficiently small. But the exact deconvolution identity in the soft-cap note preserves the original separated shear correlations in the center law. A genuinely useful next result would be a controlled multiscale reorganization of these locally tilted polymer activities that yields the physical-time normalized signed decay, not merely locality at one auxiliary smoothing step.

The absolute cluster criterion invoked above is the original [Kotecký–Preiss abstract polymer theorem](https://www.math.ucla.edu/~biskup/290k.1.24w/PDFs/Kotecky-Preiss.pdf). This one auxiliary smoothing step should not be confused with [Bałaban's lattice-gauge renormalization program](https://yangmills.qft.org/research/works/work-balaban-1987-rg-i/), which uses actual block transformations and scale-dependent large/small-field analysis.
