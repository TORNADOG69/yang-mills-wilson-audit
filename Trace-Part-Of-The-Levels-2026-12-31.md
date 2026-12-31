# E55. The trace part of the levels: not expected level by level, no method for the sum
(Dec 31) **Not a gap proof. We find no usable form of the input left open in E54.** V proved, C source or expectation, N numerical. Code: moving_gluon.py, sum_sign.py.

Setting: energies E of the SU(2) theory in a periodic box of side l; g = g(l) the running coupling, growing with l, d g/d log l = b_0 g^3, b_0 = 11/(24 pi^2). E54 asked for
**(TR)** d(l E)/d log l >= delta l E for every excited level, or some version for the whole sum.

## 1. Level by level: false in small boxes
**Published case, twisted box (C).** With one unit of magnetic flux in every plane, van Baal's review "QCD in a Finite Volume" (hep-ph/0008206, sect. 3.4, eq. (44) and table 1; read through a text tool) gives, after one loop,
 l m = 2 sqrt(2) pi + gamma g^2/(16 pi^2), with gamma = -92.08 for the lightest scalar, -91.93 for its odd partner, and
 l E = sqrt(2) pi + gamma g^2/(16 pi^2), with gamma = -5.43 and -1.16 for the flux levels e_1 and e_2.
All four fall as l grows. The review says that the scalar number is "a decreasing function of the volume, which has to turn around at some point". Below them lies only the flux state odd between the two flat fields, whose energy is zero to all orders in g and exponentially small in 1/g^2; it rises with l. So (TR) fails for the quoted levels. Nothing is claimed about the sum over levels here: at fixed t/l the many-gluon states contribute as much as the lowest ones, and their coefficients are not all quoted.

**Periodic box (C for the effective Hamiltonian, V for the sign inside it, N for the size).** At leading order the constant modes have the Hamiltonian g^(2/3) H_0, H_0 = p^2/2 + (1/4) sum |c_i x c_j|^2 (Luescher), lowest value eps_0 = 4.1167 on color singlets. A gluon with momentum 2 pi k/l has, at order g^(2/3),
 l omega = 2 pi |k| + g^(2/3) (k/|k|) . c^a T^a, T = color matrices of the gluon.
Spin terms and the one-loop potential enter at order g^(4/3).
- *One gluon.* Color must be neutral together with the constant modes. Lowest value of H_0 + c_3 . T about 4.89 (N: 4.912, 4.905, 4.896 at 7, 8, 9 quanta, an upper bound that is nearly converged), so l E = 2 pi + about .78 g^(2/3): it appears to rise. No lower bound is proved.
- *Two gluons with momenta along axes 1 and 2.* H_2 = H_0 + c_1 . T_1 + c_2 . T_2. **Claim: its lowest value is strictly below eps_0.** Proof: take psi = (ground state of H_0) x (color singlet of the pair). H_0 is even under c -> -c and its ground state is simple, hence even; the coupling is odd, so <psi, H_2 psi> = eps_0. But psi is not an eigenvector, because the coupling maps it to a nonzero odd function. (The coupling on the singlet S is (c_1 - c_2)^a T_1^a S, and the three vectors T_1^a S are independent.) So the minimum is below eps_0. N: the value is at most 2.77 (9 quanta, referee's independent code; 2.83 at 7), so
 **l E = 4 pi - a g^(2/3), a >= 1.34: this level falls as l grows.**
 It is a bound state of H_2 (V): for i != j, p_j^2/4 + |c_i x c_j|^2/4 >= |c_i|/2 (two transverse color directions). Summing over ordered pairs gives H_0 >= |c_1| + |c_2| + |c_3| in every rotated frame. Averaging over frames gives H_0 >= 3 <|v.c|> over unit vectors v, and this is >= (3/2)|c| (concave in c c^T, worst case rank one). The coupling is at least -(|c_1| + |c_2|) >= -sqrt(2)|c|. So H_2 >= (3/2 - sqrt(2))|c| (and the same with a little of H_0 kept), and its spectrum is discrete.
- *Two gluons with opposite momenta.* Here the coupling can take back all of 2|c|. The variational value keeps falling with the basis (1.90 at 7 quanta). We expect no separate level at 4 pi (C): the pair turns into constant modes around the neighboring flat connection. No statement is made about it.
- *Limits.* The falling level lies among states of one gluon with momentum (1,1,0) and highly excited constant modes, which have the same total momentum and energy. In the exact theory it is expected to appear as a narrow series of avoided crossings, not as one isolated level. So "false" is at the level of the effective theory. It is enough to say that (TR) cannot be expected level by level, and that a positivity argument for single states would have to fail in the effective theory, where the level falls.

## 2. The sum: right sign at weak coupling, for a reason that U(1) shares
z(n, beta) = 2 log Z(A) - log Z(B), A = n x (2n)^3, B = (2n)^4, weight e^(-beta S). So **dz/dbeta = <S>_B - 2 <S>_A**, exactly.

**Prop 1.** For fixed n: beta dz/dbeta -> 3/2 as beta -> infinity, for SU(2) and also for compact U(1), d = 4.
*Proof.* S >= 0 is real analytic on a compact manifold and has zeros, so Z(beta) = C beta^(-p) (log beta)^q (1 + o(1)), and the expansion may be differentiated (textbook, resolution of singularities); beta <S> -> p. It remains to find p on a torus with V sites (4V links).
- *U(1):* zeros of S are the flat fields: V - 1 gauge directions and 4 holonomies. p = (4V - (V - 1) - 4)/2 = (3V - 3)/2.
- *SU(2):* near a generic flat field: 12V link directions, minus 4 holonomies, minus 3V - 1 gauge directions (one is left unbroken), so p = (9V - 3)/2. Near the most singular flat fields (all holonomies in the center) the 12 constant modes have a quartic action and count 12/4, all others count (12V - 12 - 3(V - 1))/2, sum (9V - 3)/2: the same number, which gives one power of the logarithm and no change of p.
- V_B = 2 V_A, so p_B - 2 p_A = -3/2 + 3 = 3/2. QED (There are only these two strata: a commuting quadruple in SU(2) lies in one maximal torus and has stabilizer U(1) unless all four are central. At a central point, after gauge fixing and elimination of the other modes, S is a sum of squares plus (1/4) sum |c_i x c_j|^2 + higher order, whose zeros are the rank-one c, codimension 6 in R^12, with nondegenerate transverse Hessian. Blowing up c = r w gives exponents 12/4 = 3 at r = 0 and 6/2 = 3 along the zero set, crossing normally: hence p as stated and exactly one logarithm.)
*Check (N, Metropolis, n = 1, SU(2)):* beta <S>_A = 34.32(2) and beta <S>_B = 70.50(6) at beta = 32, against 34.5 and 70.5; difference 1.86(7), against 3/2 + 1/log beta = 1.79. At beta = 8 it is 2.27(7).
So near the weak end the sum moves the right way: with d beta = -8 b_0 d log l, dz/dlog l is about -3 b_0 g^2. The number comes from counting flat directions. It knows nothing about the running, and U(1) has the same 3/2.

**Prop 2 (no inequality that also holds for Z_2 gives the sign).** dz/dbeta >= 0 is false for the Ising model and for Z_2 gauge theory, for fixed n >= 3 at large beta.
- *Ising, d = 2, tori n x 2n and 2n x 2n, exact:* n = 4: z = .247, .734, .813, .771, .707, .693 at beta = .3, .4, .44, .5, .6, .8. It rises and then falls to log 2.
- *Reason (V):* at low temperature Z(A)^2/Z(B) -> 2, and the first correction comes from a pair of walls around the short side, cost e^(-4 beta n), which exists only in A and is positive. So z - log 2 > 0 and falls.
- *Z_2 gauge theory, d = 4:* same count. Flipping the same spatial link in each of the n layers along the short side costs only 4n plaquettes (the plaquettes between layers cancel). This fits only in A, and its weight e^(-8 beta n) is positive, so z falls to log 8 from above (8 = number of spatial flat sectors).
So no tool that applies equally to Z_2 (reflection positivity, Griffiths-type inequalities, transfer matrix positivity) can give the sign at all beta. This does not exclude tools that need a continuous or nonabelian group, or a restricted range of beta. For connected groups we know no violation and no proof. Reflection positivity alone gives z >= 0 and nothing on dz/dbeta.
- *Loop equations and the scaling identity:* moving links along the gradient of S gives beta <|grad S|^2> = <Laplacian S> on each torus. This expresses <S> on one torus through other averages on the same torus. The comparison of A with B is not in it. This is an observation, not an exclusion.

**The sign would not be enough.** In U(1) (Coulomb phase) beta dz/dbeta > 0 near the weak end while z stays above 5.5 at all sizes, because beta does not run. What is needed is a lower bound on the integral of -dz/dlog l from small boxes to 1.9 fm. That integral, with the starting value, is the box inequality itself. A lower bound at every scale is a stronger statement than the inequality. **(TR) for the sum is therefore no easier than the target, and we know no method for it.**

## 3. The preprint "Proof of the Yang-Mills Mass Gap on R^4 from Two Finite Tori"
Bhattacharjee et al., Dec 2026, unrefereed. Read: abstract page, overview, and passages of the public code and README. Not read: the paper itself (two addresses refused by a fetch limit).
- **It leaves the box condition open.** Overview: "This is a criterion, not a solution of the Clay problem"; "The level-count condition for pure SU(2) at weak coupling is not proved here, and existence of the continuum limit is also an input." Their code (LevelBlowUp.lean): "The closure conjecture itself is not proved here or in the paper beyond beta_W = 0.4373 on the base box." That is strong coupling.
- **Their condition (A), the "orbit bound",** says that the box quantity rises by at most .002 in total when the box is doubled again and again and beta is moved with it, starting from a strong-coupling box . It apparently does the work of steps 2 to 5 of our chain in one assumption (our reading of the README, not of the paper). They prove it only up to beta_W = .3626.
- **Nothing found that replaces our step 4 or (G).** The README says of its own box comparison: it "compares boxes of different lengths at one coupling and cannot move the coupling". This is the same obstacle as ours. A search of the code for "large field" and "one-step" finds no block-spin estimate.

## 4. Verdict
| form of (TR) | result |
|---|---|
| every level | false in the twisted box (published); false in the effective theory of the periodic box, expected in the exact theory |
| sum, sign of dz/dbeta, large beta | true at fixed n, equally in U(1) |
| sum, sign, at all beta | not from tools that also hold for Z_2 |
| sum, size | its integral is the box inequality; pointwise it is stronger, no method known |

E46 (eight), E54 (three) and this note close every form of input for the box inequality that we could name. The chain on one page stands unchanged: step 5 is open and has no method.

Reviewed once by a fresh hostile reader, who recomputed the pair level, the Ising numbers and the exponents: no fatal error; the wording above contains the repairs.
