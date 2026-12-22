# Gap-free symmetric centering of a reflected slab score

2026-12-12. A finite-transfer lemma for a **modified** insertion. Unlike the one-sided midpoint subtraction in [PR #7](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/7), the same corrected score stays invariant under reversal of either slab. This does not control the unmodified endpoint term of [PR #9](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/9) or prove a mass gap.

Let $P$ be a reversible Markov transfer with $0\le P\le I$ on $L^2(\pi)$, as for the vacuum-transformed positive physical Wilson transfer at finite cutoff. Let $A(x,dy)=b(x,y)P(x,dy)$ for a symmetric, real endpoint score with $|b|\le B$, and set $h=A1$. For a slab observable, $b$ can be its reflected conditional expectation given the endpoints. The only symmetric endpoint subtraction of the form $u(x)+u(y)$ giving zero conditional mean is
$$
u=(I+P)^{-1}h,\qquad c(x,y)=b(x,y)-u(x)-u(y).
$$
Indeed $C1=h-(I+P)u=0$ for $C(x,dy)=c(x,y)P(x,dy)$. The inverse has $L^2$ norm at most one; this uses positivity, not a gap above the vacuum. There is also uniform control on $L^p$ for every finite $2\le p<\infty$. No uniform $L^\infty$ bound for the exact inverse is used.

Put $Q=(I-P)/2$. The finite filter $u_m=\frac12\sum_{j=0}^{m-1}Q^j h$ uses only powers $P^j$ through $j=m-1$. For $c_m=b-u_m(x)-u_m(y)$ write $C_m=c_mP$, $r_m=C_m1$. Then
$$
r_m=Q^m h,\quad \|r_m\|_p\le 2^{-2m/p}\|h\|_p,\quad
\|c_m\|_\infty\le (m+1)B .
$$
The polynomial is a finite temporal filter, not a spatial localization statement. The residual estimate follows from $\|Q\|_{2\to2}\le1/2$ and $\|Q\|_{\infty\to\infty}\le1$, by interpolation. The same geometric series gives $\|u\|_p\le\|h\|_p/[2(1-2^{-2/p})]$. The bound on $c_m$ is the finite sum estimate $\|u_m\|_\infty\le mB/2$.

## Reflected pair estimate

If $C_m$ is used on both slabs, then the pair form is $\langle f,C_m^2 f\rangle=\|C_m f\|_2^2$. For any $f\in L^4(\pi)$ and $\mathcal E(f)=\langle f,(I-P)f\rangle$, write $C_m f=r_m f+\int c_m(x,y)(f(y)-f(x))P(x,dy)$. Conditional Cauchy–Schwarz and reversibility bound the second term by $\sqrt{2}\|c_m\|_\infty\mathcal E(f)^{1/2}$. For the first term use $\|r_m\|_4$ and $\|f\|_4$. Thus
$$
\|C_m f\|_2\le 2^{-m/2}B\|f\|_4+\sqrt2(m+1)B\sqrt{\mathcal E(f)}.
$$
If the exact $u$ is bounded on the given lattice, $C1=0$ and $\|Cf\|_2^2\le2\|c\|_\infty^2\mathcal E(f)$ without a state norm assumption. For a continuous bounded finite-cutoff kernel relative to $\pi$, boundedness of $u$ follows from $u=h-Pu$ and $P:L^2\to L^\infty$; its constant need not be uniform with volume or cutoff.

## What this does not remove

Write $S=M_uP+PM_u$, so $A=C+S$. The original pair is $C^2+CS+SC+S^2$ before scalar subtraction. Its vacuum vector is $A1=h$, not $C1=0$, and its endpoint potential is still $Ah-\pi(h^2)$. A gap-free inverse for the counterterm therefore does not show the original mixed terms are small. The next Wilson-specific step is to show that the endpoint subtraction can be represented by the proposed *physical* matched energy insertion, or to bound its original leftover endpoint form uniformly on the low-physical-energy sector. No cutoff-uniform state norm or spatial locality was proved.

Run **python check_symmetric_slab_centering_20261212.py** for exact rational tests of the filter, centering equation, and pair energy form in a two-state positive reversible chain. For the physical transfer construction, see [Lüscher, CMP 54 (1977)](https://doi.org/10.1007/BF01614090).
