# Where a trace-only Ward argument fails

13 December 2026 · [Audit base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69)

This tests the use of a degree-four stress two-point function to bound every positive energy from below. There are two distinct limitations.

* Even with a conserved translation tensor the best universal factor multiplying the $J_{11}$ threshold is at most $1/2$.
* Replacing $J_{11}$ by $\Theta=\sum_a J_{aa}$ can lose *all* information on the bottom in other sectors. This holds even with a nonzero trace two-point function of strictly positive spectral threshold.

These are free-field tests of the structural inference. They make no counterexample claim about the Wilson dynamics, its operator content or its trace asymptotic.

## 1. Normalizations and translation flux

Use a real scalar in four Euclidean dimensions with mass $\mu\ge0$ and covariance

$$
 G_\mu(s,x)=\int\frac{d^3p}{(2\pi)^3\,2\omega_p}
                  e^{-\omega_p |s|+ip\cdot x},\qquad
 \omega_p=\sqrt{\mu^2+|p|^2}.
$$

All statements about composites below use Wick products at mutually distinct points. In the convention where the negative integral of the stress against the cutoff gradient gives the **positive** derivative in the enclosed coordinate, take

$$
 J_{ab}=-:\!\left[
  \partial_a\phi\,\partial_b\phi
 -\tfrac12\delta_{ab}((\partial\phi)^2+\mu^2\phi^2)
 +\tfrac16(\delta_{ab}\Delta-\partial_a\partial_b)\phi^2
 \right]\!:\ .
$$

The improvement is identically divergence free. The other terms have divergence $-:((\Delta-\mu^2)\phi)\partial_b\phi:$. For two external elementary fields at $u,v$ use $(\Delta-\mu^2)G_\mu=-\delta$. The distributional divergence in the stress coordinate $y$ of this three-point Wick contraction is

$$
 \delta(y-u)\partial_{u_b}G_\mu(u-v)
 +\delta(y-v)\partial_{v_b}G_\mu(v-u).
$$

This computation is well-defined since the two singular supports are disjoint. Integration against a window selecting $u$ gives exactly the required sign. For products of elementary fields sum over the two legs joined to the stress and the remaining pairings. For derivatives differentiate in the external coordinates with the window fixed. For Wick polynomials first split the external points, subtract internal contractions and take the coincidence limits within each cluster. A window constant near a cluster differentiates by joint translation there, which kills every internal subtraction coefficient. Convergence on the shell follows from the Wick formula with all remaining kernels smooth across distinct clusters.

Away from contact, $\Delta:\phi^2:=2:(\partial\phi)^2:+2\mu^2:\phi^2:$, so

$$
                          \Theta=\mu^2:\phi^2: .
$$

In particular a zero trace is compatible with nonzero translation flux.

## 2. Why the factor one half is attained

For $\mu>0$ the reflected covariance is the Gram form of the one-particle vectors $e^{-s\omega_p+ip\cdot x}$ in the displayed momentum measure, $s>0$. For Wick words the reflected pairings give symmetric tensor powers by summing permutations of cross contractions. Ordinary words are triangular sums of these vectors and lower-degree ones. Time evolution multiplies by the exponential of minus time times the sum of the particle energies. The vacuum is the unique zero-energy line. Positive energies start at $\mu$, approached already on a single field vector since any open ball at $p=0$ has positive weighted measure. The cone follows by the triangle inequality.

The spatial stress singleton has two particles. Evaluate its symmetric kernel, omitting the positive heat factors, at both momenta zero. Spatial derivatives vanish there. The two terms in the bracket with $\delta_{11}$ give $-\mu^2$ from the canonical part and $4\mu^2/6$ from the improvement. Thus $J_{11}$ has kernel $\mu^2/3$ there. By continuity there is positive spectral weight arbitrarily close above $2\mu$ and none below. The same threshold holds for $\Theta$ by its constant kernel $\mu^2$.

The bounded slab steps used for the transfer can also be checked directly here. At fixed arity, a boundary-to-boundary Wick expansion has internal contractions bounded at positive mutual spacing. Each remaining leg going to an external boundary has a one-particle factor given by a polynomial in momentum and energy times a heat factor with at least the prescribed margin. Uncontracted spectator particles propagate freely across the entire width. More explicitly, order each term with creation operators on the left of the spectator heat and annihilations on its right. Reserve a third of the minimum margin at each end as exterior heat, reducing the leg lengths and spectator time accordingly. Each remaining leg is uniformly square integrable by exponential damping. Products of $k$ annihilations after a fixed heat length are bounded using $\sqrt{n(n-1)\cdots(n-k+1)} e^{-cn\mu}$ on the $n$-particle space, and the creation bound follows by adjunction. This proves the fixed-word uniformity used in the argument for this massive example. No claim of a Wilson regulator for the example is needed.

## 3. A gapped trace in a gapless theory

Take the independent product of the massive scalar with a massless real scalar. Use the sum of their improved translation tensors. Wick factorization proves the same translation law, now for both species. The trace at separated points is still just $\mu^2:\phi_\mu^2:$, with threshold $2\mu$. But a singleton of the other field has spectral weight arbitrarily close to zero. In the same units its reflected heat correlation with insertion time one is exactly

$$
             \frac{1}{4\pi^2(2+s)^2}.
$$

The massless measure has no atom at zero momentum, so the vacuum remains unique. Direct inspection of the missing channel also works. For the massless $J_{11}$ take spatial momenta $(p,-p)$ with $p\ne0$ perpendicular to axis 1. In the bracket the canonical part is $-|p|^2$, the improvement $4|p|^2/6$. The resulting kernel is nonzero on neighborhoods with energy as small as desired.

For completeness, the fixed-word bound above does not require a particle-number cutoff in the massless case. For a damped leg $f$, both $f$ and $f/\sqrt{\omega}$ are square integrable in the one-particle measure, since near zero the radial measure is proportional to $r\,dr$. For $k$ annihilations, Cauchy–Schwarz in the removed variables bounds the squared norm by $\prod_j\|f_j/\sqrt\omega\|^2$ times the expectation of the sum over ordered distinct particle indices of products of $k$ energies. That sum is bounded by the $k$th power of total energy. The exterior heat controls this power, also for the product theory.

## 4. Implication for the Wilson route

The [translation shell](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Euclid/Stress.lean) uses all the components $J_{a0}$ for a time derivative. Controlling the trace alone leaves a conserved traceless part. In contrast, spatial polarization of $J_{11}$ and conservation at positive energy recover the whole tensor. The extra step needed for a trace-only strategy would be an independent exclusion of low-energy traceless stress weight in the actual selected theory. The examples also show why replacing the factor $1/2$ by one on the basis of Ward identities alone fails.
