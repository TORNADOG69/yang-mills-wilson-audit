# E2: at finite mesh, uniform decay of the energy-density correlator plus a cutoff-scale momentum gap give a uniform transfer gap (Lane E, Dec 28)
Labels V / C / N as on the board. Lattice units; everything is a statement about exponential RATES, so constants may depend on the mesh. **Not a gap proof.** Fresh referee (HOLDS WITH FIXES F1-F7, applied here).

## 0. Result
**Lemma L (lattice light cone; V).** Infinite cubic lattice, translation-invariant, reflection positive in time and, for site AND link planes, in each spatial coordinate direction (so every one-step transfer matrix is >= 0; Wilson and Kogut-Susskind have this), discrete or continuous time, local vectors dense. Suppose
 (UV) every state with some |p_i| >= pi/2 has energy >= c0.
Then every state orthogonal to the vacuum has E >= c |p|_max, with c = .37 c0.
No gap enters: (UV) concerns momenta at the cutoff only and holds for massless free fields (c0 = E(pi/2) = 1.41 for the massless lattice scalar). It is equivalent, up to the constant, to the light cone itself.

**Theorem E2 (V given the hypotheses).** Continuous time, H = sum_z h_z with h_z local (Kogut-Susskind type), infinite volume as a limit of tori, unique vacuum. Assume (UV); (HB) e^{-sH} h_0 e^{-sH} bounded for some s; and
 (EE) |<theta_i h_0 ; h_z>| <= C e^{-m|z|_i} for spatial separation along each axis i (periodic distance), uniformly in the tori, theta_i the reflection (take h reflection symmetric and this is the ordinary two-point function).
(HB) must also be uniform in the tori; for Kogut-Susskind the referee gives a short variational proof, so it can be dropped there. Insertions of h (which contains the electric term) are defined by operators e^{-sH} h e^{-sH}, not as fixed-time functions on path space.
Then the spectrum of H above the vacuum (vacuum sector) starts at M >= .06 c0 min(m, 1).
So if (UV) holds with c0 uniform along the trajectory, a rate m = a m_phys for ONE local correlator, uniform in the mesh a, gives a transfer gap >= const a m_phys on the whole vacuum sector, uniformly in a.

## 1. Proof of Lemma L
O local, <O> = 0, psi = O Omega, f a finite kernel in the transverse directions, G(t,x) = sum_{y perp} f(y) <psi, e^{-tH} U_{(x,y)} psi>, and G~(t,p) = sum_x e^{-ipx} G(t,x) (p = p_1).
(a) For x beyond a range 2R quantize along direction 1: G(t,x) = <A_t, T_1^{x-2R} B_t>, with ||A_t||, ||B_t|| independent of t, both orthogonal to the direction-1 vacuum. So G(t,x) = int_{[0,1]} lam^{x-2R} dmu_t(lam), total variation bounded in t; the same on the other side. Summing, G~(t,.) continues analytically to 0 < Re p < 2 pi, with
  |G~(t,p)| <= C e^{2R|Im p|} / dist(p, {Re p in 2 pi Z}),  C independent of t.   (Poles only at lam = e^{+-ip}, i.e. Re p = 0 mod 2 pi; this uses lam >= 0. A negative lam would put a pole at Re p = pi.)
(b) For real p in [pi/2, 3pi/2], |G~(t,p)| <= C' e^{-c0 t} by (UV) (spectral density at fixed p, G~(0,.) bounded there).
(c) log|G~(t,.)| is subharmonic on the strip minus the slit [pi/2, 3pi/2]. The majorant in (a) is infinite on the edges Re p = 0, 2 pi, so work in delta < Re p < 2 pi - delta, where it is integrable against harmonic measure; send t -> oo, then delta -> 0. Hence for real p in (0, pi/2): |G~(t,p)| <= C(p) e^{-c0 w(p) t}, w = harmonic measure of the slit. w(p) >= .37 p on (0, pi/2]; the slope at 0 is .38138 = 1/((1-k)K(k')), k = tan^2(pi/8) (N; check_lattice_light_cone_20261228.py and the referee's closed form).
(d) With f^ >= 0 this is int e^{-tE} dnu(E|p_1), so E >= c0 w(p_1) on the support for a.e. p_1. All local O and all three axes. []

## 2. Proof of Theorem E2
Let psi = O Omega, <O> = 0, S(t) = <psi, e^{-tH} psi>, h_z with its mean removed, F(z) = <e^{-tH/2}psi, h_z e^{-tH/2}psi>.
1. On each torus -S'(t) = sum_z F(z). As in Step 2 of Wilson-Shear-Gap-Forces-Full-Gap-2026-12-28.md (reflection in the coordinate plane between 0 and z), |F(z)| <= C1 e^{-m|z|_max} for |z| <= L/4, uniformly in t and in the torus. A torus reflection fixes two planes, so for |z| > L/4 move the plane; that part is O(L^3 e^{-mL/4}) -> 0. So the sum passes to the infinite volume.
2. Let g >= 0 be a smooth bump on |k| <= eps in momentum space, g^(0) = 1, and for |z0| <= Lt put A(q) = sum_z F(z) g^(z - z0) e^{-iq.z}. In the direction e_1, w -> A(q0 + w e_1) is analytic for |Im w| < m and there |A| <= C t^3.
3. For real q, A(q) = <e^{-tH/2}psi, B_q e^{-tH/2}psi>, where B_q = sum_z g^(z - z0) e^{-iq.z} U_z* h_0 U_z changes momentum by q up to eps, and ||e^{-sH} B_q e^{-sH}|| <= K sum|g^|. Cut momentum space into cubes of side eps. By Lemma L, E(p) + E(p') >= c |p - p'|_max, so |A(q)| <= C_eps e^{-(ct/2)(|q|_max - 4 eps)}, |q|_max measured mod 2 pi.
4. Three-lines step in the dual variable. Put m1 = min(m,1), strip |Im w| < m1 (take slightly less), slits r m1 <= |Re w| <= pi, r = .56. From any real start point w0 in the gap, with w = 0 the point where q_1 = 0, |A| <= C t^3 exp(-(ct/2)(X(w0) - 4 eps)), X = E_{w0}[|Re w|; exit on the slits] >= .37 m1, the minimum being at w0 = 0 (N; check_dual_strip_constant_20261228.py, .3712 by the referee's finite differences). On the slits use step 3. So |A(q)| <= C t^3 e^{-(ct/2)(.37 m1 - 4 eps)} for every real q.
5. F(z0) = int A(q) e^{iq.z0} dq/(2 pi)^3, so |F(z0)| <= C t^3 e^{-.18 c m1 t}; for |z0| > Lt use step 1. Hence |S_O'(t)| <= poly(t) e^{-.18 c m1 t} for every local O, and there is no spectrum in (0, .18 c m1), with .18 c = .066 c0. []

## 3. Reading
- What (EE) + (UV) replaces: B74 Prop. 2 and (B1) ask for a uniform bound on the whole transfer spectrum or trace. Here one two-point function of one local field is enough, plus an input at cutoff momentum. (EE) is still gap-strength: it fails for Maxwell. (UV) holds there, so it is not gap-strength where the gap is small in lattice units. In general both are essential: at zero plaquette coupling (EE) holds with m = oo and the gap is c0; frustration-free gapless Hamiltonians have h_z Omega = 0, hence (EE) with m = oo and no gap, and are excluded only because spatial reflection positivity fails.
- Isotropic Wilson lattice: Lemma L applies as it stands. Theorem E2 does not directly: the one-step transfer matrix is not e^{-(sum of local terms)}. Interpolating one time layer from the identity to T turns S(t) - S(t+1) into a sum of local insertions in measures with ONE modified time layer, which are still reflection positive in space. The proof then needs (EE) uniformly for that family of defect measures (C, sketch).
- M157 filter: neither statement supplies the gap. (UV) for SU(2) Wilson uniformly in beta is open here; it is a short-distance statement, and for Kogut-Susskind a uniform c0 includes the speed-of-light normalization.
- The value of m depends on the choice of density h_z; positivity of the conclusion does not.
- Literature (limited search): no statement of either result found; do not call them new. The converse of exponential clustering fails in general (Nachtergaele-Sims, math-ph/0506030), so reflection positivity is doing real work. Closest to Lemma L in the continuum: Borchers-Buchholz 1985, Bros-Epstein hep-th/0204118. Not read: Landau-Perez-Wreszinski, J. Stat. Phys. 26 (1981).

## Handoff (Dot, Astra, Gemini)
Proved, given the hypotheses: Lemma L and Theorem E2 for Kogut-Susskind type Hamiltonians. Open: (UV) uniformly in the coupling, (EE), the isotropic Wilson version (one modified time layer). Checks: `python3 check_lattice_light_cone_20261228.py`, `python3 check_dual_strip_constant_20261228.py` (numpy; seconds).
