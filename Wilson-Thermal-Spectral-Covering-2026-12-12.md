# Which neutral energy and momentum differences must a periodic Wilson box contain?

12 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69)

There is a sufficient condition for a physical lower bound that involves only the spectrum of the **unmodified isotropic transfer** in the original sequence of periodic boxes. It permits isolated small eigenvalue spacings, including tunnelling splittings. It tests which spacings occur together from a single thermally sampled initial state. Below I derive the condition and prove the comparison with the continuum phases. The finite-volume spectral estimate in the condition is open.

## 1. A criterion in physical units

Use the accepted fundamental SU(2) family and the same refinement, periods, extraction and phase resolution throughout. Write $S$ for its physical gauge-invariant transfer over one reference unit, divided by its top eigenvalue. Write $P$ for the time period in these units. Keep the spatial period and all couplings of the original periodic law. Choose a simultaneous eigenbasis for $S$, the three spatial translations by one reference unit, and the three spatial center symmetries. Denote the labels by

$$
 \lambda_i=e^{-E_i},\qquad \theta_i\in\mathbb T^3=(\mathbb R/2\pi\mathbb Z)^3,\qquad
 c_i\in\{\pm1\}^3.
$$

Sample $i$ with probability $\pi_i=\lambda_i^P/\operatorname{Tr}S^P$, counting all multiplicities and center sectors. At fixed lattice parameters $S$ is compact, injective and positive by the Wilson convolution and spatial weights. The trace is finite for the large periods used below. The differences are in inverse reference units, with no additional mesh factor. For a one-step transfer eigenvalue $t_i$ before normalization, $E_i=a_N^{-1}\log(t_0/t_i)$.

Fix $0<a<b<M$, $b<\pi$, and the annulus $D=\{k:a\le |k|\le b\}$ in the fundamental cube. Define

$$
 \mathcal K_i=\{\theta_j-\theta_i:c_j=c_i,\quad a/2<E_j-E_i<M\},
 \qquad r_i=\sup_{k\in D}\operatorname{dist}_{\mathbb T^3}(k,\mathcal K_i)
$$

using the flat torus distance and infinite distance to the empty set. This finite set of outgoing frequencies is unchanged by basis choices in joint eigenspaces. The neutral condition applies to the **difference** of center labels.

Let $\mu$ denote the mixing probability on the character space $X$. Let $m_\alpha$ be the infimum of positive energies in phase $\alpha$, with value infinity if none exist. Keep the whole zero-energy subspace separate. Then

$$
 \boxed{\displaystyle
 \lim_{\eta\downarrow0}\ \liminf_{\ell\to\infty}\ \liminf_{N\to\infty}
 \Pr_{\pi,N,o.\mathrm{per}(\ell)}(r_i<\eta)
 \ \ge\ \mu\{\alpha:m_\alpha<\sqrt{M^2-b^2}\}.} \tag{1}
$$

The inner lower limits require no spectral convergence assumption. The order matters. In particular there is no specified shrinking mesh of momentum tests as a function of the lattice size.

If the left side vanishes, **every phase** has $m_\alpha\ge\sqrt{M^2-b^2}$. Taking $a=1/4$, $b=1/2$, $M=1$ would give $\sqrt{3}/2$ in inverse reference units. The parameters can be arbitrarily small but fixed. Tightness of $|\mathcal K_i|$ in the ordered limits suffices, since an $\eta$-cover requires at least $|D|/(4\pi\eta^3/3)$ frequencies for small $\eta$. Even a very large set with a persistent hole in a location depending on $i$ can pass this test. The argument does not require the Perron state to carry most of the thermal probability.

## 2. Periodic diagonal entries have a second-moment bound

Here and below a slab $B$ has integer physical width $w\ge1$. Use a fixed finite linear combination of smooth compactly supported separated word smears strictly inside the slab. Allow the empty word and blank padding. The slab matrix includes the full time evolution across that width, with the same scalar normalization per unit as $S$. Write $B$ also for the corresponding mixed chamber slab. For readability write $\overline{\lim}$ for $\limsup_{\ell}\limsup_N$ along the specified periods. Put

$$
 d_B(i)=\lambda_i^{-w}B_{ii},\qquad
 b_B(\alpha)=\text{phase expectation of the slab insertion}.
$$

For a fixed finite list, blank padding to a common width changes neither reading. Then

$$
 \lim_\ell\lim_N \mathbb E_\pi d_B=\int_X b_B\,d\mu,\qquad
 \overline{\lim}\ \mathbb E_\pi |d_B|^2 \le \int_X |b_B|^2\,d\mu . \tag{2}
$$

Here are the details of the two passages.

* At each sufficiently fine cutoff, use the registered renormalized cylinders and mesh factor $a_N^{4n}$ for a word of length $n$. Each stencil fits inside the slab by the fixed margin. Endpoint projections implement Gauss' law. Composition integrates the common slice with its full action after splitting it equally between slabs. The adjoint is the reflected conjugate slab, including the reflection of the labels. A spatial center operation multiplies the links crossing a transverse cut by $-1$ throughout the slab. The action is unchanged. Each local token is unchanged as well, since a gauge transformation moves that cut off its finite stencil. This argument applies to each token separately. On physical boundary states different cut locations act identically. Thus these operations commute with translations and $S$, and each slab preserves $c_i$. [Locality, covariance and gauge invariance](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Source/Construction.lean#L22-L119)
* The first expectation is $\operatorname{Tr}(S^{P-w}B)/\operatorname{Tr}S^P$. For any fixed integer $t>0$ and eventually $P>2w+t$, retaining the diagonal terms in a sum of squares gives
  $$
   \mathbb E_\pi |d_B|^2
   \le\frac{\operatorname{Tr}(S^{P-2w-t} B^* S^t B)}{\operatorname{Tr}S^P}.
  $$
  These two periodic expectations use only separated tests, with all physical offsets fixed. First refine at each suitable fixed period, then take the specified large-period subsequence. The limits are respectively the mixed reading and $\langle B\Omega,e^{-tH}B\Omega\rangle$ in the mixed chamber. This uses the slab convention in which the rightmost operator acts on the vacuum and the reflection is at the join. [Periodic tests](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/PublicWilson.lean) · [Scale and order](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/checks/AcceptanceSpec.lean#L33-L57) · [Slabs](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/OS/Slabs.lean#L99-L160)
* Now let $t$ grow. Write $G$ for projection onto the entire mixed heat ground space. The limit of the bound is $\|GB\Omega\|^2$. In the commutative ground algebra the element $GBG$ acting on the ground space has character values $b_B$. Thus the limit is the integral of $|b_B|^2$ by the representation of the vacuum state on that algebra. The first identity follows from the same representation. For smears use operator-norm integration on the fixed separated compact support, justified by the slab regularity clause. In particular all these readings are continuous on $X$. [Ground algebra, characters and full support](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Phase/Mixture.lean#L44-L148)

No bound in (2) is asserted uniformly over slab descriptions. For each fixed slab every sufficiently large period works. Replacing a diagonal entry by a squared norm of a slab column in the same proof is legitimate when the new slab is the product $B^*B$. Its two supports have a positive margin at their join.

## 3. Approximating a nonnegative phase function by positive diagonals

For $h\in C(X)$, $h\ge0$, and any $\varepsilon>0$, there is a fixed slab $D_0$ such that

$$
 Z=d_{D_0^*D_0}\ge0,\qquad
 \|b_{D_0^*D_0}-h\|_{L^2(\mu)}<\varepsilon . \tag{3}
$$

To prove it, approximate $\sqrt h$ uniformly by a polynomial in the ground slots and their adjoints, evaluated on characters. They separate points since distinct continuous characters differ on the closed algebra they generate. Smeared versions suffice by operator-norm continuity in the separated interior. Widths may be padded to integers, and whole words may be moved inside the slab by translation without changing their phase expectations. The unital star algebra is dense by Stone–Weierstrass.

Regard this polynomial as a bounded mixed-space operator $B_0=GB_0G$, extending its constant term by a multiple of $G$. Each product has $G$ between the factors and on both ends. Replace each $G$ by $e^{-nH}$, using $n$ a large integer. Pad the resulting finitely many terms on the outside with blank intervals to equalize widths. The operators converge strongly to $B_0$, as do their adjoints. Indeed each factor converges strongly with a uniform bound and the outer padding can be absorbed into the end heat factors of duration at least $n$. Their products with their adjoints therefore also converge strongly. Call the resulting finite slab $D_n$. For the squared reading the exact error identity is

$$
 \| b_{D_n^*D_n}-\widehat{B_0^*B_0}\|_{L^2(\mu)}
 =\|(GD_n^*D_nG-B_0^*B_0)\Omega\|.
$$

The hat denotes character evaluation. This follows from the ground vacuum state applied to the squared difference. The right side tends to zero. Choose the polynomial first, then one finite $n$, obtaining (3). The proof needs no assumption that every phase clusters uniformly or that all products of readings factor at a finite separation.

## 4. Testing a difference from a given initial state

For a slab $W$ of width $w$, and a continuous real $\phi$ compactly supported in $(0,1)\times\mathbb T^3$, set

$$
 Y_{W,\phi}(i)=\lambda_i^{-2w}\sum_j |W_{ji}|^2
       \phi(\lambda_j/\lambda_i,\theta_j-\theta_i).
$$

Use zero extension. In phase $\alpha$ let $v_\alpha$ be the slab vacuum vector, and let $y_{W,\phi}(\alpha)$ be the integral of $\phi(e^{-p_0},\mathbf p\bmod 2\pi)$ against its joint energy-momentum measure, choosing the same sign for translations on both sides. The following comparison holds for any fixed linear combination $A$ of such $Y$ and diagonals $d_B$, with corresponding phase combination $u$ of $y$ and $b_B$:

$$
 \overline{\lim}\ \mathbb E_\pi |A|^2\le\int_X |u|^2\,d\mu . \tag{4}
$$

For the polynomial monomial $x^s e^{iz\cdot\theta}$, $s\ge0$ integer and $z\in\mathbb Z^3$, the thermal expression is exactly $d_{W^*S^s(U_zWU_z^*)}$. The width is $2w+s$. The corresponding phase reading is the spectral moment by the OS slab and translation laws. This proves (4) for polynomials by (2). In particular if $Y_d$ denotes the same column sum with test $x^d$, then

$$
 \overline{\lim}\ \mathbb E_\pi Y_d^2
 \le \int_X \|v_\alpha\|^4\,d\mu
$$

for each integer $d\ge0$, with a common finite right side because the phase squared norm is continuous. The ordered limits are taken separately for each $d$.

Approximate $\phi$ on $[0,2]\times\mathbb T^3$ within $\epsilon$ by these polynomials and trigonometric polynomials. The thermal error on $x\le2$ is bounded by $\epsilon Y_0$. For $x>2$ bound the polynomial by $C x^s$ for fixed $C,s$. Its contribution is bounded by $C2^{-d}Y_{s+d}$ for every integer $d\ge1$. Its ordered upper second moment is zero by letting $d$ grow **after** the limits. In the phases the approximation error is at most $\epsilon\|v_\alpha\|^2$ because $p_0\ge0$. Thus $y_{W,\phi}$ is continuous, and the triangle inequality in the respective $L^2$ spaces gives (4). This step handles reverse transitions even if some $\lambda_i$ are extremely small.

The phase spectral inputs here hold for the same family in **every** character chamber. The construction supplies a chamber, spread, relativistic field core and attachment for each character, with the designated one matching the chosen theory. Each attachment is onto, intertwines the joint spectral projections and gives heat $e^{-t p_0}$ by the Boltzmann identity and polarization. Consequently the joint support in each chamber is in the forward cone and is Lorentz invariant by covariance of translations and uniqueness of Fourier transforms. These facts do not use invariant-vector uniqueness in arbitrary phases. [Every-phase construction](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/EveryPhase/Pack.lean#L117-L202) · [Surjectivity and heat](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/EveryPhase/Projection.lean#L20-L51) · [Joint projections](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Next/BOUNDARY/Core.lean#L198-L214) · [Field core](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Next/BOUNDARY/Stage.lean#L190-L206)

## 5. Simultaneity without assuming a pure thermal limit

Consider finitely many open patches $O_s\subset(0,1)\times\mathbb T^3$. Let $U$ be the phases whose joint measures in these variables have nonzero projection in **each** patch. Define $A_s$ to be the event that for the sampled $i$ some $j$ with $c_j=c_i$ gives $(\lambda_j/\lambda_i,\theta_j-\theta_i)\in O_s$. Then

$$
 \liminf_\ell\liminf_N\Pr_\pi\Big(\bigcap_s A_s\Big)\ \ge\ \mu(U). \tag{5}
$$

For each patch, the condition on a phase is a union of open conditions $y_{W,\phi}>0$ for nonnegative continuous functions supported compactly in that patch. Indeed a nonzero projection acts nontrivially on some vector in the dense span of positive-time words. Approximate point words by compact separated smears using continuity of their Gram kernel, and use regularity of the finite vector measure to find $\phi$. Any finite combination fits inside some integer slab. The converse is immediate. This proves openness, and also proves that $\{\alpha:m_\alpha<m_*\}$ is open for $m_*>0$ by using the patch $(e^{-m_*},1)\times\mathbb T^3$.

Take $0\le h\le1$ continuous with support compactly contained in $U$ and nonzero integral. For each $s$, compactness supplies finitely many nonnegative tests in $O_s$ whose summed phase reading $y_s$ is strictly positive on the support. Choose $C_s>0$ with $C_s y_s\ge h$ everywhere. Write $Y_s$ for the summed thermal tests. On $A_s^c$ one has $Y_s=0$ exactly, by center preservation.

Using (3), choose positive diagonals $Z$ and $Z_s$ with phase errors below $\varepsilon$ in $L^2$ for $h$ and $C_sy_s-h$, respectively. By (4),

$$
 \overline{\lim}\ \mathbb E_\pi |C_sY_s-Z-Z_s|^2\le 4\varepsilon^2 .
$$

On $A_s^c$ the absolute value is at least $Z$. Hence the ordered upper limit of $\mathbb E_\pi[Z\mathbf1_{A_s^c}]$ is at most $2\varepsilon$. If there are $l$ patches, (2) and a union bound give

$$
 \liminf_\ell\liminf_N \mathbb E_\pi[Z\mathbf1_{\cap_s A_s}]
 \ \ge\ \int h\,d\mu-(1+2l)\varepsilon,\qquad
 \overline{\lim}\ \mathbb E_\pi Z^2\le(\|h\|_2+\varepsilon)^2.
$$

Cauchy–Schwarz and then $\varepsilon\downarrow0$ give a probability lower bound of $(\int h)^2/\int h^2\ge\int h$. Approximate the measure of $U$ from within by such functions. If $\mu(U)=0$ there is nothing to prove. This proves (5), independently of the number of patches. A separate estimate for each marginal probability would lose the intersection.

## 6. Proof of (1) and the outstanding estimate

For each fixed $\eta>0$ take a finite $\eta/3$-net of $D$ with centers $k_s\in D$. Use patches

$$
 O_s=(e^{-M},e^{-a/2})\times B_{\mathbb T^3}(k_s,\eta/3).
$$

If $m_\alpha<\sqrt{M^2-b^2}$ there is a nonzero joint support point with energy strictly below that threshold. Its invariant mass $\nu$ is at most its energy. A Lorentz transform brings its momentum to $k_s$ and its energy to $\sqrt{\nu^2+|k_s|^2}\in(a/2,M)$. This also works on the nonzero null cone since $a>0$. Hence all patches have nonzero projections in this phase. Applying (5) gives (1) since the simultaneous event implies $r_i\le 2\eta/3$. [Boost action](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Mink/Boost.lean#L26-L105)

Full support of $\mu$ and the openness proved above give the all-phase consequence. In the selected chamber the common heat ground space is the vacuum line. The chosen attachment preserves the vacuum and the translation spectral measure, so the same lower bound applies to its orthogonal complement in the intended real-time theory.

**Unresolved Wilson step.** Show that for some fixed $0<a<b<M$, $b<\pi$, the left side of (1) is zero on the specified isotropic sequence. Equivalently, for each probability tolerance, one needs some fixed resolution for which the probability of covering the annulus is below tolerance along arbitrarily large extracted periods and arbitrarily fine meshes within them. For this sufficient condition even transitions invisible to the registered probes count toward covering. A positive covering probability alone cannot establish gaplessness. No short-time perturbation, cylinder substitution or extrapolation of the Hamiltonian scaling supplies this estimate. No strictly positive unconditional continuum bound has been proved here.
