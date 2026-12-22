# A second-order boundary channel for the fractionally matched SU(2) rotor
11 December 2026. Follow-up to [PR #1](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/1) and [PR #2](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/2). This is a fixed-volume Taylor coefficient in the anisotropic Hamiltonian rotor, not an estimate at fixed nonzero coupling or a result for the continuum theory. Use the [Kogut–Susskind Hamiltonian](https://doi.org/10.1103/PhysRevD.11.395) in the earlier notes' normalization.

On a cubic spatial torus of side L ≥ b+4 with b ≥ 2, set H(τ) = D − τ Σ_p χ_p/2, where the edge Casimir D_e gives 3/2 on spin 1/2 and 4 on spin 1. Write W = Σ_e w_e > 0, S_p = Σ_(e∈p) w_e, and A(τ) = Σ_e w_e D_e − τ Σ_p S_p χ_p/8 (fractional matching). Let Ω be the normalized vacuum, A_c the vacuum-centered A, and P_E the analytic continuation of the entire free energy-E cluster at fixed L.

**Proved.** For a flat pair of adjacent elementary plaquettes p,q with common edge f, write C_j for the component of χ_pχ_q with shared-edge spin j=0,1. Its energy is E_j=9+c_j, with c_0=0, c_1=4. For Taylor coefficient [τ²] (not the second derivative), the component of the normalized insertion on the line of C_j is

    Proj(C_j) [τ²](P_(E_j)(τ) A_c(τ) Ω(τ)/W)
       = (c_j−3) (8 w_f − S_p − S_q) C_j / (96 E_j W).

In particular the coefficient of τ² in the whole energy-nine transition for the cube marking all three outgoing links of each vertex has norm at least

    sqrt(b(b−1)) / (1728 b³).

Thus its Taylor coefficient is not O(b^−3) as boxes grow. This disproves inverse-volume suppression for this coefficient, not at any fixed τ≠0. It also rules out an analytic disk with a complex-uniform inverse-volume bound for this same transition by Cauchy's coefficient estimate. It does not rule out any inverse-volume bound on a real interval without adequate derivative control.

## Derivation

For fixed volume H is an analytic bounded potential perturbation of a compact-resolvent rotor; isolated eigenprojections are analytic into the D graph norm. A's electric part is bounded from that graph norm. In Ω=1+τ Ω_1+τ² Ω_2+…, Ω_1=Σ_p χ_p/12. At τ=0, A_cΩ=0 and its entire first coefficient vanishes: the electric part acting on Ω_1 gives Σ_p S_p χ_p/8, exactly canceled by A's derivative. The centering derivative is zero. Hence neither derivative of the moving cluster contributes to the coefficient.

The six exterior edges of the pair all carry spin 1/2. On f, the product of two fundamental representations splits into spin 0 and spin 1. The weighted electric eigenvalue on C_j is d_j=(3/2)(S_p+S_q−2w_f)+c_j w_f. The vacuum equation at order two gives, on C_j, the component Ω_2=C_j/(12 E_j): the two orderings in VΩ_1 contribute 1/24 each. To see why there are no other pairs, apply the linkwise central sign flips: the required odd-edge set is the perimeter of that flat 2×1 rectangle. Any pair producing it must have one shared edge, with its other six edges in that perimeter. Each square has three exterior perimeter edges in the rectangle's plane, so each lies in that plane; they must be the two elementary squares tiling the rectangle. The minimum L≥6 avoids wrapping ambiguity. Centering at order two only removes a constant, which has no projection onto C_j.

The direct magnetic operator acting on Ω_1 contributes −(S_p+S_q) C_j/96 in the same sector. Subtracting from d_j C_j/(12 E_j) and dividing by W gives the stated coefficient.

By Haar integration on f, C_0 = χ_rect/2, using the fundamental orthogonality relation (orient the plaquettes opposite ways on f). Its squared norm is 1/4. The squared norm of χ_pχ_q is 1: at fixed shared link the two complementary three-link path products are independent Haar. Consequently ||C_1||²=3/4.

For the outgoing-link b-cube, choose xy pairs with bases (b−2,y,z) and (b−1,y,z), where 0≤y<b−1 and 0≤z<b. The pair has S_p=4, S_q=3, w_f=1, and W=3b³. Distinct perimeters have distinct sign-flip characters and give orthogonal witnesses. Each unit rectangle character contributes magnitude 1/(576 W), giving the lower bound.

## Check and next estimate

Run `python3 check_fractional_second_order_20261211.py`. It builds the boundary geometry, checks the unique pairs, obtains the Haar Gram matrix from exact moments, and solves the corresponding two perturbative components with rational arithmetic. This is an algebra check, not a simulation of continuum Yang–Mills.

An added order-τ² multiplication term proportional to the rectangle character could cancel the spin-zero contribution but cannot cancel the spin-one contribution **using that same rectangle character**, because the latter is trivial on the shared edge. A more general correction can use the spin-one component as well; whether such corrections yield a controlled local energy insertion at nonzero coupling or survive blocking remains open. The analytic neighborhood and higher coefficients here are not controlled in volume. Nothing here proves a fixed physical energy estimate, an isotropic Wilson bound, or a positive continuum gap.
