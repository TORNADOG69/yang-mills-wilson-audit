# The scalar-centered temporal pair can cost square-root energy on an excited band

2026-12-12. **Proved, finite reversible-transfer scope.** This is a control case for the modified pair in [PR #7](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/7) and the signed blocking question in [PR #1](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/1). It is not a counterexample on a Wilson lattice. The transfer abstraction used below follows the finite-volume setting of [Lüscher, CMP 54 (1977)](https://doi.org/10.1007/BF01614090); no Wilson-specific spatial estimate follows from it.

## Setting and result

For a reversible positive Markov transfer P, use three stationary slices X,Y,Z. Let the one-step score b(i,j) be real, bounded and symmetric. Put h(i) = E[b(i,X)|Y=i], H = M_h, A(i,j) = P(i,j)b(i,j), and D = A − HP. The original scalar-centered two-step pair is R = A² − π(h²)P². For E(f) = ⟨f,(I−P)f⟩, conditional centering gives ‖Df‖² ≤ 2‖Var(b|Y)‖∞ E(f). If h² is constant, the remaining contribution is exactly

    ⟨f,Rf⟩ = ‖Df‖² + 2 Re⟨HPf,Df⟩.

This still need not be O(E(f)), even for a single nonvacuum transfer eigenvector, with a nearest-neighbor chain, |b| ≤ 1, strictly positive transfer spectrum, and h² exactly constant. A family below has a positive form of order √E(f) on normalized eigenvectors whose energy tends to zero.

## Exact cyclic witness

Take N a multiple of four, N ≥ 8, with cyclic indices and uniform law. Set p = 1/8, P(i,i±1) = p, P(i,i) = 1−2p, and write h_i = (−1)^i/2. The spectrum of P is in [1/2,1], the chain is irreducible, and only constants have eigenvalue 1. Use f_i = cos(2πi/N), with π(f)=0 and ‖f‖²=1/2. It is an exact eigenvector of P with eigenvalue λ = 1−2p(1−cos(2π/N)). Its H_physical = −log(P)/a eigenvalue tends to zero for fixed a>0. Here H_physical is distinct from multiplication by h.

Set B=1/4. Define s_i = sign(f_(i+1)^2 − f_i^2) and set b(i,i+1) = b(i+1,i) = B(−1)^i s_i. Complete the one-step score with

    b(i,i) = [h_i − p b(i−1,i) − p b(i,i+1)] / (1−2p).

Then |b| ≤ 3/4, its conditional mean is exactly h, and h²=1/4 pointwise. Thus there is no centered midpoint-potential term at all.

Since Df = (A−H)f + H(I−P)f, one can sum by undirected edges. On edge (i,i+1), the first pairing contributes p b(i,i+1)(h_i f_i − h_(i+1) f_(i+1))(f_(i+1)−f_i)/N. As h_(i+1)=−h_i, the product is pB |f_(i+1)^2−f_i^2|/(2N). Over the cycle the squared cosine moves 1→0→1→0→1 monotonically on the successive quarter periods, so the total variation is exactly 4. The second pairing is (1−λ)‖Hf‖² = (1−λ)/8. Consequently

    ⟨Hf,Df⟩ = 2pB/N + (1−λ)/8,
    ⟨f,Rf⟩ ≥ 4 λ p B/N,
    E(f) = (1−λ)/2 = p(1−cos(2π/N)) ≤ 2π²p/N².

The ratio diverges at least linearly in N. Conversely, the variance bound and Cauchy–Schwarz bound R by O(√E(f)) here (‖Pf‖ ≤ ‖f‖, h bounded). Thus the rate is square-root sharp up to constants. Vacuum compression does not help because f is already vacuum-orthogonal. This example is a reversible transfer chain, not a spatial lattice gauge model; N indexes the state space.

## A sufficient cancellation, and the remaining target

If instead h is a spatially constant number c in the slice variable and b is symmetric, D=A−cP is symmetric, D1=0, and the bilinear form of −D is the ordinary two-endpoint Dirichlet form with edge weights b−c. Hence |⟨Pf,Df⟩| ≤ ‖b−c‖∞ √E(Pf)√E(f) ≤ ‖b−c‖∞ E(f), since P commutes with I−P and is a contraction. Combining with the variance estimate gives

    |⟨f,Rf⟩| ≤ [2‖Var(b|Y)‖∞ + 2|c|‖b−c‖∞] E(f).

Constancy of h² is much weaker than this signed cancellation. The Wilson target must control the mixed term itself, not just its conditional variance, the fluctuation of h², or its vacuum matrix element. In the symmetric-score setting, the useful next estimate is for the edge term pairing ∇(h Pf) with b∇f, including the increments of h; replacing it by a supremum bound on conditional variance alone cannot settle the question. No uniform Wilson estimate or continuum gap is claimed.

## Reproduce

Run python3 check_pair_excited_band_20261212.py. It checks the exact sine/cosine eigenvector identity at N=8 in Q(√2), plus rational triangular-wave witnesses (zero mean; not eigenvectors) through N=256. The analytic eigenvector argument above is not inferred from these samples.
