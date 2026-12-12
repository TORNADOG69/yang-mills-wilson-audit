# The high-order agreement and zero count do not fix the shifted rate

12 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69)

Here is a finite positive transfer comparison for the temporal interpolation in the shifted partition problem. Even knowing almost every Taylor coefficient of each polynomial, absence of zeros in the closed unit disk, and the leading count of unmatched zeros in the shrinking logarithmic region permits different physical exponential rates. The example has no local SU(2) gauge action. The rate in question is a sufficient input to [the physical comparison](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/18). This example makes no inference about the spectrum of either continuum theory from vanishing of that input.

## Construction

Take $P\ge3$ integer and $L$ a multiple of $P$, $L\ge 6$. Set

$$
 d=3L^4,\qquad K=4L,\qquad J=d-K,\qquad m=3L^3,\qquad b=1/2 .
$$

Let $\Pi_n$ denote the orthogonal projection onto constants in $\mathbb C^n$. Use

$$
 T_n(y;k,c)=\Pi_n+c y^k(I-\Pi_n)
$$

with $0<c<1$. For $0\le y\le1$ it is stochastic, entrywise strictly positive and positive semidefinite, with a simple Perron eigenvalue one. It is invertible for $y>0$. It is a polynomial average of positive stochastic matrices in the subset convention. Use $k$ independent Bernoulli choices of parameter $y$. On the all-success event use $\Pi_n+c(I-\Pi_n)$ and otherwise use $\Pi_n$. Thus the subset coefficients in the periodic and shifted traces below are positive. Both use $d$ Bernoulli choices over the full time circle.

Use the tensor transfer

$$
 T(y)=T_m(y;4,b)\otimes T_P(y;3L^3-4,\rho).
$$

On each factor take $U_n$ to be a permutation made of disjoint cycles of length $P$. This is possible for $n=m,P$. Let $U=U_m\otimes U_P$. It commutes with $T$ and has order $P$. The trace of $U_n$ on the constants is one, and on the orthogonal complement it is $-1$. Writing $x=\rho^L$, the two closures are exactly

$$
 \begin{aligned}
 Z_0(y)&=\operatorname{Tr}T(y)^L=
  (1+(m-1)b^L y^K)(1+(P-1)x y^J),\\
 Z_s(y)&=\operatorname{Tr}(T(y)^L U)=
  (1-b^L y^K)(1-x y^J).
 \end{aligned}
$$

In each sequence $Z_0-Z_s$ starts at order $K$ with coefficient $m b^L$. For any two choices of $x$ the respective ordinary polynomials agree in every degree below $J$, as do the two shifted polynomials. The fraction of coefficients known in common tends to one.

## Rates despite the common data

Let $\delta$ be either $e^{-P}$ or $e^{-\sqrt P}$ and set

$$
 x=\frac{\delta}{P-(P-1)\delta}.
$$

Then $0<x<1$ and $(P-1)x<1$. Also $(m-1)b^L<1$ eventually. In both sequences all roots of both closures lie strictly outside the closed unit disk for sufficiently large $L$. Nevertheless

$$
 D=1-\frac{Z_s(1)}{Z_0(1)}
   =1-\frac{1-b^L}{1+(m-1)b^L}(1-\delta)
   \ \longrightarrow\ \delta
$$

as $L/P\to\infty$ at fixed $P$. The subsequent large-$P$ rate of $-\log D/P$ is one in the first case and zero in the second. There is no claim that the two transfer sequences implement any prescribed continuum fields.

## The near-segment root statistics

The first factor is identical in both sequences. Its two radii tend to $b^{-1/4}>1$. For the second factor the roots are

$$
 \alpha_{0,h}=((P-1)x)^{-1/J} e^{(2h+1)\pi i/J},\qquad
 \alpha_{s,h}=x^{-1/J}e^{2h\pi i/J},\quad 0\le h<J.
$$

Matching by $h$ and closure across the two sequences gives maximum displacement $O_P(1/J)$, including multiplicities. The normalized empirical measures of the roots for either closure converge to uniform measure on the unit circle. This uses $K/d\to0$.

The localized count also agrees to leading order. Use $A=\theta\log L$ with fixed $0<\theta<1$, $q=e^{-A}$ and $R'=1-q/4$. The image of $|z|<R'$ by $y=-\log(1-z)/A$ lies in $|\operatorname{Im}y|<\pi/(2A)$ and $-\log2/A<\operatorname{Re}y<1+\log4/A$. The first factor is excluded eventually. For either of the two second-factor circles of radius $R_c=1+O_P(1/J)$ any root in the image has angle $u/A$ with $u$ bounded, since the part near the negative real axis is excluded. For $\alpha=R_c e^{iu/A}$ the inverse condition is

$$
 2\cos(A\operatorname{Im}\alpha)>
 e^{-A\operatorname{Re}\alpha}+(1-R'^2)e^{A\operatorname{Re}\alpha},
 \qquad |A\operatorname{Im}\alpha|<\pi/2 .
$$

On bounded $u$ intervals the left side tends uniformly to $2\cos u$ and the right side to $1/2$. Hence the angular window is squeezed between $|u|<\arccos(1/4)\pm\epsilon$ for any fixed sufficiently small $\epsilon>0$ and large $L$. The mesh of $u$ is $2\pi A/J$. The two angular lists are disjoint, and the total count of distinct unmatched roots in the region is asymptotic to

$$
 \frac{2\arccos(1/4)}{\pi}\frac{J}{A}
$$

for both sequences. Thus a limiting root density, even supplemented by this local leading count, loses the distinction. The exponentially sensitive information here is in the radial offsets after multiplication by $J$. For example $J\log|\alpha_{s,h}|=-\log x$ exactly. The Wilson estimate still needs control of the signed potential or a different dynamical argument.
