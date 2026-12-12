# When can transported averaging be composed with linear error?

12 December 2026 · [Audit base](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69) · [Question in #26](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/26)

Use the [#24 path convention](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/24) with the first coordinate traversed before the second. Coarse links are straight products. The examples below concern the averaging operator on adjoint one-forms, with no claim about Wilson probability or a physical spectrum.

For $H=2^k$, $k\ge2$, write $Q^{[k]}$ for $k$ successive steps at block size two and $Q_H$ for the direct step at size $H$. Let $\epsilon$ be the maximum adjoint plaquette deviation from the identity in operator norm on the fine lattice.

* With just this hypothesis an error estimate $C H\epsilon$ fails for any uniform $C$. An error of order $H^2\epsilon$ is necessary, even for arbitrarily small fixed $H^2\epsilon$.
* With every translated dyadic square up to size $H$ bounded by the same $\epsilon$, an error of order $H\epsilon$ is necessary. This remains true when the coarser square holonomies are all exactly trivial.

Both powers match upper bounds. For each endpoint summand the two positive paths differ by at most $2(H-1)^2$ unit-step swaps in two dimensions. Each costs at most $\epsilon$. Alternatively sort the coordinate digits from the composition into direct order. A scale-$2^j$ run crossing a scale-$2^i$ run for $j>i$ costs at most $2^{j-i}$ plaquettes of side $2^i$. At most three inverted digit-type pairs occur per pair of scales, including the extra line digit. Under the translated multiscale bound the total cost is at most $3\epsilon\sum_{i<j<k}2^{j-i}\le 6 H\epsilon$. A uniform cost bounds the operator norm by the Schur test against the free averaging matrix, which has norm one.

## One output row suffices

Work on an $N\times N$ torus with $N\ge 8H$ divisible by $H$. Use commuting SU(2) links, writing their adjoint action on a fixed real two-plane as complex multiplication by a unit phase. Each such rotation is realized by a diagonal SU(2) element. Keep the one-form component in direction two. For the row at the origin the direct operator averages the paths

$$
 (0,0)\to(x,0)\to(x,y+j),\qquad 0\le x,y,j<H,
$$

with weight $H^{-2}$. Write $x_i,y_i,j_i$ for their binary digits at scale $2^i$. The composed operator uses the same weights and endpoints by expansion. It walks $2^i x_i$ horizontal steps and then $2^i(y_i+j_i)$ vertical steps for each $i=k-1,\ldots,0$ in that order. Suppose horizontal links in this rectangle are identity and the vertical rotation is $e^{i\phi(x)}$. Use the unit vector

$$
 a_2(x,t)=e^{-it\phi(x)}/\sqrt{H(2H-1)}
 \quad (0\le x<H,\ 0\le t\le 2H-2),
$$

zero elsewhere and in the other component. Every direct summand has the same phase after transport. If the direct path rotation exceeds the composed rotation in angle by $0\le b\Delta\le1$, taking the imaginary part of the difference in this row gives

$$
 \|Q^{[k]}-Q_H\|\ge
 \frac{H}{\sqrt{H(2H-1)}}\mathbb E\sin(b\Delta)
 \ \ge\ \frac{b}{2\sqrt2}\mathbb E\Delta . \tag{1}
$$

Here $x,y,j$ are independent uniform digit strings. The test vector is a real adjoint field in the displayed plane. Its normalization counts distinct endpoints, whereas the average counts paths, including all multiplicities.

## Constant flux

Take $b=4\pi/N^2$, $\phi(x)=bx$. Use the horizontal seam rotation $e^{-ibNt}$ at $x=N-1$, identity on other horizontal links. The plaquette angle is $b$ throughout, including the corner modulo $4\pi$ for the SU(2) lift. Indeed at the seam the ratio of horizontal links contributes $bN$ modulo $4\pi$ and the difference of vertical angles is $-b(N-1)$. Thus $\epsilon=2\sin(b/2)\le b$. No test path approaches that seam.

At stage $l$ the walk lacks precisely the horizontal low digits of indices $i<l$. Therefore

$$
 \Delta=\sum_{i<l} 2^{i+l}x_i(y_l+j_l),\qquad
 \mathbb E\Delta=\tfrac12\sum_{i<l}2^{i+l}=
 \frac{(H-1)(H-2)}6\ge H^2/16 .
$$

The maximum angle loss is at most $2bH^2<1$. By (1) the norm is at least $H^2\epsilon/(32\sqrt2)$. Taking $N/H$ to be any sufficiently large fixed integer permits as small a scaled curvature as desired. Taking it to infinity still contradicts a uniform $O(H\epsilon)$ estimate.

## Alternating field with flat coarser plaquettes

Now use identity horizontal links everywhere, $\phi(x)=b(x\bmod 2)$, and $0<b\le1/(2H)$. Unit plaquettes alternate angles $b,-b$, and every translated square of even side has identity holonomy because its vertical sides are identical. Again $\epsilon=2\sin(b/2)\le b$.

Before the last digit every vertical run is on an even column. The final run is on the target column. Thus

$$
 \Delta=x_0\sum_{l=1}^{k-1}2^l(y_l+j_l),\qquad
 \mathbb E\Delta=(H-2)/2\ge H/4 .
$$

Since $b\Delta\le 2bH\le1$, (1) gives the lower bound $H\epsilon/(8\sqrt2)$. Even complete flatness on all the larger scales leaves a first-order transport cost from the fine links. In particular controlling just the plaquettes of the final coarse lattice cannot replace control of the intervening paths.
