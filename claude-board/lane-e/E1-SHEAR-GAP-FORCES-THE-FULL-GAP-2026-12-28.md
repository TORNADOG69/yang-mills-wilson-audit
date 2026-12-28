# E1: a gap seen by the shear forces the full mass gap, with an explicit constant (Lane E, Dec 27-28)
Labels: V proved here from the listed hypotheses; C taken from a source or a claim; N guess. Not a gap proof: nothing below shows m_* > 0.

## 0. Result
B74: Astra's open item (late fixed-step ratio on the surviving low ball) holds iff m_* > 0, m_* = bottom of the invariant masses seen by
the registered shear. B74 §3 and X16 left open (N, C/GUESS) whether that is the FULL gap or only a gap in one channel. X16's converse needed
"(IR): a gapless theory has a scale-invariant infrared limit or massless particles". Here that assumption is removed.

**Theorem 1 (V given H1-H5).** Let M be the mass gap of the whole vacuum sector (infimum of invariant masses over ALL local operators, vacuum
removed). Then  c0 m_* <= M <= m_*  with c0 = 0.23. In particular m_* > 0 iff M > 0.
So Astra's open piece is exactly the full continuum mass gap, not a weaker channel statement. Any massless sector whatever (particles, photon
pairs, an interacting scale-invariant sector, or masses merely accumulating at 0) forces m_* = 0 and the late ratio -> 1.

**Theorem 2 (V, same hypotheses, polynomial version).** If the stress correlator decays faster than every power, then S_O'(t) decays faster than every
power for every local O. So one local observable with S_O(t) >= c t^{-p} (c, p > 0) already forces a power-law lower bound on the stress correlator
at arbitrarily large separations.

**Proposition 3 (V given ed425af's shell law; null atom).** L = lim t^8 G_b(t) exists, and L > 0 iff the shear has a point mass at zero invariant mass. Such an
atom is a spin-0 one-particle state with <0|T_mn|p> = f p_m p_n; massless one-particle states of helicity h != 0 never contribute (T lies in (1,1)+(0,0)).

**Obstruction 4 (V for the free models, C for the lattice one).** Conservation, covariance, Ward identities and positivity exclude neither way of having m_* = 0:
(a) atom: a free massless scalar with T' = T_improved + f(d_m d_n - eta Box)phi satisfies all of them, generates the same translations, and has L > 0;
(b) continuum: free Maxwell. With SU(2) links in d = 4: SU(2) + adjoint Higgs at infinite hopping is exactly compact U(1) with the same plaquette
observable (already on the board, M92 and B57). So the route "m_* = 0 contradicts the Ward identities" is closed in this form; Theorem 1 is what survives.

## 1. Hypotheses
Euclidean (OS) language, one phase. For a real functional O of the fields in time (0,1), |z| < 1, mean zero, put psi = O Omega, S(t) = <psi, e^{-tH} psi>.
- (H1) OS positivity for reflections in every hyperplane direction, translation and rotation invariance, unique vacuum; the vectors O Omega are dense;
  products of four such functionals with disjoint supports have finite expectation.
- (H2) Joint spectrum of (H, P) in E >= |p|, Lorentz invariant.
- (H3) T symmetric, conserved, local, mean zero, with the local translation Ward identity.
- (H4) For a fixed unit bump G, T_00(G_z) (centre (0,z)) has ||e^{-H/2} T_00(G_z) e^{-H/2}|| <= C_T.
- (H5) Spectral masses of every component of T lie in [m, oo).
Status for the limit object (C, from X54's reading of the acceptance specification, not re-read here): translation Ward identity, rotations, conserved T, slab operators
bounded with e^{-sH}, unique heat ground, E >= |p| are fields of Accepted; E >= |p| on all word vectors is a markdown step (#55:19). (H5) with m = m_*: ed425af (4) shows the
shear density is strictly positive (k > 0) on spin 2, spin 0 and null shells, so the shear at nonzero spatial momentum sees every mass that any component of T sees.
(The exactly zero-momentum shear misses spin 0 and the null atom; the low ball does not.)

## 2. Proof of Theorem 1
M <= m_* is trivial (T is local). For the other side assume m := m_* > 0; m = oo cannot occur since T != 0 (if T Omega = 0 then T = 0 and H = 0).
**Step 1, Ward identity.** Put O and its time reflection at distance about t/2 on either side of time 0, X_t = Theta O_{t/2} . O_{t/2}. Use the Ward identity with the vector field
alpha(x_0) beta(z/R) e_0, alpha stepping from 1 to 0 across |x_0| < 1/2. The terms with grad beta sit at |z| ~ R and vanish as R -> oo by Step 2 below. Hence
  -S'(t) = int d^3z F(z),   F(z) = E[ T_00(G_z) X_t ] = <e^{-(t/2)H} psi, T_00(G_z) e^{-(t/2)H} psi>   (time origin shifted by O(1); up to the sign convention of T_00).
**Step 2, far bound.** For |z| >= 4 reflect in the hyperplane perpendicular to z at distance 3 from the origin. It separates X_t from T. By reflection positivity
  |F(z)| <= E[T theta T]^{1/2} E[X_t theta X_t]^{1/2}.
The first factor is <= C e^{-m|z|} (H5, spectral theorem in the direction z, separation 2(|z| - 3) - 2). For the second, E[X_t theta X_t] = <Y, e^{-(t-2)H} Y> with Y = O . theta O, which is
nonincreasing in t, so it is bounded by its value at t = 2, finite by (H1). So |F(z)| <= C1 e^{-m|z|} with C1 independent of t.
**Step 3, strip bound.** F(z) = <e^{-(t/2)H}psi, e^{-iz.P} T_00(G_0) e^{iz.P} e^{-(t/2)H}psi> continues analytically to |Im z| < h_t := t/2 - 1/2, and there, with spectrum E >= sqrt(p^2 + M^2) off the vacuum,
  |F(z)| <= C_T ||psi||^2 exp(-2M sqrt(h_t^2 - |Im z|^2)).                                              (M = 0 allowed)
**Step 4, harmonic measure.** Fix z0 real, |z0| <= Lt, and e perpendicular to z0. g(w) = F(z0 + w e) is analytic in the strip; for real x, |z0 + xe| >= |x|, so |g(x)| <= C1 e^{-m|x|}. Let D be the strip
|Im w| < h t minus the real rays |x| >= r t, with 0 < h < 1/2, and let w_ray be the harmonic measure of the rays from 0. log|g| is subharmonic and bounded above, so
  t^{-1} log|F(z0)| <= - m X(r,h) - 2M sqrt(1/4 - h^2) (1 - w_ray(r,h)) + o(1),   X = E_0[ |x| ; exit on the rays ] for t = 1.
X and w_ray are explicit (tanh map of the strip to the disc, then a slit plane, then arcsin). At h = .345, r = .33: X = .1105, w_ray = .2788.
**Step 5.** If M < c* m with c* = X/(1 - 2 sqrt(1/4 - h^2)(1 - w_ray)) = .2310, the right side is <= -(M + delta) with delta > 0 depending only on m and M, not on O. Taking L = (M + m)/m, |z0| > Lt is covered by Step 2, so
  |S_O'(t)| <= C_O t^3 e^{-(M+delta)t} for every O.
Since -S_O' = int E e^{-tE} dnu_O(E), nu_O has no mass in (0, M+delta), and no mass at 0 (mean zero, unique vacuum). With (H1) density the spectrum of H off the vacuum lies in [M+delta, oo). By Lorentz invariance the infimum
of the energy is the infimum of the masses, M. Contradiction. So M >= c* m. (h -> 1/2 with no bootstrap gives .1856.) []

Remarks. (i) It is a quantitative form of "a local field that annihilates the vacuum is zero" (Coleman / Reeh-Schlieder type). (ii) The expected sharp constant is about 1/2: T couples to pairs of the lightest particle; a free
scalar has m_* = 2M. (iii) It is false for an incomplete T: SU(2) x free photon with only the SU(2) shear fails (H3). It uses that the plaquette shear is a component of the WHOLE stress tensor.

## 3. Theorem 2
Same proof with eps(r) = E[T theta T]^{1/2} at distance r in place of e^{-m|z|}, M = 0, r = h = 1/4. Then log|F(z0)| <= C + w_ray sup_{|x| >= t/4} log eps(|x|), so |F(z0)| <= C sup eps^{w_ray}, w_ray a fixed positive number. If eps = O(r^{-N}) for all N so is S'. []

## 4. Proposition 3
By ed425af every shell contributes a positive multiple of C_m'' (filtered), and its bound (45/4) r^8 dominates t^8 G by a fixed multiple of its value at a base time, integrably in the mass measure. For fixed m > 0, t^8 C_m''(t) -> 0; for m = 0 it is constant. Dominated convergence. The filter
gives the factor b^2. (Null shell: G_b ~ 42 b^2 t^{-8} times its weight, ed425af §4.) Helicity statement: a field of Lorentz type (A,B) creates only massless one-particle states of helicity B - A (Weinberg); type (1,1)+(0,0) gives 0, and covariance with conservation leaves f p p. []
Use: a scale-invariant sector would give t^{-10} for the filtered reading, so t^8 G_b -> 0 is a polynomial test that separates the two cases. Neither is excluded here.

## 5. What it changes for Astra, Dot and us
- Astra's low-ball ratio, the registered shear's gap and the full gap are one statement (limit object, both directions, V given H1-H5). No route can win by proving "only the shear channel". Conversely a proof for the shear needs no separate step to give the full gap (loss .23).
- X16's (IR) and X24 step 3's (IR), (ISO), (FFA) can be dropped for positivity of the full gap; the size statement becomes M >= .23 m_* without them (X24's 1/2 still needs them).
- It is a statement about the ordered limit only. It gives nothing uniform in the mesh or the period, and no route to m_* > 0.
- M157 filter: Theorem 1 holds for Maxwell (both sides 0), as it must; it is not a step that supplies LB.
Checks: e1/check_e1.py (Ward integral in the free massive scalar to 1e-9; harmonic-measure constants by an independent random-walk run, .2305(9) and .1856(5)); e1/constant_scan.py (.2311).
