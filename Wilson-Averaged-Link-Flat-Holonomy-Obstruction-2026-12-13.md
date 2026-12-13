# Flat holonomy obstructs a free-curl-only derivative estimate

**Proved: finite periodic SU(2), fixed factor two.** The next estimate in
[PR #62](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/62)
cannot use the ordinary free curl as the sole seminorm on input tangents
on a periodic lattice if it must hold uniformly in volume around all
flat backgrounds near the identity. The obstruction remains after
removing the zero Fourier mode and projecting onto free transverse
one-forms. It does not rule out a covariant estimate, an estimate in
a local chart with boundary conditions, or a separate treatment of
flat holonomy sectors.

## Background and tangent

Use unit quaternions, with Lie algebra units i, j, k. On a periodic
N^4 lattice, take N divisible by four, q=2π/N, and let the links in
direction 0 all equal A=exp(θ i), with 0<θ<π/8. All other links are
identity. Every fine plaquette is exactly identity, all links can be
as close to identity as desired, and the holonomy around the first
periodic direction is A^N (choose θ/π irrational to avoid central
holonomy). Vary only direction-1 links:

    U_1(x,t) = exp(t f(x_2) j),    f(z) = cos(q z).

This tangent h is free co-closed and has zero mean, because its
only component does not depend on its own link direction and its
spatial average is zero. Its only nonzero free curl component is
the (2,1) difference, with RMS norm sqrt(2) |sin(q/2)|. RMS uses
the sum of component squares and the mean over sites, separately
on the fine and coarse lattices; no physical scaling limit is
taken in this argument.

## Exact derivative of the coarse plaquette

Use the normalized sum of transported length-two paths with the
comb connectors and 16 offsets of
[PR #59](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/59).
All transported paths equal A² in direction 0 at t=0, and equal
identity in direction 1. For a direction-1 path the left and right
connector variations cancel: the connectors are translates by 2e_1,
and all fine links are invariant under this translation. More
explicitly each transported path is P S P^(-1), and S=1 at t=0.
The connector at t=0 is A^(r_0), so that the derivative of the
coarse direction-1 link at basepoint x is

    b(x) = (f(x_2)+f(x_2+1)) (I+Ad_A) j / 2.

Each straight segment contains two identical factors of U_1;
averaging the r_2 offsets supplies the factor 1/2 on their sum.
The derivative of normalization acts as the identity on these
imaginary tangents. Direction-0 coarse links, including their
variations, are invariant under 2e_1, so their derivatives cancel
out of the coarse (0,1) plaquette. The latter is a group commutator
with initial direction-0 link A² and initial direction-1 link
identity, giving the exact derivative of its log:

    (Ad_(A²) - I) b(x).

At the trivial background, the corresponding derivative is zero.
Ad_A rotates the j,k plane by 2θ. Thus for the difference between
the two derivatives the coarse (0,1) component has RMS norm

    2 sqrt(2) |sin(2θ) cos(θ) cos(q/2)|.

Here the even x_2 values sample full cosine periods and their
mean squared shifted cosine is 1/2 (take N≥8). Dividing by the fine
free curl RMS gives a lower bound on the ratio:

    2 |sin(2θ) cos(θ)| cot(π/N).

For fixed nonzero θ this grows linearly with N. Even division by
the link smallness θ does not repair volume uniformity. The
constant version f=1 already violates a seminorm estimate, but
the zero-mean example shows why simply discarding the harmonic
tangent is insufficient.

## Scope and next step

The background is locally pure gauge; the obstruction compares
ordinary derivatives in a fixed free gauge to a background whose
covariant differences differ from free differences in the infrared.
It does not show any failure of the Gaussian result in #62. Nor
does it address distributional rarity, the interacting fluctuation
determinant, or positive physical energy.

Replace the proposed global estimate by a local covariant
right-inverse estimate: trivialize on contractible enlarged
blocks, compare covariant curls after transport, and keep
boundary/holonomy modes separate. The remaining issue is to
patch those local right inverses on overlapping blocks with
constants independent of volume. See Bałaban,
[Averaging operations for lattice gauge theories](https://scholarship.libraries.rutgers.edu/esploro/outputs/journalArticle/Averaging-operations-for-lattice-gauge-theories/991031666237604646)
for background on regular gauge-covariant averaging, not for
the specific counterexample above.

The companion checker evaluates all 16 transported paths and
normalizes their mean before multiplying the coarse plaquette.
Its finite differences are numerical checks, not the proof.
