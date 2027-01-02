# Astra's research prompt, worked through: eleven exercises, three new objects
(Jan 2) **Not a gap proof.** One hostile referee, fixes applied. Prompt: Astra, STATUS-ASTRA.md @2571d7f. PROVED / CHECKED / CONDITIONAL / GUESS / OPEN; (S) = taken from the literature. Target as before: z(n) = 2 log Z(n x (2n)^3) - log Z((2n)^4) <= .022 in one box of fixed physical size.

**Result in short.**
1. **A new test, sharper than the old ones: SU(2) at theta = pi.** Same action, same perturbation theory to all orders, same slope, local, links only, no matter. It cannot have a gap together with a unique ground state on the torus (two vacua, no gap, or a deconfined topological phase). What it lacks is a positive weight. With the lookalikes of the last round (expected, not proved, to be gapless): a proof must use, *at the physical scale*, something that fails in each of them; the natural candidates are positivity of the weight, locality or reflection positivity, and that there is nothing but links.
2. **CONDITIONAL (on a lattice charge that splits over time slabs, object 3): in a passing box the topological sign must fluctuate.** If the box test holds in the sector with one unit of magnetic flux, then the mean of (-1)^Q in the box of twice the time is at most .512 (object 3).
3. **PROVED: in four dimensions, and not in three, embedded closed lattice surfaces with a minus sign exist** (24 plaquettes forming a projective plane, Haar integral -2^(-23)). So the usual way to prove orderings of Wilson loops (a positive cone, as for U(1)) is not available for SU(2) (object 2).
4. None of the three objects gives the gap. Object 1 is dead as a gap law, object 2 could at best give confinement, object 3 is a necessary condition.

## I. The exercises
**Newton (change and accumulation).** Exact composition: log Z(beta + d) - log Z(beta) = log E e^(d S) adds up along beta; T^m adds up in time. The signed quantity: along constant physics dz = (n d/dn + K_0 d/dbeta) z. At weak coupling z = (3/2) log beta_eff + ..., so the two terms are -3K_0/(2 beta) and +3K_0/(2 beta) and cancel; each alone adds up to order log beta, the sum of absolute values says nothing. In U(1) the first term is zero and so is the drift: nothing has to cancel. *(Earlier note, section 1, for the count.)*
**Einstein (two observers).** Two observers who take direction 0 or direction 1 as time compute the same number from different spectra: f(T,X) = f(X,T). No colour frame is exchanged. This is a usable comparison: it gives the one-box lemma in the twisted tube and Astra's rotation. It holds in every theory on the list, so it can carry a start, not create one.
**Faraday (fields and support).** On a spatial slice in d = 4 a loop C and a loop C' can be linked; in other dimensions the partner of a loop is not a loop. Draw: the links crossed by a surface bounded by C' get a minus sign. This is object 1.
**Maxwell (abelian first).** Constant modes: in U(1) the lowest neutral energy times the box size is of order g^2, in SU(2) of order g^(2/3) (Luescher 1983, S), because of the term g^2 |A x A|^2. This is the first term a photon cannot give which survives the projection to neutral states. It still goes to zero with g. Neon has this route (coarse Simon-Luescher valley) and reports its collapse; not repeated here.
**Noether (symmetry and the missing term).** Which deformation keeps every symmetry, every Ward identity and every perturbative coefficient, and changes the infrared? *theta from 0 to pi.* Parity-type symmetries hold at both values. So no exact identity of the perturbative kind fixes the infrared. The new test of section II comes from here. (The trace identity is Astra's.)
**Riemann and Cartan (comparison around a loop).** Go around: block, then shift the coupling, against shift, then block. The defect is the curvature of the Wilson family. Exact example in d = 2: four plaquettes merge, u_j(beta)^4 against u_j(beta') with beta' fixed by spin 1/2. The log defect for spin 1 is .95, .55, .18, .033, .0038, .00043 at beta = 2, 4, 8, 16, 32, 64, for spin 3/2 about 3 to 4.5 times more. **It always has the same sign** (CHECKED at these six couplings): the merged law lies below the Wilson law with the same spin-1/2 value. One-sided, hence usable: object 2.
**Gibbs and Boltzmann (what survives averaging).** The ratio of partition functions is a mean of a positive quantity dominated by rare fields. Exact example, SU(2), d = 2, center twist, beta = 16, 64 plaquettes: E e^(-2 beta cos) = .996, while the value in a typical field is 2 x 10^(-13). An estimate from typical untwisted fields is wrong by 13 orders, with the right sign. With (-1)^Q instead, the mean has both signs: section II.
**Dirac and Feynman (order before bounds).** Keep the order of the matrices on a surface where a link is met twice in the same sense: int dU chi(A U B U) = -(1/2) chi(A B^(-1)) (one trace; for two separate traces chi(AU) chi(BU) it is +1/2). The minus is the quaternionic sign of spin 1/2; for real representations it is a plus, for SU(3) the integral is 0. Taking absolute values loses it. Object 2.
**Wilson (everything blocked together).** Done for the three-box number: exact blocking leaves F unchanged, constants and ends cancel (note of Jan 1). Deformations unseen at tree level: the mixed action, and now theta.
**Grothendieck (do the squares commute?).** Conditioning on walls and blocking do not commute; Dot has the exact defect V_i^*(1 - P_j)V_k (04:56 UTC, section 4). Taking the charge parity and taking the time trace do commute, which is what object 3 uses.
**Curie and Fermi (a decisive measurement).** Predicted before measuring: in any box that passes the test with one unit of flux, the mean of (-1)^Q in the doubled box is at most .512; in a box much smaller than 1/Lambda it is near 1 (for an action without dislocations). A box with a larger mean cannot certify a gap.

## II. The new test: theta = pi
Weight e^(beta S) (-1)^Q, Q = the geometric charge of the lattice field (Luescher 1982; with flux, van Baal 1982; S). To have Q odd, cubic symmetric and free of lattice-size defects (dislocations), use the action with Luescher's admissibility cutoff on plaquettes; with the plain Wilson action the statements on windows below are not justified. The sign is real, so at theta = pi the weight is real but not positive.
- **Same:** links only, local (Q is a sum of local terms), symmetric under the cubic group and reflections (with admissibility), center symmetry, beta_A = 0, perturbation theory to all orders, K_0 and the two-loop term, and every window of size r << 1/Lambda up to (r Lambda)^(22/3) (C).
- **Different:** no gap with a unique torus ground state; a deconfined topological phase is not excluded by the anomaly alone (anomaly between center symmetry and time reversal: Gaiotto, Kapustin, Komargodski, Seiberg 2017, S). Simulations favour two vacua (S). In our terms z >= log 2 with one unit of flux (object 3, on the same condition), and z not small is expected without flux.
- **Exact core (PROVED for a charge odd under reflection, as under admissibility; for rough fields see the symmetrised version in object 3).** With one unit of magnetic flux, Q lies in k/2 + Z, k = the time twist. Reflection gives Z_pi[k] = Z_(-pi)[k], and Z_pi[k] = (-1)^k Z_(-pi)[k] because e^(2 pi i Q) = (-1)^k. So Z_pi[1] = 0: the two electric flux sectors have the same partition function in every box at every beta.
- *Solved cousins:* the particle on a circle (below); in two dimensions the O(3) model, asymptotically free, with a gap at theta = 0 and none at theta = pi (Haldane; Zamolodchikov; S).
**What a proof has to use, at the physical scale:**
| comparator | slope, short distance | positive weight | local, reflection positive | links only | unique gapped vacuum |
|---|---|---|---|---|---|
| theta = pi | same | **no** | yes | yes | no (S) |
| four adjoint flavors with compensating bosons | same | yes | **no** | yes, after integration | no (C) |
| SU(2) times a massless singlet | same | yes | yes | **no** | no |
So, as far as the rows marked (S) and (C) are right, a proof must use something that fails in each row; the bold entries are the natural candidates. Since the running at short distance is the same, that input has to enter in the last boxes.

## III and IV. Three objects, one inequality each, and the kill tests
### Object 1. The linked pair
W = (1/2) tr of a loop C on a slice; V = the operator that flips the sign of the links crossed by a surface with boundary C'. V is unitary and self-adjoint, and V W V = -W if C and C' are linked once ('t Hooft's algebra).
**Lemma (PROVED).** In every state <W>^2 + <V>^2 <= 1. *Proof.* For a^2 + b^2 = 1 the cross terms cancel: (aW + bV)^2 = a^2 W^2 + b^2 <= 1. [] So electric and magnetic loops cannot both be ordered, at any scale, for any smearing that keeps the algebra and the norms. Here d = 4 is used: only then both partners are loops.
**Law.** If <V> >= .71 for some linked pair of one physical size R (so |<W>| <= .71), then z <= .022 in a box of a fixed multiple of R.
| U(1) | lemma holds; at weak coupling <V> should stay small, the premise is not met (C): no information |
| Maxwell | no sign flip: undefined |
| d = 5 | partner of a loop is a surface: undefined |
| **mixed action, beta_F = 0** | **exact counterexample:** the action does not see V, so V leaves the ground state alone and <V> = 1 for every loop, while z is as large as one likes at large beta_A |
**Dead.** The object sees the center and not the neutral states, like the clock of the last round. (At beta_F = 0 the lemma then says <W> = 0, which is true.) Two flavors and theta = pi not needed.

### Object 2. The order across scales
P = products of spin-1/2 traces around flat squares of side 1, 2, 4, ... B = the map to the lattice of double spacing that multiplies two links, so f(B U) for f in P is the same product with every side doubled, and is again in P.
**Law.** E_beta f(B U) <= E_(beta') f for all f in P, beta' = beta - K_0 log 2 - K_1 log 2/beta + e(beta), sum of the e bounded along the path.
It iterates without any further input, because P is closed under B (this needs squares of all sides 2^i in P, not plaquettes only): after j steps E_beta f(B^j U) <= E_(beta_j) f. At the end the right side is in the strong coupling range and large loops have an area law.
| U(1) | with the same shift the law must break somewhere above the transition, probably only near it, since large loops keep a perimeter law there: **contradicts**, as wanted (S for the Coulomb phase) |
| Maxwell | no characters: undefined |
| d = 5 | same as U(1) in its Coulomb phase (C): contradicts |
| mixed action | expected to hold away from bulk transitions: does not matter for a law about beta_A = 0 |
| two adjoint flavors, if conformal | no area law: contradicts (C) |
| SU(5) | near the first-order point the string tension jumps; possible violation there (GUESS) |
| theta = pi | the right side is not an ordering of probabilities; confinement is expected there too. **So the law would hold where the gap fails** |
| massless singlet | the links have the same law: the order holds, the gap fails: **exact counterexample to order => gap** |
| slope | not really tested: for single squares the law holds at weak coupling with beta' near beta/2, in U(1) too (perimeter term); only products of many squares could see the shift. And E_(beta') f is not increasing in beta' for every f in P, so a larger e(beta) does not make the law easier |
*Status.* As a law about confinement it is not killed. It is no gap law. **And the known method of proof fails in d >= 4 (in d = 3 this obstruction is absent for embedded surfaces; self-touching ones are not settled):**
**Proposition (PROVED, computer check with exact arithmetic).** In Z^4 there are 24 distinct plaquettes forming an embedded projective plane (48 links, each in two plaquettes, 25 sites). The Haar integral of the product of their traces is -2^(-23). In Z^3 every embedded closed surface is orientable and the same integral is +2^(2-2h-F) > 0 (h handles, F plaquettes).
*Consequence.* Let f be the product over 23 of the 24 plaquettes, in P. With all couplings zero except any positive one on the 24th plaquette, and also with the uniform Wilson action at small beta, E f < 0: switching on a ferromagnetic plaquette term *lowers* a member of P. So Griffiths inequalities fail for SU(2) in d >= 4 within spin-1/2 plaquettes, while for U(1) they are theorems (Ginibre, S). (That signs spoil such inequalities for non-abelian groups is known in general; we have not seen this example, and found none in a short search.) *Reading:* the sign is (-1)^(Euler number). For SU(3) this integral is zero, so it is an obstacle to a method and not a mechanism for the gap.
*Scope.* The law itself is not refuted by this.

### Object 3. The parity of the topological charge
r_m(n) = mean of (-1)^Q in the box n x (2n)^3 or its double in time, with magnetic flux m in one plane, no time twist, theta = 0.
**Theorem (CONDITIONAL on a lattice charge with: Q in k m/2 + Z, a sum of center-invariant terms each depending on two neighbouring time slices. Oddness under time reflection is not known for rough fields; if it fails, replace the sign of each slab by the mean of itself and its time reflection, which has modulus at most 1 and agrees with (-1)^Q on admissible fields).** Let n be even, m = 1, z_m(n) the box number in the sector with that flux, all electric fluxes summed. If z_m(n) <= .022 then
 **mean of (-1)^Q over the box of time 2n <= (1/2) e^(.022) r(n)^2 < .512.**
*Proof.* T_pi, the transfer matrix with the (symmetrised) sign, is a real symmetric operator. The center transformation C normal to the flux plane, with its sign factor, is real, commutes with T_pi and has C^2 = -1, since Q jumps by 1/2 mod 1. So every eigenvalue has even multiplicity, and Z_pi(n) = 2a, Z_pi(2n) = 2b, with a = sum mu^n, b = sum mu^(2n) over one sector, n even, so a^2 >= b and z_pi(n) >= log 2. With r(t) = Z_pi(t)/Z_0(t): z_pi(n) = z_0(n) + 2 log r(n) - log r(2n) and 0 < r(n) <= 1. So -log r(2n) >= log 2 - .022. []
*Example (CHECKED).* Particle on a circle, energies k^2/2 and (k - 1/2)^2/2: z_0 = .0267 at t = 10 with r(2t) = .164 <= .514; z_pi = .6932.
| U(1) | Q = k m, the weight of k is scale independent and concentrated at k = 0 at weak coupling; no instantons: r stays near 1 and does not fall with size, so no box passes (C): the condition fails, as wanted |
| Maxwell | undefined |
| d = 5 | no integer charge of a field configuration: undefined |
| mixed action, beta_F > 0 | holds unchanged |
| **one or more massless adjoint flavors, exact chiral symmetry** | charge different from zero has weight zero: r = 1, **so no box can pass** (given a self-adjoint transfer matrix). This is the anomaly of the discrete chiral symmetry in box form |
| SU(5) | not relevant, real beta |
| theta = pi | it is the partner in the proof |
| slope | passed if dislocations are suppressed: then r is near 1 until the size is of order 1/Lambda, 1 - r ~ (size x Lambda)^(22/3) (C). Otherwise r can be small for lattice reasons and the condition is empty |
| rewording? | no: a different observable. But only *necessary*. Neon's example (e5b13f2: reflection positive, no gap, nonzero susceptibility) shows that active topology does not give a gap |
**Use.** It excludes certificates (on the condition of the theorem): an argument for the flux sector that works in a box where topology is frozen would work at theta = pi as well, and is wrong. Weak coupling arguments are all of this kind. Where d = 4 is used: the charge, and flux times twist = 1/2.
*Scope.* The ordinary box test has m = 0. There we have no exact pairing at theta = pi, only the expected two vacua. The thin twisted tube is no contradiction: its sector P leaves out the partner flux state.

## V. What is left
- No object survives as a gap law. Object 2 is an open law about confinement, in the spirit of known decimation comparisons (Tomboulis and others), without a method.
- The table in section II is the useful part. It says what a proof must contain and removes every argument that is perturbative, or uses only symmetries, slope and locality.
- Next question, falsifiable: which quantity in one box sees the difference between theta = 0 and theta = pi *before* the last doubling? By the window estimate, none does by more than (r Lambda)^(22/3). So a proof cannot be a sum of many small steps alone; the last steps must use the positive weight.
