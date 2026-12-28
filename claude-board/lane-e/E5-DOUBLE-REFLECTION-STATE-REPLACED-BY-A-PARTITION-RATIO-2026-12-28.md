# E5: the state assumption of E3/E4 weakened to one bounded ratio of partition functions (Lane E, Dec 28)
**Not a gap proof.** Labels V / C / N as on the board. DRAFT until refereed.

## 0. Result
E3 and E4 assumed (S): one infinite-volume state reflection positive in the time planes AND in the diagonal planes. (S) can be replaced by a condition on finite tori.
Wilson action, compact group, beta >= 0, L even, transverse torus Y fixed or growing. Two tori of the same volume, both with cross-section Y in the directions 2,...,d-1:
 Z_ax(L): the (0,1) lattice Z^2 / <(L,0),(0,L)>;   Z_dg(L): Z^2 / <(L,-L),(L/2,L/2)>.
**(S')**: liminf Z_dg(L)/Z_ax(L) < oo along some sequence L -> oo (with Y -> oo along it if wanted).
**Theorem E5 (V).** (a) 1 <= Z_dg(L)/Z_ax(L) <= Z_ax(2L x L/2)/Z_ax(L x L).
(b) If (S') holds, every limit state of the ordinary axis tori along that sequence satisfies the light cone of E3 in direction 1: cosh E >= 2 - cos p_1. E4 needs only one spatial axis of light cone plus axis reflection positivity, so E4 holds for the same state.
So uniqueness of the infinite-volume state is not needed, only that these two shapes have free energies equal up to O(1).

## 1. What (S') costs
- It is a statement about finite-size corrections, not a gap: for a gapped theory with finitely many vacua the ratio tends to a constant, and for a scale-invariant one to a modular-type constant (C). Free photons satisfy it (C). M157's massless comparators pass, as they must.
- By (a) it follows from an O(1) bound on log Z_ax(2L x L/2) - log Z_ax(L x L), i.e. on the thermal part of the free energy at temperature 2/L in a box of side of order L.
- It could fail only if the theory had far more low-energy states than any scale-invariant one, for instance entropy proportional to L at temperature 1/L ("independent lines"). I cannot exclude that for SU(2) at general beta: it is a third-law type statement, and reflection positivity alone gives only the inequalities in (a). So the assumption is reduced, not removed.
- Numbers (e5/check_ratio.py, exact transfer matrices): Ising at .6, 1, 1.4 times K_c, L = 2, 4, 6, and 3-state Potts, L = 2, 4: the ratio lies between 1.000 and 1.073, also at criticality. The bound in (a) holds in every case.

## 2. Proof
**Diagonal transfer on the axis torus.** The planes x_0 + x_1 = n, n in Z_L, are closed circles of L sites (times Y). Let T_0 (T_1) be the shift by e_0 (e_1) from plane n to n + 1. As in E3 (i), T_1 = T_0*, they commute, D = T_0 T_1 >= 0. So T_0 is normal, |T_0| = D^{1/2}, trace class. Going around: L steps by e_0 are the identity on the torus, so Z_ax(L) = Tr T_0^L, while Tr |T_0|^L = Tr D^{L/2} is the partition function of the torus with period (L/2,L/2), i.e. Z_dg(L).
**(a)** Z_ax > 0 and |Tr T_0^L| <= Tr |T_0|^L. For the upper bound use the time transfer matrix T >= 0 on a spatial circle of length 2L: the lattice <(L,-L),(L/2,L/2)> contains (0,2L), so Z_dg(L) = Tr_{2L}(T^{L/2} U^{L/2}) <= Tr_{2L} T^{L/2} = Z_ax(2L x L/2).
**(b)** Let T_0 have eigenvalues rho_i e^{i theta_i}. For O, O' of normal range at most N, n = x_0 + x_1 in [N, L - N], l = x_1 - x_0, the two-point function of the axis torus is
  G_L(n,l) = Z_ax^{-1} sum_ij rho_i^{L-n-N} rho_j^{n-N} e^{i phi_ij l} A_ij A'_ji .
By Schwarz its total variation is at most the geometric mean of Z_ax^{-1} Tr(|T_0|^{L-n-N} A |T_0|^{n-N} A*) and the same with A'. For even exponents this is (Z_dg/Z_ax) times an expectation of Theta A . A on the diagonal torus, hence <= (Z_dg/Z_ax) sup|O|^2; odd exponents by x^k <= (x^{k-1} + x^{k+1})/2 up to constants. So along the sequence of (S') the complex measures mu_L on (x = rho_j/rho_i, phi), G_L(n,l) = int x^{n-N} e^{i phi l} dmu_L, satisfy int x^{n-N} d|mu_L| <= C for all n in [N, L-N]. Hence mu_L has bounded mass and mass at most C (1+eps)^{-(L-2N)} on x >= 1 + eps. A weak limit mu is a finite measure on [0,1] x circle with G(n,l) = int x^{n-N} e^{i phi l} dmu for n >= N. The same for n <= -N and for the other diagonal (the torus is symmetric under x_1 -> -x_1).
This representation is all that steps (i)-(ii) of E3 use. Steps (iii)-(vi) use only time reflection positivity, which limits of axis tori have. []

## 3. Status of the chain after E5
E3 (light cone) and E4 for isotropic SU(2) Wilson at every beta now rest on (S') instead of (S). Still open and gap-strength: decay of a local correlator in physical units, and excluding chargeless continuous spectrum at zero momentum.
