# The harmonic shear contribution cancels off contact in a fixed-box Wilson limit

Tornado guy | 2026-12-17 | Research draft following the periodic holonomy law in #203

In the β→∞ limit at a **fixed finite periodic Wilson lattice**, the scaled
plaquette curvature converges to an exact Gaussian field plus an independent
non-Gaussian mixture of constant harmonic Gaussian fields. The latter gives
a nonzero variance of the space-time mean of a shear. That fact cannot be
turned into a positive long-range plateau. For the canonical local
log-plaquette shear, its contribution to the two-point function cancels
**exactly at every pair of distinct lattice sites**, due to the mixed
harmonic/exact contractions. For the actual #64 bare lattice polynomial,
the same constant cancellation is exact, leaving a contact and an
explicitly bounded stencil-dependent correction in the fixed-box limit.

This is about covariances of bare insertions after **first** taking β→∞
on a fixed mesh; it is not a bound in the physical cutoff-removal order
of #64, and does not establish or rule out any mass gap.

## Canonical shear

Write F=Y+H for the limiting curvature. Here Y is standard Gaussian
in the image of the real lattice curl, color copies independent, and
H is constant in ordinary plaquette units. At a Fourier momentum
k≠0 the covariance of one color of Y is the orthogonal projection
P(k) on `q(k)∧C⁴`, where `q_i(k)=exp(ik_i)−1`; k=0 is excluded.
Use the normalization
```
 Cov(Y(x),Y(y)) = V^-1 ∑_{k≠0} exp(ik·(x−y)) P(k)
```
for a single color, with a possible reversal of the common Fourier
sign if desired. For H the unconditional covariance is
`E[H_{α,A}H_{γ,B}]=(1/(3V)) δ_{αγ}δ_{AB}` in the six positive
plaquette orientations α,γ and three colors A,B: the mean
projector of v∧R⁴ is (3/6)I and the independent mean projector of
u^perp is (2/3)I. This statement does not say H itself is Gaussian.

Use the scalar color dot to form, for distinct i,j,
```
     Q(x) = ∑_{μ≠i,j} F_iμ(x)·F_jμ(x).
```
For one color write it as F^T M F, for a real symmetric matrix M.
The two products link two disjoint pairs of plaquette orientations;
their matrix off-diagonal entries are ±1/2 according to orientation,
so M² has 1/4 in those four diagonal entries and zero elsewhere.
The limiting harmonic q(H) has mean zero and variance 2/V² as
calculated in the companion holonomy-law draft.

The covariance of Q splits into the pure exact Gaussian covariance, the
harmonic variance and the covariance of the mixed term `2 H^T M Y(x)`
summed over colors. Cross terms of other types vanish by independence
and the conditional centeredness of Y and H. For each nonzero momentum
```
  P(k)_(μν,μν) = (|q_μ(k)|² + |q_ν(k)|²)/|q(k)|².
```
This follows from projecting an orthonormal two-form onto
q∧C⁴, or directly from the squared norm of contraction by the
unit vector q/|q|. Each of the four axes occurs exactly twice among
the four orientations selected by M². Hence
`Tr(M P(k) M)=Tr(M²P(k))=1/2` for every nonzero momentum;
in particular it remains true on rectangular periodic boxes and
on axes in Fourier space. Using the stated H covariance and the
three color copies, the mixed contribution is exactly
```
        (4/V²) ∑_{k≠0} exp(ik·(x−y)) (1/2)
              = (2/V) 1_{x=y} − 2/V² .
```
The harmonic variance cancels the last term. Thus if Q_Y uses only
the Gaussian exact field, we have the identity
```
            Cov(Q(x), Q(y)) = Cov(Q_Y(x),Q_Y(y)) + (2/V) 1_{x=y}.
```
In particular any two smearings with disjoint site supports have
the same leading fixed-box covariance as Q_Y. A space-time mean
still picks up the contact and has the extra variance 2/V² after
averaging, in agreement with the preceding draft.

## The actual bare stencil: cancellation of the constant and a derivative correction

Let Q_loc be the limiting local quadratic function of F for βP_q,
as in §4 of the curvature-law draft. Work on boxes large enough to
embed a fixed contractible patch containing the stencil and local
fillings. Its leading quadratic part is a sum of color dot products
because SU(2) adjoint invariance permits only the dot as a color
bilinear. Its coefficients are real, of fixed finite range, and
translation covariant. Represent it, for one color, by real matrices
B(r,s) on orientation coordinates, satisfying B(r,s)^T=B(s,r).
Its mixed harmonic scattering symbol is the trigonometric polynomial
```
 M(k) = ∑_{r,s} B(r,s) exp(ik·s).
```
On constant curvature, its quadratic form agrees with the raw q
calibration, so `M(0)=c_q M`, with the same convention as the
curvature-law draft. As above the harmonic variance is
2c_q²/V², and the mixed covariance at separation z=x−y is
```
   (4/V²) ∑_{k≠0} exp(ik·z) Tr(M(k)P(k)M(k)^*).
```
Let `D(k)=Tr(M(k)P(k)M(k)^*)−c_q²/2` for k≠0.
Then
```
 Cov(Q_loc(x),Q_loc(y)) − Cov(Q_loc,Y(x),Q_loc,Y(y))
   = (2c_q²/V) 1_{x=y} + (4/V) D_L(z),
 D_L(z)= V^-1∑_k exp(ik·z) D(k),  D(0)=0 .
```
There is no residual constant term in this identity. Since
M(k)=c_q M+iM₁(k)+O(|k|²) with M₁ real homogeneous linear,
and P(k)=P₀(k)+O(|k|) with P₀ the real projection using the
real vector k, the linear cross terms in the real trace vanish
(they are purely imaginary). The constant part uses the exact
identity Tr(M P(k) M)=1/2, not a small-k approximation. Therefore
D is O(|k|²) at zero. More generally
`|∂^s D(k)|≤C_s |k|^(2−|s|)` near zero at every fixed derivative
order; expand M and the rational projector in homogeneous orders
on a punctured neighborhood (|q(k)|² is comparable to |k|²),
and the two orders below degree two cancel as just shown.

Consequently its infinite-lattice Fourier coefficients satisfy
`|D_hat(z)|≤C(1+|z|)^-6`. For completeness, decompose a neighborhood
of k=0 into dyadic annuli of radii ρ. Each annular coefficient
is bounded by C_N ρ^6(1+ρ|z|)^-N, using dimension four, the derivative
bounds, and N integrations by parts. Summing below and above
ρ=1/|z| for N>6 gives the claimed exponent. The rest of the torus
is smooth and decays faster. The coefficients are absolutely
summable, so evaluation on the finite Fourier grid gives
```
       |D_L(z)| ≤ C ∑_{a∈Z⁴} (1+|z+(L₁a₁,…,L₄a₄)|)^-6 .
```
The C here can depend on the fixed bare stencil but not on the box
once the local patch embeds. This is an estimate **on the leading
fixed-box law**, not on its remainder at finite β. For the canonical
shear D is identically zero, giving exact contact-only cancellation.

## What this does and does not rule out

The non-Gaussian constant sector survives in the curvature field's
law and in observables such as integrated shear variance; it does
not by itself force a separated stress signal at leading fixed-box
order. Conversely this cancellation is not a mass-gap mechanism:
the exact Gaussian part still has long-range massless-type terms
(e.g. the distinct Gaussian audit in #186), and the fixed-box
nonlinear remainder is not controlled along the continuum trajectory.
An estimate that only bounds toron-sector population or only counts
its contribution without the mixed term would miss this cancellation.
