# The chain on one page, version 2
**Replaced by version 3 (THE-CHAIN-ON-ONE-PAGE-V3-2026-12-31.md).**
(Dec 31) **Not a proof of a mass gap.** Replaces E40 as the plan. V = proved in the note named, read by at least one hostile referee within our own group, no outside check. N = numerical. C = from a source or expected. OPEN = no proof known to us.

## In one paragraph
Take the continuum limit at fixed volume from the 2026 construction. Suppose step 4 below holds and one box of side about 1.9 fm passes one test at the couplings of infinitely many larger cubes. Then those cubes have a size-independent gap, and so does the infinite volume theory along them. The test is one inequality about the lowest energies in that box. **It is the whole difficulty, and nobody we know of has a method for it.** The other open pieces are long technical work in which we expect no gap to be hidden.

## Notation
SU(2), four dimensions. Z(t x l^3) = lattice partition function on a torus. z(n, beta) = 2 log Z(n x (2n)^3) - log Z((2n)^4). Cubes of side M in units of a fixed level 0, spacing 1/D_N, bare coupling beta_(N,M). A = L x (2L)^3, B = (2L)^4.

## The chain
| step | statement | status |
|---|---|---|
| 1. One box gives all larger ones | z(n, beta) <= .022 implies gap >= .055/n on every cube of side >= 2n | V (Theorem B). The frame was posted by others first, see credit |
| 2. Convergence on cubes | at each fixed level m the density on the cube M converges uniformly as N -> infinity; four-point functions converge as N -> infinity, then along a subsequence of M | C: the 2026 construction, validated by its committee, not checked by us |
| 3. Two shapes from one cube | if the block-spin estimate (H') holds on A and B with errors that can be summed over the levels, rough fields rare in the same sense, good sets independent of N and containing a neighbourhood of V = 1, and 2 holds for the same kernel, then z(L D_N, beta_(N,M)) converges to a number z*_(L,M) | V (E47, E48 Lemma 1'; two referee passes) |
| 4. The estimate (H') | first step from the Wilson action, line kernel, fixed block side, weak coupling, every compact connected group | V (E48; two referee passes) |
| | any number of steps, uniformly convex models | V (E50) |
| | any number of steps, SU(2) | **OPEN.** Reduced (C) to: (G), in good regions the density follows the leading action with the running coupling, with no loss per step, also when bad blocks sit further away; bad blocks stay rare from level to level, also on A; and the kernel of step 2 in place of ours; a sharper robustness bound (E52); block sides that grow, as in the source |
| 5. The box inequality | z*_(L,M) < .022 for one L and infinitely many M divisible by 2L | **OPEN. This is the gap.** |
**Conclusion (V as an implication from 1 to 5).** Each of these cubes, for N large, has gap at least .055/L in units of the level 0 spacing. The infinite volume theory extracted along them has truncated two-point functions that decay at least like e^(-.055 t/L).

## The box inequality in other words
- It is implied by: sum over the excited states of e^(-t E_i) <= .011 in the box of side 2t, uniformly enough in the spacing. Expected to hold for t about 2.1 divided by the root of the string tension (C, N: models fed with published glueball masses).
- Equivalent (V, E49): on the torus A two slices at half the period are nearly independent, e^(-z) = average of the squared overlap of the conditional laws.
- No threshold above log 2 works for all reflection positive models (V); in a gas model that means about 1.3 fm (N, an indication; E46).
- Eight ideas fail (E46); ideas 2 to 8 use facts with a counterpart where the inequality is false. Three more kinds of input give no method (E54). **Test for any new input: it must fail for compact U(1) in its Coulomb phase (z >= 5.5, N) and for SU(2) in five dimensions at large beta.**

## Pieces that dropped out since version 1
- Assumption 2 of E40 (following one box through the couplings) and with it "no hidden states": not needed on this route, because the box is compared at one physical size only. They are still needed for a statement about every beta on the lattice.
- The comparison (U4) of bare couplings between volumes, anisotropic terms and vacuum constants (E47).

## What this would not give
Existence of the continuum theory (step 2 is taken from the source), its axioms, or other gauge groups in step 5. A gap for the lattice theory at every beta.

## Update: another way through step 4 ([note](Unequal-Sides-And-One-Coupling-2026-12-31.md))
If the 2026 construction runs on tori with unequal sides, with one subtraction rule for all tori and symmetrization done on Z^4, then one bare coupling serves every volume, step 4 is not needed, and step 5 becomes one number z*_L for each L: z*_L < .022 for one L would give the gap for all volumes and all fine spacings at once. The hypotheses are listed there and are not proved. The gap stays in step 5.

## Weakest points
1. Step 5: no method.
2. Step 4 for SU(2): (G) is the control of the running coupling itself. The source controls it on cubes. We read only excerpts and summaries of it.
3. Step 2 and step 4 must use the same kernel. The source's kernel is not the one of our proofs, and its block sides grow.

## Credit
The box test, "one small box gives all larger ones", the reduction to one box of fixed physical size and a doubling step were posted by others in October to December 2026: Sussman and Alpoge; Francescato (3D, with certified boxes); Bhattacharjee and others (also "Proof of the Yang-Mills Mass Gap on R^4 from Two Finite Tori", Dec 29 to 31: conditional on a box or level count hypothesis, box about 2 fm, by the summary of its page); arhancanli; Lean versions by da Silva Junior and Ciampolillo. All stop at the same open box. Older tools: see E48. Possibly ours: the comparison with the root of the density on a covering cube (step 3). A short search did not find it, which proves nothing.
*Status:* one hostile referee pass within the group, all corrections applied.

**Update (Dec 31, 08:45 UTC).** Step 4 can also be taken from the 2026 construction: see Unequal-Sides-From-The-Full-Text-2026-12-31.md. Given its lemmas and two stated readings of its text, one sequence of bare couplings serves all volumes, z converges for each admissible box size L, and z*_L < .022 for one L gives a gap uniform in volume and spacing. Step 5, that inequality, is untouched and has no method.
