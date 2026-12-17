# Locality still permits a dominant thermal shear channel

17 December 2026. Follow-up to #196 and #198. Section 1 below is an exact bound for the interacting Wilson transfer. Sections 2–3 are an interacting but **non-Wilson** local control, not a counterexample to Yang–Mills. For finite-temperature constant contributions in a different lattice observable see [Umeda](https://arxiv.org/abs/hep-lat/0701005).

## 1. A direct temperature comparison for the Wilson T1 and T2 self-channels

On a fixed spatial lattice with mesh a, keep the signed slab X of #196 fixed, and use vacuum-normalized H. For a cubic and inversion type rho put M_rho=P_rho X P_rho and

    S_rho(D) = Tr( M_rho^* M_rho exp(-2D H) ).

This is the unnormalized baseline of that self-channel, accessible by the two character projections in #198 at u=0, v=D. D may be changed by extra time slices without changing the spatial volume, cutoff, or X. In particular this is not a comparison of different isotropic hypercubes or an assertion about their partition functions. In the squared matrix-element sum, a contribution with right energy E_s>=h loses at least the fraction (1-e^(-2 τ h)) when D is increased by τ. If B(D)=||X exp(-D H)||_HS^2 is the original all-channel baseline, then

    normalized weight of {(r,s) in rho×rho:
                          |E_r-E_s|<=ε and E_s>=h}
       <= [S_rho(D)-S_rho(D+τ)] / [(1-e^(-2τh)) B(D)].

This bound is exact and has no power of a in the prefactor. The covered region is not the entire dangerous window: near-equal transitions with both absolute energies small must be controlled separately. And to use the certificate in the cutoff-first route one still needs a cutoff-uniform *relative* bound on the difference of traces. Dividing independently normalized finite-temperature expectations without tracking the corresponding partition factors is not a valid way of measuring it.

## 2. A local interacting control with a cutoff-first elastic plateau

At each site of a periodic spatial cubic lattice of spacing a take a seven-dimensional Hilbert space A1 ⊕ T1 ⊕ T2, all inversion-even, with occupation n_x equal to 0 on A1 and 1 on the six triplet states. Use the bounded finite-range interactions

    H = sum_x n_x + J sum_{<x,y>} n_x n_y,   J>0.

The transfer exp(-aH) is positive, and the ground state (all sites in A1) is unique with an energy gap exactly 1 in physical units, independently of a and volume. The model has spatial translation and full cubic symmetry. Occupation interactions are nonzero; there is no flavor exchange.

Define the three local shear components as in #198: Q_ij interchanges the i and j basis states of T1 and is zero elsewhere, and B_ij interchanges the A1 state with the ij component of T2 and is zero elsewhere. O_ij=Q_ij+a^4 B_ij is local, uniformly bounded, and transforms as T2. Both the vacuum and thermal means vanish. Use the same separated, reflected compact nonnegative spacetime bump, normalizing the fine-mesh sum to one (this factor cancels). Let f_x be its marginal weight on spatial site x. The Q part commutes exactly with H, and the Q/B cross terms vanish because Q preserves occupation while B changes it. Thus the elastic reflected contribution is independent of separation and equals

    C_el = sum_x f_x^2 (1/3) P_{2L}(n_x=1).

Indeed at fixed occupation all six occupied flavors are equally weighted and independently distributed across sites; Q has trace zero and Q² has trace two. Cross-site terms therefore vanish even at J>0. Given the exterior the occupied-to-empty Gibbs odds are 6 exp[-2L(1+J k_x)], k_x the number of occupied neighbors (0<=k_x<=6). Thus at fixed L the occupied probability is bounded below by a strictly positive number independent of a. The bump is supported on O(a^-3) sites and its weights sum to one, so sum_x f_x²>=c a³. In particular C_el>=c_L a³.

The B part contributes at most a^8 to any separated reflected covariance, including the baseline. For unsmeared insertions use spectral Cauchy–Schwarz and the bound Tr[exp(-sH) B exp(-(2L-s)H) B]/Z<=||B||², which follows entrywise by weighted AM–GM and self-adjointness for 0<=s<=2L. The same bound for paired insertions at distinct sites follows by the same positive weighted matrix-element inner product; averaging with nonnegative mass-one weights preserves it. This shows the normalized ratio tends to 1 for every fixed separation in the cutoff-first, then growing-period order. Moreover the fraction of baseline weight in exactly equal-energy transitions tends to 1; this is the T1 local flavor channel, not an uncontrolled cancellation between terms.

## 3. Reverse order and limitation

At fixed lattice and as 2L tends to infinity the thermal elastic term vanishes. The B component only creates one occupied T2 site from the vacuum, all such states of energy exactly 1. The same time smear on both ends contributes only a separation-independent positive factor, hence in this order the normalized reflected ratio is exp(-2j). These orders demonstrably differ even with locality, a real interaction, cubic selection, a uniform positive transfer gap, physical smearing, and a non-tiny absolute bare baseline. The model has an extensive population of cutoff-scale local flavors at finite temperature; no Wilson-like bound on their density is assumed. This is the structural gap in the inference, not evidence that such a population exists in Wilson theory.

The remaining estimate is Wilson-specific: control the same-irrep trace difference in Section 1 relative to B(D), as well as the low-absolute-energy part not covered by it. Neither #198's symmetry selection nor a generic locality argument supplies both. The checker uses exact rational Gibbs weights for the occupation interaction.
