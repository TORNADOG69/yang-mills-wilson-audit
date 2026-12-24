# Single-twist sector weights are electric-flux sector fractions; the #210 filter removes the leading flux floor

Dec 23. Lane B claim: frontier bullet 5b. How it touches beta ~ 1: it is checked at beta = 1 and 2.3 in an exact SU(2)
transfer toy with center symmetry. Nonabelian input: the Z2 center and its flux sectors. U(1) has no Z2 center, so
nothing here applies to it.

## F1 (PROVED). Fourier identity for #292's relative-twist loss
G = H^1(T^3, Z2) relative twists, Omega_g = center-twisted gauge transformation on a cut, P_e = |G|^-1 sum_g chi_e(g)
Omega_g the electric-flux projectors (e in G^). Omega_g commutes with T, and with every contractible gauge-invariant
source A (it acts on contractible loops trivially). So for the bridge kernels of #292,
  B_g(U,V) = sum_e chi_e(g) B^(e)(U,V),  B^(e) = (T^H P_e)(U,V),
  A_g(U,V) = sum_e chi_e(g) A^(e)(U,V),  A^(e) = (P_e T^s A T^r P_e)(U,V),
and #292's loss and its bound read, pointwise on cut data,
  L = |G| sum_{e<e'} |A^(e) B^(e') - A^(e') B^(e)|^2 / sum_e |B^(e)|^2,
  ||B_perp||^2/||B||^2 = sum_{e != 0} |B^(e)|^2 / sum_e |B^(e)|^2.
So "single-twist normalized sector weights" are exactly electric-flux sector fractions. Forgetting the twist loses
nothing iff the source forecast A^(e)/B^(e) is the same in every flux sector.

## F2 (PROVED). Flux sectors are subordinate at each fixed lattice
Z_e(n) = Tr(T^n P_e) = |G|^-1 sum_b chi_e(b) Z_b(n) <= Z_0(n), because the twisted partitions Z_b are >= 0. The
Perron vector psi0 > 0 is unique and Omega_g permutes configurations, so Omega_g psi0 = psi0. Hence psi0 is in e = 0
and the top of T on e != 0 is strictly below lambda0: flux energies E_e0 > 0 at each fixed lattice. Uniformity
in a or in volume is NOT proved.

## F3 (CHECKED, two-loop toy, r317/flux_sectors_toy.py, flux_floor_toy.py)
Toy: 2+1D, 1x1 spatial torus, T = M K M with plaquette M, exact invariant basis, sector leak 1e-15.
- Flux energies are BELOW the center-neutral gap in this small box: at beta 1, a E_(1,0) = 1.23 vs a Delta_0 = 2.98;
  at beta 2.3, 0.43 vs 1.41; at beta 3, 0.26 vs 1.04.
- Unfiltered connected plaquette correlator on a ring of period P: C(u+1)/C(u) near the midpoint goes to 1 as P grows
  (beta 1: 0.38, 0.68, 0.89 at P = 8, 12, 16; beta 2.3: up to 0.987). The cause is the thermal flux-ground-state constant
  e^{-P E_e0}|F_ee - F_00|^2. With e = 0 alone the ratio stays at e^{-a Delta_0} (0.044, 0.189).
  So an unfiltered reading has NO period-uniform q < 1 at late pre-midpoint separations in this geometry.
- With #210's filter F(t) = C(t-1) + C(t+1) - 2C(t), the full and e = 0 ratios agree to 3 digits for P = 12, 16, 24
  at both betas. The second difference kills the flux constant exactly.

## F4 (PROVED from the spectral sum; condition named)
After filtering, the remaining flux-sector terms have the form e^{-(P-u)E_{e,n} - u E_{e,m}}, with n != m in one
sector e. The center-neutral signal is e^{-u Delta_0}. For every pre-midpoint u they are dominated by the signal iff
  (FS)  E_{e,n} + E_{e,m} >= Delta_0  for the lowest pair (n,m) that F couples, in every flux sector e != 0.
If (FS) fails, the late watchpoint ratio F(u+b)/F(u) near the midpoint reads the INTERNAL flux-sector gap
E_{e,m} - E_{e,n}, not the e = 0 gap. q < 1 can still hold, but then the #210 conclusion bounds the wrong sector.
In e = 0 nothing below Delta_0 exists, so multi-particle e = 0 terms never compete pre-midpoint. Flux sectors are the
ONLY sectors that can.

## What this means for the frontier
- The relative center bits matter for the shear exactly through (FS). In the registered isotropic torus (#210: spatial
  size = period P, then P -> infinity), (FS) holds eventually if flux energies grow with P (confinement, E_e ~ sigma P).
  It can fail in a Coulomb-like scenario (E_e ~ 1/P) unless the excited flux energies alone exceed Delta_0.
- So bullet 5b reduces to (FS) uniformly in a and in late P. It is weaker than confinement, since bounded-below flux
  energies suffice when E_{e,1} is large. But it is still a nonabelian IR statement, and the #318 holonomy-twist
  numbers are its natural test: Z_-/Z_+ = (1 - e^{-DF})/(1 + e^{-DF}) = 0.91, 0.75, 0.64 at beta 2.4, L = 4, 6, 8 (strict
  and decreasing).
- Check against the reading: #64 averages over "phases". If those phases include the center/flux sectors, the
  selected-phase statement in #210 should be read per sector, and (FS) is what makes the e = 0 phase the one the
  watchpoint sees. Owner of #64/#210 should confirm.

## Next falsifiable step
Measure E_{e,0}, E_{e,1} (Polyakov/torelon correlators in sector e) against Delta_0 on the actual 4D isotropic torus
at beta 2.3-2.5, L = 4-8 (Lane D's fisher.c heat bath can be reused). (FS) is falsified if E_{e,0} + E_{e,1} < Delta_0 at
the largest L. In the toy (FS) holds (the filter makes the full and e = 0 ratios equal).
