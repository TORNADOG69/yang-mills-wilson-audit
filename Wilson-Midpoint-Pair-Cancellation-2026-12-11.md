# Exact double-centering for a temporal pair on the Wilson transfer

2026-12-11. This is a finite-lattice identity and a conditional block bound for a **modified** signed two-slab insertion. It uses the exact reversible physical Wilson transfer; it does not bound the entire original centered probe or prove a continuum gap.

## The paired fluctuation

On the finite spatial lattice write the vacuum-transformed transfer as $P=e^{-aH}$ on $L^2(\pi)$, where $\pi$ is the law of a time slice in the stationary vacuum path. Use three successive slices $X,Y,Z$. Given $Y=y$, the past and future slabs are independent with the same reflected law. This holds first for the slice chain by reversibility, and for slab variables by the transfer construction, with the conditional slab kernels reflected as well. One may instead use their conditional expectations given the endpoints. For the physical lattice transfer see [Lüscher, CMP 54 (1977)](https://doi.org/10.1007/BF01614090). This is not a claim of conditional independence for two links *within* a slab.

Let $b(y,x)$ be any bounded real gauge-invariant temporal score on a slab, written with the midpoint as its first argument. The one-step counterpart on the right slab uses precisely the reflected convention. In particular one may take the half-trace or the deficit of a chosen marked temporal plaquette, or a weighted sum of such quantities. For a slab variable with extra randomness the integrals below include that randomness. Set
$$
h(y)=\mathbb E[b(Y,X)\mid Y=y],\qquad
(Df)(y)=\mathbb E[(b(Y,X)-h(Y)) f(X)\mid Y=y],\qquad
v(y)=\operatorname{Var}(b(Y,X)\mid Y=y).
$$
The signed product insertion
$$
F=(b(Y,X)-h(Y))(b(Y,Z)-h(Y))
$$
has endpoint form $\mathbb E[F\overline{f(X)}f(Z)]=\|Df\|^2$. More generally two different reflected scores give the mixed form $\langle D_1f,D_2g\rangle$. In particular $D1=0$ and there is no vacuum-to-excited matrix element.

Write $\mathcal E(f)=\langle f,(I-P)f\rangle$. Subtract $f(y)$ inside $D$ and use conditional Cauchy–Schwarz:
$$
|Df(y)|^2\le v(y)\,\mathbb E[|f(X)-f(Y)|^2\mid Y=y].
$$
Integrate and use stationarity and self-adjointness, which identify the integrated squared difference with $2\mathcal E(f)$. Thus $0\le D^*D\le 2\|v\|_\infty (I-P)$ as forms; this holds also for complex vectors. On the physical energy band $H\le\Lambda$, the pair's compression has norm at most $2\|v\|_\infty(1-e^{-a\Lambda})$. This proves an energy-order bound, not merely a square-root-energy bound, for the doubly centered pair. No inverse gap appears.

In particular for a single unscaled half-trace, the conditional variance is at most 1 (range $[-1,1]$); the deficit has the same variance. Sharpness of the universal factor 2: take the symmetric two-state chain with flip probability ε in (0, 1/2), use the flip indicator as the score, and take f=(1,−1). Then v=ε(1−ε), Df=−2ε(1−ε)f and the energy is 2ε. The ratio of the squared norm to v times the energy is 2(1−ε), approaching 2. This is a finite toy check, not an assertion of sharpness for Wilson theory.

The compensation defines a new observable through the true vacuum half-path law. It is not asserted to be a finite-range spatial counterterm.

## The exact block target

If the one-slab score is a sum $b_w=\sum_e w_e b_e$, the variance factor in the preceding bound is the essential supremum of $w^\top\Sigma(y)w$, where $\Sigma_{ee'}(y)=\operatorname{Cov}(b_e,b_{e'}\mid Y=y)$ is the one-slab conditional covariance matrix. A cutoff- and volume-uniform operator bound $\Sigma(y)\le C I$ for the *scaled* scores $b_e=\beta(1-s_e)$ would give $2 C(1-e^{-a\Lambda})/M$ for the pair of two equal-weight averages over $M$ links; for weights $1/M$ on $B$ crossing links it gives $2C(1-e^{-a\Lambda})B/M^2$. These two statements are **conditional**. Alternatively the integral of $w^\top\Sigma(Y)w$ times the conditional squared increment above would suffice, without an essential supremum. An average of conditional curvature against midpoint $|f(Y)|^2$ as in the [state-weighted note](Wilson-Temporal-Pair-State-Weighted-2026-12-10.md) is not that weighted energy estimate. From boundedness alone the scaled single-face statement is $2\beta^2(1-e^{-a\Lambda})$; no pointwise improvement for scaled scores or block decorrelation is claimed.

## Why ordinary vacuum subtraction does not give this result

Define $Af(y)=\mathbb E[b(Y,X)f(X)\mid Y=y]$ and let $M_h$ denote multiplication by $h$. The raw product has operator $A^*A$. The proved estimate is for $(A-M_hP)^*(A-M_hP)$, since conditional centering of the *score* gives $D=A-M_hP$. In particular the natural two-slab scalar subtraction is $A^*A-\pi(h^2)P^2$, not $D^*D$. Its decomposition is
$$
D^*D + D^*M_hP + P M_hD + P M_{h^2-\pi(h^2)}P .
$$
In this display the right-hand side equals the scalar-subtracted operator by direct multiplication. The cross term can cost order $\sqrt{\mathcal E(f)}$; the last term is an independently centered midpoint potential. Neither is controlled to energy order by the conditional-independence calculation. For an exact counterexample to inferring a pure-energy bound for the scalar-subtracted product, take the symmetric two-state transfer with diagonal $3/4$, off-diagonal $1/4$, and score $b(x,y)=1_{x=y=0}$. Then $h=(3/4,0)$ and $(A^*A-\pi(h^2)P^2)1=(9/32,-9/32)$. Mixing $1$ with an arbitrarily small multiple of $(1,-1)$ yields a linear term against quadratic energy. This is a counterexample to the inference, not to an estimate on the orthogonal complement or on Wilson theory.

Run `python check_midpoint_pair_cancellation_20261211.py` for finite rational path enumeration and the explicit two-state witness. The unresolved four-dimensional calculation is control of the unmodified block insertion, including the cross and midpoint terms, uniformly in physical energy, volume and cutoff. The signed-pair identity on its own neither bridges the rotor regime of [PR #6](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/6) to the isotropic limit nor controls the actual blocking error of [PR #1](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/1).
