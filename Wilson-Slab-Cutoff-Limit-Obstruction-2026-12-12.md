# A spurious transition after a small thermal truncation

12 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69)

A small discarded thermal weight, even with convergent word moments at every fixed arity in the large-period limit, can leave a false positive line in the compressed **centered** correlation. This is a three-state transfer example. It tests a change of quantifiers in the proposed spin cutoff argument. It is not a Wilson counterexample.

## 1. A fixed projection and a positive kernel

Take an arbitrary $m>0$, $\lambda=e^{-m}$, integer period $P$ and a number $0<t<1/2$ tending to zero. Use counting measure and the orthonormal basis

$$
 e_0=(1,1,1)/\sqrt3,\quad e_1=(1,1,-2)/\sqrt6,\quad e_2=(1,-1,0)/\sqrt2 .
$$

Fix $J$ projecting onto $e_0,e_1$, so it even contains the constant. Put $u=(e_0+e_1)/\sqrt2$, and let $O_t$ rotate the $u,e_2$ plane, fixing its orthogonal complement, by

$$
 O_t e_2=\sqrt{1-2t}\,e_2+\sqrt{2t}\,u,\qquad
 O_t u=\sqrt{1-2t}\,u-\sqrt{2t}\,e_2 .
$$

With $f_i=O_t e_i$ write $p_i=f_i f_i^*$. Use one physical unit per step and set

$$
 S=p_0+\lambda p_1+t p_2,\quad W=t^{-4}p_2,\quad
 B=SWS^2=t^{-1}p_2,\quad Z=\operatorname{Tr} S^P=1+\lambda^P+t^P .
$$

The transfer is positive definite, symmetric, and entrywise strictly positive for small enough $t$ depending on $m$. At $t=0$ the off-diagonal entries between the first two sites are $1/3+\lambda/6$ and those to the third site are $(1-\lambda)/3$. The diagonals are positive. The marked step can be realized by a bounded real path insertion $W(x,y)/S(x,y)$ at each fixed $t$. No uniform pointwise bound is assumed.

The discarded weight and a stronger norm estimate are small. With $Q=I-J$ one has

$$
 \frac{\operatorname{Tr} Q S^P}{Z}
 =\frac{t(1+\lambda^P)+(1-2t)t^P}{Z},\qquad
 \frac{\|S^{1/2} Q S^{1/2}\|_P}{\|S\|_P}
 =\frac{t(1+\lambda)+(1-2t)t}{Z^{1/P}}\le3t .
$$

Indeed the second positive sandwich is rank one. Meanwhile $R=JSJ$ on the retained space has eigenvalues converging to $1,\lambda$ with errors $O(t)$, as follows by substituting the rotation into the two-by-two matrix. The lost Perron normalization also tends to zero.

## 2. The original word vanishes

For $k$ copies of $W$ and any intervening blank steps filling the period,

$$
 \frac{\operatorname{Tr}(S^{P-k} W^k)}{Z}=\frac{t^{P-5k}}{Z}.
$$

The same formula holds if some or all steps are changed to the padded $B$ of width four and the blank widths adjusted. Adjoints have the same value. For any fixed $k$ all these readings tend to zero if $P\to\infty$ and $t\to0$. In particular for a fixed integer separation $s\ge0$ the centered pair is exactly

$$
 C_s=\frac{t^{P-10}}Z-\left(\frac{t^{P-5}}Z\right)^2 ,
$$

independent of $s$, hence tending to zero.

## 3. The compressed line survives centering

Yet $F=JBJ$ has all four entries equal to one in the retained basis, because $J f_2=\sqrt t(e_0+e_1)$. Set $Z_J=\operatorname{Tr}_J R^P$ and take $P t\to0$. By telescoping products of contractions $R^{P-c}$ converges to $e_0 e_0^*$ for every fixed integer $c$ (for large $P$), since $\|R-\operatorname{diag}(1,\lambda)\|=O(t)$. Therefore $Z_J\to1$ and

$$
 \frac{\operatorname{Tr}_J(R^{P-8-s} F^* R^s F)}{Z_J}
 -\left|\frac{\operatorname{Tr}_J(R^{P-4}F)}{Z_J}\right|^2
 \longrightarrow 1+\lambda^s-1=e^{-ms}.
$$

The limiting difference is a transition visible to this **compressed word** and invisible to the original one. The low eigenvalue itself was present all along. This example gives no counterexample to spectral convergence of the low matrix eigenvalues. Extra observables in the three-state system could see those eigenvalues even before compression.

## 4. Where the stronger argument uses the actual hypotheses

* With $t=e^{-P}$, independent of mesh index $N$, every fixed-period row is finite and the norm cost tends to zero exponentially in the infrared. It does **not** tend to zero during refinement at fixed $P$. The packed trace with $l=\lfloor(P-2)/2\rfloor$ copies of $W^*W$ is $t^{P-10l}/Z$, finite in each row but extremely large with $P$. A small error only in the outer limit cannot be multiplied by that cost without an additional rate.
* With $t=e^{-N-P}$ the norm cost goes to zero even in refinement, and every fixed-arity reading has a finite UV limit for all sufficiently large periods depending on that arity. But the packed trace above diverges as $N\to\infty$ at each large fixed $P$. The same compressed answer follows by first taking $N\to\infty$ in the two-by-two matrices and then $P\to\infty$. Thus mere eventual suitability in an arity-dependent weak sense would be insufficient.

For the actual Wilson smears the stronger [public convergence clause](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/PublicWilson.lean#L75-L92) gives a finite UV limit at **each suitable fixed period** of each separated test, which permits taking a period-dependent but then fixed number of reflected copies in that row. The spin estimate [#39](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/39) also permits making the discarded norm vanish already inside each row. These two facts together avoid both failures above. The example explains why dropping one of them in a general transfer comparison is unsafe. It gives no positive rate for the surviving physical Wilson transitions.
