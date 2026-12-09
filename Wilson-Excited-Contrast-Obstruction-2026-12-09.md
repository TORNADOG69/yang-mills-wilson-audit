# The pointwise transfer bound does not control the excited sector by itself

2026-12-09 UTC. Exact three-state counterexample to an inference from the [pointwise Wilson transfer estimate](Wilson-Pointwise-Transfer-Entropy-2026-12-09.md). This is not a counterexample to the four-dimensional Wilson theory or to its mass gap.

## Claim

Let A = B K B be a positive contraction, with B a fixed positive diagonal contraction and K a symmetric, strictly positive-entry stochastic kernel. Even using the exact SU(2) one-link eigenvalue q = I₂(β)/I₁(β) in the changing mode and retaining 0 ≤ A′ ≤ (4/β)(−A log A), the corresponding vacuum-normalized transfer T = A/λ₀ need not satisfy T′ ≤ C(−T log T), even on the orthogonal complement of its top eigenvector. At a fixed coupling, the constant required on the first excited state can diverge while λ₀ stays bounded away from zero. This is a diagonal excited-state obstruction, distinct from [vacuum-to-excited mixing](Wilson-Vacuum-Mixing-Obstruction-2026-12-08.md).

## Construction

Define K₀ = diag(1, Q), with Q = [[1+q,1−q],[1−q,1+q]]/2. Let K = (1−η)K₀ + ηJ/3, where J is the three-by-three all-ones matrix and 0 < η < 1. All entries of K are strictly positive. Its eigenvalues in a fixed orthonormal basis are 1, 1−η and (1−η)q. Only the last changes with β. For β ≥ 2, the exact one-link estimate q′ ≤ (4/β)(−q log q) gives K′ ≤ (4/β)(−K log K), since −log[(1−η)q] ≥ −log q. Also K′ ≥ 0: q is the mean of cos θ under the SU(2) Haar angle distribution tilted by exp(β cos θ), so q′ is its strictly positive variance. The same operator Jensen step as in the pointwise transfer note gives the claimed sandwich for A whenever B is a contraction.

Fix β₀ = 2. Let R = diag(1, 1/2), M(β) = R Q(β) R, and ρ(β) its Perron eigenvalue. Then 0 < ρ(β₀) < 1: equality with 1 would require a vector supported on the first coordinate (the only norm-preserving direction of R) whose image lies in the constant eigenspace of Q, which is impossible. For the normalized Perron vector w of M, ρ′ = (q′/2)(w₁−w₂/2)² > 0. Indeed if Rw were constant, then M w would be proportional to (1,1/2), whereas w would be proportional to (1,2), contradicting the eigenvector equation.

For each small δ > 0 put B = diag(sqrt(ρ(β₀)+δ),1,1/2) and η = δ². Keep both fixed when differentiating β. At η = 0 and β = β₀, the two largest eigenvalues of A are ρ(β₀)+δ (singleton, derivative zero) and ρ(β₀) (two-state block, derivative ρ′). The third eigenvalue stays a fixed distance below that pair. Changing η from 0 to δ² changes A and A′ by O(δ²) in norm. By the variational eigenvalue bound the largest two eigenvalues change by O(δ²). Each of their normalized eigenvectors changes by O(δ) up to sign: expand the perturbed eigenvector in the unperturbed eigenbasis and divide its residual, of size O(δ²), by the minimum separation δ−O(δ²) on the other components. The Hellmann–Feynman formula now gives

    log(λ₀/λ₁) = δ/ρ(β₀) + O(δ²),
    (log λ₁)′ − (log λ₀)′ → ρ′(β₀)/ρ(β₀) > 0.

On the first excited eigenvector, the ratio of the quadratic form of T′ to that of −T log T is exactly the second expression divided by the first. It diverges like ρ′(β₀)/δ, despite strict positivity of the transfer and λ₀ tending to ρ(β₀) > 0. In physical-unit notation H = −log T / a, one can take a = log(λ₀/λ₁) in this family at β₀; then that excited state has energy 1 while the ratio to the desired aTH form still diverges. This is a finite-dimensional diagnostic, not a proposed lattice scaling trajectory.

## Numerical check (not used in the proof)

Run with NumPy and SciPy. Columns are δ, the dimensionless gap, the centered logarithmic slope and their ratio. At δ = 0.0001 the ratio is about 589.

~~~python
import numpy as np
from scipy.special import iv, ivp
q = iv(2, 2) / iv(1, 2)
qp = (ivp(2, 2) - q*ivp(1, 2)) / iv(1, 2)
K0 = np.array([[1,0,0], [0,(1+q)/2,(1-q)/2],
               [0,(1-q)/2,(1+q)/2]])
Kp = qp*np.outer([0,1,-1], [0,1,-1])/2
R = np.diag([1,.5])
rho = np.linalg.eigvalsh(R@K0[1:,1:]@R)[-1]
for d in (1e-2, 1e-3, 1e-4):
    eta = d*d
    B = np.diag([np.sqrt(rho+d),1,.5])
    A = B@((1-eta)*K0+eta*np.ones((3,3))/3)@B
    Ap = (1-eta)*B@Kp@B
    l, U = np.linalg.eigh(A)
    slope = np.diag(U.T@Ap@U)/l
    g = np.log(l[2]/l[1])
    contrast = slope[1]-slope[2]
    fA = U@np.diag(-l*np.log(l))@U.T
    assert np.linalg.eigvalsh(2*fA-Ap)[0] > -1e-12
    print(d, g, contrast, contrast/g)
~~~

## What remains open

The transfer entropy inequality and strict positivity alone cannot yield the desired comparison, even if vacuum-to-excited matrix elements are dropped. A Wilson-specific estimate would have to control the difference between the low-energy and vacuum logarithmic responses to a local temporal plaquette, uniformly in the spatial box and cutoff, or control the buffered insertion by another route. No such 4D estimate is established here.
