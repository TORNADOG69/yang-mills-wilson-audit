# Why straight coarse links lose the small-field property

13 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69) · Response to [#45](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/45) on the straight links of [#27](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/27)

At long enough blocking lengths, the joint distribution of any fixed number of straight coarse links approaches independent Haar, even conditionally on the rest of the lattice outside their interiors. In particular it cannot stay concentrated on small adjoint curvature. The relevant scale in the sufficient mixing condition is linear in the bare coupling. A separate quantitative lower bound gives the perimeter dependence of the cost of a large square rotation before this regime.

Use the original four-dimensional periodic $\mathrm{SU}(2)$ Wilson probability with $\beta\ge0$ and $E(g)=1-\operatorname{Tr}(g)/2$. Write $\theta(g)\in[0,\pi]$ for its class angle and $e(g)=\|\operatorname{Ad}g-I\|=2|\sin\theta(g)|$. All sides in the statements below are at least three times the loop side in fine units.

## 1. A lower bound from two opposite shifts

Take a square of side $h\ge1$. Leave just one full side free and freeze every other fine link. No plaquette meets two of these $h$ links. For $0<\varepsilon\le1$ let $a=\arcsin(\varepsilon/2)$. Then uniformly over the frozen values,

$$
 \boxed{\displaystyle
 \Pr\{e(U_C)>\varepsilon\mid\text{frozen}\}
 \ge \frac1{1+\exp(27\beta a^2/h)} .} \tag{1}
$$

Orient the loop to start with the selected side in the positive direction and write its successive links $g_1,\ldots,g_h$ and prefixes $X_i=g_1\cdots g_i$ with $X_0=I$. For a fixed Pauli axis take $v=\exp(3ia\sigma_3/h)$. Map

$$
 g_i\longmapsto X_{i-1}^{-1}v^{\pm1}X_{i-1}g_i
$$

with a common sign, using the *original* prefixes. These triangular maps are bijections preserving conditional product Haar. The transformed prefixes are $v^{\pm i}X_i$. Consequently both mapped holonomies are outside the two central caps $\min(\theta,\pi-\theta)\le a$ if the original holonomy is inside. Indeed each new central distance is at least $3a-a=2a$, since $3a\le\pi/2$ and the quotient by the center has the induced bi-invariant distance.

For each of the $6h$ affected plaquettes the arithmetic mean of the two new normalized traces is exactly $\cos(3a/h)$ times the old normalized trace, even for an inverse occurrence. This uses the fact that the conjugating prefix is common to the two rotations. The mean action increase before multiplication by $\beta$ is bounded above by $6h(1-\cos(3a/h))\le27a^2/h$. The arithmetic mean of the two new densities is at least the original density times $e^{-27\beta a^2/h}$ by the arithmetic-geometric mean inequality. Integrate over the small-field event. Each image lies in its complement and each map preserves Haar. The two images need not be disjoint. This proves (1).

In particular take $m$ squares with disjoint boundary links. Conditioning on a side of one at a time, the other tests are measurable on the frozen links. Hence the probability that all are small is at most $(1+e^{-27\beta a^2/h})^{-m}$. At fixed $\beta$ even global smallness on **fine** plaquettes fails with probability tending to one in growing volume. A grid of step three in each coordinate, using one orientation, already supplies a family of order the volume. For an individual large square the exponent in (1) has order $\beta\varepsilon^2/h$. In the range $\sqrt\beta\,\varepsilon\gg h^2$ the upper tail by averaged fillings has the same scale up to numerical constants. No assertion of a sharp coefficient is made.

## 2. Conditional mixing of a whole aligned coarse lattice

Take $H\ge3$ dividing every side. For any subset of distinct positive links of the aligned coarse lattice, designate the interior $H-2$ fine links of each straight segment, omitting the first and last links. Freeze the remaining fine links. The coarse lattice can have any common translated origin.

No elementary face contains two designated links. Parallel fine links in different straight lines are at least $H$ apart transversely, and two edges of the same line cannot be opposite sides. If two designated links are perpendicular and share a plaquette, they meet at a vertex. The intersection of the underlying coarse coordinate lines is a coarse vertex, and no designated edge is incident on one. This proves the assertion also at periodic seams.

Conditional on the frozen links, all designated variables are therefore independent. Each has a Haar density on the unit quaternions proportional to $\exp(\kappa m\cdot g)$, where $m$ is a unit quaternion, $0\le\kappa\le6\beta$. This follows by summing the six fixed staple sources. A zero source gives uniform Haar. The independent coarse products have conditional densities $f_e$ with

$$
 \boxed{\displaystyle
 \|f_e-1\|_\infty\le B(s),\qquad
 s=\frac{H-2}{1+6\beta},\qquad
 B(s)=\frac{1+e^{-s}}{(1-e^{-s})^3}-1 .} \tag{2}
$$

To prove (2), a single designated link is a translate of the central density with multiplier $I_{j+1}(\kappa)/I_1(\kappa)$ at twice-spin $j$. Translations and the fixed endpoint factors give unitary matrices. For $\kappa>0$ the consecutive ratios $r_l=I_{l+1}/I_l$ obey

$$
 r_l'=1-r_l^2-(2l+1)r_l/\kappa,\qquad
 r_l<\exp[-\operatorname{arsinh}((l+1/2)/\kappa)].
$$

Indeed the positive stationary root on the right increases in $\kappa$ and near zero $r_l\sim\kappa/(2l+2)$ lies below it. At a first contact the derivative of the ratio is zero, impossible. With $\operatorname{arsinh}(x)\ge x/(1+x)$ this yields $r_l\le e^{-1/(1+6\beta)}$ for $l\ge1$. For zero concentration the nontrivial multipliers vanish. A product of $H-2$ independent link laws then has Fourier operator norm at most $e^{-js}$ for $j\ge1$. By absolute Peter–Weyl inversion the sum of the uniform bounds is $\sum_{j\ge1}(j+1)^2 e^{-js}=B(s)$. The same argument bounds the density for a loop made of $l$ distinct coarse links by $B(ls)$ relative to one, allowing inverse orientations.

For $m$ distinct links the total variation distance from independent Haar is at most $mB(s)/2$ by telescoping the product. Alternatively the conditional joint density lies between $(1-B(s))_+^m$ and $(1+B(s))^m$. These statements also hold after averaging over any distribution of the frozen links. At a fixed number of coarse cells, $H/(1+\beta)\to\infty$ thus washes out **all** dependence of the straight links in total variation. For growing counts the sufficient condition here is $m e^{-s}\to0$. No such size condition is needed for the next block statement.

## 3. Local failure in the long-link regime

Let good blocks require, among their tests, one aligned square of side $H$ anchored at the block's lower corner in the fixed $12$ plane with $e(U_C)\le\varepsilon$. Requiring all translated tests as well can only decrease the probability. The Haar probability of this adjoint event for $0<\varepsilon<2$ is

$$
 p_\varepsilon=\frac{2a-\sin(2a)}{\pi},\qquad a=\arcsin(\varepsilon/2),
$$

by integrating $(2/\pi)\sin^2\theta$ in both central caps. It vanishes cubically as the threshold decreases.

Among any prescribed $m$ such blocks choose at least $m/5$ with edge-disjoint test squares. A test meets at most four others of this orientation along an edge. The chosen holonomies are independent conditional on the frozen variables in Section 2. By (2),

$$
 \Pr(\text{all prescribed blocks good})
 \le \min(1,(1+B(4s))p_\varepsilon)^{m/5}.
$$

In fact a stronger argument avoids the loss five. On each aligned plane of fixed transverse coordinates, take the selected plaquettes as faces of a two-dimensional torus. For any proper subset there is an ordering obtained by peeling faces adjacent to the unselected complement in the dual graph. When the whole plane is selected, discard just one face first. The full dual grid is connected, so every subsequent peeled face has an edge shared with no remaining face. Integrate the variable on that edge using its own conditional density bound. For fixed other coarse links the event on that face has Haar probability $p_\varepsilon$ in this variable. Every full plane has at least nine faces. Thus, with no edge-disjoint thinning,

$$
 \Pr(\text{all prescribed blocks good})
 \le \min(1,(1+B(s))p_\varepsilon)^{8m/9}. \tag{3}
$$

In the peeling argument each integration drops the test just bounded, so an edge appearing earlier does not cause a dependence in the remaining integrand. Planes at different transverse positions are disjoint. This conditional proof is uniform in the torus sizes.

For example, if $\varepsilon=0.02$ and $s\ge3$, then $6400((1+B(s))p_\varepsilon)^{8/9}<1$. Counting connected sets of $m$ blocks through a root by at most $80^{2(m-1)}$ walks shows that even the **good** component of a fixed block has an exponential size tail in this regime. If testing only scales through $H/L$ in a multistep comparison, the argument applies at that smaller scale and to any subset of its aligned anchor sites. One must check the actual threshold and size at the tested scale.

## Limitation

These results preclude treating bare straight products as uniformly small effective backgrounds across all blocking lengths. They do not apply automatically to smeared or optimized background fields. They do not imply that renormalized gauge-invariant correlations vanish, that the continuum has independent links, or that a physical mass gap exists or fails. In particular the harmonic analysis used here is conditional on microscopic links. It is unrelated to a spectral lower bound on the physical transfer. A multiscale proof still needs control of the effective interactions and the centered periodic observables in the selected construction.
