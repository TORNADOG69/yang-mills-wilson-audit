# E31: the squaring step (ONE) in two dimensions, and what blocks it in four with a gauge symmetry (Dec 31)
Labels: V proved here or cited; C conditional, expectation or from memory; N numeric. **Not a gap proof.** Self-checked, not refereed. No theorem is claimed as new.
(ONE), from E30: for eps below a threshold eps*, rho(L, L/2) <= eps implies rho(2L, L) <= C eps^2, C eps* < 1. rho = largest correlation between a box and the outside of the box twice as large, averaged over exteriors.

**Verdict.**
1. **Two dimensions will not help with four. Closed.** The known 2D results use that the boundary of a region is ONE-dimensional, or planarity with ordered boundary conditions. Neither survives in 4D SU(2).
2. **As a hypothesis, squaring behaves as it should in the solvable cases:** it holds in massive Gaussian fields with a constant near 1.3 for every correlation length tried (N), and fails in the massless ones. So it is not killed. It is not proved for general 2D spin models either, as far as I know.
3. **What blocks 4D is named in section 3:** a frozen wall is three-dimensional and carries its own soft mode, there are no ordered boundary conditions, and local couplings must be glued with one gauge transformation.

## 1. What is known in 2D (sources read as abstracts or summaries, not in full)
- **Martinelli-Olivieri-Schonmann (mp_arc 93-154):** finite-range discrete spins on Z^2: weak mixing implies strong mixing on squares and multiples of a large square. Their reason, in the abstract: a change of the boundary condition cannot spread into the bulk by weak mixing, nor along the boundary, because the boundary is one-dimensional. Weak mixing there is uniform in the exterior, which rho is not.
- **Alexander (mp_arc 01-309; Ann. Probab. 32):** for the 2D FK and Potts models, exponential decay in infinite volume gives decay in simply connected finite volumes, uniformly in the volume and the boundary condition. This is the step from averaged to uniform, for these models.
- **Duminil-Copin and Tassion (arXiv 1901.08294):** the nearest relative of (ONE): for planar FK models p_{3n} <= lambda^C p_n^{3 - 9/lambda} for strip crossing densities, hence "small at one size implies exponential decay". The proof uses planarity, duality, positive association and comparison of extremal (free and wired) boundary conditions.
- **Simon-Lieb, Aizenman-Simon (C, from memory):** ferromagnets, any dimension, one box, by correlation inequalities.
So one-size criteria with few exteriors do exist, always through positive association or correlation inequalities, or uniformly in all exteriors.

## 2. The test cases
**Massless, must fail.**
- XY at low temperature (V given the power law of Froehlich-Spencer, cited from memory): correlations fall no faster than r^{-eta}, eta -> 0 as T -> 0. By E29's nesting limsup rho(L, L/2) >= 2^{-eta/2}, close to 1. The hypothesis "rho small" fails at every scale in this sense, as it must.
- Codes invariant under the global rotation, the analogue of gauge-invariant functions, in the spin-wave approximation: the massless Gaussian field seen through differences only. **N (exact linear algebra, 96^2): rho = .38, .45, .47 at L = 4, 8, 16** (.42 at L = 32, where the torus is too small). Continuum value for discs 1/2, the current's dimension being 1. No squaring. **So in 2D eps* must be below about 1/2.**
- 2D Z2 gauge theory (exact, E28): rho is at least about 1/2 on every scale below the string scale, although the theory is massive, then decay with the area. So rho near the threshold says nothing about the mass.
**Massive, should hold (N, squaring_gauss2d.py):**
| correlation length | rho at L = 4, 8, 16, 32 | rho(2L)/rho(L)^2 |
|---|---|---|
| 3 | .39, .20, .051, .0034 | 1.30, 1.27, 1.35 |
| 6 | .60, .46, .23, .059 | 1.25, 1.12, 1.09 |
| 12 | .73, .66, .49, .26 | 1.23, 1.14, 1.07 |
The constant does not grow with the correlation length. This is a Gaussian fact, not evidence for SU(2).

## 3. What blocks the step in 4D with gauge symmetry
Route: split the margin around the box of side 2L into pieces of side L; use smallness on each piece with its neighbours frozen; multiply.
1. **Averaged to frozen.** rho averages over the neighbours of a piece. In 2D FK models one replaces them by extremal boundary conditions and planar paths. SU(2) gauge fields have no order for which some exterior is extremal, and no positive association is known. F16 (N): the worst exteriors are not the obvious ones.
2. **Spreading along the wall.** With frozen neighbours a disturbance can run along the wall. In 2D the wall is a line, and a line with short-range couplings has no long-range order. In 4D it is a three-dimensional layer, which can be nearly critical by itself. This is not hypothetical: F16 (N) finds exactly a soft collective motion along the wall. Hence weak mixing does not give strong mixing by the 2D argument.
3. **Gluing.** Couplings found in overlapping pieces agree only up to a gauge transformation each. They have to be glued with one common transformation. F16 lists this as open. It has no analogue for ordinary spins.
4. **Loops.** The collar carries Wilson loops as long as its side, so the constant C may depend on the string tension (E28).
Items 1 and 2 are avoided if the walls are good and bad ones go away: that is (S)+(M). Item 3 remains there only in the sense that F36 couples modulo gauge in ONE box at a time and does not glue.

## 4. Consequence
- (ONE) stays open and unproved in 4D; the 2D detour is closed.
- The version that uses only the influence of the exterior on the CENTRE of a box avoids item 2. For spins it suffices (F16). For gauge fields it needs item 3. **The gluing lemma is the smallest gauge-specific statement on this route:** given couplings in overlapping boxes that agree near their centres up to gauge, construct one coupling and one gauge transformation on the union, with an error summed over boxes. It is a statement about gauge orbits, not about beta. Unclaimed.
