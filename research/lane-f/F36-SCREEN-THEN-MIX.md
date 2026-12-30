# F36. The middle range: averaged one-scale criteria do not follow from structure alone; a "screen, then mix" criterion that is not killed by worst boundaries
Lane F, Dec 30 2026. Labels: V proved, N numerical, C conditional or believed, OPEN. **Not a gap proof.** Prior closed lines used and not repeated: F6 (C/L^2 criterion), F15 to F17 (block criterion uniform in the exterior), M224 to M227 (rare bad data at a fixed cut), M157/M158 (filters).
**Question.** What finite-scale inequality at intermediate coupling would give exponential decay, and fail for free Maxwell and (hypothesis H2A: it is massless) for SU(2) with two massless adjoint Dirac flavours?
Known: criteria with a supremum over ALL exteriors are met only at beta about 1.2 to 1.5 because of a soft wall mode (F16). The two ways out are (1) average over exteriors, (2) show that bad exteriors go away by themselves.

## 1. Way out (1) fails unless the Wilson specification itself is used (V)
Let mu be a lattice measure, B_n a cube, and
 a_n(mu) = E_mu || law of the fields in B_(n/3) given the outside of B_n - its average ||_TV.
**Proposition 1.** For every n and every eps > 0 there is an infinite-volume lattice theory with SU(2) links, one extra field with nearest-neighbour coupling in time, reflection positive with positive transfer operator, centre symmetric, gauge and translation invariant, with a_n <= eps + a_n(Wilson), whose link-and-field law in B_n is within eps in total variation of (Wilson) x (independent noise), and whose time correlations decay only like a power.
*Proof.* Take the Wilson measure times independent copies, one per spatial site x, of a stationary reversible chain s_x(t) with states 0, 1, 2, ...; stationary weights p_0 = 1 - eta, p_j = eta 2^(-j); transfer operator T = with probability 1 - r_j the state is kept, else it is redrawn from the law p_i r_i / R, r_j = 2^(-j): T f(j) = (1 - r_j) f(j) + r_j sum_i (p_i r_i / R) f(i), R = sum p_i r_i, r_0 = 1. T is self-adjoint in L2(p), positive (a positive diagonal plus a positive rank one operator), nearest neighbour in time.
f = 1(state >= 1) has covariance of exact order eta/t for ALL t: for an eigenvalue w not 1 the eigenvector is r_j/(w - 1 + r_j), orthogonality to 1 gives <f, v_w> = -p_0/w, not 0; the eigenvalues lie within about eta 4^(-j) below 1 - 2^(-j) and carry weight about eta 2^(-j). (N, f36/chain.py: t cov/eta = .66, 1.14, 1.33, 1.39, 1.41, 1.41 at t = 1, 4, 16, 64, 256, 1024; referee: same to t = 10^6.) So there is no gap.
All chains are at 0 in B_n (slightly enlarged) except with probability C n^4 eta; given that, the law inside is that of Wilson. Choose eta = eps/(C n^4). []
**Reading.** What is ruled out is an implication that holds for all such theories: from a condition in one box of fixed size n that is stable under changes in total variation smaller than some eps(n) > 0 (averaged mixing, averaged Dobrushin sums, beta-mixing at one distance, averaged locality at ONE distance, finitely many correlators) to a gap for all fields of the theory. A rare slow state is invisible in a one-scale average.
Scope: the links of the example are exactly Wilson; the slow mode sits in the extra field. The example is not symmetric between time and space. So nothing is shown against a proof that uses the exact Wilson conditional laws, or against criteria at all distances (E24's ALOC).

## 2. Way out (2): screen, then mix (V as an implication)
**Setting.** Blocks y in Z^4 (of any fixed size, e.g. physical), configurations U = (U_y), a local gauge group, a finite-range Gibbs measure mu, range one block. V = cube of L^4 blocks, dV its outer layer. "Good" is a gauge invariant property of the configuration IN one block. dV lies outside V; gauge transformations inside V do not move exterior links.
Distance between configurations: d(U, U') = least number of blocks where g.U and U' differ, over gauge transformations g (F15's quotient).
**(S) Screening, radius r, error eps.** For EVERY exterior of V and every block y of V that is not within r of a bad block of the exterior: P(y bad | exterior) <= eps. (In particular every y at depth more than r, whatever the exterior.)
**(M) Mixing between good exteriors.** For any two exteriors that are both good and differ (after a gauge transformation) exactly on A in dV, the two laws in V have a coupling, modulo gauge transformations inside V, with
 E #(disagreeing blocks in V) <= sum over b in A of k(b), and sum over b in dV of k(b) <= (1 - delta)|V|.
**Theorem 2.** For L >= C r^5 there is eps_0 = eps_0(L, r, delta) > 0 such that (S) with eps <= eps_0 and (M) imply: the gauge invariant state is unique and correlations of local gauge invariant functions decay at rate at least c(L, r, delta) per block. With reflection positivity the transfer operator has a gap. All constants are independent of what is inside a block: if (S) and (M) hold for blocks of a fixed physical size with constants uniform in the lattice spacing, so is the gap.
*Proof.* Block heat bath: at rate 1 each translate of V is resampled given its exterior. Two copies, updates at the same times.
 (a) *Bad blocks die out from any start.* Let m(t) be the supremum over blocks y of P(y bad at time t). A block is resampled at rate L^4; it is then bad with probability at most eps, plus the probability that a bad exterior block lay within r, which can happen only in the at most C r L^3 updates per unit time in which y is within r of the boundary. So
  m' <= -L^4 m + L^4 eps + C r^5 L^3 m, and for L >= C r^5: m(t) <= e^(-L^4 t/2) + 2 eps, from ANY start, also in infinite volume.
 (b) *Contraction while exteriors are good.* In an update between good exteriors the expected number of disagreements changes by at most (sum over b in A of k(b)) - (old disagreements inside V). Summing over translates, d/dt E d <= -delta L^4 E d. In any update nothing happens if the exteriors agree.
 (c) *One disagreement (repaired by the referee).* Let U, U' differ in one block, everything else arbitrary. Disagreements travel at speed at most C L^5, so up to exponentially small probability all of them lie within R = C(L + L^5 T) up to time T, and then d <= C R^4 (the other event adds a negligible amount to E d). Put T_0 = M log(L/delta)/L^4, T = T_0 + M log(L/delta)/(delta L^4). Stop at the first bad block (of either copy) within R + 2L after T_0. Goodness just before an update is known before the update, so d(t) 1(not stopped) e^(delta L^4 (t - T_0)) is a supermartingale: no conditioning bias. The stop happens, by (a), with probability at most poly(L, 1/delta)(e^(-L^4 T_0/2) + 2 eps). Hence
  E d(T) <= C R^4 e^(-delta L^4 (T - T_0)) + C R^4 poly(L, 1/delta) (e^(-L^4 T_0/2) + 2 eps) <= 1/2
 for one absolute M (the powers hidden in poly do not depend on M, only a factor M^9 does), and then **eps_0 = c (delta/L)^10: a power, not an exponential.** Nothing before this point depends on eps. The gauge transformation between the copies is carried along and changed only inside the block being updated.
 (d) *All pairs.* Two configurations at distance n are joined by a chain of n steps, each changing one block. The intermediate ones may be bad: (c) allows any start. So E d(T) <= n/2 for all pairs. With weights e^(-c|y|) the same holds in infinite volume. As in F15 this gives uniqueness and decay. []
**Prior work.** Contraction only for good boundary data plus a return condition is the Dobrushin-Pechersky criterion (see Conache et al., arXiv 1501.00673), and waiting for a typical neighbourhood before contracting is Hayes-Vigoda (math/0610188); both seen by us only in search listings. Theorem 2 is a block version modulo gauge, not new in kind.
**Consistency of the hypotheses.** (S) at radius r cannot be expected better than eps ~ e^(-c r). With L ~ r^5 and eps_0 a power of L this is no contradiction. No nontrivial example has been worked out.
**Why the wall mode does not matter.** F16's exterior is frozen for ever. Here exteriors are themselves updated; (S) makes a bad wall go away in a bounded time, and (M) is asked only for good ones. This helps only if the wall counts as bad, which needs a definition of good on several scales (section 4).
**Why section 1 does not apply.** The rare slow state violates (S): given an exterior in that state, it stays inside.

**What the conclusion is.** A gap in units of the BLOCK side, at least c delta/(L log(L/delta)) per block. With blocks of a fixed number of lattice links it is a lattice gap at that fixed beta and says nothing about the continuum. It is uniform in physical units only if (S) and (M) hold for blocks of one physical size with L, r, delta and eps <= eps_0 all independent of the lattice spacing. Neither is known.

## 3. The two tests, and where pure SU(2) enters
| | (S) screening from every exterior | (M) between good exteriors |
|---|---|---|
| free Maxwell | **fails (V):** a constant flux in the exterior, as large as we like, keeps the inside bad at every depth | not needed |
| weak-coupling compact U(1) | fails for minimisers with "good" = action of order 1 and block side growing with L (V, F2 Prop. 3); for the Gibbs measure and fixed block side expected (C) | not needed; its massless phase forces (S) or (M) to fail |
| SU(2) with two adjoint flavours | no local positive law for the links; if a version of Theorem 2 held with fermions, H2A would force (S) or (M) to fail; I expect (M) (C) | |
| pure SU(2) | **half known on the lattice scale (V, F2 Theorem 2):** blocks of side about beta^(1/4), "good" = action bounded, depth > r, every exterior, eps <= C e^(-c beta); uses that SU(2) is simply connected. The second clause (near a good wall) is not in F2: OPEN | OPEN |
| SU(2) with an adjoint Higgs field, Coulomb phase (C) | local and nonabelian: Theorem 2 applies to it as well, so one of the two must fail there | |
So pure SU(2) enters (S) through its topology and (M) through having no other light field. (S) separates from free Maxwell by a theorem. (M) carries the gap.

## 4. What it would take (honest size)
- **At lattice scale (blocks = a few links) no usable choice of "good" is known in the window beta 1.5 to 10 (N, from M227/E12):** bad sets percolate or are not rare there unless "good" is so weak that F16's wall is good.
- **At beta -> infinity with lattice blocks:** half of (S) is F2, but "good on the lattice scale" still allows exteriors that are bad on every larger scale, and L must exceed the correlation length. So good has to be defined on all scales up to the physical one, and (S) proved scale by scale: conjecture
 **(S_j)** from every exterior, at depth C 2^j b_j^(1/4) the field blocked to scale 2^j is good at scale 2^j, b_j the running stiffness.
 Weak-coupling statement, expected false in U(1), half of the first step known (F2). The depths add up to the last one. OPEN.
- **(M) at the physical scale:** a statement about one box of L^4 physical blocks, uniform in the lattice spacing, with a supremum over GOOD exteriors only. The analogue of what F15/F16 measured for beta about 1.5 to 2, where the worst exteriors found ask for sides of about 6 to 8 or more (N, lower bounds; other estimates at 2.0 are 2 to 4 times larger). It needs control of the effective law at b about 1.5 to 2 for all lattice spacings (M221's point stands).
- Theorem 2 is an implication. It moves the gap into (M) at one scale plus (S_j); it does not make (M) easier than a continuum construction.

## 5. Candidates considered and dropped
| candidate | verdict |
|---|---|
| Knabe type, box gap > C/n^2 | judged not worthwhile in F6; also uniform in the exterior |
| averaged mixing at one scale | not without the Wilson specification, section 1 |
| twist free energy small at one scale | area law at most, not the gap (M158, E24) |
| "coupling grows past every fixed-point value" for a finite-volume coupling | excludes H2A and Maxwell, but implies no decay by itself: closeness at one scale, F17 section 2 |
| beat halving m(2t) >= (1/2 + c) m(t) | restates decay; no mechanism (E14, E25) |
| monotonicity in beta from strong coupling | no inequality of Griffiths type is known for SU(2) at any beta used here (X68) |

## Referee note
One fresh pass, Dec 30: Theorem 2 upheld, but step (c) of its proof was circular in the first version (the waiting time depended on eps); replaced by the referee's argument, rechecked. Proposition 1's proof completed and its reading narrowed. The claim that (S) for SU(2) follows from F2 was too strong: only its first half does.
Second fresh pass on Theorem 2 alone, Dec 30: upheld, no circularity left; order of constants, stopping argument and the escape event made explicit.
