# A spatial frequency test using three periodic Wilson time shifts

12 December 2026. The starting point is [9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69). This note proves a formula for a threshold of the **mixed** theory. Its strict inequality would give an explicit bound for the selected theory. The strict inequality remains open.

Use the construction's physical reference units. Fix the open box $B=(1/4,3/4)\times(-1/4,1/4)^3$ in time-first notation. Use finite complex combinations $F$ of arbitrary registered words smeared smoothly with compact support on configurations of distinct points in $B$. There is no bound on coefficients, arity or degrees. All smears and coefficients in a particular $F$ are fixed before either lattice limit.

Take an energy $0<M<\pi$, set $q=e^{-M}$, and write $U_z$ for spatial translation by $z\in\mathbb Z^3$ in **physical** units. Let $D_R=\{0,\ldots,R-1\}^3$, $k\in[-\pi,\pi)^3$, and use normalized Lebesgue measure $dk/(2\pi)^3$ on this torus. Form

$$
 F_{R,k}=R^{-3/2}\sum_{z\in D_R}e^{-ik\cdot z}U_zF .
$$

For $s=0,1,2$ take the periodic expectation of the reflected conjugate of $F_{R,k}$ times its time translate by $s$. Reflection acts on the labels as well. Denote the resulting numbers by $C_s$ and put

$$
 A=(1+q)C_1-C_2-qC_0,\qquad h(u)=\min(1,\max(0,u)).
$$

An additive disconnected piece cancels, including phase-dependent constants. For fixed $F,R$ define

$$
 L_R(F)=\lim_{j\to\infty}\lim_{N\to\infty}
 \int h(\operatorname{Re} A_{N,o.\mathrm{per}(j)})\,\frac{dk}{(2\pi)^3},
 \qquad \mathcal L(M)=\sup_F\inf_{R\ge1} L_R(F).
$$

Here $N$ runs through the full refinement at suitable fixed period, followed by the specified volume subsequence. The finite Fourier sum is taken inside the expectation. Only finitely many separated test pairings occur for fixed $F,R$. Each converges in this order, so the trigonometric polynomials converge uniformly in $k$ at each limit. This justifies the clipping and integral. No time growing with the volume appears.

**Identity.** Write $m$ for the infimum of the strictly positive energies in the mixed OS chamber, with value $+\infty$ if absent. Then

$$
 \boxed{\displaystyle\mathcal L(M)=\frac{(M^2-m^2)_+^{3/2}}{6\pi^2}.} \tag{1}
$$

In particular $\mathcal L(M)\le M^3/(6\pi^2)$ is unconditional here. If at $M=1$ one could save a fraction $\delta\in(0,1)$ from this upper bound uniformly in $F$, the selected physical lower bound would be at least $\sqrt{1-(1-\delta)^{2/3}}$ in inverse reference units. For the same $F$ the spatial window $R$ witnessing a saving is allowed to depend on $F$. The proof also works with any unbounded subsequence of integer window sizes.

## 1. Actual lattice implementation

For a $b$-letter term use the lattice sum with mesh power $a_N^{4b}$, the smooth test at centered lattice coordinates and the product of the family's $b$ renormalized insertions. Every integer shift is exactly on the mesh since $a_N^{-1}$ is an integer. For fixed $R$ and sufficiently large physical period the supports fit in the centered chart. Positive and reflected points stay separated, even at $s=0$. In each summand the points within one word remain separated. Products of terms on opposite sides are therefore among the public separated tests. The actual labels use the family's renormalization maps at $(N,p)$. [Periodic smearing](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/PublicWilson.lean) · [Scale, finite moments and UV order](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/checks/AcceptanceSpec.lean#L33-L57)

There is also an exact finite-mesh transfer description. At fixed $F$ and sufficiently fine mesh the stencil of each token fits strictly between times zero and one. This follows from the fixed finite stencil for that degree and the positive margin. Reality, signed rotations, translation and gauge invariance identify the reflected integral with the adjoint slab. Spatial sums preserve these properties. [Wilson cylinders and support](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Source/Construction.lean#L22-L119) · [Reflection convention](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Euclid/Words.lean#L57-L82)

Let $S$ be the physical transfer over one **whole reference unit**, with largest eigenvalue one, and $W$ the same unit slab with the insertion $F_{R,k}$ and the same normalization. Split boundary action in halves, integrate interior and temporal links, and project endpoints onto gauge-invariant functions. The empty slab gives $S$. Composition integrates the shared slice by Haar and restores its full spatial action. Reversing the slab and conjugating its function gives $W^*$. For time period $P>4$ in reference units, cutting the time circle at the ends of these two unit slabs and the intervening blank interval gives

$$
 C_s=\frac{\operatorname{Tr}(S^{P-2-s} W^* S^s W)}{\operatorname{Tr} S^P},\qquad
 A=\frac{\sum_{i,j}\lambda_i^{P-2}|W_{ji}|^2
          (1-\lambda_j/\lambda_i)(\lambda_j/\lambda_i-q)}
          {\operatorname{Tr}S^P}. \tag{2}
$$

Here $\lambda_i>0$ are eigenvalues of $S$. Strict positivity in the spectral sense follows from the positive Wilson character multipliers and invertible spatial weights at finite parameters. Slabs have bounded kernels at fixed cutoff and volume. Expand the polynomial into its three trace sums before estimating, so division by small eigenvalues causes no convergence problem. For a spatial shift convention reversing $k$, change variables $k\mapsto-k$ throughout. Only transitions with $0<E_j-E_i<M$ contribute positively, where $E_i=-\log\lambda_i$. Negative differences contribute nonpositively. The index $i$ ranges over the whole thermal trace.

## 2. Local words are total in this chamber

Here are the specific reconstruction inputs. For the accepted final object, the mixed chamber has a bounded slab insertion for each separated word strictly inside the slab. Its vacuum vectors are the OS plants. Blank slabs are heat operators $E(t)$, consecutive slabs concatenate and spatial translation conjugates each insertion. The word Gram representation is total. [Slab laws](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/OS/Slabs.lean#L99-L160) · [Word GNS space](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/OS/Schwinger.lean#L68-L95) · [Density clause](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Hilbert/Kolmogorov.lean#L34-L38)

For clarity, even without vacuum uniqueness the mixed chamber carries a forward-cone Poincaré representation. Use the first component of `onFinal` and the field core and attachment of that compatibility certificate. The core has the translation spectrum and the forward cone clause. The attachment is isometric and preserves translation spectral measures. Surjectivity follows by applying `EveryPhase.onto` with $T=S_{\rm table}$ the mixed table itself. In its hypotheses take symmetry and smoothness from the hierarchy, quotient respect by reflexivity, the rhythm and reveal/hull from compatibility with the core's induced star, and transport the corner along the rhythm's wave equality. Thus no missing orthogonal sector has been discarded. The OS heat acts as $e^{-tH}$ in the joint representation by the diagonal Boltzmann identity and polarization. [Both compatibilities](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/EveryPhase/Compatibility.lean#L23-L30) · [Core and attachment clauses](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Next/BOUNDARY/Stage.lean#L190-L215) · [Projection transport](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Next/BOUNDARY/Core.lean#L198-L214) · [Onto argument](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/EveryPhase/Surjective.lean#L178) · [Heat pairing](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/EveryPhase/Projection.lean#L35-L50)

To prove totality **inside $B$**, first take point words with $0<t_1<\cdots<t_b$ and spatial locations $y_i$. Locally fix $u>0$ so $t_1>u$ and consecutive spacings exceed $2u$. Write $B_i$ for the bounded width-$2u$ slab with letter $i$ at its midpoint and spatial origin. The word vector equals

$$
 E(t_1-u)U_{y_1}B_1
 \left[\prod_{i=2}^b E(t_i-t_{i-1}-2u)U_{y_i-y_{i-1}}B_i\right]\Omega .
$$

This follows by concatenation and invariance of $\Omega$. For $d>0$, the joint multiplier of $E(d)U_y$ is $e^{-d p_0+i y\cdot\mathbf p}$ in the radian convention, up to spatial sign. It is operator-norm analytic locally in the complex domain $\operatorname{Re}d>|\operatorname{Im}y|$, since $|\mathbf p|\le p_0$ absorbs all polynomial factors on smaller neighborhoods. The word vector is real analytic on the connected ordered domain. A vector orthogonal to every local smear has zero scalar pairing there first on the open subset in $B$ by test-function separation, then everywhere by analyticity. Equal-time distinct points follow by continuity of the Gram kernel, and arbitrary orders by permutation symmetry. Include the empty word. This proves density in the whole mixed chamber. [Radian convention](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Spectral/Frequencies.lean#L65-L68) · [Forward cone](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Mink/Geometry.lean#L77-L88)

## 3. From three times to a momentum ball

Write $v$ for the OS vector of $F$, $T=E(1)$, $Q=(I-T)(T-qI)$ and $v_{R,k}$ for the modulated sum of translated vectors. By the Gram rule, the limit of (2) is $\langle v_{R,k},Qv_{R,k}\rangle$. It is real. Let $\sigma_v$ be the spatial pushforward modulo $2\pi$ of the joint spectral measure of $v$, weighted by

$$
 f(p_0)=(1-e^{-p_0})(e^{-p_0}-q).
$$

The quadratic form is $K_R*\sigma_v$ where $K_R(k)=R^{-3}|\sum_{z\in D_R}e^{ik\cdot z}|^2$ is the product Fejér kernel. The kernel is nonnegative with normalized integral one. Outside any neighborhood of the origin its integral tends to zero by the one-coordinate geometric sum and a union bound.

Poincaré covariance of the translation representation makes the joint spectral support Lorentz invariant. This follows by conjugating translations and using uniqueness of the Fourier transforms of scalar measures, with the dual action on momenta. Every nonzero timelike support point can be boosted to its rest energy. A nonzero null point can be boosted to arbitrarily small positive energies. Consequently all nonzero support points satisfy $p_0^2-|\mathbf p|^2\ge m^2$, and the infimum of the invariant masses off the origin equals $m$ since invariant mass is at most energy. The case of no positive energies is immediate. [Action and spectrum](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Fields/System.lean#L86-L135) · [Boost formulas](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Mink/Boost.lean#L26-L105)

Since $f$ is positive only at $0<p_0<M$, the positive part of $\sigma_v$ is supported in the closed momentum ball of radius $\rho=\sqrt{(M^2-m^2)_+}$. There is no wrapping of that ball as $M<\pi$. Outside a fixed enlargement of it, the integral of $h(K_R*\sigma_v)$ tends to zero by domination by $K_R*\sigma_v^+$ and kernel concentration. Inside the enlargement use $h\le1$. Shrink the enlargement to obtain the upper bound in (1).

**Lower bound without a particle hypothesis.** Suppose $m<M$. For any closed annulus $D=\{b\le|\mathbf p|\le c\}$ with $0<b<c<\rho$, choose $m_1>m$ with $m_1^2+c^2<M^2$. Write $\Pi$ for joint momentum projections. Take the reducing subspace for

$$
 \mathcal A=\{(p_0,\mathbf p):\mathbf p\in D,\quad 0<p_0,\quad
 0\le p_0^2-|\mathbf p|^2<m_1^2\}
$$

inside the cone. Its spatial projection measure has precisely Lebesgue null sets on $D$. Here are details, including continuous invariant-mass spectra.

1. For any nonzero forward momentum, pushing a probability equivalent to Haar on the connected Lorentz group through $g\mapsto\mathbf p(gp)$ gives a measure equivalent to Lebesgue on the spatial mass shell coordinates. The image is all of $\mathbb R^3$ for positive mass and excludes just the origin for null momentum. At any transformed point the three infinitesimal boosts change spatial momentum by $p'_0$ times the three coordinate vectors. This is a submersion since $p'_0>0$. In countably many local projection charts the claim follows from smooth positive Haar density and Fubini. A probability equivalent to Haar exists by sigma finiteness.
2. For a null spatial subset of $D$, average its spectral weight in the transformed vectors $V(g)u$. By covariance and step 1 the average is zero. The weight is continuous in $g$ by strong continuity, so it vanishes also at the identity, for every $u$. Conversely a positive-measure subset of $D$ has strictly positive averaged weight for a nonzero vector supported in $0<p_0<m_1$. Such a vector exists by the definition of $m$. Its Lorentz transforms preserve the invariant mass restriction and hence the average on the subset is within $\mathcal A$. Thus the corresponding projection is nonzero.
3. A single vector in this subspace can be chosen with spatial density positive almost everywhere on $D$. To see this, take a maximal orthogonal family of cyclic subspaces for the spatial projections, which exhausts the subspace by maximality. The essential union of the positivity sets of their generating densities is $D$ up to null sets by step 2. To extract a countable subfamily, take finite unions approaching the supremum of their measures, then their countable union. Any further positivity set enlarges it only on a null set. Sum the corresponding normalized generators with positive square-summable coefficients. Orthogonality of the reducing subspaces adds the weighted measures.
4. On $\mathcal A$, $p_0$ lies between $b$ and $\sqrt{m_1^2+c^2}<M$, so $f$ is bounded below by a positive number. For the vector from step 3 the weighted spatial measure has a density $g>0$ almost everywhere on $D$ relative to normalized torus measure. Apply the spatial spectral multiplier $g^{-1/2}$ on $D$, zero elsewhere, to obtain $u$ with $\sigma_u=\mathbf1_D\,dk/(2\pi)^3$. The domain condition follows from the positive lower bound for $f$. This needs no isolated shell or fixed multiplicity.

Now $0\le K_R*\mathbf1_D\le1$, so clipping preserves its integral $|D|/(2\pi)^3$ at **every** $R$. Approximate $u$ by a single fixed local word combination $v$. Orthogonality of Fourier characters gives $\int\|v_{R,k}\|^2 dk/(2\pi)^3=\|v\|^2$, even if the translated vectors overlap. The Lipschitz property of $h$ and Cauchy–Schwarz bound the change in the clipped integral, uniformly in $R$, by

$$
 \|Q\|\,\|v-u\|(\|v\|+\|u\|).
$$

Take arbitrarily accurate approximations and exhaust the ball by annuli. This proves (1). No coefficients depending on $R$ were used.

## 4. What the Wilson limits force on thermal transitions

One can pass more than the three signed entries through the two limits, without assuming convergence of any individual energy level. Use $W_F$ for the unmodulated unit slab. Within each eigenspace of $S$ diagonalize the commuting integer spatial translations. Let $\vartheta_{ji}$ be the torus frequency acquired by $(W_F)_{ji}$ upon translating the insertion, with the same sign convention as in the continuum. Form the finite positive measure

$$
 \xi_{N,p}=\frac{1}{\operatorname{Tr} S^P}
 \sum_{i,j}\lambda_i^{P-2}|(W_F)_{ji}|^2
 \delta_{(\lambda_j/\lambda_i,\vartheta_{ji})}
 \quad\text{on }[0,\infty)\times\mathbb T^3.
$$

For any continuous $\varphi$ with polynomial growth in $x$ uniformly in the torus coordinate,

$$
 \limsup_{l\to\infty}\limsup_{N\to\infty}
 \left|\int\varphi\,d\xi_{N,o.\mathrm{per}(l)}
 -\int \varphi(e^{-p_0},\mathbf p\bmod 2\pi)\,d\langle v,\Pi(p)v\rangle\right|=0. \tag{3}
$$

For $x^s e^{iz\cdot\vartheta}$ with integer $s\ge0$, $z\in\mathbb Z^3$, this is the same cut trace with the right word shifted by $(s,z)$, for eventual $P>s+2$. Each such correlation is an allowed separated pairing. For a fixed polynomial growth order only sufficiently large periods are needed for integrability. To prove (3) by contradiction, choose bad periods along the extraction and arbitrarily fine bad meshes within each. Pass to a subsequence so the first $l$ mixed moments in a fixed enumeration at the $l$th chosen pair differ from their continuum values by at most $1/l$. This uses convergence of the finite list of rows before choosing the mesh and does not assert an arbitrary diagonal limit.

The total masses and first moments are bounded on that sequence, hence the measures are tight. Higher moments give uniform integrability for each fixed power after discarding finitely many indices. Every weak limit therefore has the indicated moments. Its $x$-moments are bounded by $\|v\|^2$ for every order, so it is supported on $[0,1]\times\mathbb T^3$. Polynomial and trigonometric approximation there identifies it uniquely. Uniform integrability now contradicts the bad choice for $\varphi$.

For example, at every fixed $\epsilon>0$ the weighted mass of transitions with $E_j-E_i\le-\epsilon$ vanishes in this iterated upper-limit sense, even with weight $1+x^2$. Use a continuous majorant supported in $x>1$. More generally let $d(\vartheta,0)$ be Euclidean distance to the nearest representative of zero. The same conclusion holds on $x\ge\exp(\epsilon-d(\vartheta,0))$, since the limiting measure satisfies $x\le\exp(-d(\vartheta,0))$ by the forward cone. This is control of the **actual word-weighted difference measure**. It gives no smallness at the light cone itself or on its allowed side. No claim about the unweighted thermal density of states follows.

## 5. A finite Wilson sign target and its limitation

One sufficient target avoids estimating any renormalization coefficients. Keep the finitely many smooth separated tests defining $F$ fixed and allow arbitrary linear combinations of their **unscaled local section components** at each cutoff, with the same test weights. Use the finite lists of component choices for each test and all their tensor products. In fact the cylinder formula places a cutoff-dependent linear combination of those components at each anchor, with the same coefficients at translated anchors. Enlarge the span to include the constant. Form the polynomial $A_{N,p}$ with the raw function on one side and its actual reflected conjugate on the other. Its sign is independent of a nonzero common rescaling of the function. [Cylinder formula](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/docs/examples/OctoberChain.lean#L43-L95)

Fix $M=1$. It would suffice to find a single $\delta>0$ such that for every finite list there is a finite $R$ for which

$$
 \liminf_{j\to\infty}\liminf_{N\to\infty}
 \sup_{F_{\rm raw}\ {\rm in\ that\ span}}
 \frac{|\{k:\operatorname{Re} A_{N,o.\mathrm{per}(j)}(F_{\rm raw},R,k)>0\}|}{(2\pi)^3}
 \le \frac{1-\delta}{6\pi^2}. \tag{4}
$$

Indeed $h(u)\le\mathbf1_{u>0}$ and the actual cutoff combination belongs to the span. Pass its clipped integral through the two limits before taking the infimum in $R$. The two lower limits on the right are sufficient since the left actually converges. This implication uses neither a simultaneous limit of discontinuous signs nor an exchange of supremum and limit. Raw directions outside the physical combination could make (4) unnecessarily strong. A direct strict bound on the clipped quantity in (1) suffices.

A mixed lower bound passes to the selected theory by the full-support phase argument in [the periodic word test](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/12). Explicitly, any continuous nonnegative heat multiplier supported in the putative forbidden interval has zero mixed word expectation. For each point word the phase expectation is continuous with the given barycenter, first for powers of heat by whole-word slots, then for continuous multipliers by polynomial approximation. Full support forces zero in every phase. Totality gives the selected OS exclusion and the attachment transports it to the selected boundary theory. Its common heat ground space is the vacuum line. [Phase clauses](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Phase/Mixture.lean#L65-L148) · [Selected heat pairing](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/EveryPhase/Projection.lean#L91-L101)

**Checkpoint.** The unconditional bound uses the full forward cone and reaches precisely the massless value. The open Wilson step is a strictly positive saving uniform over all finite combinations in (1), with (4) a stronger possible route. One may choose a different fixed $M$ if needed. Spatial windows concern the correlation test, not the physical time period, which must first tend to infinity for each fixed window. At finite period (2) involves differences of thermal energies. Counting single transfer levels or using a vanishing absolute bound on one bare insertion does not estimate (4). No positive value of $\delta$ has been obtained, and the result gives no unconditional positive mass. The citations identify mathematical inputs from the pinned construction, without claiming a new formal verification.
