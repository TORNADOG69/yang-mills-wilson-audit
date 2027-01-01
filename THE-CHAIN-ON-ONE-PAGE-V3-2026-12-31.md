# The chain on one page, version 3
**Replaced by version 4 (THE-CHAIN-ON-ONE-PAGE-V4-2027-01-01.md): the transfer step is not needed for the implication.**
(Dec 31) **Not a proof of a mass gap.** Replaces version 2 as the plan. V = proved in the note named, read by at least one hostile referee within our own group, no outside check. S = stated in the 2026 source. R = our reading, not written out. C = expectation. OPEN = no proof and no method known to us.

## In one paragraph
Take the 2026 construction of the continuum limit at fixed volume (written for cubes). Run it on boxes of other shapes with four changes, all from the same bare coupling. Then the test "one small box gives a gap for every larger cube" becomes one number z*_L for each reference size L. Granted the source's lemmas (step 2) and the transfer (step 4), neither proved by us: if z*_L < .022 for one admissible L, SU(2) lattice Yang-Mills at the bare couplings beta_N of the construction has a gap of at least .055/L in physical units, on every cube of side at least 2L and for every fine enough spacing. **That number is the whole difficulty, and nobody we know of has a method for it.** Steps 2 and 4 are also not proved here; they are long weak-coupling estimates in which we see no hidden gap statement.

## The chain
| step | statement | status |
|---|---|---|
| 1. One box gives all larger ones | z(n, beta) = 2 log Z(n x (2n)^3) - log Z((2n)^4) <= .022 implies gap >= .055/n on every cube of side >= 2n | V (Theorem B); posted by others first, see credit |
| 2. The source's lemmas on cubes | one block step with its bounds, the running coupling, the limit of many steps | S. Its Lean check is claimed by its authors; we reran nothing. Its written proof is marked as still under revision, and a later draft of it calls the construction conditional and lists missing estimates. Its authors claim no mass gap |
| 3. Four changes | symmetrize over the axes on Z^4, not on the box; one subtraction rule for all shapes; one truncation index; the constant of a step compared by a determinant lemma | V, given 2 and 4 ("Unequal sides from the full text", two referee passes) |
| 3a. Locality | every term of a step is a formula in nearby data, the same on every box | V, given convergence and positivity ("Every term is local"); the last repairs are not refereed |
| 3b. The constant of a step | a = (3 l^4 + 1) log s - 4 log Z_noise per coarse site, plus a determinant, plus local terms | V, given convergence (same note) |
| 4. Transfer | the source's estimates hold with the same constants on boxes with sides 1 : 2 : 2 : 2, for the expansion of 3a | **R, not written out.** For cubes the source has a related splitting with bounds, under premises we did not trace, and it leaves out the cutoffs, tags and forced terms (S). So for cubes too the bounds for our expansion are not written out. Line by line, the source uses the period only as a lower bound; we found one sentence where equal sides change a number, repaired in 3; the other uses of the symmetries of the cube are replaced by formulas on Z^4 |
| 5. The number | from 1 to 4: z(L D_N, beta_N) converges to z*_L. Needed: z*_L < .022 for one admissible L | **OPEN. This is the gap.** |
**Conclusion (V as an implication from 1 to 5).** For N >= N_0 every cube of side at least 2 L D_N at bare coupling beta_N has gap at least .055/L in units of the level 0 spacing.

## About the number
- The coupling at level 0 is at least 2^224, so z*_L < .022 can be expected only for L of order exp(coupling/kappa_G). That is allowed by the construction, but it means that no computation at moderate L will settle it.
- It is implied by: the excited levels of the box of side 2t satisfy sum e^(-t E_i) <= .011. Expected for t about 2.1 divided by the root of the string tension (numerical).
- Eleven kinds of input were tried; none gives a method. Test for a new one: it must fail for compact U(1) in its Coulomb phase and for SU(2) in five dimensions at large beta. Steps 1 to 4 do not tell these apart in kind, except that the source needs a simple nonabelian group.
- We have no useful upper bound on z*_L for any L, and no evidence beyond the expected string tension.

## What this route no longer needs
The square-root comparison of two shapes, the one-step estimate for our own kernel, the many-step estimate for convex models, the repair bound and the robust average. They were replacements for step 4 of version 2. What each is still worth alone:
| note | alone |
|---|---|
| Two shapes from one cube + One step at fixed coarse field | an unconditional one-step estimate at weak coupling for every compact connected group, U(1) included. Correct as far as our referees see, no known use now |
| Many steps for convex models | a theorem about convex models; the U(1) part is a sketch |
| The repair bound | SU(2), a fixed number of steps only |
| A robust block average | a deterministic lemma, reusable |

## What this would not give
Uniqueness of the infinite volume limit, the axioms, other gauge groups in step 5, a statement at bare couplings other than beta_N, which depend on L, or a gap at every lattice coupling.

## Next, in order
1. Step 4: write out the transfer for the one block step (positivity of the Hessian and of the covariance, the energy inequality, the sizes of the expanded terms) on sides 1 : 2 : 2 : 2. We expect finite work without a new idea (C, not checked).
2. Step 5: only with a new idea. Do not repeat the listed ones.

## Credit
The box test, "one small box gives all larger ones", and the reduction to one box of fixed physical size were posted by others in October to December 2026 (Sussman and Alpoge; Francescato; Bhattacharjee and others; arhancanli; Lean versions by da Silva Junior and Ciampolillo). The construction is the work of the authors of the 2026 source and of its informalization. Ours: the list of what uses the cube, the adaptation to unequal sides (one subtraction rule, one index, the determinant lemma), and the write-up of 3a and 3b. The tree average, the prefactor and the chain expansions are in the source for cubes. We have not searched for a published version of the unequal-sides step.
