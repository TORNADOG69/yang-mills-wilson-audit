# Same-period whole-cut spin truncation of the actual Wilson marked numerator

20 December 2026. Follow-up to #250, #260, #263 and #265. This is an explicit source-relative finite-rank approximation at each cutoff, not a cutoff-uniform compactness theorem or mass-gap proof.

## 1. Site-cut finite rank via the polar factor

Use the finite Wilson site-cut transfer T=M Kβ M on the physical gauge-invariant space, elementary-step powers. As in #265, B=Kβ^(1/2)M has unitary polar factor U, B=U T^(1/2). Let n be the actual even time period and Z=Tr T^n. Take the same registered marked-cell A, even repeat count k and positive guards s,r≥1/2 with s+r=n/2−n/k. Write

J=T^s A T^r = B* U C U* B,    C=T^(s−1/2) A T^(r−1/2).

Define Q_J0 as the electric Peter–Weyl projection onto spins j_e≤J0 on EVERY spatial link in the link-reflection representation; it commutes with the local gauge action and Kβ. The finite rank candidate is

J_approx=B* Q_J0 U C U* Q_J0 B.

Its range and corange lie in the GLOBAL SITE function space M Ran(Q_J0), since B*=M Kβ^(1/2) and the convolution diagonal is nonzero on every finite spin. This is a finite span of weighted spin networks, not an assumption that the physical source is an analytic fixed-stencil pilot.

## 2. Average single-edge electric weight: no many-edge exponential cost

Let N be the number of spatial cut links. For each e use just that one-link electric strengthening weight E_e(j_e)=r_(j_e)(2β)/r_(j_e)(β) as in #265. It is ≥1, and log E_e≥c min(j_e²/β,j_e) for β≥1. Form the commuting positive average Ebar=N^(-1)Σ_e E_e. On Q_bad=I−Q_J0 at least one j_e>J0, so spectrally

Q_bad ≤ N exp(−v(J0)) Ebar,    v(J0)=c min(J0²/β,J0).

For every single e, #265's same-period strengthened transfer gives ||B* E_e B||_n≤C Z^(1/n), C≤2^(3/2). This is the Schatten norm of the positive sandwich, equal by singular values to the corresponding strengthened link-reflection transfer weight. No inverse of small vacuum amplitudes is used. The unbounded electric products are legitimate by the bounded factor E_e^(1/2)B (strengthened convolution), and the finite Ebar sum is handled as a positive quadratic form. Consequently by Schatten triangle and positive monotonicity,

||B* Q_bad||_(2n)^2 = ||B* Q_bad B||_n ≤ C N exp(−v(J0)) Z^(1/n).

Of course ||B*||_(2n)²=Z^(1/n), and inserting Q_J0 (an orthogonal projection) can only decrease this norm.

## 3. Actual same-period marked error

Telescope J−J_approx into its left Q_bad contribution and its right Q_bad contribution with left Q_J0 retained. On each use the half-step Schatten bound above and Hölder with reciprocal exponents 1/(2n),(s−1/2)/n,1/k,(r−1/2)/n,1/(2n), which sum to 1/2 as in #265. With R_k=(Tr|A|^k/Z)^(2/k),

||J−J_approx||_HS/√Z ≤ 2√(C N) exp(−v(J0)/2) √R_k.         (1)

This bounds the ACTUAL full two-cut marked forecast in L² on the antipodal ordinary law μ=K(x,y)^2/Z, provided the ORIGINAL K=T^(n/2) denominator is retained: ||(J−J_approx)/K||_(L²μ)=||J−J_approx||_HS/√Z. No replacement of registered Pq, no shortened-period partition-function ratio, no one-cut approximation and no ground state inversion. At a fixed suitable physical period the same registered arity-k anchor gives R_k/D0 bounded under #250's hypotheses. To make (1) ≤ε√R_k, it suffices to choose

J0 ≥ C'[√(β log(C''N/ε²)) + log(C''N/ε²)].

In particular for N=O(a^−3) and β=O(log 1/a), J0=O(log 1/a) at fixed error. This is a controlled whole-cut truncation of the actual marked numerator, not a low-rank physical approximation uniform in continuum. Rank is at most [Σ_{j≤J0,2j integral}(2j+1)^2]^N ≤[C(1+J0)^3]^N, and gauge projection may reduce it. It still grows exponentially in the cut size. Nor is J_approx/K a finite local dictionary just because the numerator is finite rank: K is a full joint cut denominator. Any physical coarse dictionary or inexpensive numerical method must control additional structure.

As a separate spectral-band bound at each cutoff, normalize T by ||T|| (equivalent normalization of B), and take v with unit norm in the physical band T≥e^(−aΛ). Then B*U=T^(1/2) and ||B*||≤1, so

||v−B* Q_J0 Uv|| ≤ aΛ/2 + ||Q_bad Uv||.

The electric transfer norm estimates of #265 give the same union suppression of the last term: apply the positive E_e weight to Uv in the finite-energy band of That. This supplies a site-space approximation even for low-energy eigenvectors, not uniform finite-energy dimension.

## 4. A coarse marked-profile tightness result (not source retention)

At fixed suitable physical period, normalize the marked squared norm to a probability, D=||J||_HS²/Z>0, and require R_k/D bounded through refinement. On either or both original site cuts, form nonnegative Radon measures a³ Σ_p βd_p δ_(x_p), one point per spatial face. For link-reflection labels form instead a³ Σ_e log E_e(j_e) δ_(x_e), on the corresponding separate positive spin measure of #265. These are different representations, not a commuting joint classical law. For any fixed nonnegative continuous φ, tilt each site by θ_p=η φ(x_p)/||φ||∞ with fixed 0<η<1 and use (2) of #265, log R≤C Σ θ_p. For electric labels the elementary convex bound exp(θ log E)≤(1−θ)+θ E for 0≤θ≤1 permits subset expansion: positivity of the spin-label law and the subset bound (6) of #265 give the product bound ∏(1+(2^(3/2)−1)θ_e) times R_k/D. Consequently either positive measure M_a obeys

P_mark{M_a(φ)>C a³ Σ φ(x_e or p)+ε}≤ (R_k/D) exp(−η ε/(a³||φ||∞)).

Use the correct lattice orientation multiplicity in the Riemann sum. At each fixed compact physical cut the total mass is tight (φ=1), and every subsequential limit in the weak topology is supported on measures bounded above by C times physical spatial volume measure: apply the estimate to a countable dense collection of nonnegative continuous tests. This excludes marked macroscopic hot spots in these NONNEGATIVE profiles. It does not establish tightness of signed stress profiles, lower overlap, or distinguish a translated constant profile.

## 5. Why upper tails and finite rank do not yield global vacuum AC

A gauge-compatible comparison suffices to demonstrate the missing logical input. In a flat Abelian connection sector on a periodic spatial torus, a winding rotor θ∈S¹ is invisible to all contractible plaquette defects. Let the SAME positive normalized heat transfer be diagonal in the Fourier basis with eigenvalue exp(−a j²/β), ψ=1, polar unitary I. Its physical-energy band j²/β≤Λ contains N0∼√β Fourier modes as β grows. All their electric weights exp(c j²/β) are uniformly bounded, stronger than the corresponding doubling-step weight; magnetic defects vanish. The normalized vector f_N0=N0^(-1/2) Σ_{j=0}^{N0−1} exp(ij(θ−θ0)) has Fejér squared density. The arc E_N0 of radius N0^(-1/2) around θ0 has ordinary vacuum measure tending to zero but f_N0 weighted mass tending to one, since outside this arc the integral is O(1/(N0·N0^(-1/2))). This is a constrained Gaussian/flat-rotor comparison, NOT an isotropic SU(2) Wilson counterexample. It shows why even in one aligned representation upper control of both magnetic defects and electric weights can coexist with rare smooth collective information and growing band dimension. #260's global row-angle issue needs more than local tail control; no uniform global AC follows from (1).

Magnetic site-cut and electric link-reflection projections can be composed as contractions after pulling back electric projections by U; a telescope bounds the resulting HS approximation by the sum of their source-relative tail errors, no commutation needed. This can preserve a previously calibrated signed pilot overlap but does not prove that overlap is positive. Likewise selecting finitely many fixed physical linear pilots cannot universally retain a growing low-momentum stress direction (even free quadratic models); scale-adaptive pilots need independent physical source approximation.

**Remaining:** actual physical coarse retention of the selected propagated shear, uniform late two-reading contraction, and global vacuum-relative row angle. No mass-gap claim.
