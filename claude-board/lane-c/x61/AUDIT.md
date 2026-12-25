# X61 audit: arXiv 2612.00849 (Misumi)

Read on arxiv.org (abs page and HTML v1) through the fetch tool. Direct curl to arxiv.org was refused by the proxy. The fetch tool gives paraphrases and short quotes, so equation numbers below are the paper's, but the wording is condensed.
Labels: V = read in the paper, C = my inference, N = not in the paper, GUESS.

**Identity (V).** arXiv 2612.00849, v1 only, submitted 2026-12-02. Title: "Glueball bound state and mass gap at weak coupling in SU(2) lattice gauge theory on R^2 x T^2 with 't Hooft flux". Author: Tatsuhiro Misumi. Categories: hep-lat, hep-th, math-ph.

## 1. What is proved
- V: The setting is a lattice. It is a 4D hypercubic Wilson action (Eq. 2). Direction 1 is Euclidean time and direction 2 is noncompact space, so the base is Z^2, reached as a limit of open rectangles. Directions 3 and 4 are compact, with a fixed number N >= 2 of sites each. The twist is b_34 = -1 on one plaquette (y = (N-1,N-1)) of each compact 34-torus.
- V: The quantifiers are "For every integer N >= 2 and sufficiently small bare coupling". There is no explicit constant and no stated N-scaling of the threshold. One quote: "No estimate uniform as N -> infinity is claimed."
- V: Thm 1 gives a reflection-positive, translation-invariant vacuum. Clustering is uniform in base volume, with rate mu_*. The Wilson-loop area law is |<Tr U(C)/2>| <= [tanh(beta N^2)]^{A(C)} (Eq. 40).
- V: Thm 2 says the full gap and the center-neutral gap are positive, with a m_gap -> omega_0 and a m_n -> 2 omega_0 as g0 -> 0. Here omega_0 = 2 arcsinh[sin(pi/(2N))] is in lattice units, so N omega_0 -> pi in units of 1/L. The gap is the bottom of spec(H) on the vacuum's orthogonal complement, with H = -a^{-1} log T.
- V: Thm 3 says the lightest states are torelons, which are electric-flux charged poles with a m = omega_0 + O(g0^2).
- V: Thm 4 says the glueball is a simple pole at zero momentum, m_gl = 2 m_ch - (g0^4/L) f(d) + O(g0^5/L) (Eq. 17), with f > 0 from Eq. 15. So it is a two-torelon bound state strictly below the 2-torelon threshold. The closed form of f(+inf) (Eq. 18) uses Delta_N^(1) > 0, which is checked only numerically for N = 2,3,4,6,8,12,16. Positivity for all N is conjectured (Eq. 20). The paper says this is not an assumption of Thms 1-5.
- V: Thm 5 says m_n = m_gl.
- V: The paper itself says that g0 -> 0 at fixed N "is not the continuum limit at fixed physical L, which requires N -> infinity". It also says the continuum 4D gap "remains an open problem".
- C: The method is a small-field cluster expansion around a unique classical vacuum on what is effectively a 2D base. It is fixed-N and asymptotically large-beta.

## 2. Is the twist essential?
- V: The twist "removes all compact adjoint zero modes", shifts the compact momenta by pi/N, and makes "the classical vacuum unique up to gauge". The paper also states that "the free gap is kinematic". The untwisted case is not analyzed (N).
- C: The twist is essential. Without it, the free gap at g0 -> 0 is 0, because the zero modes and the flat-connection (toron) moduli survive. Lemma 4's covariance decay needs omega_0 > 0.
- C: U(1) would not get a gap from this method. U(1)'s adjoint is neutral, so a background b_p cannot shift the photon's momenta, and its zero modes stay. The mechanism is nonabelian (adjoint charge under the center twist). The paper only says it "differs from Abelian Coulomb phases".

## 3. Seed relevance (nu = Tr e^{-nH} - 1 on periodic T^3_{2n}, time n)
- C: No overlap. The paper differs from the seed in four ways:
  - geometry: two infinite directions vs the seed's three compact spatial directions and finite time;
  - boundary conditions: magnetic-twisted, a different sector, vs periodic;
  - coupling: g0 -> 0 at fixed N, threshold unknown and not uniform, vs O(1) coupling at growing mesh;
  - the gap itself: kinematic, of size about pi/L.
- C: It cannot bound nu_0 or nu_flux on a seed-shaped torus. Its torelons are electric-flux states, but only inside the magnetic-twisted sector. nu_flux uses the 7 temporal Z2 twists on a periodic box. That is a different Hilbert space, where the untwisted free theory is gapless at g0 -> 0.

## 4. Traps
- (a) U(1): passes the trap (C, see section 2).
- (b) Free massless fermion: fails as a discriminator (C). A free massless fermion with antiperiodic b.c. on the same T^2 gets the same kind of kinematic gap of order pi/N. So the positive gap alone is the small-box effect and says nothing about an infinite-volume gap. Only the binding in Thm 4 is dynamical, and the paper says so (V).
- (c) Crossover (C, partly V): this is a small-volume result only.
  - In physical units the gap is about pi/L, which goes to 0 as L grows.
  - Constants degrade with N: lambda_0 = c_* N^{-4} (Lemma 2), the N^4 in Lemma 1 cannot be improved (V), and the string-tension bound is -log tanh(beta N^2).
  - The threshold g_*(N) is not given and not uniform.
  - Reaching L sqrt(sigma) ~ 2 needs N -> infinity at fixed physical L, which the paper explicitly does not control.
  - The paper conjectures a gap at L Lambda << 1, which is the opposite of the crossover regime.

## 5. Verdict
It cannot be an input to conditional Theorem B: the result is fixed-N, twisted-sector and asymptotically weak-coupling, with no mesh uniformity. Its only use is as a falsifier check: the kinematic gap of order pi/L shows that a seed criterion must not be met by twisted or antiperiodic free-field kinematics alone. (C)
