# Norm-resolvent Hamiltonian limit of the finite-box Wilson transfer

This is an analytic **fixed-spatial-lattice, anisotropic** result. It gives convergence of whole low-energy spectral bands, not merely their matrix elements on a spin cutoff. It gives no four-dimensional continuum mass-gap bound.

## Statement

Fix a periodic spatial lattice with finitely many links, on its gauge-invariant Haar Hilbert space. Use the normalization and plaquette sum of [the neutral-band note](Wilson-Neutral-Band-Spatial-Response-2026-12-09.md): (A_β=M_β K_β M_β), (K_β) the product of normalized temporal link convolutions, and (M_β=exp(τ V/(2β))), for fixed real (τ). Set (κ_β=‖A_β‖), (T_β=A_β/κ_β), and let (C_e) be the single-link Casimir with eigenvalue (m(m+2)) on spin (m/2). Define

    H0 = (1/2) sum_e C_e,         Hτ = H0 − τ V.

Then both (β(I-T_β)) and (−β log T_β) converge in norm resolvent to (H_τ-E_0(H_τ)). For every bounded energy interval whose endpoints avoid the limiting spectrum, the full spectral projections converge in norm and eventually have the same rank. For the band from zero through (E>0), take the lower endpoint to be any strictly negative number. The result holds on each fixed center-flux sector as well, with the same physical Perron normalization.

## 1. Free norm-resolvent limit without an all-spin expansion

Let (L_β=β(I-K_β)). A spin assignment has temporal multiplier (prod_e q_{m_e}(β)), where (q_m=I_{m+1}/I_1). For every fixed finite set of assignments,

    β[1 − product_e q_(m_e)(β)] → (1/2) sum_e m_e(m_e+2).

This uses the fixed-order [Bessel expansion](https://dlmf.nist.gov/10.40), not an expansion uniform in order. On the complement of the finite-rank projection onto assignments with every (m_e<R), positivity and the decrease of (q_m) in (m) imply (L_β ≥ β(1-q_R)). Also (H_0 ≥ R(R+2)/2) there. Thus for any (s>0) the limsup, as (β) tends to infinity, of the norm of the difference of the two resolvents on that complement is at most (2/(s+R(R+2)/2)). On the finite-rank projection the difference tends to zero. Taking (R) to infinity afterwards proves norm convergence of ((L_β+s)^{-1}) to the compact ((H_0+s)^{-1}). Gauge projection and any fixed center projector commute with the free operators and respect this argument.

## 2. Bounded perturbation, then exact Perron subtraction

Put (X_β=β(I-A_β)=L_β+B_β). In norm (β(M_β-I)=τ V/2+O(1/β)) at fixed box. Expanding the product shows

    Bβ = −(τ/2)(V Kβ + Kβ V) + O(1/β).

Here the remainder is an operator-norm bound, but the leading term converges to (-τ V) only strongly, using (K_β→ I) strongly. All (B_β) are self-adjoint and uniformly bounded for (β ≥ 1) at this fixed box. Write (R_β=(L_β+s)^{-1}), (R=(H_0+s)^{-1}). Then ((B_β+τ V)R→0) in norm by compactness of (R) and uniform boundedness, so (B_β R_β→-τ VR) in norm. Choose (s) larger than the perturbation bounds. Factoring

    (Xβ+s)^(-1) = Rβ (I + Bβ Rβ)^(-1)

proves norm-resolvent convergence to (H_τ). The largest eigenvalue of the shifted positive resolvent is ((s+β(1-κ_β))^{-1}), which converges in norm to the largest eigenvalue ((s+E_0(H_τ))^{-1}). Thus (E_β=β(1-κ_β)→ E_0(H_τ)), (κ_β→1). The identity

    β(I−Tβ) = (Xβ−Eβ)/κβ

now gives the claimed normalized limit. The limit Hamiltonian has compact resolvent and a simple vacuum: the product heat kernel is positivity improving, and a bounded real potential preserves positivity improvement by the heat-kernel Feynman–Kac formula. The positive ground state on the unrestricted link space is gauge invariant by symmetry and simplicity. For the finite transfer the strictly positive kernel gives the same simplicity on the physical space. Center sectors reduce all operators; one must still subtract the **global** vacuum energy, not an energy separately fitted to each sector.

## 3. Logarithm and entire bands

For (x=β(1-λ) ∈ [0,β)), (λ) an eigenvalue of (T_β), set (y=−β log(1-x/β) ≥ x). On bounded (x)-intervals (y-x→0) uniformly. For (x ≥ A), the difference of ((s+x)^{-1}) and ((s+y)^{-1}) is at most ((s+A)^{-1}), including the endpoint (λ=0) by continuity of the resolvent functions. The spectral theorem and then (A→infty) turn the normalized limit into the logarithmic one. Finally pass to the bounded resolvents. The spectral band of interest is separated by the endpoints of its reciprocal interval; a continuous function equal to its indicator on nearby spectra proves norm convergence of the projections. Norm distance less than one gives equality of ranks. No splitting of a degeneracy is required.

## Scope and next obstruction

The bounded perturbation estimates use (‖V‖ ≤ N_face), so their constants are not uniform in the number of faces. Here (γ=τ/β), not (γ=β). This identifies the fixed-box Hamiltonian and removes the moving-band issue **in this scaling only**. It does not establish convergence of the rescaled insertion (β^2 P_β(∂_e T_β)P_β): the existing full-space estimate for that rescaled insertion grows as (O(β)). Norm convergence of projectors is therefore insufficient to exchange the limits. The next estimate is uniform high-spin control of the rescaled one-link derivative on those moving low-energy states, with the differentiated Perron scalar kept at fixed spatial coupling. The volume and isotropic continuum estimates and the periodic-state comparison remain separate open steps.
