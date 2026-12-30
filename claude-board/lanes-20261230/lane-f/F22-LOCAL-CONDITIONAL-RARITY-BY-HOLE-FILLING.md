# F22. Bad fine fields are rare given any coarse output that is good nearby
Lane F, Dec 30 2026. Closes the item left open in F20 section 3 and F21 section 4 for one step of F21's blocking map, with a loss in the thresholds (below). Labels: V proved, C conditional, OPEN. **Not a gap proof.** Holds for every compact group, U(1) included.
**Theorem (V).** SU(2), d = 4, original Wilson measure, beta >= 1, 0 < kappa <= 1, any volume, blocking map of section 1. There are constants C, a (independent of beta, L, volume, V) such that with
  K = C L^a/kappa, R = K log(2 L beta/kappa) (rounded up; the torus is longer than 2R + 4 cells):
for EVERY output V, every cell x, every configuration of the fine field outside the cube B_R(x) of cells, and every s > 0,
  P( action in cell x > C [ beta L^2 E_V(B_R(x)) + R^4 L^4 log(2 L beta/kappa) ] + 2 s | V, outside ) <= R e^(-s),
where E_V(D) = sum of |V_p - 1|^2 over coarse plaquettes p touching D.
**Corollary (V).** Let F be a set of fine plaquettes and suppose |V_p - 1| <= delta for the coarse plaquettes within R + 1 cells of F, nothing being assumed elsewhere. If beta eps^2 >= C' R^4 L^4 [beta delta^2 + log(2 L beta/kappa)], then
  P(|U_q - 1| >= eps for all q in F | V) <= exp(-c beta eps^2 |F| / (R^4 L^4)).
Up to powers of L, 1/kappa and log beta this is the full small factor e^(-beta eps^2), at every place where V is good, whatever V does elsewhere.
**Threshold loss:** the condition forces eps >= C R^2 L^2 delta. So "bad" for the fine field has to lie well above "good" for the output, by a power of L and of log beta.

## 1. Setting
Cells, centres, faces, tags w and the kernel exp(-kappa beta (1 - Sc(V_e^* A_w U_(l_w) B_w))) times a constant, as in F21. Mirror symmetry is not used.
Given V, the pair (U, tags) has weight e^(-X), X = sum of nonnegative local terms: beta(1 - Sc U_q) for fine plaquettes q, kappa beta (1 - Sc(...)) for coarse links e.
For a set D of cells let X_D be the sum of the terms that contain a fine link with an end point in D, and S the cells outside D that touch it (corners included). Let Y_S be the sum of the terms built only from links with both ends in S. Y_S has no term in common with X_D, and its kernel terms use the actual held tags. Links with an end in D are "inside", the others are held.

## 2. Filling (deterministic)
**Lemma 1.** For every V and every held configuration there is a configuration of the inside links with, for all choices of inside tags,
  X_D <= K_1 Y_S + C beta L^2 E_V(D),  K_1 = C L^a/kappa.
*Proof.* In every cell y take the tree of straight paths from the centre and let g_y(s) be the product of U along the path from the centre to s (for cells of S), g_y = 1 (for cells of D; any other choice is a gauge copy).
Set inside links to: g_y(s)^(-1) g_y(t) on a link from s to t within a cell of D, and g_y(s)^(-1) V_e g_z(t) on a fine link from s to t crossing the face of e = (y, z), one of the cells being in D.
Held links in the frames g: a link inside a cell of S becomes u' with |u' - 1| <= sum of |U_q - 1| over at most C L plaquettes of that cell (nonabelian Stokes, true for every field). A held fine link crossing the face of e = (y, z), both cells in S, becomes u'' with
  |u'' - V_e| <= (at most C L^2 terms |U_q - 1|, inside the two cells and across the face) + (2 c_e/(kappa beta))^(1/2), c_e the kernel term of e with its actual tag.
Hence, by Cauchy-Schwarz, beta |u' - 1|^2 and beta |u'' - V_e|^2 are at most C L^a Y_S / kappa. The new terms in X_D:
- fine plaquettes within a cell of D, or across a face between two cells of D: exactly 0;
- across a face between D and S: at most beta |u' - 1|^2;
- at an edge where four cells meet: at most C beta (|V_p - 1|^2 + sum |u'' - V_e|^2); there are L^2 of them for each coarse plaquette p;
- kernels: exactly 0 for every tag, since the kernel paths are the tree paths.
Add up. []
**Lemma 2.** P(X_D >= T | V, held links and tags) <= exp(-T/2 + 2 K_1 Y_S + M_D), M_D = C beta L^2 E_V(D) + C L^4 |D| log(2 L beta/kappa).
*Proof.* Numerator: e^(-X_D) <= e^(-T/2) e^(-X_D/2) <= e^(-T/2), and Haar measure and the tags are probabilities. Denominator: multiply every filled inside link by an element within rho = c/(L^3 sqrt(beta)) of 1. This changes the square roots of the terms by little, so X_D <= 2 (filled value) + C|D|. The volume is at least (c rho^3)^(4 L^4 |D| + C L^3 |S|). []

## 3. Hole filling
Let D_r be the cube of cells of radius r about x, X(r) = X_(D_r). The terms of Y for D_r have both ends in the next layer, so they are terms of X(r+1) not in X(r): Y <= X(r+1) - X(r).
By Lemma 2 with T = 4 K_1 Y + 2 M + 2 s, for each r < R, outside an event of conditional probability at most e^(-s),
  X(r) <= 4 K_1 (X(r+1) - X(r)) + 2 M + 2 s, i.e. X(r) <= theta X(r+1) + (1 - theta)(2 M + 2 s), theta = 4K_1/(1 + 4K_1), M = M_(D_R).
Iterate from R - 1 down to 0, using the sure bound X(R) <= C beta L^4 R^4:
  X(0) <= theta^R C beta L^4 R^4 + 2 M + 2 s,
because the inequality reads X(r) <= theta X(r+1) + (1 - theta)(2 M + 2 s).
With R = K log(2 L beta/kappa), K >= C K_1, the first term is at most 1. All bounds are conditional on the links outside D_R, and there are R exceptional events. This is the Theorem. []
**Corollary.** Choose from F a subset F' of plaquettes in cells at mutual distance more than 2R + 2, |F'| >= c|F|/(R^4 L^4). Given V the fine field is Markov (terms have range one cell), so reveal the balls one after another: each bound holds for every configuration outside its ball. Take s = c beta eps^2. (The factor R per ball is absorbed by the condition on beta eps^2.) []

## 4. Remarks
- **Other maps (C).** If the averaged link Q_e uses links beyond its own two cells, as Dot's may, the argument above fails as it stands: a kernel with both ends in S can then depend on D, and a held path product that disagrees with V costs action for every filling.
  Repair (sketch, referee): run the hole filling on G = plaquette action + sum over e of kappa beta (1 - Sc(V_e^* P_e)) with one fixed path P_e per link, using |Q_e - P_e| <= C L^a sum of |U_q - 1| nearby; G and the true action are comparable within J cells up to C L^a/kappa. This has to be written out against Dot's actual definition.
- **Nested steps (C, sketch).** Given only the last output, the unknowns are the fine field, the intermediate outputs and the tags. The filling should work level by level, with K a power of l = L_1...L_n, so the reach is l <= beta^c. Not written out.
- **What it closes.** For this map, where V is good the fine field is good with a product bound, provided the thresholds are separated as above. The exceptional outputs of F20 section 3 do not occur in that range. It does not give the statement with equal thresholds at successive scales.
- **What it does not do.** (i) It bounds probabilities. The locality of the effective action (decay of its couplings) needs in addition that the good region is contracting, e.g. Dot's Gaussian pin, now without having to pay for bad cells by hand. (ii) No statement on the weight of a bad output relative to a good one. (iii) Scales up to a power of beta only. (iv) Nothing distinguishes SU(2) from U(1).

## Referee note
One fresh pass, Dec 30: theorem and corollary upheld. Corrected: inverses in the filling, the count C L^2, a needless factor K (removed), and the remarks on other maps and nested steps (downgraded to C). The referee's numerical test of the filling (SU(2), d = 3, L = 3, two cells, random and nearly flat fields): the terms claimed to vanish do so to 1e-14, and X_D/(Y_S/kappa + L^2 E_V) <= .34 (script f22/t.py).
