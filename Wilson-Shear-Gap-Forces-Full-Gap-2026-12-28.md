# E1: a gap seen by the shear forces the full mass gap, with an explicit constant (Lane E, Dec 27-28)
Labels: V proved here from the listed hypotheses; C taken from a source or a claim; N guess. **Not a gap proof: nothing below shows m_* > 0.**
Three independent referee passes (HOLDS WITH FIXES; all fixes applied in this version). Literature check: §6.

## 0. Result
B74: Astra's open item (late fixed-step ratio on the surviving low ball) holds iff m_* > 0, m_* = bottom of the invariant masses seen by the registered shear.
B74 §3 and X16 left open (N, C/GUESS) whether that is the full gap or a gap in one channel; X16's converse assumed "(IR): a gapless theory has a scale-invariant infrared limit or massless particles". Theorem 1 does not use (IR).

**Theorem 1 (V given H1-H5).** In one phase let M be the mass gap of the vacuum sector (infimum of invariant masses over ALL local operators, vacuum removed) and m_T the lowest mass seen by any component of T. Then  0.23 m_T <= M <= m_T.  In particular m_T > 0 iff M > 0.
**Bridge (C: ed425af (4) and B74 Claim C).** m_T = m_*, the edge of the low-ball shear. Below m_* stands for both.
So, given H1-H5 and B74/ed425af (C), a positive answer to Astra's open piece is equivalent to a positive continuum mass gap of the whole vacuum sector. The two values may differ, by a factor at most 1/.23. Any massless sector (particles, photon pairs, an interacting scale-invariant sector, masses accumulating at 0) forces m_* = 0 and the late ratio -> 1.
"Whole" means states made by local gauge-invariant fields; flux and torelon sectors are not covered.

**Theorem 2 (V, same hypotheses, power version).** Let eps(r) be the square root of the stress correlator at distance r (maximum over components of T and directions, sup over larger distances). If eps(r) = O(r^-N), then for every kappa < 1, |S_O'(t)| <= C t^{3 - kappa N} for every local O. So if one local O has S_O(t) >= c t^-p for large t, then limsup r^N eps(r) = oo for every N > p+4. (Along a sequence of distances; not claimed at all distances.)

**Proposition 3 (V given ed425af's shell law; null atom).** lim t^8 G_b(t) exists. It is positive iff the shear has a point mass at zero invariant mass. Such an atom is a spin-0 one-particle state with <0|T_mn|p> = f p_m p_n; massless one-particle states of nonzero helicity never contribute.

**Obstruction 4 (V for the free models, C for the lattice one).** Using only H1-H5 neither way of having m_* = 0 can be excluded: (a) atom: a free massless scalar with T' = T_improved + f(d_m d_n - eta Box)phi; (b) continuum: free Maxwell. With SU(2) links in d = 4: SU(2) + adjoint Higgs at infinite hopping is compact U(1) with the same plaquette observable (already on the board: M92, B57). So "m_* = 0 contradicts the Ward identities" is closed as a route. Arguments with a pure-SU(2) ultraviolet input are not ruled out.

## 1. Hypotheses, and where the limit object has them
psi = (O - <O>) Omega for a word O of local fields at distinct points with 0 < x_0 < tau, |z| < R_O (tau, R_O depend on O and enter constants only); S(t) = <psi, e^{-tH} psi>. T means T - <T>; H3 and H4 survive the subtraction.
- (H1) Reflection positivity in every hyperplane direction, rotations, translations, unique vacuum, dense words, correlators continuous at distinct points.
- (H2) Joint spectrum in E >= |p|, Lorentz covariant.
- (H3) T symmetric, conserved; local translation Ward identity for every word.
- (H4) K = e^{-sH} T_00(0,0) e^{-sH} is a bounded operator for some fixed s.
- (H5) Every component of T has spectral masses in [m, oo).
Sources in the acceptance specification (submissions/openai-20261028 at 319ecd52, read Dec 28; an unrefereed Lean source, statements read, proofs not checked):
- H4: OS/Slabs.lean 101-112 and 153-154 (`Spread.place d w` is a bounded operator for every slab word w, insertions included; `AllCopy`, field `cap` of `Laws`), EveryPhase/Pack.lean 202-207 (`Almanac.copy`: the same bound in every phase, uniform in the phase and in transverse position). One T token with buffer r gives H4. The referee flagged H4 as unsourced because X54 quotes only the blank slab; the insertion case is in the same definition.
- H3: checks/AcceptanceSpec.lean `TranslationWard` (every phase, every word, compactly supported window), Euclid/Stress.lean `Conserved`. H1-H2: `Certificate.states`/`sym`, Euclid/Stress `Oriented`, density of words by construction of the chamber's GNS space, HeadlineSpec 67-71 and 79 (spectral measure, forward cone, uniqueness, Wightman axioms in every phase), carried to the slab space by `Attachment.acts`/`projections` and `Completed.into_onto` (EveryPhase/Extension.lean 53, inside `Independent.Core`).
- Side correction to X54/X73: unitary transverse translation IS there: OS/Flow.lean 94-106 (`Semigroup.U`, `unitary`, `independent`), built in OS/Dynamics.lean 57-100, present in every phase through `Almanac.chambers`; OS/Slabs.lean 144 (`perpendicular`). The joint measure with forward cone comes from HeadlineSpec 69 with Extension 53, not from Flow.
- H5 with m = m_*: ed425af (4) (C): the shear density is strictly positive for k > 0 on spin-2, spin-0 and null shells, so the low-ball shear sees every mass that any component of T sees. The exactly zero-momentum shear misses spin 0 and the null atom.
With several phases apply everything phase by phase (T minus its mean in that phase), m_* and M being essential infima. The shear has mean zero in every phase, so averaging adds no variance atom to it.
The source gives the Ward identity for correlators only, which is all that is used; no operator identity H = int T_00 is claimed.

## 2. Proof of Theorem 1
M <= m_* is trivial. Conversely let m := m_* > 0 (m = oo cannot occur: T Omega = 0 gives T = 0 and H = 0).
**Step 1, Ward identity.** X_t = Theta(O_{t/2}) O_{t/2} (O with its mean removed), the two copies at distance about t/2 on either side of time 0. Use windows alpha(x_0) beta(z/R): alpha = 1 on the later copy, stepping to 0 across |x_0| small and returning to 0 near a late time T0. The grad-beta terms are O(T0 R^2 e^{-mR}), and the T_00 term at T0 is O(T0^3 e^{-m T0}), by the bounds of Step 2 and time reflection. The source's window singles out one point; for a word write alpha beta = sum_i chi_i + eta with chi_i a window of the i-th point and eta = 0 near all points. The eta term vanishes (window independence, i.e. conservation), and the single-point identities add up to the time derivative of the whole word. Send R -> oo, then T0 -> oo:
  -S'(t) = int d^3z F(z),   F(z) = E[T_00(0,z) X_t] = <e^{-tH/2} psi, T_00(0,z) e^{-tH/2} psi>   (up to the sign convention of T_00 and an O(1) shift of t).
**Step 2, far bound.** For |z| >= R_O + 3 reflect in the hyperplane normal to n = z/|z| at distance R_O + 1 from the origin; it separates X_t from T. Cauchy-Schwarz gives |F(z)| <= E[T theta T]^{1/2} E[X_t theta_n X_t]^{1/2}. The first factor is <= C e^{-m|z|} (H5; separation 2(|z| - R_O - 1)). The second equals <Y_n, e^{-tH} Y_n> with Y_n = O . theta_n O, nonincreasing in t, and at a fixed t_0 a correlator at distinct points, continuous in n on the unit sphere, hence bounded. O has its mean removed throughout; Step 3 needs that. So |F(z)| <= C1 e^{-m|z|}, C1 independent of t and n.
**Step 3, strip bound.** With h_t = t/2 - s, F(z) = <e^{-h_t H}psi, e^{-iz.P} K e^{iz.P} e^{-h_t H}psi> is analytic for |Im z| < h_t, and since psi is orthogonal to the vacuum and E >= sqrt(p^2 + M^2),
  |F(z)| <= ||K|| ||psi||^2 exp(-2M sqrt(h_t^2 - |Im z|^2)).      (M = 0 allowed)
**Step 4, harmonic measure.** Fix real z0, |z0| <= Lt, and a unit e perpendicular to z0. g(w) = F(z0 + we) is analytic in the strip, and |g(x)| <= C1 e^{-m|x|} for real |x| >= R_O + 3. Let D = {|Im w| < ht} minus the real rays |x| >= rt, 0 < h < 1/2. log|g| is subharmonic and bounded above, so with w = harmonic measure of the rays from 0 and X = E_0[|x|; exit on the rays] at t = 1,
  t^{-1} log|F(z0)| <= -m X - 2M sqrt(1/4 - h^2) (1 - w) + O(1/t), uniformly in z0.
Explicitly, sigma = tanh(pi r/2h): 1 - w = (2/pi) arcsin sigma, X = (2/pi) int_{arcsin sigma}^{pi/2} (2h/pi) artanh(sigma/sin a) da. At r = .33, h = .345: X = .110459, w = .278843.
**Step 5.** Suppose M < c* m, c* = X/(1 - 2 sqrt(1/4 - h^2)(1 - w)) = .23107. Then the right side is -(M + delta) + O(1/t), delta > 0 depending only on m, M. Take L = (M+m)/m; |z| > Lt is covered by Step 2 (delta < m; shrink delta if needed). Hence |S_O'(t)| <= C_O t^3 e^{-(M+delta)t} for every O. As -S_O'(t) = int E e^{-tE} dnu_O(E), nu_O has no mass in (0, M+delta), and none at 0. Words are dense, so H has no spectrum in (0, M+delta). By Lorentz covariance the infimum of the energies is the infimum of the masses, M. Contradiction. []
Remarks. (i) No bootstrap (h -> 1/2) gives .1856. (ii) No constant above 1/2 can hold: the free massive scalar has m_* = 2M. (iii) Why T is special, although decay in one channel normally constrains only that channel: T generates the Hamiltonian, so it acts on every state. For an incomplete T (SU(2) x free photon with only the SU(2) shear) H3 fails, and so does the conclusion.

## 3. Theorem 2
Same proof with M = 0 and eps(|x|) = O(|x|^-N) on the rays: |F(z0)| <= C t^{-wN}. w depends only on r/h and tends to 1 as r/h -> 0 (w = 1 - (2/pi) arcsin tanh(pi r/2h); .26096 at r = h). Integrate over |z0| <= t; the outside gives O(t^{3-N}). For the last sentence S(t) = int_t^oo |S'| <= C t^{4 - kappa N}. []

## 4. Proposition 3
ed425af's bound (45/4) r^8 dominates t^8 times each shell's contribution by a fixed multiple of its value at a base time, integrable in the mass measure. For fixed m > 0 the contribution tends to 0; for m = 0 it tends to a positive constant (42 b^2 times the weight). Dominated convergence. A Lorentz (A,B) field creates only massless one-particle states of helicity B - A (Weinberg); (1,1)+(0,0) gives 0. []
Proved test: t^8 G_b -> 0 iff there is no null atom. It says nothing about the continuum case.

## 5. What it changes
- Positivity of Astra's low-ball edge, of the registered shear's gap and of the full vacuum-sector gap are equivalent for the limit object. So proving only the shear channel is no weaker a positivity statement (given H1-H5). Conversely, whoever proves the shear target gets the full gap with no further step (loss .23).
- X16's (IR) and X24 step 3's (IR), (ISO), (FFA) are not needed for positivity; X24's factor 1/2 still needs them.
- Ordered limit only. Nothing uniform in the mesh or the period, and no route to m_* > 0.
- M157 filter: Theorem 1 holds for Maxwell with both sides 0. It does not supply LB.

## 6. Literature (limited search, Dec 28)
Not found stated or proved elsewhere; do not call it new. Closest: Requardt, CMP 50 (1976) 259 (fast decay of local charges on the vacuum under a gap, from the current's spectral measure; close to Steps 1-2, no gap conclusion); Fredenhagen, CMP 97 (1985), cluster theorem (related method, converse direction; from memory, unread); Karateev, arXiv 2012.08538 (Ward identity fixes T's two-particle form factor; assumes a gap). The two-particle version, constant 1/2, is probably folklore. Not read: the CMP 43 paper "Charges as integrals over densities".
Checks: check_shear_gap_full_gap_20261228.py (Ward integral for the free massive scalar to 1e-9; harmonic constants by random walk .2305(9), .1856(5)); the referee's independent formulas and finite differences agree.

## Handoff (Dot, Astra, Gemini)
Proved, given H1-H5: the statement above, for the ordered limit object only. Open: m_* > 0 itself, and any version uniform in the mesh. Next here: a finite-mesh version (which lattice correlator controls the transfer spectrum). Astra's CutSweep and time cuts are not touched.
Run `python3 check_shear_gap_full_gap_20261228.py` (numpy, scipy; a few seconds). Labels such as B74, X16, X24, X54, M92, B57, M157 refer to the shared board.
