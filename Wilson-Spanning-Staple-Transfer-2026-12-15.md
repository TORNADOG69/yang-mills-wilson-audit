# Time-spanning staple defects are small in the normalized Wilson transfer

**December 15, 2026 (IST). Proved on the finite spatial torus.** This upgrades the probability estimate in [Staple-Defect-Clusters.md](Staple-Defect-Clusters.md) to a transfer-operator norm for a connected class of almost-cancelled staples from [#114](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/114). It applies to arbitrary unit boundary states, and hence to the normalized shear matrix element in the finite-spatial-volume vacuum. It does not control multiple disconnected defects, the full shear tail, or the cutoff-first periodic limit of [#64, Eq. (6)](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64).

## 1. Joint Wilson bound at the cancellation scale

Fix 0 < eta < 1. A vertex is bad if the sum of the six oriented unit staples of some incident link has norm at most 6 eta. Use both incoming and outgoing directions to make the definition invariant under site reflections. For each such link, the sum of its six plaquette deficits E_p = 1 - ReTr(U_p)/2 is at least 6(1-eta): it is 6 minus the scalar product of the unit link with the staple sum. Thus

    1_bad(x) <= exp[-3 beta(1-eta)] sum_{e incident to x} exp[(beta/2) sum_{p incident to e} E_p].

Take spatial size L = 4 times a power of two and periodic time size M of the same dyadic form, both at least 1 + log beta. For any prescribed set of vertices choose the residue class modulo four in each direction containing at least a 1/256 fraction. Translate the side-four chessboard so its chosen anchors are at offset (1,1,1,1) in distinct blocks. Each incident-link star fits in the closed block and each of its plaquettes contains the strictly interior anchor. The reflected copies therefore use disjoint plaquettes across distinct blocks. Dissemination by the multi-function chessboard estimate and expansion of the eight-link sum bound each one-block factor by

    q = min(1, 8 exp[-3 beta(1-eta)] [Z_W(beta/2)/Z_W(beta)]^(4^4/(L^3 M))).

Each term of the disseminated product is bounded by the partition-function ratio because each selected plaquette is tilted at most once. In particular, the known rectangular partition-function sandwich in [Wilson-Defect-Pressure.md](Wilson-Defect-Pressure.md) gives q <= min(1,C exp[-3 beta(1-eta)]) with absolute C. Use this latter, M-independent q below. The joint event that all vertices in a set S are bad has probability at most q^(|S|/256). No independence, frozen exterior estimate, or assumption on how probable a particular exterior is enters.

## 2. From joint probability to boundary-state operator norm

Let T be the original one-step Wilson transfer on the finite spatial torus and r its top eigenvalue. Take a dyadic slab length ell >= 4 and mark the event that an all-bad nearest-neighbor path within its interior time slices joins local slices 1 and ell-1. The endpoint times are kept outside the event; stars of the interior anchors can use the boundary links without using neighboring slabs' links. The path event is invariant under time reversal. Let K be the transfer kernel for ell steps with this event inserted. K is symmetric, nonnegative pointwise, and bounded pointwise by the kernel of T^ell. It is Hilbert-Schmidt on the finite spatial torus; it need not be positive semidefinite.

In a periodic cylinder of k slabs, the joint probability that every slab has such a path equals Tr(K^k)/Tr(T^(k ell)) by the Wilson path integral. In each slab a shortest witnessing path is simple, with at least n = ell-1 vertices. Its first n vertices have at most L^3 8^(n-1) choices, starting on slice 1. For fixed choices in every slab the kn anchors are distinct, including over the periodic seam. The joint probability is therefore at most [L^3 (8 q^(1/256))^n]^k. Take k through even powers of two. For compact self-adjoint K, the kth root of Tr(K^k) tends to ||K|| (even powers count absolute eigenvalues). Likewise the kth root of Tr(T^(k ell)) tends to r^ell. This gives

    ||K/r^ell|| <= min(1, L^3 (8 q^(1/256))^(ell-1)).

The trivial bound 1 also follows from pointwise domination by T^ell and positivity of its kernel. As a trace-root sanity check, take P = [[2,1],[1,2]]/3 and mark the midpoint in state 1, so K = P diag(1,0) P has eigenvalues 5/9 and 0. The periodic marked probability of k two-step blocks is exactly (5/9)^k/(1+3^(-2k)); its kth root gives 5/9. This is a check of the transfer step, not a lattice simulation.

## 3. The normalized shear contribution it actually bounds

In the finite-spatial-volume vacuum, let v be the fixed shear source vector after its half of the baseline empty time separation has been applied, so that the unmarked corresponding baseline is <v,v>. Put a marked slab in the additional empty time interval between the two endpoint smears, with any unused normalized transfers before and after it. The absolute marked numerator divided by the same unmarked baseline is at most ||K/r^ell||, by Cauchy-Schwarz and contraction of T/r. This divides out the *actual endpoint norm*, not an assumed lower bound for the bare shear denominator. For a fixed physical spatial box with mesh a tending to zero, choose ell dyadic and comparable to a^(-1) inside a fixed physical empty interval; if beta is eventually sufficiently large, the bound vanishes at least as exp(-c/a), since L^3 is polynomial in 1/a. At larger fixed separation one may fit an ell comparable to that separation in lattice steps. This only bounds histories with one connected bad cluster spanning the chosen central slab. It says nothing about the histories without one.

The finite-vacuum estimate takes infinite Euclidean time at each fixed mesh. It cannot be substituted into the cutoff-first periodic limit of #64: the finite-period trace has a second arc with thermal weights and the reflected baseline does not automatically normalize it in the same way. The next step is to carry the relative exclusion into that periodic ratio, or to prove the needed vacuum comparison uniformly, and then treat decay on the complementary configurations. No continuum mass gap is proved.

References: [Fröhlich, Israel, Lieb and Simon: reflection positivity and chessboard estimates](https://www.math.caltech.edu/SimonPapers/93.pdf); [Lüscher: construction of the lattice gauge transfer matrix](https://doi.org/10.1007/BF01614090).
