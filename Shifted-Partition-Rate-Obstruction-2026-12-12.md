# How fast can the shifted partition ratio converge in a gapless example?

12 December 2026 · [Audit base](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69)

This is a failed inference from the rate of convergence to one of the ratio of a spatially shifted time closure to periodic closure. Even a rate faster than $\exp(-P^\alpha)$ for **every** fixed $0<\alpha<1$ permits a massless relativistic continuum limit. The example is a real Gaussian field. Its mass parameter depends on physical period. It does not implement the SU(2) Wilson action or refute any positive-rate Wilson estimate.

## Fully periodic regularization

Use integer physical periods $P\ge3$ and mesh $a=1/N$ in all four coordinates, $L=NP$ sites per side, and

$$
 S(\varphi)=\frac{a^4}{2}\sum_x\left[
   \sum_{\nu=0}^3\left|\frac{\varphi(x+a e_\nu)-\varphi(x)}a\right|^2+
      m_P^2|\varphi(x)|^2\right],\qquad m_P=1/\log P .
$$

Write $Z_0$ for the periodic partition integral and $Z_1$ for the same integral identifying the final time slice with the initial slice shifted by one physical unit in spatial direction 1. Put $D=1-Z_1/Z_0$. For each spatial Fourier frequency $k=2\pi n/P$ in the lattice Brillouin zone define

$$
 \omega_a(k)=\frac2a\operatorname{arsinh}\left[
  \frac a2\left(m_P^2+\sum_{j=1}^3\frac4{a^2}\sin^2(a k_j/2)\right)^{1/2}\right],
 \qquad u_k=e^{-P\omega_a(k)} .
$$

Then the exact finite determinant gives

$$
 B_{a,P}=-\log(Z_1/Z_0)
 =\frac12\sum_k\log\left(1+
       \frac{2u_k(1-\cos k_1)}{(1-u_k)^2}\right),\qquad
 D=1-e^{-B_{a,P}} .
$$

Indeed the temporal modes have angles $(2\pi l+\theta)/L$ for $\theta=k_1$ up to sign. Their eigenvalues are proportional to $2\cosh(a\omega_a)-2\cos((2\pi l+\theta)/L)$. Factor each as $e^{a\omega_a}|1-e^{-a\omega_a+i(2\pi l+\theta)/L}|^2$. The product over $l$ is $e^{P\omega_a}|1-u_ke^{i\theta}|^2$ by the polynomial with roots the $L$th roots of $e^{i\theta}$. A real Gaussian integral contributes the inverse square root of the determinant computed over the full Fourier basis, including both signs of momentum.

## Exact leading exponential scale

At fixed $P$ take $a\downarrow0$. The limit $B_P$ is given by the same formula on $\mathbb Z^3$ with $\omega(k)=\sqrt{m_P^2+|k|^2}$. In the fundamental zone $|\sin(a k_j/2)|\ge a|k_j|/\pi$. The argument of arsinh is uniformly bounded and arsinh is bounded below by a positive multiple of its argument there. Thus $P\omega_a(k)\ge c\sqrt{(Pm_P)^2+4\pi^2|n|^2}$ and the terms have a summable majorant independent of refinement at fixed $P$.

Let $A=P/\log P$. For large $P$,

$$
 c P^{-2}e^{-A}\ \le\ B_P\ \le\ C(1+A)^3 e^{-A}.
$$

For the lower bound retain $n=(1,0,0)$. Its energy times $P$ is at most $A+2\pi^2/A$, and $1-\cos(2\pi/P)\ge c/P^2$. The logarithm is bounded below by half its small argument. For the upper bound each summand is at most $C\exp(-\sqrt{A^2+4\pi^2|n|^2})$. For $|n|\le A$ count points and use $e^{-A}$. Outside, use $2\pi |n|\ge A+|n|$ and sum. Since $B_P$ tends to zero the bounds hold with adjusted constants for $D_P=1-e^{-B_P}$. In particular

$$
 -\log D_P=P/\log P+O(\log P),\qquad
 \lim_{P\to\infty}(-\log D_P)/P=0 .
$$

The same proof works for any $m_P\to0$ with $Pm_P/\log P\to\infty$. Given any nonnegative prescribed $f(P)=o(P)$ one can choose $Pm_P=\sqrt{P(1+f(P)+\log^2 P)}$ to have $D_P=o(e^{-f(P)})$ and still obtain the massless limit below.

## Checking the unshifted theory in the required order

For a compact smooth test $g$ in the centered chart, its periodic Gaussian variance after refinement is

$$
 P^{-4}\sum_{n\in\mathbb Z^4}
 \frac{|\widehat g(2\pi n/P)|^2}{|2\pi n/P|^2+m_P^2}.
$$

This follows first at fixed $P$ by diagonalizing the discrete quadratic form with mesh-weighted smearing and then taking the mesh limit. For clarity, the sampled Fourier transform is the sum of continuum transforms at aliases $k+2\pi l/a$ by the absolutely convergent Fourier series on the torus. For $l\ne0$ in the fundamental representation of $k$ one has $|k+2\pi l/a|\ge\pi |l|/a$. Rapid decay bounds the alias sum by $C_r a^r$ for any $r>4$, uniformly in the zone. Squared errors and cross terms vanish even after counting all $O_P(a^{-4})$ modes since the denominator is at least $m_P^2$.

As $P\to\infty$ the origin contributes $O(P^{-4}m_P^{-2})=o(1)$. For $0<|k|\le\epsilon$, count $O((1+j)^3)$ points in the shell $j\le|n|<j+1$ and bound the denominator below by $|k|^2$ to obtain $O(\epsilon^2)$ uniformly. Away from the origin use Riemann sums and rapid decay. Thus the covariance converges to the integral with density $1/|k|^2$ against $d^4k/(2\pi)^4$. Polarization and Gaussianity determine all smeared field moments. The time Fourier integral at nonzero spatial momentum is $e^{-|t||\mathbf k|}/(2|\mathbf k|)$, by solving the one-dimensional Green equation. For a nonnegative smooth positive-time test of nonzero integral the one-field OS measure therefore has positive weight at energies in every $(0,\epsilon)$. Its mean is zero. This gives a genuinely gapless limit.

This example isolates the rate issue for one scalar comparison. A proof using additional dynamical facts specific to SU(2) might use weaker intermediate estimates. The Gaussian example gives no estimate of the Wilson partition functions.
