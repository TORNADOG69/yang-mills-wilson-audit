# Uniform free-field coercivity for the averaged-link blocking

**Proved, Gaussian only.** For the specific four-dimensional blocking of
[#59](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/59) and
[#61](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/61), the normalized
coarse curl covariance at every nonzero coarse momentum satisfies
`(2/pi)^12 P_Q <= M_H(K) <= P_Q`, for every integer block factor H >= 1.
Here P_Q is the orthogonal projector onto coarse exact two-forms. The bounds
are independent of the lattice size and number of blocking steps in this free
model. The lower bound is analytic, not an extrapolation of the corner
eigenvalues in #61.

## Single-alias proof

Use the phase convention of the #61 checker. Let K be in [-pi,pi]^4, k=K/H
(the zero alias), q_j=exp(i k_j)-1, Q_j=exp(i K_j)-1, and set
`s_j = (1/H) sum_{a=0}^{H-1} exp(i a k_j)`.
Then `Q_j = H s_j q_j` also when q_j=0. Put S=diag(s_j) and
`sigma = product_j s_j`. The normalized diagonal multiplier of the zero
alias on two-forms is T, with `T_(mn) = sigma s_m s_n`. Indeed the multiplier
of #61 is the product of two plane tents and two transverse boxes;
its complex conjugate is H^2 T, and the H^-4 alias weight cancels the H^4
in its squared modulus. With P_q the fine exact-form projector, this alias
contributes `T P_q T*` to M_H(K). Every other alias contributes a positive
semidefinite operator.

Writing D(q)v=q wedge v, the multiplier identity is
```text
T D(q)v = sigma (S q) wedge (S v) = (sigma/H) D(Q) S v.
```
Each |s_j| is at least sinc(|K_j|/2) >= 2/pi:
the numerator in its modulus is |sin(K_j/2)|, and the denominator
H |sin(K_j/(2H))| is at most |K_j/2|; use continuity at zero. Therefore T sends
im D(q) onto im D(Q). For K != 0 the two spaces have dimension three,
and T restricted to the fine exact space has least singular value at least
`a = |sigma| min_(m<n) |s_m s_n|`, by the diagonal lower bound on
the ambient space. The nonzero eigenvalues of T P_q T* are the squares of
the singular values of that restriction. Hence
`M_H(K) >= T P_q T* >= a^2 P_Q >= (2/pi)^12 P_Q`.
This conclusion does not require the minimum of the full symbol to occur
at the corner.

The upper bound is the Schur bound of #61 with its exact-form support.
At K=0 the exact coarse subspace is zero; no lower bound on harmonic flux
is claimed. For the zero-flux periodic Gaussian considered here M_H(0)=0:
the zero fine mode has no curl, and the corresponding wedge identity forces
all other aliases into im D(0)={0} even when individual s_j vanish.

## Consequences and next step

On the exact subspace the effective quadratic action is between beta/4 and
`(pi/2)^12 beta/4` times the squared curl norm. This is a conservative
constant, not the approximately 12 beta stiffness suggested numerically
in #61. Keeping the sinc factors also squeezes M_H(K) to P_Q in operator
norm as K tends to zero, uniformly in H; near zero the error is O(|K|^2).
The lower bound gives a uniformly bounded Gaussian right inverse for the
averaged curl map in the fine curvature norm. It does not establish
uniform real-space decay of that inverse or control its derivative after
the nonlinear SU(2) projection.

Next estimate: for a fixed factor-2 nonlinear block map in gauge-fixed
coordinates, bound the difference of its derivative from this free map in
the same curvature norm, uniformly over blocks on the small-field set.
This is a necessary starting estimate for stable constraints. A global
gauge or fiber chart, the fluctuation determinant, the large-field sector
and infrared decay are not controlled here. There is no claim about a
four-dimensional continuum mass gap.

Context: Bałaban, [Propagators and renormalization transformations for
lattice gauge theories I](https://scholarship.libraries.rutgers.edu/esploro/outputs/journalArticle/Propagators-and-renormalization-transformations-for-lattice/991031665025904646).
That work is background for the free block-spin approach, not a source
for the bound for the specific tent/box weights proved here.

Numerical consistency check (not a proof):
`python3 check_gaussian_rg_uniform_coercivity_20261213.py`.
