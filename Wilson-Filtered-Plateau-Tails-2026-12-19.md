# The whole finite-circle shear tail in the ordered Wilson limit

19 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69)

This uses the finite isotropic Wilson transfer of [#196](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/196), the filter of [#209](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/209), and the continuum hypotheses in [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64). We use the shell decomposition in Sections 1 and 3 of the companion **Wilson-Filtered-Shear-Loss-2026-12-18.md** on **codex/filtered-shear-loss**. The finite-circle formulas below hold without that decomposition. The ordered conclusions use it, in particular its exclusion of a zero-energy atom. The estimates are additive. They leave the fixed-step relative loss of [#210](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/210) open.

In this note $o_{\rm ord}(1)$ means the absolute error is at most any prescribed positive tolerance for all sufficiently late extracted periods and then for all sufficiently fine meshes at each such period. A supremum inside this notation is taken **before** both limiting operations. We allow the onset indices to depend on fixed physical shifts.

## 1. Low transition weights, including the thermal part

Keep the exact two reflected smears of #64, separation of centers $4+n$, time circumference $2L$ and $D=L-4$. Use compatible shifts, e.g. a fixed positive even integer $b$ in physical units. For the signed Hermitian slab $X$ and positive transfer of #196 let $\mu$ denote the probability of $d=|E_i-E_j|$ in the baseline squared matrix elements. Normalize by $B(0)>0$ at the same cutoff and period. With $R_a(n)=B(n)/B(0)$,
$$
 R_a(n)=\int \frac{e^{-nd}+e^{-(2D-n)d}}{1+e^{-2Dd}}\,d\mu(d).
                                                                    \tag{1}
$$
All entries, including the ones with both absolute energies high, remain in this sum. Define $F_a(n)=R_a(n-b)+R_a(n+b)-2R_a(n)$. Let $\mu_b$ be the probability obtained by multiplying the baseline probability by
$$
 (1-e^{-bd})^2\frac{1+e^{-2(D-b)d}}{1+e^{-2Dd}}
$$
and dividing by $F_a(b)$. This is defined eventually by #210. It is the law for the filtered measurement at its first offset. Its analog of (1) uses $D-b$, $n-b$ and $F_a(n)/F_a(b)$.

Write $P_s(x)=\int_0^x v^{s-1}e^{-v}\,dv/(s-1)!$. The following hold **simultaneously over the window width** $u\ge0$:
$$
\begin{aligned}
 \mu([0,u])&\le \tfrac{45}4 P_6(4u)+o_{\rm ord}(1),\\
 \mu_b([0,u])&\le \tfrac{45}4 P_8((4+b)u)+o_{\rm ord}(1).
\end{aligned}                                                       \tag{2}
$$
In particular $P_s(x)\le x^s/s!$. Exact and arbitrarily near degeneracies have vanishing total baseline weight in any window shrinking to zero in the ordered sense. This does not exclude weight in a fixed small window.

To prove (2), apply (1) at each fixed $n=jb$ to the compact variable $\lambda=e^{-bd}$. The difference from its $j$th moment is at most $2n/[e(2D-n)]$ by $1-e^{-2nd}\le2nd$, as in [#197](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/197). The same argument applies to the filtered probability. Hence every polynomial integral converges in the ordered sense to its counterpart for the ordered energy laws with moments $R(jb)$ and $G_b(b+jb)/G_b(b)$ respectively. The latter laws are the shell mixtures of the companion note. They have continuous distribution functions in $\lambda$ including both endpoints, by the densities in energy, absence of a shear ground atom and finite normalization. Continuous approximation above and below each interval indicator proves convergence at each threshold. Choose a finite partition on which the limiting mass of each interval is below a given tolerance and use monotonicity between the finitely many thresholds. This proves uniform absolute convergence of distribution functions. The Gamma bounds in (2) now follow from the decreasing-test comparison in the companion note with $t=4$ and $t=4+b$. This proof does not need convergence of spectral probabilities at each fixed period before extraction.

## 2. A bound on the backward image with no mesh cost

For all valid $b\le n\le D$ with $W=2D-n-b>0$, set $f(d)=(1-e^{-bd})^2$. There is an exact formula
$$
 0\le F_a(n)-\int f(d)e^{-(n-b)d}\,d\mu(d)
 =\int f(d)e^{-Wd}\frac{1-e^{-2nd}}{1+e^{-2Dd}}\,d\mu(d)
 \le 2nb^2\left(\frac3{eW}\right)^3.                              \tag{3}
$$
Expand (1), bound the two factors by $b^2d^2$ and $2nd$, and maximize $d^3e^{-Wd}$. Furthermore the rightmost bound may be multiplied by $o_{\rm ord}(1)$ **uniformly over** $b\le n\le D$. Indeed after division by that bound the small window $d\le u$ costs at most $\mu([0,u])$. On its complement the maximum of $(Wd)^3e^{-Wd}$ tends to zero uniformly since $W\ge D-b$. Use (2) and then take $u$ small. In particular $F_a(n)$ has a backward-image error $o_{\rm ord}(D^{-3})$ at fixed $n$. This controls the image of the actual finite probability. Replacing the probability itself by its limit has no such proved rate.

The unfiltered readings satisfy
$$
 \sup_{0\le n\le D}|R_a(n)-R(n)|=o_{\rm ord}(1)                    \tag{4}
$$
on the valid grid. For the forward contribution use uniform cumulative convergence and the monotone test $e^{-nd}$ of range at most one. The remainder in (1) is at most $\int e^{-Dd}\,d\mu(d)$, which tends to zero by the same small-window argument. At unregistered real arguments $R$ denotes the Laplace interpolation, used here only for bounds. In particular the periodic plateau at the midpoint, when measured, vanishes relative to the bare baseline in this ordered limit. No relative uniform convergence to the small values of $R(n)$ is inferred.

## 3. Summing the entire finite-circle contrast

There is stronger control than pointwise convergence for the filtered readings. Set $m=\lfloor D/b\rfloor$, $r_j=R_a(jb)$, and form the following nonnegative sequence on $j\ge1$:
$$
 h_j=\begin{cases}
 j F_a(jb)&j<m,\\
 m(r_{m-1}-r_m)&j=m,\\
 0&j>m .
 \end{cases}
$$
Only the final **slope** is required if the midpoint is off the grid. For $mb=D$ it is half the midpoint contrast times $m$, as in #210. If an endpoint needs extra buffers one may stop at any earlier valid $m$ tending to infinity. We have
$$
 \sum_{j\ge1}|h_j-j G_b(jb)|=o_{\rm ord}(1).                       \tag{5}
$$
Indeed finite telescoping gives $\sum h_j=1-r_m$ and (4) gives $r_m=o_{\rm ord}(1)$ when $mb\to\infty$. The limiting sum is one by integrating $\sum_{j\ge1}j(1-\lambda)^2\lambda^{j-1}=1$ against the limiting baseline law, which has no atom at one. Every fixed prefix converges by #64. Subtract a sufficiently long fixed prefix from the two total masses to control both tails. Alternatively, the upper bound one on the finite total alone suffices. In that proof the vanishing of $r_m$ follows as a consequence.

The tail has the explicit uniform bound, for **all** integers $J\ge1$,
$$
 \sum_{j\ge J} h_j
 \le \frac{315}{4}\left(\frac4{4+(J-1)b}\right)^6+o_{\rm ord}(1).   \tag{6}
$$
The limiting tail equals $J R((J-1)b)-(J-1)R(Jb)$. Its test $\lambda^{J-1}(J-(J-1)\lambda)$ is nonnegative and decreasing in energy. The same Gamma comparison bounds the tail by
$$
 \frac{45}4\left(\frac4{T}\right)^6
 \left[1+(J-1)\left(1-\left(\frac{T}{T+b}\right)^6\right)\right],
 \qquad T=4+(J-1)b .
$$
The bracket is at most seven. Apply (5) to conclude (6). In particular there is no lost first moment of the contrast at offsets that recede with the torus. The additive tolerance in (6) cannot be divided by the displayed power uniformly in $J$.

## 4. Exact finite check

Run the following with Python 3. It uses the reciprocal pair in (1) and includes misaligned midpoints, equal energies and the final slope. The notation $z=e^{-d}$ uses unit lattice steps for this check.

~~~python
from fractions import Fraction as Q
from itertools import product

count = 0
for D, b, a in product(range(4, 25), range(1, 4), range(1, 9)):
    m = D//b
    z = Q(a, 8)
    def r(t):
        return (z**t+z**(2*D-t))/(1+z**(2*D))
    def f(t):
        return r(t-b)+r(t+b)-2*r(t)
    h = [j*f(j*b) for j in range(1, m)]
    h.append(m*(r((m-1)*b)-r(m*b)))
    assert min(h) >= 0 and sum(h) == 1-r(m*b)
    for j in range(1, m+1):
        t = j*b
        diff = f(t)-(1-z**b)**2*z**(t-b)
        assert diff == (1-z**b)**2*z**(2*D-t-b)*(1-z**(2*t))/(1+z**(2*D))
        assert sum(h[j-1:]) == j*r((j-1)*b)-(j-1)*r(t)-r(m*b)
        count += 1
print(count)
~~~

## Unresolved

A distribution extending down to zero with a continuous energy density proportional to $E^5 e^{-4E}$ obeys these conclusions and fails the fixed-step test of #210. This is a control law, not a Wilson counterexample. What remains is a dynamical estimate giving an actual positive interval of exclusion, or equivalently a loss bounded away from zero in the late filtered ratios at a fixed physical step under the hypotheses of #210.
