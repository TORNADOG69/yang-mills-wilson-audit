# An algebraic window and neutral Wilson spectral weights

13 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69)

This is a limitation on gap arguments in **mesh units**. In an explicit growing time window the centered Wilson plaquette correlation has an inverse eighth power asymptotic. The corresponding positive spectral differences, sampled with the plaquette matrix element and propagation in this window, have a gamma limit. On an auxiliary infinite time cylinder the conclusion concerns the actual neutral vacuum excitation energies. This range of times does not reach a specified nonzero physical time in the selected construction.

The input from the companion note on Gaussian plaquette coupling is the following uniform comparison on the original periodic Wilson lattice,

$$
 \left|\operatorname{Cov}(X_p,X_q)-\frac32\Pi_{pq}^2\right|\le C\sqrt\eta,\quad
 X_p=\beta(1-\operatorname{Tr}U_p/2),\quad
 \eta=\frac{\log(2b)}b+\frac{b^2}{\sqrt\beta}+\frac{b^4}{\beta}. \tag{1}
$$

Here $\Pi$ projects onto real ordinary periodic link curls, $b$ is an integer at least two, every side is at least $3b$, and $\beta\ge C_0 b^4$. That proof uses [#36](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/36), an open-box comparison with matched seam costs and Gaussian transport. All new deductions below are explicit given (1).

## 1. The time axis and constant

Use a spatial plaquette in the $12$ plane and its translate by $j$ steps in direction four, the time direction. Write $C(j)$ for their covariance in (1). The spatial lengths are $L_i$ for $1\le i\le3$, and the temporal length is $n$. Take $b\to\infty$, $\eta\to0$. For any integer $R\to\infty$ satisfying

$$
 R^8\sqrt\eta\longrightarrow0 ,
$$

one has, for every $j/R\to s\in(0,\infty)$,

$$
 \boxed{\displaystyle R^8 C(j)\ \longrightarrow\ \frac{3}{2\pi^4 s^8}.} \tag{2}
$$

For instance $b=\lfloor\min(\min_i L_i/3,n/3,\beta^{1/6})\rfloor$ and $R=\lfloor b^{1/20}\rfloor$ work when all lengths and $\beta$ diverge. In particular a volume- and coupling-independent bound $C(j)\le C_* e^{-m j}$ with constant $m>0$ in lattice units is impossible even for these bare observables.

Here is the evaluation of $\Pi_{pq}$. Off zero momentum the curl is wedge by $z_\mu=e^{ik_\mu}-1$ so its image projection is $(z\wedge)\iota_{\bar z}/|z|^2$. At zero it vanishes. For a spatial frequency $k$ in the centered three-dimensional grid put

$$
 A=\sum_{i=1}^3 4\sin^2(k_i/2),\quad B=\sum_{i=1}^2 4\sin^2(k_i/2),\qquad
 \omega=2\operatorname{arsinh}(\sqrt A/2).
$$

The $12,12$ multiplier is $B/(A+2-2\cos k_4)$. Fourier expansion of the one-dimensional denominator by summing two geometric series and periodizing gives for $0\le j<n$

$$
 \Pi_{pq}=\frac1{L_1L_2L_3}
 \sum_{k\ne0}\frac{B}{2\sinh\omega}
 \frac{e^{-j\omega}+e^{-(n-j)\omega}}{1-e^{-n\omega}} . \tag{3}
$$

The spatial zero contributes zero, including at temporal momentum zero.

Now $R/\min(L_i,n)\to0$ since $\eta\ge\log(2b)/b$. Rescale $u=Rk$. Multiplication by $R^4$ leaves a Riemann sum with mesh widths $2\pi R/L_i$ and integrand tending, off $u=0$, to $(u_1^2+u_2^2)e^{-s|u|}/(2|u|)$. Convergence is uniform on compact annuli. Indeed $\omega$ is comparable with $|k|$, $B/\sinh\omega\le C|k|$, and $(1-e^{-x})^{-1}\le1+1/x$. Thus the rescaled integrands are bounded by $C_s(|u|+R/n)e^{-c_s|u|}$ once $j<n/2$. This controls the small ball and the tails of the rectangular sums by elementary cell comparison even at unbounded aspect ratios. Integration with measure $d^3u/(2\pi)^3$ yields $1/(\pi^2s^4)$, by angular averaging and $\int_0^\infty r^3 e^{-sr}dr=6/s^4$. Squaring and using (1) proves (2).

## 2. A Wilson spectral measure in the same window

Let $T$ denote the gauge-invariant one-step transfer with top eigenvalue one. At each fixed spatial lattice and coupling it is positive, injective and trace class. These properties follow from the positive normalized Bessel convolution multipliers, the positive invertible spatial half weight and gauge projection. In a simultaneous eigenbasis with the spatial center operations write $T e_i=e^{-E_i}e_i$ in mesh units. Let $F$ multiply by the indicated $X_p$ minus its exact periodic mean. This is neutral. Hence the transition weights

$$
 d\sigma_R(x)=\frac1{\operatorname{Tr}T^n}
 \sum_{i,l} e^{-n E_i}|\langle e_l,F e_i\rangle|^2
       \delta_{R(E_l-E_i)}(dx)
$$

are nonnegative and couple only equal center labels. All sectors are included in the initial sum. For bounded $F$ at each cutoff the trace formula gives
$C(j)=\int e^{-jx/R}\,d\sigma_R(x)$.
In particular the transform is finite for real times between zero and $n$ by Hölder. Differences of either sign and zero differences have been retained.

Define $\mathbb P_R(dx)=e^{-x}\,d\sigma_R(x)/C(R)$, a probability for large enough $R$ by (2). Then

$$
 \boxed{\displaystyle \mathbb P_R\Rightarrow
 \mathbf1_{x>0}\frac{x^7e^{-x}}{7!}\,dx .} \tag{4}
$$

In fact the log of the real-time transform is convex by Hölder. Between two consecutive integer times it is bounded above by the joining chord and below by the extrapolation of the preceding chord. Each neighboring integer time in (2) has the same scaled limit, so (2) holds also at real $sR$ for every fixed $s>0$. Therefore the Laplace transform of $\mathbb P_R$ at $t>-1$ tends to $(1+t)^{-8}$. Bounds at small positive and negative $t$ give tightness and uniform integrability at all smaller absolute parameters. Every weak subsequential limit has this transform near zero, which determines the gamma law. This proves (4) without assuming disappearance of reverse transitions in advance.

For every fixed $0<u<v$ there is the sharper unweighted local consequence

$$
 \lim R^8\sigma_R([u,v])=
 \frac{3}{2\pi^4}\,\frac{v^8-u^8}{8!}. \tag{5}
$$

Use (4) with $e^x\mathbf1_{[u,v]}$ and then (2) at $s=1$. This is genuine positive spectral weight in a prescribed band of differences, with a specific normalization. It is not an assertion about the number of distinct initial states or their individual weights.

## 3. The infinite time cylinder as a separate conclusion

At fixed spatial lattice and fixed coupling let $n\to\infty$ first. The top eigenvalue is simple by strict kernel positivity, its vector $\Omega$ is gauge invariant and center neutral, and $T^n$ converges to the vacuum projection in trace norm. In (1) take $b$ depending on the spatial lengths and coupling only. The bound passes to vacuum centering at each fixed separation. Equation (3) loses its second exponential and the denominator $1-e^{-n\omega}$. The same proof therefore proves (2)–(5) on this cylinder along the indicated growing spatial boxes with

$$
 \sigma_R([u,v])=\|\mathbf1_{[u/R,v/R]}(-\log T)F\Omega\|^2 ,
 \qquad F=X_p-\langle\Omega,X_p\Omega\rangle .
$$

Consequently the first neutral excited energy $g$ in mesh units has $R g\to0$ for each admissible $R$ by taking $v$ arbitrarily small in (5). An explicit order bound is $g\le C'\eta^{1/16}$ for all sufficiently small $\eta$. Indeed take $j=\lfloor c\eta^{-1/16}\rfloor$ with $c>0$ fixed and small. The projection calculation alone applies to $j,2j$ since $j/\min L_i\to0$. Their leading Gaussian values have order $j^{-8}$ and $(2j)^{-8}$. Choose $c$ small enough that the absolute error in (1) is at most one quarter of the latter asymptotic value. Then $C(2j)/C(j)$ is bounded below by a numerical positive constant, while the vacuum spectral formula bounds this ratio above by $e^{-jg}$. The constants here inherit the numerical constants in (1).

## What the obstruction does and does not rule out

The time scale is in lattice steps. On a fixed physical torus of period $P$ with spacing $a=P/n$, one has $aR\to0$. The excited energies tested in (5) are therefore **large** in physical units. These estimates exclude a cutoff-independent exponential rate per mesh step. They are compatible with a positive mass in physical units as well as with a vanishing mass. They give no control of the low physical transition band of the renormalized words. The infinite time cylinder argument cannot replace the periodic UV limit, subsequent volume extraction and selection of a phase.
