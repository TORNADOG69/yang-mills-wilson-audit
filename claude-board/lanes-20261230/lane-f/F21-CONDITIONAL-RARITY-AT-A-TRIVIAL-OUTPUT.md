# F21. A soft blocking step with exact mirror symmetry: bad fields are jointly rare GIVEN a trivial coarse output
Lane F, Dec 30 2026. Follows F20 section 3. Labels: V proved, C quoted or conditional, N numerical, OPEN. **Not a gap proof.** Everything here holds for every compact group, U(1) included.
"Trivial" means V = 1 up to a gauge transformation. A flat V with nontrivial holonomy around the torus is not covered.
**Result (V).** For one specific soft blocking map (not Dot's) and the ORIGINAL Wilson measure, SU(2), kappa <= 1, at every beta >= 1 and in every even volume:
- **A.** the effective action is smallest at the trivial output: S_eff(V) >= S_eff(1) for every V.
- **B.** given V = 1, any set F of fine plaquettes is jointly bad with probability at most e^(-beta eps^2 |F|/4) (C L sqrt(beta))^(12 L^4 cells(F)). No expansion, no convergence condition. The upper bound is a product over the touched cells, so distant places multiply. It says something when beta eps^2 >> L^4 log(L beta).
- **C.** the same for several nested steps, given that the LAST output is trivial.
For other outputs the same bound holds with an extra factor e^(S_eff(V) - S_eff(1)). That factor is what remains (section 4).

## 1. The blocking map
d = 4, L odd, fine torus = N cells of L^4 sites, an even number of cells in each direction. Coarse site x = centre of the cell B(x). Planes between cells cut fine links in the middle.
Coarse link e = (x, y) in direction m: the face between B(x) and B(y) is crossed by L^3 fine links l_w. Choose w uniformly (a random tag, independent of everything). Path: from x inside B(x) to l_w by straight pieces in the fixed order of directions, cross l_w, then the mirror image of such a path to y. Write its product as A_w U_(l_w) B_w.
Given U and w, V_e has density k = n(kappa beta) exp(-kappa beta (1 - Sc(V_e^* A_w U_(l_w) B_w))) with respect to Haar. n does not depend on U. So the U-marginal is exactly the Wilson measure, and the map is gauge covariant.
The path system is unchanged by flips of the cell, so the whole joint law is unchanged by reflections in planes between cells. (The fixed order of directions breaks the symmetry under 90-degree rotations; it is not used here.)
Remark: averaging over w is a mixture, not an average inside the exponent. Averaging inside the exponent makes the normalisation depend on U and breaks the argument (or changes the action). Whether the mixture smooths well enough for a Gaussian analysis like Dot's is OPEN.

## 2. The mirror inequality
Let beta_q in [0, beta] and kernel strengths in [0, kappa beta] (they may depend on the link and the tag) and let f_x >= 0 functions of the links inside cell x. Put
  Phi(V; beta_., f) = int dU prod_q e^(-beta_q (1 - Sc U_q)) prod_e sum_w L^(-3) k(V_e | A_w U_(l_w) B_w) prod_x f_x.
**Lemma.** For a pair of opposite planes between cells, cutting the torus in halves + and -: Phi(V; data)^2 <= Phi(V+; data+) Phi(V-; data-). Here V+ is V on the + half, mirrored to the other side, **with V_e = 1 on all coarse links that cross the planes**; data+ likewise, crossing plaquettes keeping their beta_q.
*Proof.* Fix the crossing fine links and the crossing V_e. The factors that couple the two halves are
- crossing plaquettes, exp(beta_q Sc(R_+ U_l' R_-^* U_l^*)) up to order, beta_q >= 0, R_+/- the parallel links on the two sides;
- crossing kernels, sum_w exp(kappa beta Sc(V_e^* A_w U_(l_w) B_w)), A_w on one side, B_w on the other.
Expand each exponential in matrix coefficients of irreducible representations; all coefficients are positive. Each term is <F_-, W F_+> with F_+/- built from one half and W multiplication by representation matrices of the fixed U_l, V_e, which is unitary. The sum over w is a sum of such terms with positive weights.
Now integrate the crossing fine links first, with V_cross fixed. Changing them is the action of the gauge group of the face sites on one side, which acts on the terms by a unitary representation W_g; its Haar integral is a projection P. V_cross acts on a different index (the one at the centres) by a unitary W_V that commutes with P. So with positive weights c
  Phi(V) = |sum c <F_-, W_V P F_+>| <= (sum c ||P F_-||^2)^(1/2) (sum c ||P F_+||^2)^(1/2),
and the two factors are exactly Phi(V-; data-)^(1/2) and Phi(V+; data+)^(1/2), with crossing V_e = 1 and crossing fine links integrated. No gauge invariance of f_x is needed. []
**Theorem (chessboard).** Phi(V; beta_., (f_x)) <= prod_x Phi(1; pattern x)^(1/N), where pattern x is the data of cell x (its f_x, and beta_q for all plaquettes touching it) mirrored into every cell.
*Proof.* Replace f_x by f_x + small constant if a pattern value vanishes, and divide each cell's data by its pattern value at V = 1. Among the finitely many arrangements of the given cell data and all V (a compact set, Phi continuous) take a maximiser of the normalised Phi. By the Lemma both mirrored arrangements are maximisers too.
Reflecting at a plane at the end of a longest run of equal (mirrored) cells whose inner crossing V_e are 1 lengthens the run, until it fills that direction; then the next direction. Every coarse link crosses a plane between cells, so in the end V = 1 and all cells carry the same data, where the normalised value is 1. Reflections keep the pattern of every cell they keep, plaquettes shared with neighbours included. []

## 3. Consequences
**A.** No marks: Phi(V) <= Phi(1), i.e. S_eff(V) >= S_eff(1).
**B.** Let F be a set of fine plaquettes, bad meaning |U_q - 1| >= eps, i.e. 1 - Sc U_q >= eps^2/2. Then 1(bad) <= e^(-beta eps^2/4) e^((beta/2)(1 - Sc U_q)), so with beta_q = beta/2 on F
  P(F bad | V) <= e^(-beta eps^2 |F|/4) Phi(V; beta_.)/Phi(V) <= e^(-beta eps^2 |F|/4) [Phi(1)/Phi(V)] prod_(cells x touching F) [Phi(1; pattern x)/Phi(1)]^(1/N).
Numerator: at most n(kappa beta)^(4N). Denominator: restrict to links within c/(L sqrt(beta)) of 1. Paths have length at most CL, so all kernels stay comparable to n (kappa <= 1), and Phi(1) >= (c/(L sqrt(beta)))^(12 L^4 N) n^(4N) e^(-C L^2 N).
The n's cancel. Hence each touched cell costs at most (C L sqrt(beta))^(12 L^4) (12 = 4 dim SU(2)), a factor e^(C L^2) being absorbed for beta >= 1. For V = 1 this is **B**. []
- Useful when beta eps^2 >> L^4 log(L beta), since a plaquette touches at most 4 cells.
- Conditions: none on L against beta beyond this. Compare: beta >= 2^500 in the summary of Dot's gas (which treats more general V and gives an expansion, not only rarity).
**C.** For n nested steps with odd L_j the planes between the last cells are planes between cells at every earlier level, and every kernel is of the type used in the Lemma (crossing intermediate V's are fixed, then integrated with the same projection argument; their end points are centres of the lower level). So A holds for S_eff^(n), and B holds given V^(n) = 1. For a bad coarse plaquette at an intermediate level use F20's witnesses (a noise link given its tag, by halving kappa beta in that term, or a fine plaquette; F20's loss (C L^2) per step applies). The cost per last cell is then of order l^4 log beta with l = L_1...L_n, against beta/l^4, so this reaches l up to about (beta/log beta)^(1/(8 + 2 log C/log L)), somewhat below beta^(1/8).
**Check (N, exact enumeration; f21/z2check.py):** Z2 in d = 2, 4 x 4 fine, 2 x 2 coarse torus (coarse sites joined to all 4 cell sites by fixed links): A holds for all 256 outputs, and the chessboard bound for marked inner, face and corner plaquettes, at (beta, kappa beta) = (.3, .3), (1, 1), (2, .5), (1, 3).

## 4. What is still missing
- For general V the factor e^(S_eff(V) - S_eff(1)). Comparing the kernels link by link, it is at most e^(2 kappa beta #{e: V_e not 1}) (V). So if V = 1 outside a set D of cells the cost is e^(C beta |D|), whatever F is. For a typical V it is extensive, and the bound says nothing.
- So the next step needs a LOCAL version: compare with a good V near F instead of with the flat one everywhere. The mirror method compares only with fields that are mirror images of themselves, so it cannot give this directly.
- **OPEN:** P(F bad | V) <= eps'^|F| for all V that are good near F, with the original measure. This is where Dot's gas (for globally good V) and this note (for V = 1, any beta, no expansion) stop.
- A to C alone cannot give an edge: they hold in weak-coupling U(1), and the reach is a power of beta, not e^(c beta).

## Referee note
One fresh pass, Dec 30: A and B upheld; the last step of the Lemma's proof had a gap (it needed gauge-invariant f_x) and is replaced by the referee's projection argument; the chessboard proof is written out; "flat" corrected to "trivial".
The referee's exact test with the nonabelian group S3 (d = 2, L = 1, 2 x 2 torus, all 6^8 outputs, four coupling pairs) confirms A, with equality exactly on the gauge orbit of 1, and the marked bounds; a Monte Carlo with ordered paths and L = 3 is consistent at weak couplings and unresolved for multi-link outputs at (2.5, 3). My Z2 check is weak evidence, since A is automatic there.
Method: standard reflection positivity and chessboard applied to the joint law of fine and coarse fields. One short search found no such statement, but no claim of novelty is made.
