# A same-ring two-cut sign comparison for Wilson shear

19 December 2026. Follows [#209](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/209), [#210](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/210), [#225](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/225), and [#226](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/226).

**Status:** exact finite-lattice identity and sufficient condition. No cutoff-uniform signed comparison or continuum gap is proved.

## Wilson ring and physical slab buffers

Let K be the ground-state normalized reversible Wilson transfer, PSD on its slice Hilbert space, with symmetric transition densities p_j relative to the stationary law. Let P be the raw lattice period, H=floor(P/2), w the transfer span of the real Hermitian shear slab S, N=P−2w the free period, and k=2h the filter step in lattice units. Consider u with integer α=(u−k)/2, and let γ=H−α−w−k. Use buffered placements [α,α+w] and [α+k,α+k+w] strictly inside [0,H−h]. The signed difference Q of their path observables has half-bridge numerator V=K^α[S,K^k]K^γ, which represents a path of actual length H. Moving both cuts left by h changes the two padding powers by +h and −h.

Write C*=(X0,X_(H−h)), C0=(X0,X_H), C1=(X_(−h),X_(H−h)). All expectations below use the same Wilson ring. Put f=E[Q|C*], and f_i=E[Q|C_i]=E[f|C_i] by temporal Markov shielding. Each f_i is the appropriate bridge numerator divided by p_H. A common multiplicative normalization of the filtered correlation is immaterial; use F(t)=B(t−k)+B(t+k)−2B(t) with the same trace normalization.

## Compare mirror components, not separate forecast sizes

Let Θ reflect integer time by t↦H−h−t on the ring. It exchanges the two cut pairs and reverses the common inner arc. Write f_±=(f±Θf)/2 and a_±=E[f_±|C0]. For even P, the outer cut law has density p_H(x,z)^2/Z. Thus F(u)=||a_++a_−||² and F(u+k)=||a_+−a_−||²; subtracting gives 4〈a_+,a_−〉 exactly. Equivalently the difference equals E Var(f|C1)−E Var(f|C0).

For odd P=2H+1, the original filtered trace is Tr(V K V*)/Z. It is the seam bilinear expectation of f0(x,z)f0(x,y) under density p_H(x,z)p_1(z,y)p_H(y,x)/Z. The corresponding right-seam operator S_R acts on the original cut pair by sampling y given x,z, with conditional density p_1(z,y)p_H(y,x)/p_(H+1)(z,x). It is reversible for the cut marginal and PSD: its quadratic form integrates a K quadratic form of the function p_H(x,·)a(x,·), for each x, divided by Z.

Use the *left* seam on the shifted half. Θ maps this to the right seam on the original half. The shifted left seam puts one extra transfer step on the left of the squared insertion, corresponding to F(u+k+1), not F(u+k). The same comparison now reads F(u)=||a_++a_−||²_S and F(u+k+1)=||a_+−a_−||²_S, with 〈a,b〉_S=〈a,S_R b〉. In particular, for v=u+k+(P mod 2),

    F(u)−F(v) = 4〈a_+,a_−〉_S,

where the seam metric is the ordinary cut metric when P is even. For odd P, log-convexity implies F(u+k)/F(u)≤[F(v)/F(u)]^(k/(k+1)); the extra reading must have valid buffers. The comparison is stated on the indicated integer-padding subgrid; do not replace half-integer powers by Markov kernels. The cutoff application needs the ordered late-watchpoint quantifiers of #210.

## A sufficient test and a control

Let E=||a_+||²_S+||a_−||²_S and X=2〈a_+,a_−〉_S. If E>0, a uniform X/E≥c>0 implies F(v)/F(u)≤(1−c)/(1+c). No separate small far-cut forecast is needed. A potential certificate projects a_± onto finitely many gauge-invariant cut tests in the seam metric and subtracts the product of the two residual norms from the projected cross term. The moments are signed correlations in the same Wilson ring. No positive uniform certificate has been obtained.

Separate one-cut errors can be too strong. A toy of two independent binary chains A and B with transfer eigenvalue λ=1/2 uses the time-even slab B₂(A₁A₃−λ²) and its translate by k=4. As even P grows, the one-cut norm is of order λ^P, while the common-inner two-cut forecast at separation L=P/2−2 has norm at least order λ^L on an event of limiting positive probability. This follows by computing the binary bridge conditional product: the centered A factor on equal inner endpoints is (1−λ⁴)λ^(L−2)/(1+λ^L), versus (1−λ⁴)λ^(P−2)/(1+λ^P) on one cut. Thus the relative extra forecast can grow despite strong one-cut decay. This does not disprove a Wilson comparison.

The reflected seam identity was checked in 22,005 exact finite-chain cases, including 9,585 odd periods. The displayed operator identity is the proof; those checks are not simulations of Wilson decay. **Open:** control the signed cross term uniformly for the actual Wilson shear.
