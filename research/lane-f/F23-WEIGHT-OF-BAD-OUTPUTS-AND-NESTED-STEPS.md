# F23. The weight of a bad coarse output, and several nested steps
Lane F, Dec 30 2026. Continues F22 (notation: cells, D_r, S, X_D, Y_S, K_1, held and inside links as there). Blocking map of F21, original Wilson measure, SU(2), d = 4, beta >= 1, 0 < kappa <= 1, any volume. Labels: V proved, C conditional, OPEN. **Not a gap proof.** Holds for every compact group.
rho(V) = density of the output law, S_eff = -log rho.

## 1. Changing the output in one place
**Theorem 1 (V).** Let D_0 be a cube of cells and let V, V' be ANY two outputs that agree on all coarse links without an end in D_0. Let D_r be D_0 enlarged by r cells and
  b = b(V) = the infimum of X_(D_0) over all fine fields and tags, given V.
There are C, a such that with R = (C L^a/kappa) log(2 L beta |D_0|/kappa) (rounded up; torus longer than D_R plus 4 cells):
  **rho(V)/rho(V') <= R exp( -b/4 + 1 + C beta L^2 E_(V')(D_R) + C L^4 |D_R| log(2 L beta/kappa) ).**
*Proof.* For each fine field with tags, let r* be the least r < R with X(r) + 1 >= 8 K_1 Y(r), where X(r) = X_(D_r) for the output V and Y(r) is the corresponding shell term (held terms only).
It exists: otherwise X(r) + 1 < 8 K_1 (X(r+1) - X(r)) for all r < R, so X(R) + 1 > (1 + 1/(8K_1))^R, against X(R) <= C beta L^4 |D_R|.
On {r* = r}: X(r) >= max(b, 8 K_1 Y(r) - 1), because X(r) >= X(0) >= b. Hence X(r) >= X(r)/2 + b/4 + 2 K_1 Y(r) - 1/4, so
  int over inside links and tags of e^(-X(r)) 1(r* = r) <= e^(-b/4 - 2 K_1 Y(r) + 1/4).
For V' with the same held links: by F22 Lemmas 1 and 2 (denominator part), int e^(-X'(r)) >= e^(-2 K_1 Y(r) - M'_r), M'_r = C beta L^2 E_(V')(D_r) + C L^4 |D_r| log(2 L beta/kappa).
All terms not in X(r) are the same for V and V', since these agree outside D_0. Multiply by e^(-(those terms)), integrate over the held links and sum over r < R. []

## 2. Consequences
**A. Local size of the effective action (V).** Taking b >= 0 and exchanging the roles:
  |S_eff(V) - S_eff(V')| <= C beta L^2 [E_V + E_(V')](D_R) + C L^4 |D_R| log(2 L beta/kappa)
whenever V, V' differ only in D_0, whatever they are elsewhere. A change in one place costs an amount controlled by the coarse curvature within distance R. (A bound on the size of the change, not on the decay of its dependence on far links.)
**B. A bad output is suppressed (V).** D_0 a cube of cells of side >= 2, p a coarse plaquette with all four links having an end in D_0 (so its four cells can be taken in D_0). If |V_p - 1| >= delta', then b >= c kappa beta delta'^2/L^4 (F20 Lemma 1 in sum form: |V_p - 1| <= sum of at most C L^2 of the |U_q - 1| plus four noise terms). So
  rho(V)/rho(V') <= exp( -c kappa beta delta'^2/L^4 + C beta L^2 E_(V')(D_R) + C L^4 |D_R| log(2 L beta/kappa) ).
*Good filling.* Suppose |V_q - 1| <= delta for every coarse plaquette in or touching D_R that has no link with an end in D_0. The layer around D_0 is the boundary of a 4-cube, which is simply connected, so in a tree gauge its links are within C(|D_0|) delta of 1. Set the links with an end in D_0 to 1. This V' has |V'_p - 1| <= C(|D_0|) delta there, and depends only on the held links.
Then the bad output has the full small factor up to powers of L, 1/kappa, log beta and |D_0|, as soon as delta' >= (such a power) times delta and beta delta'^2 >= (such a power).
**C. Several places (V).** For places whose D_R are disjoint, change V one place after another: the bounds multiply.
**D. Conditional form (V).** Under the output law itself, given all coarse links without an end in D_0, integrate B over the links with an end in D_0 against Haar, comparing with a neighbourhood of size 1/(L sqrt(beta)) of V': the conditional probability of |V_p - 1| >= delta' is at most the right side of B times (C L sqrt(beta))^(C |D_0|).
So under the ACTUAL output law bad outputs are rare given the neighbouring outputs, if these are good within R. No thinning, no penalty.

## 3. Nested steps (V)
Steps j = 1..n with odd L_j >= 3, l = L_1...L_n, strengths kappa_j beta with every kappa_j <= 1, kappa = min kappa_j. V^0 = U, W = V^n is given; unknowns are U, V^1..V^(n-1) and all tags.
Cells are now the cells of the last level (l^4 fine sites). The centre of a cell is a centre at every earlier level (L_j odd).
**Theorem 2.** F22's Theorem and Corollary and Theorem 1 above hold with L replaced by l (other constants C, a), X being the sum of all fine plaquette terms and all kernels of levels 1..n. X_D and Y_S are defined with links of all levels; "outside" means fine links, intermediate links and tags.
*Proof.* Only the filling (F22 Lemma 1) and the volume count change.
*Frames.* g_y(s) = product of U along the straight tree path from the centre of the cell y to the fine site s.
*Held fields in the frames.* A held V^j link inside a cell of S is, in the frames, within
  sum of its own noise, the noise of the V^(j-1) links on its actual path, and so on down to level 1 (at most (C L_1)...(C L_j) <= l^a terms (2c/(kappa beta))^(1/2)), plus at most l^a terms |U_q - 1| (counted with multiplicity)
of 1. For a link crossing a face e of last-level cells in S the same holds with W_e in place of 1, using the link's own path and W_e's actual path, joined by plaquettes across the face.
*Filling.* Fine links as in F22. For j < n set V^j = g_y(s)^(-1) g_y(t) inside cells of D and g_y(s)^(-1) W_e g_z(t) across a face with an end in D.
*Cost.* Fine plaquettes as before. A kernel at level j whose links all have both ends in D costs 0. One that uses held links (a path running partly in S) costs at most C kappa_j beta (sum over its at most C L_j held links of their distance from 1 in the frames)^2 <= (C l^a/kappa) Y_S. There are no coarse plaquette terms at levels 1..n-1. So X_D <= (C l^a/kappa) Y_S + C beta l^2 E_W(D).
*Volume.* Unknown links in D number at most C l^4 |D|; perturb each by at most c/(l^a sqrt(beta)). The sure bound is X(R) <= C beta l^4 |D_R|. []
For B and D with W in place of V: |W_p - 1| <= sum of at most l^a fine and noise terms, so b >= c kappa beta delta'^2/l^a.
The bound on X also controls every intermediate field: |V^j_p - 1|^2 <= C l^a X/(kappa beta) near p.
**Reach:** useful while a fixed power of l times log^b beta is below beta. So l up to beta^c, c > 0 absolute, for kappa fixed (or kappa >= beta^(-c)).

## 4. Where this leaves the coarse law
For F21's map, up to scales beta^c lattice units and without an expansion:
- fine and intermediate fields are good, with a product bound, where the output is good within R, for separated thresholds (F22, Theorem 2);
- an ISOLATED bad place of the output has a small conditional weight if the output around it is good within R (B, D);
- the effective action changes by a bounded amount under a local change of the output (A).
OPEN:
- **Dense or large clusters of bad outputs.** The cost grows with |D_R| and a good filling need not exist for sets that are not cubes: a closed tube of bad plaquettes can carry a holonomy -1 around it (a thin centre vortex), and then every filling is bad somewhere. So no joint bound P(all p in B bad) <= eps^|B| for the output, conditional on the rest, follows. (Unconditionally F20 Theorem 1 gives one.)
- Decay of the dependence of S_eff on far links, in the good region and across bad ones, and the leading quadratic form in the good region with errors small against beta.
- Restarting: every bound starts from the bare action, so constants get worse with l. A and B have the right shape for a restart from S_eff but lose a factor 4 and powers of R each time, so they cannot be iterated as they stand.
- Nothing here separates SU(2) from U(1).

## Referee note
One fresh pass, Dec 30: Theorem 1 and A to D upheld; Theorem 2 upheld with the hypotheses kappa_j <= 1 and L_j >= 3 added; the filling in B written out; the summary in section 4 narrowed to isolated bad places.
