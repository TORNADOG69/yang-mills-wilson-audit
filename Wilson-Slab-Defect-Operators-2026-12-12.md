# From arbitrary plaquette sources to slab operators and parallel replacements

12 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69)

The main point is that a product bound on **all** prescribed sets of faces passes to an operator norm, even for a slab insertion with no time symmetry. This gives a convergent estimate for simultaneous first-order pair replacements on $o(\beta)$ links, including their scalar Perron normalization. It leaves a volume factor for dense layers.

## 1. Input and notation

Use the isotropic periodic four-dimensional $\mathrm{SU}(2)$ Wilson model. The three spatial side lengths are arbitrary integers at least three. Put $X_p=\beta(1-\tfrac12\operatorname{ReTr}U_p)$, $\beta>0$. We use

$$
 \mathbb E_{\rm per}\exp(\sum_p t_p X_p)\le \prod_p(1-t_p)^{-3/2},\qquad 0\le t_p<1. \tag{1}
$$

The companion note on inhomogeneous Wilson deficit sources gives a detailed proof. Here is the argument to make this note independent. Choose an axis with nonzero sources incident to it, of length $n$. Transfer along it with the modified spatial half weights $M_i$ and temporal convolution products $K_i$, including all scalar factors. Integration of the time links projects to the physical space and all factors commute with this projection. With $K$ unmodified, $K_i\le r_i K$ in positive operator order where $r_i$ is the product of $(1-t_p)^{-3/2}$ over temporal faces of slab $i$. Indeed the normalized single-link multipliers $I_{m+1}(b)/I_1(b)$ increase with coupling by [the ratio argument](Wilson-Centered-Link-Norm-2026-12-09.md). The unnormalized scalar ratio is at most $(1-t)^{-3/2}$ by rescaling the Haar density proportional to $\sqrt{E(2-E)}$ in the deficit $E$. Hölder for the trace of $\prod_i M_i K_i M_{i+1}$ and splitting each factor at $K_i^{1/2}$ bound the partition function by

$$
 \prod_i r_i\prod_i\big(\operatorname{Tr}[(M_i K M_i)^n]\big)^{1/n}.
$$

In detail the two factors in each split have Schatten $2n$ norms squared equal to the Schatten $n$ norms of the corresponding positive sandwiches. Eigenvalue monotonicity bounds each sandwich by its unmodified temporal comparison with factor $r_i$. The remaining traces are partition functions with the indicated spatial slice repeated and the temporal sources removed. Divide by the original partition function and induct on the number of orientations carrying sources. Every surviving source replicates $n$ times under an $n$th root. This proves (1) for time lengths at least three, sufficient below.

## 2. Alternating the slab and its adjoint

Fix the physical time direction again. Let $A$ be the unnormalized one-step transfer with the spatial weight split equally at the endpoints and $\kappa$ its Perron value. Set $T=A/\kappa$. For a bounded gauge-invariant insertion $F$ on a slab of $n\ge1$ steps define $B(F)$ by inserting $F$ in the ordinary slab integral and dividing by $\kappa^n$. Thus $B(1)=T^n$. Use spatial Haar measure on the invariant space or equivalently conjugate to the ground-state Markov representation. If $n=0$, $B(F)$ means spatial multiplication. Assume

$$
 |F|\le C_F\exp\left(\sum_{p\text{ in slab}} t_p X_p\right),\qquad 0\le t_p<1 .
$$

There are two choices of boundary convention.

* For $n\ge1$ if the majorant uses no **spatial** face of either endpoint, put $D=B(F)$.
* Without this restriction, including $n=0$, put $D=T^{1/2}B(F)T^{1/2}$.

Then on the whole physical Hilbert space,

$$
 \boxed{\displaystyle \|D\|\le C_F\prod_p(1-t_p)^{-3/2}.} \tag{2}
$$

Indeed take $\operatorname{Tr}(D^*D)^m$ in the sense of $\operatorname{Tr}[(D^*D)^m]$. In the second convention adjacent half powers combine cyclically into one ordinary unmarked step. The first convention needs no such buffer. This trace is the integral on a periodic lattice with $2m$ alternating reflected conjugate and original copies of $F$, with total time length $L=2mn$ or $2m(n+1)$ respectively, divided by $\kappa^L$. All time reflections preserve the scalar deficit. Each majorizing plaquette appears once at most since no endpoint faces carrying sources are identified between copies. Taking absolute values in the path integral and using (1) gives

$$
 \operatorname{Tr}[(D^*D)^m]\le
 \operatorname{Tr}(T^L)\left[C_F\prod_p(1-t_p)^{-3/2}\right]^{2m}.
$$

The slab kernel is Hilbert–Schmidt by boundedness at finite lattice, and in the multiplication case the smoothing factors suffice since $T$ is trace class. The original kernel is positive semidefinite with strictly positive integral kernel, so $\operatorname{Tr}(T^L)\to1$ at this fixed spatial volume as $L\to\infty$. Take $2m$th roots. Only this auxiliary norm calculation takes infinite time first. There is no assumption that a finite physical time circle realizes a ground vector.

With $P_\Lambda=\mathbf 1_{[0,\Lambda]}(-a^{-1}\log T)$, the buffered estimate gives

$$
 \|P_\Lambda B(F)P_\Lambda\|\le e^{a\Lambda} C_F\prod_p(1-t_p)^{-3/2}
$$

by bounded inversion of the two half powers on that spectral window. For instance, for an event that $m_0$ distinct spatial plaquettes on one slice have average $X_p\ge v>3/2$, any unit vector in this window gives probability at most

$$
 e^{a\Lambda}\exp[-m_0(v-3/2-(3/2)\log(2v/3))].
$$

Use the exponential majorant with $t=1-3/(2v)$. More generally an indicator of any slab event with that majorant has the same bound on its compressed kernel. This controls rare local events without any dimension of the energy window in the constant. It does not estimate deviations from their vacuum probability on the scale of the excitation energy.

## 3. Keeping the exponential of the actual replacement

In a two-step slab select $k$ spatial links in the middle slice such that no face contains two selected links. All six-face stars are then disjoint **as sets of faces**. They can share retained links. For each such link put $s=6$, denote the unit quaternion staples by $a_i$ oriented to pair with the same link, and define

$$
 h=s-\left|\sum_i a_i\right|,\qquad
 D_e=\sum_{i<j}(1-a_i\cdot a_j)=sh-h^2/2,\qquad
 Y=\beta h\le\sum_{p\ni e}X_p .
$$

The inequality follows by maximizing the scalar product with the staple sum. For $z(b)=\int e^{-b E(g)}\,dg$, removing the selected link gives, after dividing by the aligned constant, the exact logarithm $-Y+\log[z(\beta(s-h))/z(\beta s)]$. The anchored pair logarithm is $-\beta D_e/s$. Their difference is

$$
 r_e=-\beta h^2/(2s)+\log[z(\beta(s-h))/z(\beta s)] .
$$

The exact integral factorizes over selected links conditional on all retained ones. Therefore $A_{\rm pair}/\kappa^2=B(\prod_e e^{-r_e})$ for the two-step transfer with these anchored replacements, using the same aligned constants. The stars are strictly interior for the purpose of (2), since their only endpoint incidences are on temporal faces.

Uniformly for $\beta\ge1$,

$$
 r_e\le C/\beta,\qquad
 |e^{-r_e}-1|\le (C/\beta)e^{3Y/4}. \tag{3}
$$

In fact the logarithmic term is nonnegative. For $h\le s/2$ it is at most $(3/2)\log(s/(s-h))\le C h$ by the Haar rescaling. Completing the square gives the first claim in this range. For $h>s/2$ use $\log(1/z(\beta s))\le C+(3/2)\log\beta$ by integrating a cap of radius $\beta^{-1/2}$, against a negative term at most $-\beta s/8$. Enlarging the constant on bounded intervals proves the first claim. Also $-r_e\le Y^2/(2s\beta)\le Y/2$. For negative $r_e$ use $e^{-r_e}-1\le Y^2 e^{Y/2}/(2s\beta)$, and for positive $r_e$ use $1-e^{-r_e}\le r_e$. This proves (3).

For any subset $J$ of the selected links and $G_e=e^{-r_e}-1$, (2) and (3) give

$$
 \left\| B\left(\prod_{e\in J}G_e\right)\right\|\le (C_1/\beta)^{|J|}.
$$

Each star costs at most $4^{9}$ from (2) and each face has tilt at most $3/4$. The bound holds also with the absolute value of the product. Expanding and summing now yields

$$
 \|A_{\rm pair}/\kappa^2-T^2\|\le (1+C_1/\beta)^k-1. \tag{4}
$$

For the norm of the sum of terms of degree at least $j$, the analogous bound is $e^{C_1 k/\beta}(C_1 k/\beta)^j/j!$ by the binomial estimate. In particular the estimate controls products of replacement **increments**, beyond additivity of the log weight.

The replacement is reflection symmetric, with strictly positive continuous kernel. Let $\kappa_{\rm pair}$ be its Perron value. Pointwise $e^{-\sum r_e}\ge e^{-C k/\beta}$, so testing on the original vacuum gives

$$
 e^{-C k/\beta}\le \kappa_{\rm pair}/\kappa^2
 \le (1+C_1/\beta)^k .
$$

The middle quantity is the operator norm of $A_{\rm pair}/\kappa^2$ by positivity preservation and symmetry, even if there are negative eigenvalues. Consequently

$$
 \boxed{\displaystyle
 \left\| A_{\rm pair}/\kappa_{\rm pair}-T^2\right\|
 \le 2\min\{1,(1+C_1/\beta)^k-1\}.} \tag{5}
$$

Indeed renormalizing a nonzero operator of norm $b$ to norm one changes it by $|b-1|$, bounded here by (4). This explicitly accounts for the changed Perron scalar. It gives no estimate on the change of the Perron vector without additional spectral control.

## Exact limitation

All constants in (3)–(5) are numerical, independent of the link positions, spatial sides, $\beta\ge1$, mesh $a$ and cutoff $\Lambda$. There is no spin truncation. The dependence on $k$ is essential to this absolute-value proof. In fact on the event $Y\in[K,2K]$ for sufficiently large fixed $K$ and $\beta$, (3)'s derivation gives $r_e\le-c_K/\beta$. More directly the [single-link lower tail](Sharp-Staple-Tails.md) gives a fixed positive probability of $r_e\le-c/\beta$ at large $\beta$ on the indicated tori. Thus summing absolute first-order terms can already cost order $k/\beta$ in vacuum expectation. This argument places no such lower bound on the normalized difference in (5).

For a physical volume filled with replacements, the estimate can saturate the trivial bound two. Even a vanishing one-step operator norm difference of order $1/\beta$ is generally too large compared with a transfer energy of order $a$. The first failed step here is a connected estimate for the simultaneous replacement after subtracting the interacting vacuum effect, on the scale of $I-T^2$. A second elimination would also require controlling induced interactions. Neither (1) nor the finite-volume auxiliary time limit in (2) establishes the fixed-physical-time centered periodic correlation bounds for renormalized observables through the actual refinement, infinite-volume and phase-selection limits. No physical mass bound follows.
