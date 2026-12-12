# Inhomogeneous Wilson deficit sources and sharp rates for many stars

12 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69)

## Comparison on the original torus

Consider any rectangular periodic four-dimensional lattice with all sides at least three. Use normalized Haar measures. Put $E(g)=1-\tfrac12\operatorname{ReTr}g$, $E_p=E(U_p)$ and $z(b)=\int e^{-bE(g)}\,dg$ on $\mathrm{SU}(2)$. For a homogeneous coupling $\beta>0$ the following comparison holds for **arbitrary** deterministic sources $0\le s_p\le\beta$,

$$
 \boxed{\displaystyle
 \mathbb E_\beta\exp\Big(\sum_p s_p E_p\Big)
 \le\prod_p \frac{z(\beta-s_p)}{z(\beta)}
 \le\prod_p(1-s_p/\beta)^{-3/2}.} \tag{1}
$$

The first bound is finite even at full deletion. No separation, dyadic size or lower bound on side length depending on $\beta$ is used. The first comparison also allows different positive baseline couplings for each of the six orientations, replacing $\beta$ everywhere at face $p$ by the corresponding constant. This is a statement about partition function ratios. It does not assert stochastic domination of the joint distribution or positivity of individual connected correlations.

### Proof

On one link let $k_b$ be convolution with $e^{-bE}$, including its scalar normalization. Then for $0\le b\le B$,

$$
 0\le k_b\le \frac{z(b)}{z(B)}k_B .
$$

Indeed the Peter–Weyl multipliers of $k_b/z(b)$ at spin $m/2$ are $I_{m+1}(b)/I_1(b)$. Integrating the character $\sin((m+1)\theta)/\sin\theta$ against $(2/\pi)e^{-b(1-\cos\theta)}\sin^2\theta\,d\theta$ and dividing by dimension gives this using the cosine integral and Bessel recurrence. The ratio is a product of consecutive ratios $r_j=I_{j+1}/I_j$ for $1\le j\le m$. Each is increasing by $r'_j=1-r_j^2-(2j+1)r_j/b$. Its derivative is positive near zero by the power series, and a first zero of the derivative would have $r''_j=(2j+1)r_j/b^2>0$, a contradiction. Use continuity at zero. See also [the pinned link calculation](Wilson-Centered-Link-Norm-2026-12-09.md).

Let $Z(s)$ denote the partition function with couplings reduced by $s$. Choose any axis as time, of length $n$. On the spatial gauge-invariant Hilbert space let $M_t$ multiply by the square root of the modified spatial weight at slice $t$, and $K_t$ be the tensor product of the modified temporal convolutions in slab $t$. Write $K$ for the unmodified temporal product. The transfer identity gives

$$
 Z(s)=\operatorname{Tr}\prod_{t=0}^{n-1}M_t K_t M_{t+1},\qquad M_n=M_0 .
$$

To see the restriction explicitly, integration over the time links in a slab acts by averaging the gauge transformation on the next configuration. All the spatial multipliers are invariant and the convolutions commute with the simultaneous gauge action, since each link kernel is invariant under common left and common right translation. The single-slab projection therefore commutes through all factors and the trace restricts as stated. The products are trace class by the positive convolution spectra with summable multiplicities at finite coupling (also immediate from the Bessel series). No symmetry between the two endpoint weights is needed.

By the link estimate, $0\le K_t\le R_t K$ with $R_t=\prod_{p\text{ temporal in }t} z(\beta-s_p)/z(\beta)$. For the Schatten norms, Hölder and splitting at $K_t^{1/2}$ give

$$
 \|M_t K_t M_{t+1}\|_n
 \le \|M_t K_t M_t\|_n^{1/2}\|M_{t+1}K_t M_{t+1}\|_n^{1/2}
 \le R_t\,\|M_t K M_t\|_n^{1/2}\|M_{t+1}K M_{t+1}\|_n^{1/2}.
$$

The last inequality is eigenvalue monotonicity of the positive sandwiches. In particular we never multiply noncommuting operator inequalities inside a trace. Apply trace Hölder across the $n$ factors to get

$$
 Z(s)\le \Big(\prod_t R_t\Big)\prod_t Z(s^{[t]})^{1/n}. \tag{2}
$$

Here $s^{[t]}$ vanishes on temporal faces and repeats the spatial sources of slice $t$ on every slice. Indeed its partition function is $\operatorname{Tr}(M_t K M_t)^n$.

Induct on the number of orientations carrying a nonzero source. Pick a direction incident to one of them. Each new array in (2) has strictly fewer such orientations and the background couplings are unchanged. Divide by $Z(0)$ and apply induction. The replicated spatial factors appear $n$ times each under the $1/n$ power, so every original spatial source contributes its ratio exactly once. The temporal factors have already been paid. This proves the first inequality. For the second, $b^{3/2}z(b)$ increases with $b$, by substituting $y=bE$ into the Haar density proportional to $\sqrt{E(2-E)}$. This proves (1).

### Consequences for nonlinear defects

Write $X_p=\beta E_p$. For any nonnegative factors $F_i$ supported on face sets $A_i$, if $F_i\le a_i\exp(\sum_{p\in A_i} t_{ip}X_p)$ with $a_i,t_{ip}\ge0$ and $t_p=\sum_i t_{ip}<1$, then

$$
 \mathbb E_\beta\prod_i F_i\le \prod_i a_i \prod_p(1-t_p)^{-3/2}. \tag{3}
$$

For instance, for arbitrary $0\le\epsilon_p(1+2\beta)\le1/4$,

$$
 \log\mathbb E_\beta\exp\Big(\sum_p\epsilon_p(X_p+X_p^2)\Big)
 \le C\sum_p\epsilon_p .
$$

Indeed $e^{\epsilon_p(X_p+X_p^2)}-1\le C\epsilon_p e^{X_p/2}$ by the mean value bound. Expand the product of one plus these increments and apply (3) to each subset. This gives the quadratic pressure estimate directly for nonuniform sources, extending the geometry of [the earlier calculation](Wilson-Quadratic-Pressure.md).

For any $m$ distinct faces, the upper tail of the average of the $X_p$ at level $v>3/2$ is at most

$$
 \exp[-m(v-3/2-(3/2)\log(2v/3))] . \tag{4}
$$

Use the common tilt $1-3/(2v)$. This pays for each distinct face. For example, the event that a given connected set of $m$ plaquettes all have $E_p\ge u$ has this bound with $v=\beta u$. Summing over rooted connected sets costs at most $\Delta^{2(m-1)}$ for any chosen face adjacency of maximum degree $\Delta\ge2$, by walking around a spanning tree. No independence or unrestricted boundary comparison has been assumed.

## Sharp rate for specified stars, uniformly in their number

For a link $e$ let $A_e$ be its six incident faces. Take any $k\ge1$ links whose stars share no **links of their face boundaries**. This stronger separation is used only for this lower bound. For every fixed $0<u<2$,

$$
 \lim_{\beta\to\infty}
 \frac{-1}{6k\beta}\log
 \Pr_\beta\{E_p\ge u\text{ for every }p\in\bigcup_e A_e\}=u . \tag{5}
$$

The convergence is uniform in the rectangular torus, $k$ and positions satisfying the hypothesis. The number $k$ can grow without a rate constraint. Equation (4) supplies the lower bound on the negative logarithm. For the reverse direction fix $\eta>0$ with $u+2\eta<2$.

First require all $6k$ faces to have $\|U_p-I\|_{\rm op}\le\eta$. We show the probability of this requirement is at least $\exp[-o_\eta(\beta) k]$ uniformly, where the little-oh is for fixed $\eta$ as $\beta$ grows. A given star fails with probability at most $q=6\cdot2^{3/2}e^{-\beta\eta^2/4}$ by (1). With probability at least $1-\sqrt q$ at most $\sqrt q\,k$ stars fail by Markov. Hence there is a fixed subset $J$ of at most $\sqrt q\,k$ stars such that every star outside $J$ passes with probability at least $(1-\sqrt q)2^{-k}$. This follows by a union bound over choices of the subset.

Condition on all links except those in the boundaries of the stars in $J$. Passing outside $J$ is measurable in the conditioned links. For each remaining link require a ball of radius $\eta/4$ around the identity, sufficient by telescoping. There are at most $24|J|$ such links and at most $144|J|$ affected faces. The conditional probability of the balls is at least

$$
 b_\eta^{24|J|}\exp(-288\beta |J|),
$$

where $b_\eta>0$ is the Haar probability of one ball. This follows by deleting all constant exterior factors and bounding the remaining normalizing integral by one. Multiplication by the preceding probability proves the requirement, also when $J$ is empty.

Now multiply each selected central link on the left by one fixed group element $g$ with $E(g)=u+\eta$. Each affected plaquette is cyclically equivalent to $g^{\pm1}$ times a cyclic representative of the original plaquette. The latter remains within $\eta$ of identity by conjugation invariance. Thus each affected deficit lies in $[u,u+2\eta]$ and no other face changes. The map preserves product Haar and increases the action by at most $6k(u+2\eta)$. The image of the simultaneous good event proves the required lower probability bound upon taking $\beta\to\infty$ and then $\eta\downarrow0$.

If only the **average** over the $6k$ faces is required to exceed $u$, (5) holds with just disjoint face sets. Indeed (1) gives $\mathbb E E_p\le3/(2\beta)$ by the right derivative at zero. Hence the average of $\|U_p-I\|_{\rm op}$ is at most $\eta$ with probability tending uniformly to one by Jensen and Markov. The same multiplication argument controls the average transformed deficit within $\eta$ of $u+\eta$ and suffices without conditioning on any collars.

## Scope

These rates concern large bare plaquette deficits. In particular (5) rules out a strictly larger universal exponent per face, even on sparse disjoint sets. It does not determine the rate for an isolated single plaquette subject to the lattice Bianchi relations. None of (1)–(5) provides an estimate on connected correlations of two remote sets after subtracting their interacting means. The initial Wilson measure is essential to (2). An effective law after blocking would require a new comparison. The missing physical step remains a uniform estimate at fixed physical separations for centered observables generating the selected continuum space, through refinement, the infrared sequence and phase selection.
