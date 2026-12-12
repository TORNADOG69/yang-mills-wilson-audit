# The endpoint potential of the centered Wilson temporal pair

2026-12-12. Finite-transfer identity and a conditional reduction. This does not estimate the endpoint potential in the four-dimensional Wilson law or prove a gap.

Let $P$ be the vacuum-transformed reversible Markov transfer on $L^2(\pi)$ at a finite Wilson cutoff. Write $\mathcal E_j(f)=\langle f,(I-P^j)f\rangle$. Use a real bounded reflected one-slab score; if it depends on variables inside the slab, replace it by its conditional expectation given the two slices. Assume the resulting score $b(x,y)$ is symmetric and $|b|\le B$. Thus $A(x,dy)=b(x,y)P(x,dy)$ is self-adjoint. Define $h=A1$, $\mu=\pi(h^2)$, and the unmodified, scalar-vacuum-centered pair $R=A^2-\mu P^2$. As in [PR #7](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/7), this uses reflection at the common slice and does not posit independence within a slab.

## Exact reduction

Put
$$
g(x)=(Ah)(x)-\mu=\mathbb E[b(X,Y)b(Y,Z)\mid X=x]-\mu.
$$
Then $\pi(g)=0$, and for complex or real $f$,
$$
\left|\langle f,Rf\rangle-\int g|f|^2\,d\pi\right|
\le (B^2+\mu)\mathcal E_2(f)\le 2(B^2+\mu)\mathcal E_1(f).
$$
In particular, on any given excited subspace, energy-form control of the original centered two-slab insertion is **equivalent**, up to the stated additive constant, to energy-form control of multiplication by this single potential. The same is true for an upper bound alone or a lower bound alone. At fixed cutoff the comparison is volume-independent if $B$ is. Conversion to physical units or any cutoff-dependent rescaling of the insertion must carry the comparison constant along.

**Proof.** Integrate the product over the intermediate slice to represent $R$ as a signed two-step kernel $r$. The symmetric measure $\pi(dx)r(x,dz)$ is dominated in total variation by $(B^2+\mu)\pi(dx)P^2(x,dz)$. Its row sum is $R1=Ah-\mu$. The mean is zero since $\langle1,A^2 1\rangle=\|h\|_2^2$. Expanding an endpoint difference against this symmetric signed measure gives
$$
\langle f,Rf\rangle=\pi(g|f|^2)-\tfrac12\int |f(x)-f(z)|^2\,\pi(dx)r(x,dz).
$$
Domination proves the first comparison. The second follows from $2(I-P)-(I-P^2)=(I-P)^2\ge0$. No positivity of the signed measure is assumed.

The conditional mean at the midpoint is $h^2$, whereas the endpoint sees $Ah$. The endpoint potential captures every contribution larger than energy order, even when the midpoint potential is constant. Both decompositions subtract the same $\mu$.

## Two sanity checks

- The excited-band family in [PR #8](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/8) has $h^2$ constant but an insertion of order $\sqrt{\mathcal E_1}$ on normalized low-energy states. By the comparison, its endpoint potential must carry that order, up to an error of order $\mathcal E_1$.
- Conversely, an oscillating $h^2$ does not force an oscillating $g$. Take $P=J/3$ on three equally likely states, where $J$ is the all-ones matrix. Set $A=Q/5$ with $Q=I-2vv^T/(v^Tv)$, $v=(1,2,0)$. Then $A$ is permitted by a bounded symmetric score $b=3A$ and its $h^2$ values are distinct. But $A^2=I/25$, so $g=0$ and $R=(I-P)/25$ exactly. This is a reversible finite-state example, not a Wilson example.

Run **python check_pair_endpoint_potential_20261212.py**. It checks detailed balance, the exact signed-kernel identity, the two-step comparison, and the three-state example as rational arithmetic. The next Wilson-specific step is to bound the endpoint potential on low-energy states for the intended block probe in the required scaling regime. The identity neither supplies that bound nor turns midpoint centering into a proof of it.
