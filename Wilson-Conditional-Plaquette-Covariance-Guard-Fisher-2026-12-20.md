# Negative conditional plaquette covariance and guard-Fisher identity in the actual Wilson law

20 December 2026. Follow-up to #250–251, #255, #265 and #273. Actual isotropic finite SU(2) Wilson identities and a concrete negative conditional association example. Not a selected-shear sign counterexample or mass-gap claim.

## 1. One-link aligned thermal covariance can be strictly negative

On a nondegenerate rectangular periodic 4D lattice freeze all but one link q. In quaternion coordinates the six staple normals A_j are unit quaternions (orient all plaquette trace expressions as q·A_j); conditional Gibbs density is vMF proportional to exp(β q·Σ A_j). Choose two of the six normals

A_+=cosδ e0+sinδ e1,   A_−=cosδ e0−sinδ e1,

with four others=e0. Here e0 is the real unit quaternion, e1 one imaginary direction, δ=c/√β with fixed c>1/2. This is an aligned THERMAL-SCALE configuration, not a frustrated antipodal staple example. The two corresponding gauge-invariant plaquette traces X_±=q·A_± obey exactly

Cov(X_+,X_−|spectators)=cos²δ Var(q0)−sin²δ E(q1²).

The conditional concentration is κ=β(4+2cosδ), with axis e0. For S³ vMF, as κ→∞ tangent variables √κ q_perp converge in all fixed moments to three independent standard normals and κ(1−q0)→χ²_3/2 in moments (Laplace expansion of sin²θ exp[κ cosθ], tails exponentially small away from the mode). Hence κ² Var(q0)→3/2 and κ E q1²→1, giving

**β² Cov(X_+,X_−|spectators) → 1/24−c²/6 <0.**          (1)

Thus there is no universal conditional positive association of neighboring gauge-invariant plaquette traces based just on nearly aligned staples. This is not a statement about arbitrary partial orders on noncommuting variables, and it does not identify the covariance of the actual P_q with a score.

## 2. Realizable exterior event of ordinary positive probability

Each of the central link's six plaquettes has its own distinct opposite parallel link (for sufficiently large embedded patches). Freeze all other links and prescribe these six opposite links. Each staple normal is a left/right orthogonal multiplication, possibly inversion, of its own opposite link with frozen connectors; it can be prescribed independently. The target normals need not be realized as an isolated one-link choice of globally inconsistent plaquettes: they are actual configurations of the six distinct active opposite links.

Choose a fixed enlarged finite filling patch and a tree avoiding these six links AND q. This is possible in an embedded large Z⁴ patch chosen to contain detours: deleting seven edges cannot disconnect the infinite lattice of edge-connectivity eight, and finite connector paths suffice to enlarge the fixed patch. On the ordinary good event all finite filling and affected incident plaquette deficits are ≤K/β, with probability≥1/2 by #36 for suitable fixed K. In its frozen-tree gauge all relevant links and normals are within C/√β of e0. Conditional on the complement of the six opposite links (including q and tree), target normals in small disjoint thermal caps around the prescribed A_j are reached by moving only those six links a distance O(β^-1/2). Every affected plaquette is still O(β^-1/2) from identity; action changes are bounded by a constant. Thus conditional density ratios between good configurations and target caps are bounded below by a fixed positive constant. The target product Haar volume and the upper bound on good-section volume are both constant multiples of β^-9 (six S³ links). Integrate comparison over the good section and then the frozen exterior, as in #263. It gives a positive ordinary Wilson probability independent of β/volume for the target cap event.

The sign is robust throughout small such caps. Let A_j=(sqrt(1−|a_j|²/β), a_j/√β) in that local frame with a_j in a fixed compact target neighborhood, bar a=(Σa_j)/6. With n the conditional mode, the exact covariance of two linear traces has radial term Var(q_parallel)(p·n)(r·n) plus tangent covariance coefficient times Π_n^perp p·Π_n^perp r. Expanding at large β gives scaled covariance limit 1/24+(a_+−bar a)·(a_−−bar a)/6 uniformly on the compact neighborhood. Choose sufficiently small cap radius to preserve (1)'s strict negative margin. The event is a condition on spectators (the central q is not restricted by the trace covariance criterion). This is an ordinary conditional example of positive-probability failure, NOT a marked rare-event inequality or claim that all Wilson exterior data are frustrated.

## 3. What the actual #273 completed response measures

Let B denote the actual retained cut(s), F a separated registered raw marked insertion disjoint from active cut links, m=E[F|B]. Use one cut-projectable smooth field X (for simplicity supported only on a finite set of B links, with B-measurable coefficients), with completed full Gibbs score J=X S_W−div X. Define g=E[J|B] and b=E[m g], the actual signed response coefficient of #273 (without hard label projection). Full IBP gives E[FJ]=E[XF]=0 by the separation of support; it does NOT imply b=0. Exact identities are

b=−E[(F−m)(J−g)]=−E Cov(F,J|B),

and Xm=−Cov(F,X S_W|B) because derivative of the conditional Gibbs normalization subtracts the conditional action derivative mean (X F=0). Thus b=E[Xm]. A projected score is not an arbitrary direct contact with the bare source. A local Gibbs extension that nearly cancels J−g can also suppress the desired b by Cauchy–Schwarz, unless it acts on the source. A conditional Poisson construction making that residual zero with away-source support would make b exactly zero. For a hard-quantized forecast/score use ordinary conditional overlap, not a derivative through discontinuous labels.

Now choose an EXACT guard/separator set Z of links: conditional on the already fixed B and Z, the interaction graph (plaquette supports) separates the support of F from that of J, with the differentiated cut-vector support on the correct side. Strict free buffers are required for all terms of a signed/filtered mark; if B contains both antipodal cuts, the separation must hold with both fixed. X is tangent to Z (does not vary guard data). Let M_Z=E[F|B,Z]. Then conditional Wilson Markov factorization gives Cov(F,J|B)=Cov(M_Z,E[J|B,Z]|B).

Marginal Haar integration/differentiation in B yields E[J|B,Z]=−X logρ(B,Z)−div_B X, and g=−X logρ(B)−div_B X. Here densities are ordinary joint/reference Haar densities, strictly positive at fixed finite cutoff. Their difference is −X logρ(Z|B). Combining the signs,

**b=E[(M_Z−m) X logρ(Z|B)].**              (2)

Equivalently if the exact guard makes M_Z independent of varying B at fixed Z in the direction X, this follows by differentiating m=∫M_Zρ(Z|B); without that geometry an additional derivative term appears in that route. Formula (2) requires true conditional separation, not just a coarsened guard given a finite label. A coarsening can reduce the Fisher norm but can destroy the exact conditional factorization.

## 4. Actual volume-free guard Fisher budget and chain

For this field define I_X(B)=E[|X logρ(Z|B)|²|B]. The score is exactly −E[X S_W|B,Z]+E[X S_W|B], so

E I_X = ||E[X S_W|B,Z]−E[X S_W|B]||²_2 ≤ E|X S_W|².       (3)

For one unit Haar tangent direction at a cut link, the derivative of each incident normalized plaquette trace is bounded by C sqrt(d_p), since real radial components do not contribute. Hence the ordinary bound on the right is O(β) by #36. For X a fixed plaquette-gradient field, its norm contains another local curvature factor ≤C sqrt(d_p0), so X S_W is bounded in fixed ordinary L^r by C_r uniformly β/volume, yielding E I_X≤C. The same holds for fixed bounded finite-local multipliers of this field. This is per local direction with fixed stencil; it is not a sum over physical surface area, nor is the normal-face moment automatically a marked spatial-cut #265 estimate. At a fixed compatible period a one-cut source with actual #250 L^q control can transfer these local moments by Hölder to the corresponding squared source weight, but full two-cut #265 only gives its specific marked deficit upper tails and does not license arbitrary Hölder reweighting.

Cauchy–Schwarz in (2) gives a precise ordinary upper |b|²≤E I_X · E|M_Z−m|²≤C Δ_guard for the plaquette-gradient field, Δ_guard the exact conditional forecast variance gain. In the reverse direction, an INDEPENDENT measured signed response |b|² supplies a lower Δ_guard≥|b|²/C. This is not an independent lower on b. For nested exact guard data Z_j, write G_j=E[J|B,Z_1,...,Z_j]. Differences G_j−G_(j−1) are −X logρ(Z_j|B,Z_<j) when X remains tangent to these guard data. Martingale orthogonality gives the sum of their squared norms ≤E Var(J|B) (or of X S_W since the divergence is B-measurable), uniformly for one bounded local field. The source conditional increments M_j split cross-pairings by the same nesting; their signs may cancel across levels. For a finite noisy guard label with positive conditional probabilities, its score is the conditional average of the exact guard score, so Fisher decreases; if p(z|B)≥p_*>0, its squared score sum is ≤p_*^−1 Σ_z |X p(z|B)|². That is useful only after controlling the lost separator information.

## 5. Remaining dynamical input

The actual signed score profile in #273 needs a nonnegligible norm relative to the same filtered/late reference D0 AND localization on a tangential window at scale t when x=λt². (2)–(3) identify the guard innovation and conditional Fisher response that would have to be controlled with the actual source. Small local score variance, nonzero bare innovation, a finite label floor, or even positive conditional covariance for some alignments do not supply either lower; section 1 prevents treating generic conditional association as available. Reflection-even scalar score seeds can moreover have exact odd-profile cancellations for an η-odd registered shear; use the actual shear-compatible dictionary and guard positions. All these are ordinary phase-averaged Wilson identities, not selected-phase gap statements. No mass gap.
