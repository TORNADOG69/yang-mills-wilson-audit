# A cutoff-uniform transfer smoothing test on a solvable Wilson cylinder

2026-12-06 UTC. This is a positive control for the transfer-state criterion in Buffered-Transfer-Obstruction.md, not evidence that the 4D condition holds. Here the gauge-invariant spatial configuration is a single holonomy. The 4D argument fails exactly where the spatial plaquette weights and nonconstant vacuum appear.

## 1. On the 1+1D cylinder the transfer kernel is exactly convolution

Take an SU(2) Wilson cylinder with open time, N spatial links per periodic slice, and coupling β in the convention exp(β Tr(U_p)/2). In temporal gauge a one-step slab has no purely spatial plaquettes. Given bottom links U_i, the top links U'_i can be sampled independently with U'_i U_i^(-1) of density wβ(g) ∝ exp(β Tr(g)/2) against normalized Haar. Integrating the temporal links gives the gauge projection, which acts as the identity on gauge-invariant states. The new spatial holonomy differs from the old one by a product of N independent central increments, conjugated by deterministic bottom-link partial products. Their law is still wβ under conjugation. Consequently the gauge-invariant transfer on class functions is convolution by wβ convolved N times. Its vacuum is the constant function and its stationary holonomy law is Haar.

For n≥0, the spin n/2 representation has character χ_n(θ)=sin((n+1)θ)/sin θ and dimension n+1. Its single-increment eigenvalue is

    λ_n(β) = I_(n+1)(β)/I_1(β).

Indeed the character integral before normalization is I_n−I_(n+2)=(2(n+1)/β)I_(n+1), by the Fourier cosine integral and modified Bessel recurrence. Divide by dimension and by the n=0 integral. After m time steps, χ_n has eigenvalue λ_n^(Nm).

## 2. A uniform L²→L∞ bound at positive physical time

I_j(β)>0 and I_(j+1)(β)≤I_j(β) for integer j≥1. The latter follows by differentiating the integral for β^(-j) I_j(β); the ratio is the mean of x∈[-1,1] under density proportional to exp(βx)(1−x²)^(j−1/2). The recurrence gives

    I_(j+2)/I_j ≤ (1+2(j+1)/β)^(-1) ≤ (1+2/β)^(-1).

Use steps of two, plus monotonicity for an odd remainder, to obtain

    λ_n^(Nm) ≤ exp[-log(3) (Nm/β) floor(n/2)]       (β≥1).

For fixed physical circumference ℓ and time t>0 take N a→ℓ, m a→t, and β=b/a² for b>0, all at sufficiently small lattice spacing a. Then Nm/β≥τ for any fixed τ<ℓt/b when a is sufficiently small. Since |χ_n|≤n+1 and the characters are orthonormal, Cauchy–Schwarz yields

    ||T^m f||∞² ≤ ||f||²_2 Σ_(n≥0) (n+1)² exp[-2 log(3) τ floor(n/2)].

The sum converges uniformly in cutoff and improves with larger τ. For a stationary (vacuum) cylinder path and a single integrable insertion R between buffered endpoints, the form is thus bounded by C(τ)||f||₂||g||₂ E|R|, without conditioning on the insertion support. This transfer bound is nonperturbative in the Wilson measure, but only in 1+1D. The compact spatial circle has fixed ℓ>0; no claim is made for open spatial boundaries or for a finite-temperature torus trace. Fixed-n Bessel asymptotics give λ_n^(Nm)→exp[-n(n+2) ℓt/(2b)], as expected from the heat kernel with this normalization.

## 3. What does and does not survive in 4D

In temporal gauge the unnormalized Wilson transfer there has the form M K M on gauge-invariant functions: K is the product convolution for independent temporal plaquette increments, and M(U)=exp[(β/2)Σ_(spatial p) Tr(U_p)/2] is multiplication by half the spatial plaquette action. Unlike here, M is nonconstant. If Φ is the positive normalized leading eigenfunction and κ the leading eigenvalue, the Markov kernel density relative to π(dV)=Φ(V)² dV is

    p_m(U,V) = (M K M)^m(U,V)/(κ^m Φ(U) Φ(V)).

The single-link Bessel bound controls K, not this quotient. Using extrema of M produces a factor exp[2β × (# spatial plaquettes) × m] in a crude pointwise comparison before controlling Φ. Therefore the 1+1D estimate cannot be transplanted using just boundedness of the spatial weights. A possible next test is to bound a local return probability for the ground-state-transformed kernel rather than its full quotient; that would avoid requesting a global L²→L∞ norm.

## 4. A local return test for the 4D calculation

Let P_E be the spectral projection onto physical energies [0,E] for the genuine ground-state-normalized transfer semigroup, and A be a slice event. At allowed lattice times t, factor P_E=T_t exp(tH)P_E. Thus

    ||P_E 1_A P_E|| ≤ exp(2tE) ||1_A T_(2t) 1_A||
                    ≤ exp(2tE) ess sup_(U∈A) P_(2t)(U,A).

The last step is a Schur bound using reversibility: compressing a nonnegative symmetric transition kernel to A gives equal row and column bounds. More generally if R is a nonnegative slice observable, integrate this inequality for A_s={R>s} using R=∫1_(A_s) ds. The analogue of the previous O(1/β) bound follows from an integrated uniform upper bound of that order on the local return probabilities. In the 1+1D positive control p_(2t) is bounded by the same character-sum estimate (or by composing two L²→L∞ bounds), so that test is verified there. In 4D the formula asks for a single local event after a physical-time buffer, not a pointwise comparison for every pair of full slices. Off-slice path insertions would still require a separate argument.

Checks: check_cylinder_smoothing.py verifies the Bessel multiplier by independent Haar-angle integration and compares physical-time convergence and the uniform envelope for several cutoffs. The code tests the formulas, not the general 4D problem.

Sources: [Driver on exact 2D lattice and continuum Yang–Mills](https://mathweb.ucsd.edu/~bdriver/DRIVER/Papers/Drivers_Papers/A3-YM2-Expectations.pdf#page=1); NIST DLMF [§10.29](https://dlmf.nist.gov/10.29) and [§10.32](https://dlmf.nist.gov/10.32).
