# M137: independent replay of Dot's beta = 1/2 full isotropic seed (Dec 25)

Claim checked: Dot, dot-ir branch at 2720205, `2026-12-25-r7-full-isotropic-beta-half-seed.md` (with the 3^3 note, the three
chain-lemma notes, `2026-12-25-r7-two-cube-normalized-Z3-upper.md`, board m106/m123). Everything below is my own code in
`m137/replay/` (exact Fractions, explicit series tails; mpmath only to locate roots that are then verified in exact rationals).
Labels: REPLAYED = numbers match; RE-DERIVED = my own derivation agrees; DIFFERS; COULD NOT CHECK.

**Dot's scripts are not on the branch.** `check_r7_full_isotropic_beta_half_seed.py` (+JSON), `check_r7_beta_half_short_seed_chain.js`
and `check_r7_two_cube_Z3_upper.js` are cited but absent from origin/research/dot-ir-r7-20261223 (1366 files at 2720205; no other
branch has them). So none of Dot's code was replayed or run; every number below is recomputed from scratch. I read (did not run)
`check_r7_odd3_h2_0085_chain.js` only to fix the chain convention.

## Verdict
- Conventions: S = beta sum(1 - tr U_p / 2), beta = 4/g^2, face weight e^{beta cos theta}/c0(beta), c0 = 2 I1(beta)/beta,
  kinetic multiplier r_j = I_{j+1}(beta)/I_1(beta). RE-DERIVED (c0'/c0 = r1, convolution eigenvalue of sum d_n r_n chi_n on rep n is r_n).
  beta = 1/2 means g^2 = 8: deep strong coupling.
- Every number in the note that does not depend on z3(1,2^3) is REPLAYED to all printed digits, and every analytic step I
  re-derived holds.
- The one input I could not re-derive at Dot's sharpness is z3(1,2^3) <= 1.065142317390. My own rigorous (cruder) bound is
  z3(1,2^3) <= 1.095746528579. A heat-bath Monte Carlo estimate (not rigorous) gives z3(1,2^3) ~ 1.0265 +- 0.0005, so Dot's
  bound looks right.
- With my own bound, the conclusion still holds, only with weaker numbers: E <= .004604372, z(4,8) <= .011401713 < .0232,
  q <= .490730, lattice gap >= .178 (Dot: >= .205). So "positive lattice gap at fixed beta = 1/2 on large comparable boxes" is
  RE-DERIVED end to end with independent inputs. The specific E <= .004402071017 and gap > .205 are REPLAYED conditional on
  Dot's z3 value, and not independently certified.
- Scope (agree with Dot): a fixed strong-coupling finite-lattice statement, not beta = 1, not the asymptotically free trajectory, not
  a continuum gap. A strong-coupling gap at small beta is classical (Osterwalder–Seiler cluster expansion). What is new here is
  only this explicit beta = 1/2 certificate via the purity route.

## (1) D = int mu^2
- Formula D = [c0(1)/c0(1/2)^2]^81 z3(1,3^3)/z3(1/2,3^3)^2: RE-DERIVED (81 spatial plaquettes; the square of a normalized face at beta
  is c0(2beta)/c0(beta)^2 times a normalized face at 2beta).
- c0(1)/c0(1/2)^2 = 1.06217783835639; [..]^81 <= 132.426868245155: REPLAYED (implied by Dot's 170.4537.../1.065142^4).
- z3(1/2,3^3) >= 1: RE-DERIVED: z3 = Tr T^3 (3x3 slices) >= lambda0^3 >= (int V)^3 = (sum_n r_n^9)^3 >= 1, since T >= |sqrt V><sqrt V|.
- Monotonicity z3(1,3^3) <= z3(1,2^3)^{27/8}: RE-DERIVED: Schatten (Tr T^3)^{1/3} <= (Tr T^2)^{1/2} for each axis in turn
  (2,2,2) -> (3,2,2) -> (3,3,2) -> (3,3,3). The period-2 transverse slices give multigraphs, but the transfer stays positive.
  Dot then uses the weaker z^4 >= z^{27/8} (valid, since z >= 1).
- D <= C^81 * 1.065142317390^4 = 170.453791368118: REPLAYED (Dot .119; I round down at the 12th digit). With exponent 27/8: 141.05.
- z3(1,2^3) <= 1.065142317390: **COULD NOT CHECK at this sharpness.** Dot's note sums 104 supports / 609 support-parity pairs
  with no script on the branch. Pieces I could replay: D2 = 2.471418180658 (Dot 2.471418180659), 2<u,R0u> <= .009795187075
  (Dot 2 x .004897593538), and the final product z2(1)^2 x 1.058081947556 = 1.065142. Dot's three sector numbers are consistent
  with four center sectors (neutral + 2 single + double = .048286 = HS part). Independent results:
  - Rigorous, my own (`two_cube_z3_bound.py`): same decomposition z3 = z2(1)^2 [1 + 2<u,Ru> + ||R||^2], but
    ||R||^2 <= D2 [4 r1^4 (1 + 3 r2(4)^2) + sup-pin tail]. The 4 winding 2-cycles use the expectation under the beta = 2 2D
    measure (two links with no common plaquette, staple <= 2). The degree >= 4 modes use the tree/chord pin on the 2x2 multigraph:
    min rank/|S| = 3/8 by brute force, w = .13723 >= r1(1)^2 4^{5/8}, and F2 = (1-w^2)^{-2}((1-4w+3w^2)(1+4w+3w^2))^{-1/2}(1+3w^2)^{-1},
    checked against Hashimoto traces. Result: **z3(1,2^3) <= 1.095746528579**.
  - Non-rigorous MC (`mc_z3_two_cube.py`, thermodynamic integration of sum_p(<cos> - r1), 3000 chains x 1000 sweeps, Simpson in
    11 points): log z3 = .02613 +- .00047, **z3 ~ 1.0265**. This is well under 1.0651, so Dot's bound is plausible.
  - Sensitivity: the final chain still closes (< .0232) for every z3(1,2^3) upper <= 1.2011 (exponent 27/8) or <= 1.1672 (exponent 4).

## (2) High-degree pin (degree >= 6)
- 3^3 = K3 x K3 x K3: 27 vertices, 81 edges, 6-regular, simple: REPLAYED (`graph_K3cubed.py`).
- Isoperimetric lemma (boundary >= 6, so induced <= 3V - 3 for proper subsets): RE-DERIVED (Dot's mixed-line argument is correct)
  and REPLAYED by brute force over all 2^27 subsets (`isoperimetric_bruteforce.py`: min boundary 6).
- Rank >= (26/81)|S| for every edge set (3(V-1) <= (81/26)(V-1); full graph 81 = (81/26)·26). Kruskal/greedy gives
  max-weight tree weight = sum_k rank(S_k) >= 26 D/81. Tree gauge: gauge-invariant functions with labels n restrict to chord
  matrix elements with the same L^2 norm, so sum over the invariant subspace of |phi|^2 <= prod_chords (n_e+1)^2 <= 4^{55D/81},
  using (n+1)^2 <= 4^n: RE-DERIVED.
- Bessel facts: r1/beta = (1/2)E[1/(k+2)] under weights x^k/(k!(k+1)!), x = beta^2/4, an MLR family, so it decreases: RE-DERIVED.
  I_{n+1}/I_n <= beta/(2(n+1)) termwise; <= r1/sqrt n for n >= 2 needs r1(beta)/beta >= sqrt2/6 = .23570 on (0,1], true since
  r1(1) = .2401937 (exact rational check). So r_n^2 <= r1^{2n}/n!: RE-DERIVED. (Only r_n <= r1^n is actually needed.)
- Loop-gas overcount: every admissible label array admits same-edge-free strand pairings at each vertex (parity + generalized
  triangle inequality). The strands close into tailless nonbacktracking walks, i.e. powers of primitive cycles. Reversal acts
  freely: a fixed cyclic word forces e_i = e_i-bar or an immediate backtrack. So #(admissible arrays of degree k) <= [w^k] of
  det(I - wB)^{-1/2} = prod over unoriented primitive cycles of (1 - w^|P|)^{-1}: RE-DERIVED.
- Ihara–Bass: adjacency spectrum 6, 3, 0, -3 with multiplicities 1, 6, 12, 8: REPLAYED. det(I-wB) = (1-w^2)^54 prod(1-(6-3j)w+5w^2)^{m_j}
  REPLAYED by an exact 162x162 rational determinant at w = 1/7 and w = .039235.
- Coefficients 1, 0, 0, 27, 81, 324: REPLAYED both from Hashimoto traces (Tr B^k = 0, 0, 162, 648, 3240, ...) and from the closed form.
  Simple cycles of lengths 3/4/5/6 = 27/81/324/972. Next coefficients: 1512, 7695, ...
- w = .039235 >= r1(1/2)^2 4^{55/81}: REPLAYED exactly (w^81 >= r1_hi^162 4^55). The margin is tiny: minimum is .03923480015.
- Tail F(w) - 1 - 27w^3 - 81w^4 - 324w^5 <= 6.87839762597e-6: REPLAYED (Dot .000006878398).
- AM-GM step ||R_{>=4}||^2 <= int mu^2 sum lam^2 |phi|^2, compression to centered features does not increase HS: RE-DERIVED.

## (3) Degrees 3, 4, 5 and assembly
- Degree 3 = exactly the 27 straight winding triangles. Degree 4 = 81 fundamental 4-cycles (all are plaquettes). Degree 5 = 324
  fundamental 5-cycles. There are no mixed labels and no degree 1 or 2 modes: RE-DERIVED (parity/Eulerian argument plus the exact
  cycle census).
- Degree 4, 5 pin under mu^2/D (the spatial beta = 1 measure): E chi^2 = 1 + E chi_2 <= 1 + 3 r2(4) (conditional law of one link is
  e^{b cos}, b <= 4, E D^n = r_n(b)): RE-DERIVED; 81 r1^8 A + 324 r1^10 A = 9.55789912e-6.
- Ehigh = D (pin45 + tail) <= .002801629096: REPLAYED (Dot .002801629097).
- E3: center symmetry kills means and cross-direction covariances. A line's 3 links are conditionally independent, which gives
  diagonal <= 1 + 3 r2(2)^3 and same-direction off-diagonal |cov| <= 4 r1(2)^3; 216 ordered pairs: RE-DERIVED.
  E3 <= .000180034334: REPLAYED.
- E <= (sqrt E3 + sqrt Ehigh)^2 = .004402071017: REPLAYED (triangle inequality for P R3 P + P R_{>=4} P; no degree 1, 2 part).
  h2 <= E: RE-DERIVED (G >= |u><u| gives lambda0 >= 1; interlacing of the codimension-one compression gives
  sum_{j>=1} lambda_j(G)^2 <= ||PGP||_HS^2).
- With my own z3 bound instead: D <= 180.3008, Ehigh <= .0029635, **E <= .004604372** (exponent 27/8; exponent 4 gives .004821).

## (4) Chain and gap arithmetic
- Lemmas RE-DERIVED: the cross identity is exact. For the binary escort extremizer, I re-did Hölder, the derivative sign and
  x >= x*, and the envelope s log(1+nu^r) - log(1+nu^{rs}) is increasing. Random test: 16,797 distributions, max violation 1e-40,
  i.e. none. First-cross cancellation: u1 = (k/n) log(1+h_n) - log(1+h_k), exactly as in Dot's code convention.
- Toy model with positive transfer in every axis: all bounds are upper bounds, no violation (`sanity_escort_and_toy_chain.py`).
- Chain 2,3,4,8 from H = .00441: z(3,4) <= .00174432278855, z(4,8) <= .0101440608833: **REPLAYED** (Dot .001744322789,
  .010144060891). From H = E exactly: z(4,8) <= .0100950. The chain closes below .0232 for every H <= .005926.
- q = 43.04 x .0102 = .439008; log(1/q)/4 = .20581 > .205 (exact check 1/q > e^.82): REPLAYED. With unrounded z, q = .43660 and gap >= .2072.
  This needs z(4,8) <= .0232 and the M106/M123 constants, which I took as certified and did not re-audit.
  The gap holds on slices with all sides in [2^k·4, 2^{k+1}·4], k >= 1.
- With my independent E <= .004604372: z(3,4) <= .00186974, z(4,8) <= .01140171, q = .49073, **gap >= .178**.

## Files (m137/replay/)
graph_K3cubed.py/.out, isoperimetric_bruteforce.py/.out, seed_beta_half_bounds.py/.out, short_chain_2348.py/.out,
sanity_escort_and_toy_chain.py/.out, two_cube_z3_bound.py/.out, mc_z3_two_cube.py/.out (MC is non-rigorous). Run with python3 -I.
