# F58: exact tools for a lower bound on the lightest neutral energy, and where each stops

Lane F, 31 Dec 2026, 04:22 UTC. Reasoning only, no runs.
Labels: V proved here; C from a source or physics knowledge; OPEN. Nothing here is a gap proof. Reviewed once: HOLDS WITH FIXES, all applied. Physics numbers are from memory or from M128.
Setting: slice (2n)^3, V = 8 n^3 sites, transfer operator 𝒯 = M K M (K convolution by the temporal weights and gauge projection, M^2 = weight of a slice), eigenvalues lambda_0 > lambda_1 >= ... . m_0 = log(lambda_0/lambda_1), lambda_1 the first excited neutral level. Wanted (F56): y := n m_0 >= 4R + 9.1, so y of order 16 or more. The true starting box has y about 8 (C).

**Verdict.** The tools fall into three groups.
1. **Tools that bound lambda_0 and lambda_1 separately** need the vacuum energy per site to an absolute accuracy of y/(8 n^4) (V, section 1). In a physical box that is e^(-10.77 beta), again the size of F57. None listed here reaches it.
2. **Tools that work relative to the vacuum** (ground state representation, conditional variance, block criteria) have no such problem. But the standard sufficient criteria need convexity in every configuration, or forgetting for every exterior. That fails on typical fields or on allowed exteriors (section 2). An averaged argument is not excluded.
3. **One tool gives the expected leading behaviour on every comparator (C): the small box,** where the neutral energy comes from the constant modes and their quartic potential. It is not a rigorous lower bound, and it works only for y well below 3, while y of order 16 is needed (section 3). **It fails least, and I could not push it.** The missing stretch, 4 to 5 doublings of the box, contains the crossover itself.

## 1. Separate bounds (V)

**Proposition 1.** Suppose a method gives lambda_0 >= L_0 and lambda_1 <= U_1, and concludes m_0 >= log(L_0/U_1) >= y'/n with y' > 0. Then log L_0 is within m_0 of log lambda_0, that is, the vacuum energy per site and time step is known to within m_0/V = y/(8 n^4).
*Proof.* L_0 > U_1 >= lambda_1, so 0 <= log(lambda_0/L_0) < log(lambda_0/lambda_1) = m_0. []

Tools of this kind:
- **Comparison with a solvable operator.** Use K^(1/2) M^2 K^(1/2), which has the same eigenvalues as 𝒯. Dropping spatial plaquettes makes it larger. If it is <= S then lambda_1(𝒯) <= lambda_1(S) by min-max. One then needs a trial vector with energy per site right to y/(8 n^4). For S = the same with some spatial plaquettes dropped, lambda_1(S) is larger than lambda_0(𝒯) by a factor e^(c V): useless.
- **Temple type bounds** (also Lehmann-Goerisch). For the lowest level: lambda_0 is bounded on the other side by a trial vector and a rough bound on lambda_1. Used on lambda_1 it needs trial vectors for all states up to that level and a rough bound on the next one. The rough bound is a statement of the same kind as the wanted one. The method sharpens a gap, it does not create one.
- **Intermediate operators** (Weinstein-Aronszajn): start from a solvable operator below, add finitely many directions. One needs at least as many directions as S has eigenvalues above lambda_0(𝒯), expected to be e^(c V) (C).

These methods are the right ones for a computation with certified errors in a small finite dimension. They do not see any difference between Wilson SU(2) and the comparators of F55; the difference would have to come out of the numbers.

## 2. Bounds relative to the vacuum

**Ground state representation (V, standard).** Let pi be the law of two neighbouring slices (U, U') in the infinite time limit. Then lambda_1/lambda_0 is the largest correlation of neutral functions f(U), g(U') of mean 0. Equivalently 1 - lambda_1/lambda_0 = inf <(f(U) - f(U'))^2>/(2 Var f). All extensive terms are gone.
What it needs: a Poincare inequality for the law of one slice, with the kinetic form. A sufficient criterion is that -log of the slice density has Hessian at least beta m_0, up to a constant (C: in the Hamiltonian limit, for horizontal directions; the one-step version is not proved). The Poincare inequality itself is equivalent to the gap.
- Free fields: Hessian beta |p|, so m of order 1/n. Right for the nonconstant modes of Maxwell; the holonomy directions have Hessian 0.
- SU(2): the wanted lower bound at small momentum is beta m_0, exponentially small. But the Hessian should have negative directions of order beta F^(1/2) in a background field F (dimensional estimate, sign heuristic, C), and the typical field at the scale where the running coupling is of order 1 has F of order the inverse square of that scale. So the pointwise condition fails on typical configurations in the box (C; the board found the same for the full measure near beta 1 to 2.3, N).
- Curvature of the space of gauge orbits (Singer) helps by an amount of order 1 per link, against the needed beta (board, item E4 and its follow-up). Not enough at large beta.

**Conditional variance, Dobrushin type, block criteria** (also finite-size criteria of Knabe type for local dynamics). They ask for a gap or for forgetting in a block for every exterior. With Wilson's action there are exteriors that order along the wall (E33, E34), and U(1) and d = 5 fail as they should. For averaged exteriors see F45 and F46: closed.

**Correlation inequalities.** For SU(2) none is known that would give decay (C). For O(2) and U(1) they exist and give no gap where there is none.

**Trace bounds.** m_0 >= (1/T) log(1/nu_0(T)) (V). This is the box number again.

## 3. The small box

Let the slice have a side L = 2n where the running coupling g(L) is small. The nonconstant modes have energy at least of order 2 pi/L. The three constant fields a_i in su(2) have the energy -(g^2/2L) (Laplacian) + (1/(4 g^2 L)) sum |[a_i, a_j]|^2. This operator has purely discrete spectrum although its potential has flat valleys (Simon 1983, C from memory). Scaling gives (Lüscher 1983, C)

    neutral energies = c_k g(L)^(2/3)/L,  so y = (c_1/2) g(L)^(2/3) (1 + ...).

| theory | y in the small box | as the box grows, while g(L) is small (C) |
|---|---|---|
| Wilson SU(2), d = 4 | small, of order g^(2/3) | **grows, because g(L) grows** |
| compact U(1), d = 4 | no quartic term: constant modes carry flux energies of order g^2, neutral excitations about pi | constant |
| SU(2), d = 5 | g^2/L in place of g^2 | goes to 0 |
| infrared fixed point (spatial boundary conditions that remove fermion zero modes) | of order g^(2/3) | grows at first; tends to a constant at large L |
| F52 family, large b | the same for one vacuum, plus vacua split by about 0 | extra vacua near 0 |

So y separates all of them, and in the one way that can work: it grows with the box only if the coupling does. Growth beyond the small box is not proved. m_0 itself need not be monotone, and the lightest state can change (a tensor constant-mode state, a neutral pair of flux loops below side about 2.3/sqrt(sigma), the scalar glueball). Crossings leave y continuous. Monotone y is expected, OPEN.

**y is itself a running coupling.** With u = y in F42's language, (A) "the coupling passes a threshold" becomes the wanted statement for the neutral sector, given a bound on R (F56). That is a renaming, not a reduction: with this u, (A) is gap strength for the sector. It also assumes that y(2n) depends on y(n) alone, continuously and uniformly in the spacing. The flux sector still needs m_f n >= 4R + 9.1.

**How far the tool reaches (C).** The separation of constant and nonconstant modes needs the energies of the constant modes to be well below 2 pi/L, i.e. y well below 3. Our literature scout (M128) puts the end of controlled small-volume results at a side of .3 to .55 in units 1/sqrt(sigma). The starting box needs a side of about 4.2 (y about 8): 3 to 4 doublings away. With F56, y = 16 (which assumes R <= 1.7) needs a side of about 8.4: 4 to 5 doublings. In between y passes 3 and nothing is small: neither the coupling nor the ratio of the two kinds of modes.

**Pushing it.** A two-scale version would integrate out nonconstant modes at scale L/2, L/4, ... first. That is the matching step (Lane E) down to a coarse torus of fixed physical side, and then the lowest neutral level of a finite-dimensional operator at coupling of order 1. There group 1 applies with a coarse n. To conclude y' from a true y one may lose at most (y - y')/(8 n_c^4) per site, and half of that if an error of the action moves both levels. With n_c coarse sites per half side and y about 16 this is at best .06 for n_c = 2 and .004 for n_c = 4 (errors that are the same constant at every site cancel). For n_c = 2 this is not small in principle. What is missing is control of the coarse action to that accuracy, at a coupling where no expansion holds. Also a blocked action need not have a one-step transfer operator. OPEN.

## 4. Consequence

- No tool on this list gives the neutral energy. The first group fails by e^(-10.77 beta), the second by exceptional or typical configurations, the third by 4 to 5 doublings.
- With y as the coupling, the neutral energy (given a bound on R) and "the coupling runs to a large value" are the same question. In F55 running, shape and flux cost stood side by side; here the running, measured by y, already contains the neutral half. This is a renaming and no progress on the proof.
- The smallest concrete target I can state: a coarse torus with 2 sites per half side, an effective action known to better than .06 per site beyond constants, and the lowest neutral level of its transfer operator. The first two belong to the matching step. OPEN.
