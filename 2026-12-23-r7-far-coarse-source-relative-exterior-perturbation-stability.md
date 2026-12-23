# Source-relative exterior perturbation stability for the first-block far-coarse witness

Status: exact probability comparison, conditional on actual marginal local density control. Independently checked. This is a quantitative acceptance interface for the first microscopic source witness, not M53's robust unmarked full-lattice gap.

Let (P,O,V) be the actual original Wilson experiment of the far-coarse witness theorem, with interior source support, O the physical exterior of an intermediate pinned contractible cube, and V=V_far the coarse output whose ancestor footprint is outside that cube. Then conditional on O the source and coarse noise/output are independent (true raw Wilson locality and normalized unused tags). For m(O)=E[P|O], any bounded real g(V) gives E[P g]=E[m g]. Suppose the actual fixed microscopic theorem provides
  Var(m)≤C_m S,  |Cov(P,g)|≥c sqrt(S Var(g)),  Var(g)>0,
where S is the matched running Gram (β^-2L^-8 times the chosen source weight scale, or β^-2 b²L^-10). Assume the finite cutoff old law has positive variance.

## Exact robust density comparison, without raw source variance

Consider a modified law preserving conditional independence P,V given full O, with the same conditional law of P given O (e.g. perturbations confined to exterior, not intersecting active interior) and same conditional V kernel. Fixing only the conditional marginals without conditional independence is not sufficient. Assume the modified joint LAW of (boundary shell O_loc,V) compared to base, after integrating all other exterior variables, has density w with |w−1|≤ε<1. It suffices that O_loc includes all links on which m depends; no full-volume density bound needed. Equivalently a normalized log density ratio ≤η gives ε=e^η−1. Let m0=m−E m, g0=g−E g centered under base. Then
 Cov_new(P,g)=E[w m0 g0]−E[w m0]E[w g0].
Hence
 |Cov_new(P,g)−Cov(P,g)| ≤ (ε+ε²) sqrt(Var(m) Var(g)).
The second term uses E[w m0]=E[(w−1)m0] and Cauchy. Also Var_new(g)≤(1+ε)Var(g) by evaluating the old mean in the variance infimum. Therefore
 Var_new(E[P|V]) ≥ [c−(ε+ε²) sqrt(C_m)]_+² S/(1+ε).
Choose ε small relative c/√C_m, independent cutoff/volume in the actual microscopic class. The result controls loss relative to the CALIBRATED near forecast scale, not the raw UV variance. Source centering shifts under the new law handled by covariance. Same statement works on physical orbit observables.

If modified conditional source mean m' differs from m, and ||(m'−m)−E_new(m'−m)||_{L²(new)}≤η_s sqrt S, the mixed covariance lower loses at most η_s sqrt(S Var_new(g)). Thus explicit additional conditional-source perturbation bound suffices, no assumption full raw P comparable to S. A small local action perturbation touching source interior does not automatically meet this condition: exact normalized contact interpolation or matched source-renormalization must supply it. A modification of the stochastic coarse kernel can instead be compared on joint (m,V) using the same density or actual source-weighted residual conditions. Arbitrary singular deterministic block not covered.

## Interpretation

For a strictly exterior perturbation the conditional Markov mean is exactly unchanged. This may help preserve actual source retention across class/local-polymer changes once the boundary-shell plus far-output marginal is quantitatively close, even if the complete exterior volume is large. It does not prove that RG produces that marginal closeness, that local analytic polymer norm implies it in the crossover, or that the compensated B is small. The full twist/complex source microscopic results address conditional local blocks; transferring to ordinary coarse output requires exact retained/reconstructed shell or actual coarse witness. A robust unmarked gauge-theory gap in M53 asks far more than this first-block variance retention. No continuum claim.
