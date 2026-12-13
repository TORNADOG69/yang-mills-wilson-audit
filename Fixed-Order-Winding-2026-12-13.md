# The sharp strip rate survives every fixed order of the one-step expansion

13 December 2026 · stacked on [#89](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/89) (uses [#78](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/78)'s kernel and [#84](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/84)'s root location)

[#84](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/84) proves that the flat one-loop twist curvature satisfies $|C(n)|\asymp n^4\rho^{-n}$, $\rho=3+2\sqrt2$, and names the next estimate: the interacting correction. This note does the part of that which can be done order by order. Every fixed order of the formal $1/\beta$ expansion of the one-step fiber integral has twist curvature $O(n^{c}\rho^{-n})$. A genuine two-loop graph on the real kernel shows the exponential rate is attained, not beaten. The polynomial factors matter, though: a two-point insertion already costs one extra power of $n$, and that power is the first-order term of a shift of the decay rate. So the interacting rate should be $\log\rho+O(1/\beta)$, not $\log\rho$ itself (section 3).

What it does not do is sum the orders. That needs a convergent single-step expansion, discussed at the end.

Notation as in #84. $h(k)=\sum_R K(R)e^{-ik\cdot R}$ is the 45 by 45 flat fiber symbol, $k=(k_0,p)$, $G=h^{-1}$, $t=\sin^2(k_0/2)$, $\det h=2^{46}P(t)$.

## 1. Quantitative strip (proved)

**Lemma A.** For real $p$ and $k_0=\theta+iy$ with $|y|<\log\rho$,
$$
|\det h(k)|\ \ge\ 2^{46}\left(\tfrac78\right)^{14}\left(\frac{3-\cosh y}{2}\right)^{3}.
$$

*Proof.* First the leading coefficient. As $t\to\infty$, $c_i\to-2\sum wB_{ii}$ and $c_0/t\to0$. Since the choices are independent with $\sum_{x_j}(1-x_j)=1$,
$$
\sum wB_{ii}=\sum_{x_i}(1-x_i)^2=\cos^4\tfrac{p_i}4+\sin^4\tfrac{p_i}4=1-\tfrac12\sin^2\tfrac{p_i}2 .
$$
So $P(t)=\lambda(p)\prod_{r=1}^{17}(t-t_r)$ with $\lambda=-8\prod_i(1-\frac12\sin^2\frac{p_i}2)\in[-8,-1]$.

Next each root factor. Write $z=e^{ik_0}$, so $t=(2-z-z^{-1})/4$, and for a real root $t_r$ with $|2-4t_r|\ge2$ let $\zeta$ be the real number with $\zeta+\zeta^{-1}=2-4t_r$. Then $t-t_r=-(z-\zeta)(z-\zeta^{-1})/(4z)$. Using $|z-\zeta|\ge||\zeta|-|z||$ and the same for $\zeta^{-1}$, with $|\zeta|^{-1}\le|z|\le|\zeta|$,
$$
|t-t_r|\ \ge\ \tfrac14\big(|2-4t_r|-|z|-|z|^{-1}\big)=\tfrac14\big(|2-4t_r|-2\cosh y\big).
$$
By #84 three roots satisfy $t_r\ge2$, so $|2-4t_r|\ge6=2\cosh\log\rho$, giving $|t-t_r|\ge(3-\cosh y)/2$. The other fourteen satisfy $t_r\le-15/8$, so $|2-4t_r|\ge 9.5$ and $|t-t_r|\ge(9.5-6)/4=7/8$. Multiply. ∎

The power 3 is sharp: at the transverse origin the root at $t=2$ is triple. On an axis it is simple, and the true $|\det h|$ grows like $\eta^{-2}$ faster than the bound there (check 4). The constant $(7/8)^{14}$ is crude, by about $10^{19}$ in the samples; only the shape in $y$ matters below.

**Lemma B.** For the same $k$, $\|G(k)\|\le \|h(k)\|^{44}/|\det h(k)|\le C_h\,(3-\cosh y)^{-3}$, with $\|h(k)\|\le\sum_R\|K(R)\|e^{|R_0||y|}$ and $C_h$ explicit. This is $1/\sigma_{\min}\le\sigma_{\max}^{44}/\prod\sigma$. Crude, but polynomial in $1/(\log\rho-|y|)$, which is all that is used.

**Symmetry (proved, from #84's derivation).** The derivation of #84's formula (2) passes through
$$
\det h(k)=8^8\Big(\prod_q\Delta_q\Big)^2\,\sum_{\mu=0}^{3}4\sin^2\tfrac{k_\mu}2\prod_{\nu\ne\mu}C_\nu(k),\qquad
C_\mu=\sum_q\frac{\cos^2(q_\mu/2)\prod_\nu\cos^2(q_\nu/2)}{4\,\Delta_q},
$$
the sums and products running over the 16 aliases $q$ with $2q\equiv k$ and $\Delta_q=4\sum_\mu\sin^2(q_\mu/2)$. This is $\det h=8^8(\prod\Delta_q)^2\Delta_c\det G$ with the cofactor formula for the compression of $\operatorname{diag}(C_\mu)$ to the complement of the coarse gradient. #84 then sums the two temporal aliases, which is where time looks special. The displayed form is visibly invariant under all 384 permutations and sign changes of $(k_0,\dots,k_3)$, since each of them permutes the aliases.

So the strip $|\Im k_\mu|<\log\rho$ holds in every lattice direction with the others real, and Lemma A holds with $t$ replaced by $\sin^2(k_\mu/2)$. Shifting the contour along the coordinate with the largest $|x_\mu|$ gives, for every $0<\eta\le1$,
$$
\|G(x)\|\le C\eta^{-3}e^{-(\log\rho-\eta)\|x\|_\infty}
$$
for the infinite-volume fiber covariance. This is the decay input a cluster expansion needs.

I re-checked the displayed formula against the kernel to $5\cdot10^{-14}$ at complex $k$ (check 2), and the symmetry of $\det 4h$ itself by an exact randomized test mod $2^{61}-1$. The proof rests on #84's derivation, which I tested but did not re-derive line by line.

## 2. Fixed-order theorem (proved, given the setup below)

**Setup**, as in [#75](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/75) and #84. The charged twist enters only as a Bloch shift: a component of adjoint charge $q\in\{2,0,-2\}$ lives at momenta $k+q\alpha e_0/n$, $k\in\Lambda_n^*=(2\pi/n)\mathbb Z_n^4$. The formal expansion of $\log Z_n(\alpha)$ in $1/\beta$ around the flat background is a sum of connected graphs. Lines carry $G\otimes1_{\rm color}$. Vertices come from the Wilson action, the Haar density, the nonlinear solution of the blocked constraint and its Jacobian. Each is a finite-range local polynomial, so in momentum space a Laurent polynomial in $e^{ik}$. All of them are covariant under constant gauge transformations, so the Cartan charge is conserved at every vertex. At each order there are finitely many graphs.

Fix a connected graph $\Gamma$ with $L$ loops and $I$ lines. Choose a spanning tree, loop momenta $\kappa_j$ on the chords, and let $B_{ej}\in\{0,\pm1\}$ be the cycle matrix. Charge conservation makes the line charges an integer circulation, so $q_e=\sum_jB_{ej}c_j$ with $c_j$ the chord charges. Hence
$$
W_\Gamma(n,\alpha)=n^{4-4L}\sum_{\kappa\in(\Lambda_n^*)^L}F_\Gamma(\kappa+\alpha c\,e_0/n),
$$
with $F_\Gamma$ the product of vertex polynomials and $G(\sum_jB_{ej}\kappa_j)$, contracted.

**Theorem.** There is $K_\Gamma$ with $\big|\partial_\alpha^2W_\Gamma(n,0)\big|\le K_\Gamma\,n^{4+3I}\rho^{-n}$ for all $n\ge2$.

*Proof.* Keep the $3L$ spatial momenta as exact finite sums. For fixed spatial momenta let $g(\theta)$, $\theta\in\mathbb T^L$, be $F_\Gamma$ as a function of the temporal components. Poisson summation in those alone gives
$$
\partial_\alpha^2W_\Gamma(n,0)=-n^{4-4L}\sum_{\rm spatial}n^{L}\sum_{m\in\mathbb Z^L}(m\cdot c)^2\,\hat g(nm).
$$
The $m=0$ term drops. There are $n^{3L}$ spatial points, so the prefactor is $n^4$. For $m\ne0$ pick $j_*$ with $|m_{j_*}|=\|m\|_\infty$ and shift the contour, $\theta_j\to\theta_j-i\,\mathrm{sgn}(m_j)y_j$, with $y_{j_*}=a=\log\rho-\eta$ and $y_j=\delta=\eta/(2L)$ otherwise. Every line momentum then has $|\Im k_0|\le a+(L-1)\delta\le\log\rho-\eta/2$. The spatial parts stay real, so Lemmas A and B apply on the whole shifted torus. Vertices are bounded there. So
$$
|\hat g(nm)|\le A_\Gamma\Big(\sup_{|y|\le\log\rho-\eta/2}\|G\|\Big)^{I}e^{-n(a\|m\|_\infty+\delta(|m|_1-\|m\|_\infty))}.
$$
Since $3-\cosh(\log\rho-u)\ge u\sinh(\log\rho-\tfrac12)$ for $u\le\frac12$, the sup is at most $C\eta^{-3}$. Take $\eta=1/n$, so $e^{-na}=e\rho^{-n}$ and $n\delta=1/(2L)$. Summing over $m$: at most $2L$ choices of $(j_*,\pm)$, and each other coordinate contributes $\sum_{|m_j|\le k}e^{-n\delta|m_j|}\le1+4L$. Then
$$
\sum_{m\ne0}(m\cdot c)^2|\hat g(nm)|\le A_\Gamma(Cn^3)^I\,|c|_1^2\,2L(1+4L)^{L-1}\sum_{k\ge1}k^2(e\rho^{-n})^k .
$$
For $n\ge2$ the last sum is at most $2e\rho^{-n}$. ∎

**Corollary.** For every $L$, the coefficient of $\beta^{-L}$ in the twist curvature of the one-step fiber is $O_L(n^{c_L}\rho^{-n})$, with $c_L=4+3\max I$ over the graphs of that order. Order by order, each coefficient decays at #84's exponential rate up to a polynomial. Part of the powers $n^{3I}$ is an artifact of the sup bound. Part is real, as section 3 shows. Integrating the shifted contour instead, with the pole only near the axes, should bring them down to the free $n^4$ times a fixed power. Not done.

## 3. The rate is attained at two loops (checked)

Check 5 computes a genuine non-factorizing graph on the real kernel. It is the sunset with lines of charges $+2,-2,0$, momenta $k_1+k_2+k_3=0$ and rank-one on-site vertices $v_i^TG(k)v_i$ (fixed random $v_i$):
$$
W(n,\alpha)=n^{-4}\sum_{k_1+k_2+k_3=0}f_1(k_1+2\alpha e_0/n)f_2(k_2-2\alpha e_0/n)f_3(k_3).
$$
$\partial_\alpha^2W$ is computed exactly from $G'=-Gh'G$, $G''=2Gh'Gh'G-Gh''G$, by FFT, and checked against finite differences in $\alpha$ to $10^{-6}$. Results:

* The sign is $(-1)^{n+1}$ for $n=3,\dots,15$. The vertex is arbitrary, so the sign means nothing by itself; the alternation is #78's parity again.
* $D(n)\rho^n$ for $n=9..15$: $5.23, 7.68, 10.9, 15.0, 20.1, 26.4, 34.0$ (units of $10^6$).
* A fit $\log|D|=-rn+k\log n+c$ on $n=9..15$ gives $r=1.7618$ against $\log\rho=1.7627$, with $k\approx3.66$. On $n=11..15$, $r=1.7649$, $k\approx3.70$.

So the two-loop curvature decays at exactly the free rate, with a polynomial factor of about $n^{3.7}$ in this range. For comparison, the one-loop $C(n)\rho^n/n^4$ is still growing slowly at $n=15$ (local power about $n^{4.8}$). That is pre-asymptotic: #84 proves $n^4$, and the transverse Gaussian sums $\sum_je^{-4\pi^2c j^2/n}$ with $c\approx0.01$ to $0.03$ only reach their $\sqrt n$ regime for $n$ in the hundreds.

**A two-point insertion shifts the rate (checked).** Replace $h$ by $h+\varepsilon V$ with the local insertion $V=I$. The first-order coefficient is the one-loop graph $4\sum_k\partial_0^2\operatorname{tr}(G(k)V)$. Its ratio to the free $C(n)$ is $-2.09,-2.51,\dots,-6.21$ for $n=5,\dots,15$: linear in $n$, slope $-0.41$ (check 6). This is $C(n)e^{-\varepsilon n\,\bar r}$ to first order. Here $\bar r$ is a weighted mean of the outward speed $r'(s)$ of the axis zero, which I computed from the null vectors as $0.31$ to $0.61$ along the axis. So fixed-order coefficients can grow like $n^L\rho^{-n}$ relative to the free term, and they resum to a shifted rate. The true self-energy fixes the size and sign of the shift. This is not computed here.

## What this does and does not show

Proved: Lemma A, Lemma B, the hyperoctahedral symmetry and the sup-norm covariance decay (given #84's derivation), the Theorem and its Corollary, for the formal expansion in the setup of section 2.

Checked: the symmetric formula numerically and the invariance of $\det 4h$ by a randomized exact test, the leading coefficient, Lemma A on samples, and the two-loop rate.

Assumed: that the formal $1/\beta$ series is what the setup says. At fixed $n$ this is Laplace's method on a compact fiber. That needs the flat background to be the unique minimizer up to gauge, and nondegenerate. Nondegeneracy is #84 ($h>0$ on the real torus). For uniqueness, [#86](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/86) section 5 proves the zero-flux case for its composed fiber: flat minimizers are gauge-unique once outputs are fixed. One step with a constant twist transition is a special case of that argument. I have not re-checked it line by line.

Not shown: the size or sign of the $O(1/\beta)$ rate shift, and anything uniform in the order. The constants $K_\Gamma$ grow with the graph, and the number of graphs grows factorially. So this does not give a bound uniform in $n$ at fixed large $\beta$. By the insertion check, the right uniform target is $|C_{\rm int}(n)|\le C\beta^{-1}n^k e^{-(\log\rho-C'/\beta)n}$, not one at rate exactly $\log\rho$.

A correction to my earlier wording on the task: that uniform one-step bound is not the gap itself. It is a single-scale statement about a massive, weakly coupled lattice integral (Lemma B is the mass). The proper tool is a convergent cluster expansion of the one-step fiber with small-field/large-field splitting, i.e. one Bałaban step. It is hard, but it is not equivalent to the mass gap. #84's scope still applies after it: the multiscale control and the physical-time estimate of [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64) remain.

## Running the checker

`python3 check_fixed_order_winding_20261213.py` (about 4 minutes on 4 cores, sunset up to $n=11$). `--nmax 15` runs the longer series quoted above (about 10 minutes). It prints `[ok] 1` to `[ok] 6` and `All checks passed.`
