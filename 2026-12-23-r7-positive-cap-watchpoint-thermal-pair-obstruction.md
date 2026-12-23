# Positive cap-model obstruction to inferring #210 from ordinary separator mixing
December 23, 2026. Exact counterexample to a proposed logical implication, not to the Wilson theorem or registered source.

## 1. Actual reflected contrast is a two-cut forecast, but cuts do not nest

Read draft PR #210, head research/wilson-filtered-watchpoint-20261218: B(t) is the finite-circle same Hermitian slab insertion correlator; F(t)=B(t−b)+B(t+b)−2B(t) on valid buffers at one period. The ordered condition requires a fixed q<1 and arbitrarily late pre-midpoint aligned F(u+b)≤qF(u), as periods grow and mesh is refined at each period. For a reflection-positive circle path law, if two reflection boundary cuts C0,CM separate reflected halves and the halves are conditionally independent given cuts, put H_d=A_{d−b/2}−A_{d+b/2} in one half (use valid mesh/half-grid indices). Reflection gives exactly F(2d)=||E[H_d|C0,CM]||². This follows by expanding the four pairings, diagonal separations 2d−b,2d+b and cross 2d. A Hermitian edge insertion can be treated by indexing bond centers, so no contact ambiguity on allowed readings.

Translate the source pair to one fixed physical location. On a half-circle of length M, the two cut distances are d and M−d (up to fixed buffer). Increasing d by b/2 moves the near-left boundary outward and the right boundary inward. Thus the far pair is NOT separated from the source by the old near pair: its right member lies inside the right old boundary. The all-seam direct influence mixing estimate and data processing do not give the needed relative contraction on this changing pair. A sufficient conditional alternative is to compare source forecasts on a fixed source-side intermediate separator plus the additional boundary member; the latter is a conditional bypass, with relative cost bounded by conditional maximal correlation times the residual source/near norm ratio. That ratio is not controlled merely by source-free mixing.

## 2. Concrete positive smooth annular network with uniform ordinary mixing

Let K_β(u,v)=Σ_{n≥1} r_{n−1}(β)^4 χ_n(u)χ_n(v), an actual four-face square-prism annulus cap kernel, dimension n, class-Haar measure. This is strictly positive by exact private Haar integration and normalized in each argument (all nontrivial characters have Haar mean zero). Characters form orthonormal class basis; K_β transfer eigenvalues r_{n−1}^4>0 with simple vacuum eigenfunction 1. For β∈[1,1.12] uniform sup|K−1|<.021 and first excited eigenvalue≤.267^4; all higher ratios bounded by .267^{4(n−1)}. A circle of these smooth prisms is a permitted positive restricted seam network when cap seams vertex-disjoint and private interiors disjoint; lengthwise straight chains use unshared successive unit cap locations and actual elementary base square. Different chains can be spatially separated, so independent. Ordinary conditional influence between any disjoint graph separators obeys the prior q<.14 weighted estimate in seam graph distance; use small σ fixed uniformly. No dense correction needed.

Choose β_+=1.12, α=r_1(β_+)^4 and ε_*=log(r_1(β_+)^4/r_1(1)^4)>0, by strict monotonicity (or direct one-parameter exponential-family mean of Re U). For ε∈(0,ε_*), select β_−∈(1,β_+) with r_1(β_−)^4=α exp(−ε). Use two independent chains at these couplings as one species, product transfer T_ε=K_{β_+}⊗K_{β_−}. Two orthonormal excited eigenfunctions φ=χ_2⊗1, ψ=1⊗χ_2 have eigenvalues α, α exp(−ε). Their vacuum means are zero.

Define selfadjoint finite rank insertion A_ε=|φ><ψ|+|ψ><φ|. It annihilates the vacuum, has zero transfer trace Tr A_ε T_ε^m=0 for every m≥0, and is a genuine bounded real signed edge observable under the positive path law:
O_ε(x,y)=A_ε(x,y)/T_ε(x,y).
The latter denominator is uniformly >0 since each annulus kernel in 1±.021; numerator bounded by 8. It is separately gauge invariant in cap groups, symmetric in x,y, temporally one bond wide. This artificial insertion swaps excited sectors; it is not identified with a plaquette shear or registered source.

## 3. Exact thermal trace and ordered gapless contrast

On a circle with P+2 transfer bonds, insert O at two distinct bonds with t unmodified bonds on one arc and P−t on the other; this is the valid buffered reading (t≥1 if wanted). By replacing each marked kernel with A, the exact stationary expectation is
B_{ε,P}(t)= Tr(A T^t A T^{P−t})/Tr T^{P+2}
= α^P [exp(−ε t)+exp(−ε(P−t))]/Z_ε(P+2).
At t=0 the two marked bonds are distinct adjacent bonds; one may use any fixed positive reference separation instead if demanded. Same single insertion mean zero; cross expectations between independent species vanish.

Now choose N independent spatial species ε_j=ε_* (j−1/2)/N, source O_N=N^−1/2 Σ O_{ε_j}, summed over spatial species but still one temporal bond. The same unmodified phase law is a product of positive cap circles with uniform separator mixing independent of N. The exact B_N,P is the arithmetic mean of B_ε,P; cross terms vanish by the zero-trace property. Normalizing by B_N,P(0) cancels the common α^P. At fixed P, N→∞ gives the integral over uniform ε∈(0,ε_*) of the displayed bracket times Z_ε(P+2)^−1, divided by its t=0 integral. The integrand is continuous in ε and bounded. Since Z_ε(P+2)=∏_{sign} Σ_{n≥1} r_{n−1}(β_sign)^{4(P+2)}, ratio bound above gives Z→1 uniformly as P→∞. For each fixed t, dominated convergence therefore gives ordered limit
R(t) = ε_*^−1 ∫_0^{ε_*} exp(−εt) dε.
This is a normalized spectral probability on strictly positive energies, with arbitrarily small positive energies and no atom at zero. It has positive filtered reference G(b)=ε_*^−1∫(1−exp(−εb))²dε>0, and all ordered moments exist. If a different fixed reference t0>0 is used, only a positive density exp(−εt0) and shift of t result, same obstruction.

For fixed b>0, ordered F(t)/B_N,P(0) at t≥b tends
G(t)=ε_*^−1 ∫ exp[−ε(t−b)] (1−exp(−εb))² dε.
As t→∞, G(t+b)/G(t)→1, either by concentration of the positive tilted measure near 0 or by elementary Laplace asymptotics. For any proposed q<1 choose a fixed sufficiently late aligned t so ordered ratio >q. On all sufficiently long P and then sufficiently large N, the actual ratio at this t is >q. Since finite-circle F is nonnegative exponential sum and log-convex by #210, every later valid aligned ratio is at least that ratio. Thus the required #210 watchpoint fails, despite strong uniform ordinary separator mixing and all stated ordered normalized spectral positivity properties in this restricted example.

## 4. Interpretation

The normalized filtered contrast can measure near-degenerate EXCITED-to-EXCITED transfer transitions; the actual transfer spectrum of each component is strongly separated from its vacuum, yet its thermal-pair energy differences approach zero across species. The α^P weight vanishes as P grows, but reference B(0) has precisely that factor, so dividing by the actual source reference retains those transitions. This is a sharp reason why an arbitrary signed slab source cannot be substituted into a separator theorem or inferred from first-excited transfer mixing. A true source-specific vacuum overlap or relative conditional bypass estimate is necessary.

The example uses the exact positive smooth cap law, but its species-limit is not a Wilson continuum mesh and its insertion is artificial, not #64. No disproof of physical Yang–Mills or source hypotheses beyond the explicitly matched ordered spectral and positivity conditions. A continuum argument must exploit the registered source and genuine geometry, not merely uniform seam mixing plus positive thermal spectral representation.
