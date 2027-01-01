# The chain on one page, version 4
(Jan 1) **Not a proof of a mass gap.** Replaces version 3. V = proved in the note named, read by at least one hostile referee within our own group, no outside check. S = stated in the 2026 source. C = expectation. N = numbers from models. OPEN = no proof and no method known to us.

## The chain
SU(2), Wilson action. z(n, beta) = 2 log Z(n x (2n)^3) - log Z((2n)^4). y(n, beta) = 16 log Z(n^4) - log Z((2n)^4).
| step | statement | status |
|---|---|---|
| 1. One test gives all larger cubes | z(n, beta) <= .022 (n >= 2) implies gap >= .055/n on every cube of side >= 2n at the same beta | V (Theorem B); posted by others first |
| 2. Equal sides are enough | 0 <= z <= y, so y(n, beta) <= .022 is enough | V; our notes of December, from Dot |
| 3. A sequence of couplings | beta_N with spacing 1/D_N for which the theory in a fixed physical cube has a limit | S (the 2026 construction, for cubes) |
| 4. **The test itself** | for one physical size L and all large N: z(L D_N, beta_N) <= .022, or the same for y | **OPEN. This is the gap.** |
**Conclusion (V as an implication from 1 and 4).** For all large N every cube of side at least 2 L D_N at beta_N has gap at least .055/L in physical units. Step 3 says what "physical" means and supplies the limit in a fixed cube. Existence and uniqueness of an infinite volume theory are not claimed.

## What changed since version 3
- **The transfer step is gone.** Version 3 asked for the construction's estimates on boxes with unequal sides. They are not needed for the implication, only for knowing that z(L D_N, beta_N) tends to one number. With y this can be asked of two cubes, where only the source's own shapes occur ("What the implication to the gap really needs").
- So the notes on unequal sides and on locality are side results: correct as far as our referees see (the second given convergence), and not on the path to the gap.
- The flux half and the neutral half of step 4 remain separate tasks; neither has a proof.

## About the test
- Expected sizes (N): z = .022 at side 2n of about 1.9 fm; y = .022 at cubes of about 1.4 and 2.8 fm.
- It must fail for compact U(1) in its Coulomb phase (z >= 5.5, N) and for SU(2) in five dimensions at large beta. Any proof has to use something that fails there.
- Equivalent in kind, by others: too few low energy levels in one cube of about 2 fm, at every spacing (Bhattacharjee and others, Dec 31, assumed there; the same authors state the implication from z with the weaker threshold 1/24).
- If the construction's estimates are written out, only finitely many physical energies matter (Dot's heat-tail criterion), but how many is not explicit.
- Eleven kinds of input were tried; none gives a method.
- Another reading, by Bhattacharjee and others (their Theorem 13.75, statement seen, proof not read): tune the coupling so that the test holds with equality at size n. Then the gap in units of n is built in, and the open question becomes whether this coupling goes to infinity with n, at the rate of asymptotic freedom if the limit is to be the usual theory. So the difficulty can be put as "a gap at every fixed coupling, however small", without uniformity in the spacing. That is still open for SU(2) beyond strong coupling, and it is false for compact U(1).

## Next
Only step 4 moves the goal. What would count: a bound on the free energy difference of two cubes, or on the lowest neutral and flux levels in one cube, uniform in the spacing, whose proof fails for Coulomb U(1). We have no such idea at present and do not count rewordings as progress.

## Credit
As in version 3; in addition Dot for the two-cube quantity and the heat-tail criterion.
