# Periodic Wilson word tests for the selected energy spectrum

12 December 2026 · Starting point [9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69)

**Conditional result.** It suffices to estimate one scalar difference per reflected word on arbitrarily late, possibly word-dependent, physical time steps. An unselected test gives a bound for **every** phase, even one of measure zero. A localized variant tests just a designated phase. The proof uses the original periodic expectations and needs neither a lattice ground-state comparison nor uniqueness of the mixed ground sector. The quantitative Wilson input in (3) below is open.

## The observable and the limit order

Fix the accepted family for the fundamental SU(2) representation and keep its calibration, extraction, table $S$ and chosen character $i_*$ together. Use the original time coordinate in which the reference spacing is one. Let $r>0$ be a fixed physical duration and $0<q<1$ a common number. Use all raw words $w$ at distinct Euclidean points strictly in the positive time half-space, in all arities and registered labels. Write $\theta$ for word reversal, conjugation, time reflection and the corresponding action on labels. For $n=0,1,\ldots$ define

$$
 C_n(w)=S(\theta w\,\Vert\,\mathrm{translate}_{nr} w),\quad
 D_n=C_n-C_{n+1},\quad
 R_n=D_{n+1}-qD_n. \tag{1}
$$

Here $\Vert$ concatenates lists. These are scalar OS diagonal pairings. Subtracting any constant independent of $n$ from $C_n$ leaves both differences unchanged. In particular this removes the disconnected product *and* any other zero-energy contribution in the mixture. It never factors a multipoint word across phases.

To compute (1) from the lattice, take a smooth probability bump of radius $\eta$ around the full separated configuration of each concatenated word, with reflected labels as above. For instance translate the same product of radial bumps as $n$ changes. Choose the radius below the distance to a collision and below the positive-time margin. Write $C_{n,\eta,N,p}$ for the corresponding periodic Wilson pairing using the family's renormalized token insertions, summed with mesh factor $a_N^{4k}$ for total arity $k$. No condition on individual lattice eigenvalues is used. For each fixed $n$ and $w$,

$$
 C_n=\lim_{\eta\downarrow0}\lim_{j\to\infty}\lim_{N\to\infty}
 C_{n,\eta,N,o.\mathrm{per}(j)} . \tag{2}
$$

Only suitable physical periods enter each inner limit, which is along the full mesh sequence. Suitability holds eventually for each fixed finite list of tests. The first two limits give the integral against $S$ by the public convergence clause. The last step uses off-diagonal smoothness of the mixed table. One may use a sequence of radii. Equation (2) also holds for the finite linear combination $R_n$, with real part taken if needed. The zero-arity case is constant. No convergence on the coincidence diagonals is required. [Periodic smear and convergence](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/PublicWilson.lean) · [Fixed scale and full UV clause](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/checks/AcceptanceSpec.lean#L33-L57) · [Reflection and Gram convention](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Euclid/Words.lean#L57-L124) · [Hierarchy and common data](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Spec/Closed.lean#L19-L73)

## A scalar criterion with no uniformity in the word

The following condition suffices for a selected physical lower bound $m_*=-\log(q)/r$:

$$
 \text{For every such } w,\qquad
 \liminf_{n\to\infty} q^{-n} R_n(w)<+\infty . \tag{3}
$$

In particular one may bound $R_n$ from above by $K_w q^n$ on any unbounded sequence for that word, after (2). Even the weaker hypothesis $R_n\le K_w n^b q^n$ on that sequence suffices by the exponential divergence in (4), for any fixed finite $b$. The constants, starting times and subsequences may depend on the word. No finite collection of sampled times suffices by this argument. Time tends to infinity **after** the limits in (2).

For any phase $i$ let $v_{i,w}$ be its OS word vector and $T_i$ its OS heat operator at $r$. Each phase has the hierarchy and hence a strongly continuous self-adjoint contraction semigroup by OS construction. The half-time square gives $0\le T_i\le I$. The mixed table has its own such operator. For either one, the spectral measure $\nu_w$ of the word vector on $[0,1]$ gives

$$
 C_n=\int x^n\,d\nu_w,\qquad
 q^{-n}R_n=\int (x/q)^n(1-x)(x-q)\,d\nu_w(x). \tag{4}
$$

Apply this first to the mixed table. The negative part on $[0,q]$ tends to zero by bounded convergence. On $(q,1)$ any positive mass contains positive mass on a compact subinterval, forcing exponential divergence to $+\infty$. The atom at one contributes exactly zero. Thus (3) is equivalent to $\nu_w((q,1))=0$ for every mixed word. It follows that $R_n\le0$ for every $n$, including the earlier ones. The strict endpoint $q$ permits equality at the proposed mass. [OS realization and word translations](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/OS/Dynamics.lean#L57-L107) · [Word space](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/OS/Schwinger.lean#L68-L92)

## Why an exceptional chosen phase is covered

For fixed $w$ and each continuous $g$ on $[0,1]$ define $M_i(g)=\langle v_{i,w},g(T_i)v_{i,w}\rangle$. For monomials this is a phase reading of a whole separated word. These readings are continuous in $i$ by the slot and weak continuity clauses. Their integrals equal the mixed readings. In particular the total masses $M_i(1)$ are bounded on the compact character space. Uniform polynomial approximation now gives continuity and the barycenter identity for every $g$. This argument does not require a measurable family of choices of Hilbert space identifications.

Choose $g(x)=(1-x)(x-q)_+$. Its mixed value vanishes by (4). The function $i\mapsto M_i(g)$ is continuous, nonnegative and integrates to zero against a full-support probability. It vanishes everywhere, including at $i_*$. Therefore $\mathbf1_{(q,1)}(T_i)v_{i,w}=0$ for every word in every phase. The span of the individual positive-time word vectors is dense by the Gram construction. A bounded projection killing these generators vanishes on the whole space. No common exceptional set of phases or inequality on cross terms has to be assumed. [Resolution, support, continuity, barycenter and phase certificates](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Phase/Mixture.lean#L65-L148) · [Gram density](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Hilbert/Kolmogorov.lean#L34-L38)

## The intended Hamiltonian

For the selected chamber the fixed space of $T_{i_*}$ equals the common heat ground space by the nonnegative generator, and is one-dimensional by the selection certificate. The time generator on its orthogonal complement is at least $m_*$. To see that this answers the energy question for the actual boundary reconstruction, use the following specific interfaces of the same final object.

* The selected half of `onFinal` gives compatibility for its contour and chamber. Apply `Compatible.attachments` to the actual field core obtained from its realization. This provides a vacuum-preserving isometry $J$ from the Wightman Hilbert space into that chamber. [Compatibility](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/EveryPhase/Compatibility.lean#L17-L30) · [Attachment clause](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Next/BOUNDARY/Stage.lean#L190-L199) · [Isometry and spectral measures](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Next/BOUNDARY/Core.lean#L156-L209)
* The diagonal pairing of $J^*E_{i_*}(s)J$ for the selected heat semigroup at **any** duration $s$ is the integral of $e^{-s p_0}$ against the actual translation spectral measure. For $\psi$ perpendicular to the physical vacuum this is at most $e^{-s m_*}\|\psi\|^2$ for all $s>0$. Positive spectral weight below $m_*$ would violate that inequality as $s\to\infty$. This uses the same time coordinate on both sides and only an isometry into the chamber. [Heat pairing](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/EveryPhase/Projection.lean#L91-L102)

These are mathematical uses of the cited interfaces. No fresh Lean compilation or independent verification of the construction is claimed.

## Localizing the test if the mixed spectrum is too large

It is logically stronger to require a gap above the whole mixed ground space than to bound a single phase. Here is an alternative to (3) using the designated character. It requires its values on a separating family. This is additional data to evaluate, not a claim that the lattice limit canonically chooses a character.

The continuous functions $a_u(i)$ given by whole-word phase readings separate points. Indeed the characters are distinct, and the slots generate the closed star algebra. By compact metrizability a countable subfamily separates points (take a countable subcover of the off-diagonal of $X\times X$ by the separation sets). Rescale each member so $|a_j|\le1$. For example use a bound from its slot operator norm. For positive integers $k,h$ put

$$
 W_{k,h}(i)=\left(1-\frac{1}{8k}\sum_{j=1}^k |a_j(i)-a_j(i_*)|^2\right)^h.
$$

The base lies in $[1/2,1]$. For each continuous $f$, the normalized integral $\int fW_{k,h}/\int W_{k,h}$ approaches $f(i_*)$ in the sense that the limit as $k\to\infty$ of the **limsup** as $h\to\infty$ of the absolute error is zero. Indeed the nested compact sets of exact matches intersect in $\{i_*\}$, so eventually lie in any given neighborhood. For such fixed $k$, the maximum of the base on the complement is strictly below one. A smaller open neighborhood has base uniformly above that maximum and has positive measure. The mass ratio outside the given neighborhood thus goes to zero. This proves the claim without presuming convergence for fixed $k$ or any quantitative lower bound on small-ball probabilities.

For $f=C_{i,n}(w)$ each numerator and denominator is a finite linear combination of products of slots integrated against the representing measure. Conjugates use adjoints. To recover each integrated monomial, represent its slots by mixed slab operators $A_1,\ldots,A_l$ whose words are shifted into strictly open slabs. With $P_0$ the **whole** mixed heat ground projection, that monomial has expectation

$$
 \langle\Omega,A_1 P_0 A_2\cdots P_0 A_l\Omega\rangle
 =\lim_{s\to\infty}\langle\Omega,A_1 E(s) A_2\cdots E(s) A_l\Omega\rangle .
$$

The left identity with the phase integral follows from multiplicativity and the ground representation. The right identity uses strong convergence of heat to $P_0$ and a finite telescoping sum with all other factors bounded at fixed monomial. The empty product is one. Each right-hand pairing at finite $s$ is a **single** mixed word by the blank-slab, adjoint and concatenation laws. It is therefore given by (2) for that word. [Slab calculus](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/OS/Slabs.lean#L101-L133) · [Strong ground projection](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/OS/Core.lean#L34-L74) · [Slots and ground integral](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Phase/Mixture.lean#L43-L91)

In order, take the limits in (2) for each fixed concatenation, send the blank widths to infinity, form the normalized polynomial readings, and take the localization limits just proved (iterated upper and lower limits of real and imaginary parts agree in the outer limit). Only then apply (3) in $n$ to the resulting selected readings. Formula (4) now works directly in the chosen chamber. This route allows other phases to have arbitrarily low positive energies. Localizing after an uncontrolled long-time estimate, or dividing by the weight of a singleton character, would not justify the passage.

## Checkpoint

The unresolved input is to produce a common physical $r>0$ and $q<1$ and prove the upper bound in (3) on the ordered Wilson pairings for the full register, or on their localized versions. For an explicit target one can set $r=1$ in reference units and search for an integer $j\ge2$ with $q=1-1/j$. A proof for one such $j$ would give $-\log(1-1/j)$ in inverse reference units. No such $j$ has been established. The [starting estimate](Wilson-Signed-Line-Pressure-2026-12-12.md) concerns bare scaled deficits and has an additive error before field normalization. It gives neither control of this three-time difference for all renormalized words nor an exponential rate. The next estimate must retain cancellations through the renormalization maps on the separated test supports. A finite-box energy or a finite set of numerical late-time ratios cannot supply that estimate.
