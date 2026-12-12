# Centered Wilson plaquette correlations at the typical fluctuation scale

13 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69) · Follows [#36](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/36) and the question at the end of [#44](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/44)

Here is a centered calculation for the **bare** isotropic Wilson law in four dimensions. It compares the full collection of scaled plaquette energies to a common Gaussian model, uniformly over displacements and without a growth condition relating coupling to side lengths. The seam variables between boxes matter. Paying for all cut links separately in only the lower partition estimate would leave a loss of order $\log\beta$ per cut and would restrict the joint limit.

## 1. Statement

Take any rectangular periodic torus with $V$ sites and minimum side $N$. Use probability Haar measures and $\beta>0$. For each positively oriented elementary face set

$$
 E_p=1-\tfrac12\operatorname{Tr} U_p,\qquad X_p=\beta E_p.
$$

Let $d$ be the ordinary real oriented link-to-face curl and $\Pi$ the orthogonal projection in counting measure on $\operatorname{im}d$ on the same torus. Let $G$ be three independent real centered Gaussian face fields of covariance $\Pi$. Choose an integer $2\le b\le N/3$ with $\beta\ge C_0 b^4$ for a sufficiently large numerical constant. Put

$$
 \eta=\frac{\log(2b)}b+\frac{b^2}{\sqrt\beta}+\frac{b^4}{\beta}.
$$

There is one coupling of the entire Wilson field with $G$ such that

$$
 \boxed{\displaystyle
 \sup_p\mathbb E\left|\sqrt{2X_p}-|G_p|\right|^2\le C\eta .} \tag{1}
$$

In particular, uniformly for **every pair** of faces, including coincident ones,

$$
 \begin{split}
 |\mathbb E X_p-\tfrac32\Pi_{pp}|&\le C\sqrt\eta,\\
 \boxed{\displaystyle
 \left|\operatorname{Cov}(X_p,X_q)-\tfrac32\Pi_{pq}^2\right|
 \le C\sqrt\eta .} \tag{2}
 \end{split}
$$

All constants here are numerical. Any fixed joint polynomial moment has the corresponding additive error with a constant depending on the polynomial. Neither statement needs a spin truncation. One can take $b=\lfloor\min(N/3,\beta^{1/6})\rfloor$ eventually in the joint limit $N,\beta\to\infty$.

The two centerings in (2) use the actual Wilson means and the actual Gaussian means, respectively. For example the projection between faces in planes $12$ and $34$ vanishes exactly. The estimate then controls the covariance left after cancellation. A logarithmic estimate on their joint tail would not give this bound.

## 2. Open boxes and the original Wilson moments

We use [the arbitrary-source product bound](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/36) in two places. First, on any of the tori here,

$$
 \mathbb E e^{X_p/2}\le2^{3/2},\qquad
 \|\theta(U_p)\|_{L^j}\le C_j/\sqrt\beta \quad(1\le j<\infty), \tag{3}
$$

since the class angle satisfies $\theta(g)\le C\sqrt{E(g)}$. Second, on a coarse rectangular torus with $K$ sites and minimum side at least three the ordinary Wilson partition function satisfies

$$
 Z_c(\beta/b^4)\le b^{36K}Z_c(\beta). \tag{4}
$$

This uses $6K$ faces at relative tilt $1-b^{-4}$. No comparison of a blocked measure with a Wilson law is required. These two applications rely on normalized single-link multiplier monotonicity followed by trace Hölder in successively chosen time directions, as detailed in #36.

Partition each spatial and temporal ring into $\lfloor N_i/b\rfloor\ge3$ intervals of lengths in $[b,2b]$ where $N_i$ is its own length. Take the resulting $K$ product boxes. Call a positive link cut if it crosses to the next interval, and a face cut if it uses a cut link. There are $M=O(V/b)$ cut links and $O(V/b)$ cut faces, with $K\le V/b^4$.

Use the tree in each open box consisting of positive noncut edges in direction $i$ whose earlier local coordinates are all zero. Each nonroot vertex has a unique parent obtained by reducing its first positive coordinate. Set these tree edges to identity by a vertex gauge with the box corner fixed. Conditional on tree coordinates under product Haar this rotation preserves product Haar on the other edges. The transformed integrand is independent of the initial tree variables, which integrate to one. This is the open-box gauge used in [the pressure calculation](Wilson-Signed-Line-Pressure-2026-12-12.md).

Write the internal free links as unit quaternions $\exp A_e$ in the imaginary quaternion convention, $|A_e|<\pi$. Set $A=0$ on tree links. The density in these logs is $c_0 J(A_e)$, $c_0=1/(2\pi^2)$ and $J(A)=(\sin|A|/|A|)^2$. For an internal face take $z_p=U_p-I$ in quaternion coordinates in this gauge. Then

$$
 |z_p|=\sqrt{2 E_p},\qquad
 |z_p-(dA)_p|\le C\sum_{e\in p}|A_e|^2 . \tag{5}
$$

The second follows by Taylor expansion with uniformly bounded second derivatives on the closed coordinate balls. Regard $dA$ as purely imaginary. By moving a nontree link successively down its earlier coordinates one expresses its geodesic distance from identity as bounded by at most $6b$ face angles. At each move choose the first positive earlier coordinate. Both connectors of the face in that direction are tree edges, so the step is exactly a comparison of two parallel links. The same linear recursion controls any free coordinate by at most $6b$ ordinary curls. In particular $d$ on internal tree-fixed links is injective.

Let $\mathcal G$ be the unrestricted Gaussian on the internal real free coordinates with quadratic action
$Q=\tfrac\beta2\sum_{p\ {\rm internal}}|(dA)_p|^2$,
and write $Z_G$ for its integral against $\prod c_0\,d^3A_e$. Under $\mathcal G$ each scalar curl has variance at most $1/\beta$ since the scaled curl covariance is an orthogonal projection. Adding a nonnegative quadratic penalty preserves this upper bound by inverse order. Thus both under these Gaussians and under Wilson, by (3) and the recursion,

$$
 \|A_e\|_{L^j}\le C_j b/\sqrt\beta .
$$

Under Wilson the $L^2$ norm of the remainder in (5) is at most $C b^2/\beta$. Using the exact $z_p$ as reference yields

$$
 \mathbb E_{\rm W}|Q-S_{\rm int}|
 \le C V (b^2/\sqrt\beta+b^4/\beta), \tag{6}
$$

where $S_{\rm int}=\beta\sum_{p\ {\rm internal}} E_p$. For the Gaussian trials restricted below, the same bound follows using $dA$ as reference.

## 3. Matching the seam partition costs

Each box has four outgoing bundles of cut links. In a bundle all tails lie in one boundary hyperplane and the transverse coordinates form a three-dimensional open grid. The cut link at the three transverse zeros is the root $R_e$ of the bundle. The $4K$ roots are naturally the coarse link variables. Because the straight coordinate segments from the box corner are tree paths, each coarse root is the full straight link between successive corners in this gauge.

In each bundle take a spanning tree of the transverse grid rooted at zero. For every nonroot cut link select the plaquette joining it to its parent. The two transverse connectors are internal to the two boxes. Conditional on all internal links and the roots, replacing the other cut links by the corresponding oriented face holonomies is triangular in tree order and preserves product Haar. Write $S_{\rm sel}$ for the action on these $M-4K$ selected faces. With $z(t)=\int e^{-tE(g)}dg$ define a reference integral

$$
 Z_*=Z_G\,z(\beta)^{M-4K} Z_c(\beta/b^4).
$$

This is exactly the integral of $e^{-Q-S_{\rm sel}-S_c}$ in unrestricted internal log coordinates and cut-link Haar, where $S_c=(\beta/b^4)\sum_{p_c} E_{p_c}(R)$, using the same factors $c_0$ for internal coordinates. The unit quaternion exponential is defined for unrestricted logs for the connectors in $S_{\rm sel}$. The reference probability has internal marginal $\mathcal G$. Under the actual Wilson law, a coarse face holonomy is bounded in angle by the sum of at most $4b^2$ fine angles by the rectangular filling. Thus (3) gives

$$
 \mathbb E_{\rm W} S_c\le C K . \tag{7}
$$

A comparison in the other direction requires a partition **lower** bound. Let $\partial$ consist of internal free links lying on a boundary hyperplane of their box and put $R_\partial=\tfrac\beta2\sum_{e\in\partial}|A_e|^2$. Use the following independent trial variables.

* Internal logs have Gaussian action $Q+R_\partial$, restricted in each box to $|A_e|\le1$ for all its free coordinates.
* The roots have ordinary coarse Wilson law at coupling $\beta$.
* Each nonroot cut link is its root multiplied on the left by an independent Haar variable restricted to the angular ball of radius $\beta^{-1/2}$.

We spell out the costs to track uniformity. The penalty reduces the Gaussian integral by a factor whose negative log is at most
$\tfrac12\sum_{j\in\partial_{\rm real}}\log(1+\beta\operatorname{Var}_{\mathcal G} A_j)\le C(V/b)\log(2b)$
by the Gaussian determinant formula and Hadamard's inequality. Each penalized coordinate now has variance at most $1/\beta$ by the penalty itself. The probability that any free log in one box exceeds one is at most $C b^4 e^{-c\beta/b^2}$ by the previous variance bounds and Gaussian tails. It is at most $1/2$ by the hypothesis on $\beta$. Restriction therefore costs at most $K\log 2$ in negative log, and all the local moments used in (6) retain their bounds up to fixed factors by independence of the boxes. The internal log Jacobian costs in expectation at most $C V b^2/\beta$ since $-\log J(A)\le C|A|^2$ on the restricted balls.

For any cut face involving just one cut direction, the two cut edges are perturbations of the same root and the transverse edges lie on boundary hyperplanes or are tree edges. Its angle has $L^2$ norm $O(\beta^{-1/2})$. For a cut face with both directions cut, the four cut links are perturbations of the four roots of a coarse face. Its root angle has the same bound by (3) applied on the ordinary coarse torus at $\beta$. Bi-invariance and the triangle inequality therefore give expected full cut action at most $CV/b$. This is why the boundary links can be integrated without paying for the absolute size of each root separately.

The Haar mass of each nonroot ball is at least $c\beta^{-3/2}\ge c' z(\beta)$ by the radial density. Jensen's inequality on this trial measure, dropping the nonnegative contributions from the trial penalty and coarse action in the log density ratio, gives for the full partition integral

$$
 \log Z_{\rm W}\ge
 \log Z_G+(M-4K)\log z(\beta)+\log Z_c(\beta)-CV\eta . \tag{8}
$$

In particular (4) implies $\log(Z_*/Z_{\rm W})\le C V\eta$. The $\log\beta$ costs of the nonroot links have cancelled, even if $\beta$ grows unusually fast relative to the period. The coarse integrals used in this proof are auxiliary normalization factors. The actual coarse marginal has never been replaced by either auxiliary measure.

## 4. From relative entropy to a coupling on faces

Denote the reference probability of Section 3 by $\nu_*$ and the tree-fixed Wilson probability by $\mu$. Their log density ratio on the Wilson chart is

$$
 \log\frac{d\mu}{d\nu_*}
 =\log(Z_*/Z_{\rm W})+\sum_e\log J(A_e)
   +Q-S_{\rm int}+S_c-(S_{\rm cut}-S_{\rm sel}) .
$$

Here the Jacobian sum ranges over internal free links. It is nonpositive and the last parenthesis is nonnegative. Equations (6)–(8) and projection to the internal logs give

$$
 \operatorname{Ent}(\mu_A\mid\mathcal G)\le
 \operatorname{Ent}(\mu\mid\nu_*)\le C V\eta . \tag{9}
$$

The first inequality is conditional Jensen for the density. This is an entropy estimate per unit volume, not a small total variation estimate on the whole lattice.

Map internal logs to $Y=\sqrt\beta\,dA$ with zero extension on cut faces. Its Gaussian reference is a standard normal on the internal curl subspace for each color. Write $\Pi_o$ for projection onto that subspace in scalar face space. Gaussian quadratic transport gives a coupling of $Y$ to a Gaussian $Y_o$ of this law with

$$
 \mathbb E\|Y-Y_o\|^2\le2\operatorname{Ent}(\mu_A\mid\mathcal G).
$$

For completeness one can take orthonormal coordinates on this subspace and generate the target coordinates in order by conditional monotone rearrangements of independent standard normals. For the increasing real transport $T$ from a standard normal $Z$ the entropy is
$\mathbb E[(T(Z)^2-Z^2)/2-\log T'(Z)]$.
After subtracting $\mathbb E|T(Z)-Z|^2/2$, Gaussian integration by parts gives $\mathbb E[T'-1-\log T']\ge0$. The conditional densities here are positive inside bounded intervals for almost every past, by linear projection of a positive density on the open product of balls. The increasing quantiles are locally absolutely continuous, with bounded range for fixed lattice, so the integration by parts follows by exhaustion. Summing by the entropy chain rule proves the stated coupling.

Complete $Y_o$ by independent Gaussian noise on the orthogonal complement to obtain a standard real face array $g$ for each color. Use $G=\Pi g$ color by color. Restricting a periodic curl to the internal faces gives an open-box curl, and arbitrary open-box curls arise this way by extending the links. Thus $\operatorname{rank}\Pi_o\le\operatorname{rank}\Pi$, while $(I-\Pi_o)\Pi$ takes values supported on cut faces. Consequently

$$
 \|\Pi-\Pi_o\|_{\rm HS}^2
 =2\|(I-\Pi_o)\Pi\|_{\rm HS}^2+\operatorname{rank}\Pi_o-\operatorname{rank}\Pi
 \le 2\,\#\{\text{cut faces}\}.
$$

This bounds $\mathbb E\|G-Y_o\|^2$ by $C V/b$. There is no comparison of two noncommuting heat kernels in this step.

Recover the remaining Wilson variables conditionally on $A$ and undo the gauge with its Haar tree variables. On internal faces the difference between $\sqrt{2X_p}$ and $|Y_p|$ has second moment at most $C b^4/\beta$ by (5). On cut faces the second moment is bounded by (3). Combining the three errors gives total expected squared discrepancy at most $C V\eta$. Apply one independent uniform torus translation to both members of this coupling. Both marginal laws are translation invariant. The resulting cost per face in each orientation is bounded by the total cost divided by $V$. This proves (1).

## 5. Centering

Telescope any fixed monomial in the squared radii. Each difference factors as a difference of radii times a sum of radii. Use (1) in $L^2$ and Hölder with the uniform moments from (3) and the Gaussian variance bound on the remaining factors. The error is $O(\sqrt\eta)$ even when the locations depend on the torus. Wick's rule for three independent colors gives
$\operatorname{Cov}(|G_p|^2/2,|G_q|^2/2)=3\Pi_{pq}^2/2$.
Subtracting the separately controlled means proves (2).

In particular, the projection in the small-angle variational problem of #44 also governs the **centered typical fluctuations**. This comparison uses the original periodic law at arbitrary aspect ratios and fields at individual lattice faces. The additive error is independent of distance. It can swamp the leading term at physical separations, and the powers in the renormalization of physical observables are absent. Nothing here gives the low-energy estimate for the actual registered slab words or a continuum spectral lower bound.
