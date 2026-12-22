# Ground-state completion of the block insertion, and where locality is lost

11 December 2026. Follow-up to [the second-order boundary calculation](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/3). This is the finite-volume anisotropic Hamiltonian rotor, not the isotropic Wilson transfer. The underlying ground-state transform and linked-cluster principle are standard. The point here is to identify the precise completion of this repository's matched insertion, including its first nontrivial local terms.

## Exact completion and its limitation

On a finite spatial torus, let H = D + V, with D = sum_e D_e, D_e = −Δ_e/2 (unit-quaternion convention), and V = −sum_p t_p χ_p/2 with independent real plaquette couplings. Let Ω be the positive normalized ground state with energy E₀. Positivity improvement follows from the strictly positive compact heat kernel and Feynman–Kac for bounded V. Consequently the ground state on the full product Hilbert space is unique and gauge invariant, so it is also the physical ground state. Elliptic regularity makes Ω smooth and compactness gives a strictly positive minimum at each fixed box and coupling.

For nonnegative weights w_e, define D_w = sum_e w_e D_e, W = sum_e w_e > 0 and the multiplication function B_w = (D_w Ω)/Ω. The completed insertion is Â_w = D_w − B_w. For a smooth f, integration by parts with f = Ω g gives

    <f, Â_w f> = (1/2) sum_e w_e ∫ Ω² |∇_e(f/Ω)|² dU.
    0 ≤ Â_w/W ≤ (max_e w_e)/W · (H − E₀)     (quadratic forms).

The second line follows because B_1 = E₀ − V pointwise and all summands are nonnegative. These inequalities extend from smooth functions by closure (equivalently, close the displayed weighted gradient form). They hold on the physical subspace, for all spins, and need no spectral gap assumption. The relative constant 1/(3b³) for a block of 3b³ unit edge weights is volume-independent apart from that displayed normalization. The completed insertion annihilates Ω exactly. Among insertions D_w minus a multiplication function, this completion is unique up to an additive constant if Ω is required to be an eigenvector.

This is **not** a bound for the original insertion. For homogeneous t_p=τ, put S_p=sum_{e in p} w_e and A_w=D_w−τ sum_p S_p χ_p/8 as before. The difference A_w−Â_w is multiplication by R_w=B_w−τ sum_p S_p χ_p/8. After centering, all vacuum-to-excited matrix elements of A_w come from R_w alone. The exact order bound has moved the problem to a vacuum-dependent potential, not bounded it. A full finite-volume transfer version is not established here.

## Rooted locality at each finite Taylor order

The Taylor coefficient of the single-edge B_e=(D_e Ω)/Ω at any monomial in the t_p vanishes unless its distinct plaquettes form a connected family under shared **edges** and their union contains e. When it does not vanish, it is the same function obtained by computing that coefficient on only the edges in the family, with the unused edges free. To see this, set all other couplings to zero before extracting the coefficient. For each connected component the Hamiltonian acts on its own edge variables, hence the positive unique vacuum is a tensor product with the free constant ground state on unused links. Therefore B_e vanishes off the union and depends on only the component containing e otherwise. Mixed derivatives involving a second component vanish. This factorization is on the full product space before restriction to gauge invariants; it does not assume that imposing Gauss law factorizes the physical Hilbert space.

The coefficients are well-defined in C^k at fixed volume for any fixed k: isolated simple-eigenvalue perturbation in L² followed by elliptic bootstrapping of the eigenvalue equation gives analytic dependence in arbitrarily high Sobolev norms, and Ω is near 1 there for sufficiently small t in that box. Taking the quotient then preserves analyticity near t=0. Each fixed homogeneous order of B_e has a finite-volume-independent sup bound on cubic tori larger than the order's cluster diameter: only finitely many rooted cluster shapes with multiplicities contribute, and each coefficient is smooth on a fixed compact group product. This argument gives **no growth estimate in the order**, hence no volume-uniform convergence radius. In particular it gives nothing near the isotropic continuum trajectory.

## The entire second-order correction

Choose the vacuum series with constant projection equal to 1, since B_w is unchanged by scalar normalization. At homogeneous τ,
Ω₁ = sum_p χ_p/12 and
[τ²]B_w = D_w Ω₂ − Ω₁ D_w Ω₁.
The linear term is exactly the existing fractional matching. There are no contributions from plaquettes sharing no edge by rooted locality. For a repeated plaquette, χ_p²=1+χ_p^(1), where χ_p^(1) is the spin-one trace. The nonconstant Ω₂ component is χ_p^(1)/(24·16), with weighted eigenvalue 4 S_p; subtracting S_p χ_p²/96 leaves just the constant −S_p/96.

For two distinct plaquettes sharing one edge f (flat or folded), set S=S_p+S_q and write C_j for the shared-edge spin j part of χ_pχ_q. With c₀=0 and c₁=4:
 
    E_j = 9+c_j,   d_j = (3/2)(S−2w_f)+c_j w_f.
    [τ²]B_w from that unordered pair =
      sum_j (d_j/(12 E_j) − S/96) C_j
    = sum_j (c_j−3)(8w_f−S) C_j/(96 E_j).

This is calculated pair by pair with independent couplings; possible overlaps between spin-network supports of different pairs do not require a uniqueness claim for the sum. The calculation applies on cubic tori large enough that distinct elementary plaquettes share at most one edge. With opposite orientations at f, Haar projection gives C₀=χ_perimeter/2 and C₁=χ_pχ_q−C₀. Equivalently the pair correction is the single multiplication function

    (8w_f−S) · ( χ_pχ_q/1248 − χ_perimeter/468 ).

Adding **minus** τ² times this correction, summed over pairs, to A_w cancels its entire vacuum response through quadratic order at each fixed box; the repeated-face constants fall out under vacuum centering. The uniform weight case provides a consistency check: 8w_f−S=0. For arbitrary weights, the shared-spin-one term requires the plaquette product, not just the perimeter trace. The derivation uses no spin truncation beyond the spins dictated by the Taylor order.

## Checks and remaining estimate

Run `python3 -I check_ground_transform_correction_20261211.py` (SymPy). It checks the shared-edge projections and solves the two-face order-two vacuum equation as quaternion polynomials, then verifies the correction for several weight patterns, including their zero sum in the uniform case. It also checks the repeated-face channel independently. These are exact finite-order algebra checks, not evidence of uniform convergence.

The immediate open estimate is a volume-uniform summable bound for rooted coefficients (or a nonperturbative localization bound for B_e). Even if established for small τ, it would not control the original uncompleted insertion without a separate signed estimate on R_w, or identify an isotropic Wilson/continuum limit. No continuum gap is implied.

References: [Kogut–Susskind Hamiltonian](https://doi.org/10.1103/PhysRevD.11.395); [Hamiltonian linked-cluster expansions](https://www.sciencedirect.com/science/article/pii/0550321384902189) (background only; no convergence theorem invoked).
