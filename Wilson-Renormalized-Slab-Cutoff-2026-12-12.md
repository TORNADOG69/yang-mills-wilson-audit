# A common spin cutoff for the renormalized periodic Wilson words

12 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69) · Uses [the thermal spin estimate #39](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/39)

The registered insertions can have large cutoff-dependent coefficients. There is a way to compress at physical slab boundaries with **one spin range independent of all the renormalization matrices**, while preserving the ordered limits of the centered correlations. The key estimate uses a long product of reflected copies inside each *fixed* physical torus. The arity can grow with the torus. The proof needs no convergence for such growing arities in the infrared.

This yields a test for a physical mass bound in terms of weighted transitions between **finite matrices**. The matrix entries still involve exact Wilson slab integrals, including all interior spins. The dynamical estimate on the transitions is open.

## 1. Precise setup

Use one accepted fundamental $\mathrm{SU}(2)$ family, with its actual scale, calibration, extracted periods, mixed table and phase resolution. Write $P$ for the integer physical period, $a=1/D$ the mesh, $n=PD$ the number of steps around time and $d=3n^3$ the spatial links. Use the ordinary periodic physical trace including all center sectors. Let $T$ be the one-step Wilson transfer divided by its top eigenvalue, $S=T^D$ the transfer by one physical unit, $Z=\operatorname{Tr}S^P$. Positivity, injectivity and powers refer to the gauge-invariant space. All traces below use this same normalization, including all factors of the Perron scalar inside marked slabs.

Take a fixed finite linear combination of the family's registered word smears on compact configurations of distinct points, with all times inside $(0,b)$ for an integer $b\ge1$, and positive margins from the two ends. There is no fixed upper bound on $b$, arity, degree or coefficients. Each term uses the lattice sum with the original mesh power $a^{4k}$ at arity $k$, the prescribed token insertions and a smooth separated test. Let $W$ be this width-$b$ slab integral. Use the corresponding adjoint under reflected conjugation. Write

$$
 B=S W S^2,\qquad w=b+3 .
$$

Blank padding is in physical units. In the vacuum vector convention this adds a left heat factor of duration one. Taking all such words still gives a total family since this heat factor has dense range. The right padding acts trivially on the continuum vacuum.

At sufficiently fine mesh, the finite stencils fit strictly inside their slabs. Splitting boundary spatial action equally, composing slabs by integration on the shared slice and projecting the endpoints via the time links give the ordinary Wilson transfer description. Translation by integer physical offsets is a literal lattice translation. Reflection includes the action on the labels and conjugation. These facts use [the actual cylinders, fixed stencils and covariance laws](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Source/Construction.lean#L22-L119). The same statements hold for the empty word with $W=S^b$.

For a positive integer $r$ let $J$ be the physical projection retaining twice-spin $m_e<r$ on every **spatial Haar link**. Put $Q=I-J$. Use the finite matrices on its range

$$
 R=JSJ,\qquad F=JBJ,\qquad Z_J=\operatorname{Tr}_J R^P .
$$

No projection is made inside $W$ or a physical unit of $S$. $R$ is positive definite because the original transfer is injective. $J$ commutes with spatial translations and center twists. The individual local token stencils admit moving a center cut off their support by a gauge transformation, so the insertion preserves center sector on physical endpoints. One should allow equal incoming and outgoing sectors of **any** center label.

The following common choice works, with $\beta$ evaluated at the actual cutoff and period,

$$
 L=\log(4d n^4),\qquad
 r=\left\lceil\max\{\sqrt{128\beta L},8L\}\right\rceil . \tag{1}
$$

This gives a potentially very large dimension at large volume, but depends on no insertion data. In particular no trajectory asymptotic for $\beta(a)$ is being imposed.

## 2. A reflected moment valid at each suitable fixed period

For sufficiently large $P$ depending on the fixed support and $b$ put

$$
 m=\left\lfloor\frac{P-2}{2b}\right\rfloor,\qquad
 h=\frac P{2m}-b,\qquad
 M_{W,P,N}^{2m}=\frac{\operatorname{Tr}\big(S^{P-2mb}(W^*W)^m\big)}{Z}. \tag{2}
$$

Then $m\ge1$, $0<h\le1$ eventually since $2\le P-2mb<2b+2$. The trace is nonnegative. For each sufficiently large **fixed** physical period this number has finite limit as the mesh is removed along the full sequence.

Indeed the $2m$ copies occupy consecutive intervals in a time segment of length $2mb\le P-2$. Translate the segment to $[-mb,mb]$. All supports are strictly inside the centered time chart. All spatial supports also fit eventually. Products of their tests are smooth compact separated tests since adjacent copies have positive margins, and the reflected tokens are fixed labels or finite combinations. After expansion the number of terms is finite at that period. One uses the clause giving convergence for **every suitable fixed** $p$ of each test. For this purpose one is free to choose a different finite test after fixing $p$. No single function is used to take a simultaneous diagonal limit. [Public smearing, suitability and the full row quantifier](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/PublicWilson.lean#L59-L92) · [Family identification and scale](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/checks/AcceptanceSpec.lean#L33-L57)

The point of (2) is the following Schatten estimate, with $M=M_{W,P,N}$,

$$
 \|W S^h\|_{2m}\le M Z^{1/(2m)}. \tag{3}
$$

For clarity, set $X=W^*W$. Interpolate the analytic product $X^{mz/2} S^{mhz}$ in $0\le\Re z\le1$. The operator norm at zero real part is at most one. At real part one the Hilbert–Schmidt norm is $\|X^{m/2}S^{mh}\|_2$, since the imaginary powers on the outside are isometries on their supports. Schatten interpolation at $1/m$ proves (3), using $\|X^{1/2}S^h\|_{2m}=\|WS^h\|_{2m}$. One may work throughout on finite compressions of $X$ in an increasing eigenbasis cutoff for $S$, regularizing zero eigenvalues of the finite $X$ and then removing that regularization. The compressed powers converge strongly with bounded norm at a fixed lattice. On the right $S^{mh}$ is Hilbert–Schmidt, and on the left $S^h$ belongs to Schatten $2m$, since $2mh=P-2mb\ge2$. Thus both sides converge by finite-rank approximation of these fixed ideal factors. No fractional time insertion needs to be evaluated by the lattice construction.

## 3. The compression error

Write
$\delta=\min(1,4d e^{-I_\beta(r)})$
where $I_\beta(r)=\sup_{t\ge0}\{rt-2\beta(\cosh(4t)-1)\}$. Equation (3) of [#39](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/39) gives
$\|QT^{1/2}\|_{2n}\le\sqrt\delta\, Z^{1/(2n)}$
by averaging imaginary link rotations in the original transfer. Formula (1) ensures $\delta\le n^{-4}$. Hölder with $T^{D-1/2}$ now gives

$$
 \|QS\|_P=\|SQ\|_P\le \sqrt\delta\,Z^{1/P}.
$$

For each $0<l\le P$ one has $\|S^l\|_{P/l}=Z^{l/P}$. Assign a slab of width $u$ the norm $\|\,\cdot\,\|_{P/u}/Z^{u/P}$. These norms are submultiplicative when widths add to at most $P$ by Schatten Hölder. Compression by $J$ cannot increase them. Use the factorization

$$
 B=S(WS^h) S^{1-h} S
$$

with widths $1,b+h,1-h,1$ respectively. A width-zero identity is harmless. Thus in the norm for its width, $B$ costs at most $M$, and $B-JBJ=QB+JBQ$ costs at most $2\sqrt\delta M$. The corresponding costs for $S$ are one and $2\sqrt\delta$.

For any cyclic list of padded marked slabs and single blank units filling $P$, write $A$ for its trace divided by $Z$, $A_J$ for the same list of finite matrices divided by $Z_J$, and $M_i$ for the separate costs (2) of its marked slabs. Telescoping with the preceding norms gives

$$
 \left|\frac{Z_J}{Z}-1\right|\le 2P\sqrt\delta,\qquad
 |A-A_J|\le \frac{4P\sqrt\delta}{1-2P\sqrt\delta}\prod_i M_i
 \quad (2P\sqrt\delta<1). \tag{4}
$$

Indeed the numerator error divided by $Z$ is at most $2P\sqrt\delta\prod M_i$, and $|A|\le\prod M_i$. The denominator difference contributes at most as much before dividing by $Z_J/Z$. These are finite-lattice estimates. The first bound could be sharpened by the identity-slot argument in #39.

For each fixed suitable large period, $P\sqrt\delta\to0$ in refinement and all the $M_i$ for a fixed list are bounded by Section 2. Thus the row errors vanish, regardless of the growth of those bounds with $P$. Centering by subtracting the product of the two separately computed periodic means works as well. Each factor converges to its own row value and products therefore converge. In the subsequent infrared limit use only the original fixed-arity pairings, **never** the growing-arity estimates in (2).

## 4. Reading the physical threshold as a weighted transition problem

Use a simultaneous basis for $R$ and the center symmetries with eigenvalues $\lambda_i>0$ of $R$. The matrices, including the labels $i$, depend on $N,p$. Put

$$
 \mu_J=Z_J^{-1}\operatorname{Tr}_J(R^{P-w}F),\qquad
 G=F-\mu_J R^w,\qquad
 \nu_{J,B}=\frac1{Z_J}\sum_{i,j}
 \lambda_i^{P-2w}|G_{ji}|^2\,\delta_{\lambda_j/\lambda_i} . \tag{5}
$$

Use the eigenvalues of the one-**physical**-unit matrix. There is no further factor of $1/a$ in the logarithm. The use of $R^w$ in centering is intentional. The compressed empty word $JS^wJ$ need not equal $R^w$. The prescription (5) subtracts the actual disconnected product for this finite trace. For each fixed nonnegative integer $s$ and eventually $P>2w+s$,

$$
 \int x^s\,d\nu_{J,B}
 =Z_J^{-1}\operatorname{Tr}_J(R^{P-2w-s}F^*R^s F)-|\mu_J|^2.
$$

By (4) and the accepted ordered limits this tends first in refinement, then along the extracted periods, to the $s$th moment of the mixed OS heat spectral measure $\nu_B$ of $v_B-\langle\Omega,v_B\rangle\Omega$, with $v_B=B_{\rm OS}\Omega$. Here heat time is one. Indeed the trace is the ordinary separated reflected two-word pairing before compression, with fixed blank widths at the central join and the rest of the period on the outside. The left padding fixes the same distance to the join in each copy. The mean terms likewise have their own public limits. The identification uses the [OS slab composition and reflection conventions](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/OS/Slabs.lean#L99-L160). No convergence of a particular eigenvalue or eigenvector has been assumed.

Ratios above one are allowed in (5). For any continuous $\phi$ compactly supported in $(0,1)$, extended by zero, one has

$$
 \lim_{\ell\to\infty}\limsup_{N\to\infty}
 \left|\int\phi\,d\nu_{J,B;N,o.\mathrm{per}(\ell)}
             -\int\phi\,d\nu_B\right|=0 . \tag{6}
$$

In fact, approximate $\phi$ by a polynomial on $[0,2]$. Beyond two a polynomial of degree $k$ costs at most $C x^k$, with integral there bounded by $C2^{-l}\int x^{k+l}\,d\nu_{J,B}$ for any fixed integer $l>0$. In the ordered upper limits this last moment is at most the total mass of $\nu_B$ since its support is in $[0,1]$. Let $l$ increase after fixing the polynomial. The approximation on $[0,2]$ costs only the uniform error times the bounded limiting total masses. This handles reverse transitions and does not assert a UV limit for the individual nonpolynomial tests at every period.

**Remaining estimate.** For a fixed $m_*>0$ in inverse reference units, let $\phi_*(x)=(x-e^{-m_*})_+(1-x)_+$, where $u_+=\max(u,0)$. The same proof covers this continuous function on $[0,\infty)$, including its zero at one. It would suffice to prove, for every fixed $W$ as above,

$$
 \boxed{\displaystyle
 \liminf_{\ell\to\infty}\liminf_{N\to\infty}
 \frac{\sum_{i,j}\lambda_i^{P-2w}|F_{ji}|^2\,
            \phi_*(\lambda_j/\lambda_i)}
      {\sum_i\lambda_i^P}=0 .} \tag{7}
$$

The diagonal subtraction drops out because $\phi_*(1)=0$. This is an exact criterion for an empty interval $(0,m_*)$ above the full mixed ground space. The necessity follows from (6). For sufficiency the nonnegative heat functional vanishes on all the indicated vectors and hence on their closed linear span. Distinct positive-time point words are approximated in norm by the separated smears by continuity of the off-diagonal Gram entries. Their span is dense by OS construction, and the common extra unit of heat preserves totality by injectivity. This proves the mixed statement. It requires a common $m_*$ but no convergence rate uniform in $W$.

For the phase passage use the uncentered slab vectors for this functional since it kills the ground space. For each polynomial in heat the phase readings are continuous and integrate to the mixed reading by evaluation on the entire concatenated words. Passing by uniform approximation on $[0,1]$ gives the same assertion for $\phi_*$ because the phase squared norms are continuous on the compact character space. Nonnegativity and full support give vanishing at **every** phase if (7) holds. The same density argument in each chamber and the identification of its heat with the relativistic time translation give the claimed selected bound under (7). This avoids treating the mixed mean as the selected mean. See [ground slots and mixture](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Phase/Mixture.lean#L44-L148), [projection transport](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/EveryPhase/Projection.lean#L20-L51) and [the earlier phase argument #12](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/12).

## Checkpoint

Equation (7) is **unproved for every positive candidate threshold**. The upper bounds on spin tails do not suppress the ratio window in (7). The finite matrices still grow with volume and refinement and their entries require full interior integrals. The estimate gained here removes the dependence of the boundary spin range on the size of each bare representative, while keeping the actual renormalized fields and the order of limits. There is no unconditional physical lower bound and no independent end-to-end verification.
