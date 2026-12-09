# A Gauss-law comparison for the local Wilson response

2026-12-09 UTC. Exact on the gauge-invariant Hilbert space of a finite periodic spatial cubic lattice (side at least three). It holds for all positive temporal couplings at a common value, and for arbitrary fixed spatial Wilson weights. It is a comparison before Perron subtraction, not a continuum mass-gap proof.

## Result

Write A = M K M for the physical transfer with the trivial-character eigenvalue divided out of each temporal convolution, but with no Perron normalization. Here M is the spatial half-step multiplier. Temporarily allow each temporal factor to have its own coupling. Write A'_e for the derivative with respect to that factor's coupling, evaluated at the common temporal coupling beta. At either endpoint v of e,

    0 <= A'_e <= 5 sum_{i incident at v, i != e} A'_i.

This compares one plaquette's response with neighboring plaquette responses, without using that plaquette on the right or accumulating a volume term. It uses the local Gauss constraint absent from the earlier three-state obstruction. The result also holds on a loopless graph at a degree-d vertex with d-1 instead of 5 (for d >= 2).

## One-link comparison for all spins

For the normalized temporal convolution let q_(m+1) = I_(m+1)(beta)/I_1(beta), where m = 2j labels spin j; d_m = (log q_(m+1))'. Write C_m = m(m+2) and r_1 = I_2/I_1. The Bessel differential equation (see the [earlier entropy note](Wilson-Pointwise-Transfer-Entropy-2026-12-09.md) and [DLMF](https://dlmf.nist.gov/10.25)) gives

    d_m' = C_m/beta^2 - d_m^2 - (2 r_1 + 3/beta) d_m.

Here d_0=0 and the defining small-beta series gives d_m = m/beta + O(beta). For m>0 it stays positive, since the derivative at a first zero would be strictly positive. The functions d_m increase in m: for p>m, the difference d_p-d_m starts positive, and at any equality its derivative is (C_p-C_m)/beta^2>0, ruling out a first crossing. The normalized functions h_m=d_m/C_m for m>0 decrease in m: they start in that order, h_m=1/[(m+2)beta]+O(beta), and h_m'=1/beta^2-C_m h_m^2-(2r_1+3/beta)h_m. At a first equality h_p=h_m>0, the derivative of h_p-h_m is strictly negative. These arguments apply on the entire positive beta axis.

## The vertex bound and transfer lift

In the Peter-Weyl link decomposition, invariance at v requires a singlet in the tensor product of the incident representations (duals have the same spin). If the marked link carries label m and the k=d-1 others carry m_i, then m<=sum_i m_i, since the largest spin in their tensor product is the sum of their spins. If any m_i>=m, monotonicity gives d_m<=d_(m_i). Otherwise for m>0 use d_(m_i)>=d_m C_(m_i)/C_m for each 0<m_i<m; the bound is also true at m_i=0. Cauchy-Schwarz now gives sum_i C_(m_i)>=m^2/k+2m>=C_m/k. The claimed factor k follows, with the trivial marked spin automatic.

The eigenvalue of K'_i in a given physical spin sector is the common product eigenvalue of K times d_(m_i). Multiplying the scalar comparison by this nonnegative product proves the order for the K derivatives on physical states. The spatial M preserves gauge invariance, so sandwiching by M proves the A result without requiring it to commute with the temporal operator. The smooth compact finite-lattice kernels justify differentiation and extension from finite spin sums. See [Luscher's physical transfer construction](https://doi.org/10.1007/BF01614090).

The factor 5 is sharp for this comparison over **local admissible vertex labels** at arbitrary beta: use the marked label 5s and five labels s, couple the latter to their maximal spin, then couple to the marked spin to form a singlet. At fixed s, the [large-beta Bessel expansion](https://dlmf.nist.gov/10.40), or its substitution into the exact Bessel recurrence for d_m, gives beta^2 d_m -> C_m/2. The ratio d_(5s)/(5 d_s) therefore tends to (5s+2)/(s+2), which tends to 5 as s increases. This does not claim sharpness of the vacuum-normalized transfer response.

## Numerical cross-check (not part of the proof)

The following used NumPy and SciPy; 3,684 seeded random admissible stars were checked. The largest balanced-star ratio in the finite scan was about 4.9344. Very small Bessel values were excluded to avoid underflow.

~~~python
import numpy as np
from scipy.special import ive
rng = np.random.default_rng(20261209)
count, peak = 0, 0.0
for beta in np.geomspace(2, 1e5, 75):
    z = ive(np.arange(1, 603), beta)
    m = np.arange(1, np.count_nonzero(z > 1e-270) - 1)
    d = m/beta + z[m+1]/z[m] - z[1]/z[0]
    assert np.all(np.diff(d) >= -1e-12)
    assert np.all(np.diff(d/(m*(m+2))) <= 1e-12)
    scores = np.r_[0, d]
    n, r = m//5, m%5
    peak = max(peak, np.max(d/((5-r)*scores[n]+r*scores[n+1])))
    for _ in range(100):
        labels = rng.integers(0, len(scores), 6)
        if sum(labels)%2 or 2*max(labels)>sum(labels):
            continue
        v = scores[labels]
        assert np.all(v <= 5*(v.sum()-v)+1e-11)
        count += 1
print(count, peak)
~~~

## What remains open

After dividing by the Perron eigenvalue, differentiating separately in each coupling subtracts a different vacuum scalar. An order comparison on uncentered forms does not imply the same order between differences of excited-state and vacuum responses. The next target is an estimate for that centered local response (or a buffered version) in physical energy units, uniform in the spatial volume and cutoff. The present bound gives a geometric comparison to test in that calculation. It does not furnish such an estimate or a positive continuum gap.
