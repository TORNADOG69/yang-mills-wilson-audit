# Why a time buffer doesn't by itself control an insertion

This is an obstruction to a generic inference, not a counterexample to Yang–Mills or a claim that actual Wilson states concentrate. It motivates a specific local bound to look for next.

## Counterexample

For β≥1 put π(A)=p=exp(−2√β) on a two-point space {A,B}, and Π f=Eπ f. For a fixed m>0 take H=m(I−Π), so T_t=exp(−tH)=Π+exp(−mt)(I−Π). It is a reversible Markov semigroup with strictly positive transition probabilities at t>0, vacuum 1 and gap m. Its stationary path law is reflection positive: condition on X_0, use reversibility and the conditional independence of past and future, and integrate the square of a conditional expectation. Sampling every a>0 gives the same properties for a discrete-time transfer with physical Hamiltonian H.

Let u=√β on A and zero on B, and let R=u²/β=1_A. Then Eπ exp(u)≤2 and ||R||_q=exp(−2√β/q)=O_q(β^-1) for every fixed q<∞. But the state f=(1_A−p)/sqrt(p(1−p)) is unit, vacuum orthogonal and satisfies H f=m f. At any fixed physical t>0,

    ⟨T_t f, R T_t f⟩ = exp(−2mt)(1−p),

which does not vanish as β grows. The bound also fails on arbitrarily large spatial boxes: take independent copies at each site with generator H_Λ=m Σ_x(I−Π_x) (Π_x averages only site x); the uniform gap is m, and observables on disjoint spatial sets factorize under the path law. Use f and R on one site. Thus even exact spatial clustering is not the missing inference for arbitrary low-energy states.

The proof can use the actual six-staple scalar error rather than the indicator. On A set D=1/√β and on B set D=0; this D is attainable for k=6 with five staples equal and one making cosine 1−D/5 with them. Write Z_1(t)=exp(t)z(t) as in the fixed-link note. Then β√(k²−2D)=βk−√β/k−1/(2k³)+O(β^-1/2) on A, and the log z difference is O(β^-1/2) by the bound |(log z)'(t)|≤C/t for t≥1. Thus the exact anchored absolute error on A tends to 1/(2k³); the moment bounds and the nonvanishing cutoff limit for the buffered form still hold. The synthetic dynamics are not a Wilson law.

## A sufficient local bound

Suppose a Wilson transfer comparison has a normalized stationary reversible Markov representation, with the insertion R a single measurable function of a local path segment between endpoints X_0 and X_s. Let G denote only the sigma-field of this local insertion's support. In the associated π-state representation, the buffered insertion form is

    E[ R · conjugate(T_t f(X_0)) · T_t g(X_s) ].

Given |R|∈L^p of norm O(β^-1) for 1/p+1/q=1, it suffices that for both endpoints j∈{0,s},

    || E[ |T_t f(X_j)|² | G ] ||_q ≤ C ||f||²

at fixed physical t, uniformly in cutoff and volume. Weighted Cauchy–Schwarz reduces the bidirectional form to a product of two diagonal expectations; condition on G in each, then apply Hölder. This yields a single-insertion form bound O(β^-1). The condition is local, weaker than requiring a global L²→L^(2q) estimate. For a slice multiplication and a low-energy spectral projection one can instead test the same local density condition on the projected states. The counterexample shows why an independent Wilson-specific argument is needed. This does not establish the representation for a particular blocking comparison, control a sum over all links, or produce a continuum gap.
