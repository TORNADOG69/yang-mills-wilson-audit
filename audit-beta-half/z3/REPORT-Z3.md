# M137/z3: independent rigorous bracket for z3(1, 2^3) (Dec 25)

Object: 3D SU(2) Wilson, S = beta sum_p (1 - tr U_p/2), beta = 1, periodic 2x2x2 (8 sites, 24 links, 24 plaquettes),
each face weight exp(beta cos th)/c0(beta), c0 = 2 I1/beta, so f = sum_n d_n r_n chi_n, r_n = I_{n+1}/I_1 (n = 2j).
Own code only (z3_bound.py, exact Fractions, interval arithmetic, explicit tails). Dot's code was not read or run;
the note 2026-12-25-r7-two-cube-normalized-Z3-upper.md was read for its claim only.

## Result (PROVED, computer-assisted, exact rational arithmetic)
  **1.026865420522 <= z3(1, 2^3) <= 1.034138138821**
- The upper bound is below Dot's 1.065142317390 (margin .0310). So Dot's claimed bound is TRUE (it follows from ours).
  Dot's 609-pair census itself is not replayed; we prove a stronger number by a different route.
- Below the earlier board bound 1.095746528579.
- Consistent with the earlier non-rigorous MC 1.0265 +- .0005 (our rigorous lower bound sits .8 sigma above its centre).

## Exact identity used (re-derived)
Temporal gauge on the 2-slice torus: z3 = Tr(mu K mu K P) on the gauge-invariant L^2 of the slice graph Gamma
(2x2 periodic: 4 vertices, 8 edges, every neighbour pair joined by 2 distinct links). K = prod_links (convolution by f)
has eigenvalue lam_a = prod_e r_{n_e}(1) on a spin network phi_a with edge labels n_e. Hence
  z3 = z2(1)^2 * TrG2,  TrG2 = sum_{a,b} lam_a lam_b M_ab^2,  M_ab = <phi_a, mu2 phi_b>,
mu2 = prod_{4 spatial plaquettes} f / z2(1). Every term is >= 0. Geometry check: 4+4 spatial + 8+8 temporal plaquettes = 24.

## Exact 2D inputs (2x2 torus, row transfer T2 = sum_k r_k^2 |chi_k><chi_k| on the row Polyakov holonomy h)
z2(b) = sum r_k(b)^4: z2(1) = 1.003330852999, z2(2) = 1.035514530847; D2 = ||mu2||^2 = (c0(2)/c0(1)^2)^4 z2(2)/z2(1)^2
= 2.471418180658 (agrees with Dot's 2.471418180659 and the replay).
- e = E[chi_1(h)] = sum_{k>=1} r_k^4 / z2 = .003319795249 (beta = 1); .034296506509 (beta = 2, the measure mu2^2/D2).
- c = E[chi_1/2(h_0) chi_1/2(h_1)] = Tr(M T2 M T2)/z2 = 2 sum r_k^2 r_{k+1}^2 / z2 = .115180008480.
- P = E[chi_1/2(U_p)] = sum_k ((k+2) r_{k+1} + k r_{k-1})/(k+1) r_k^3 / z2 = .486521069072 (torus gluing).
Non-rigorous 2D Metropolis sanity (mc_2d_sanity.py): P, e, c = .48646, .00345, .11462 (s.e. ~3e-4). Agrees.

## Bounding scheme (each step an inequality between nonnegative sums)
Label arrays on Gamma by degree sum n_e (all even; Gamma is bipartite): 1, 0, 4, 0, 26, 0, 92, 0, 299, ... (direct
enumeration to degree 16, admissibility = parity + triangle at each 4-valent vertex). Degree 2 = the 4 winding
2-cycles W (lam = r1^2). Degree 4: 16 four-cycles (4 are plaquettes), 4 doubled windings, 2 parallel winding pairs,
4 figure-eights. Center symmetry Z2 x Z2 (sign flip of the dir-1 links at x = 0, resp. dir-2 at y = 0) kills every
M_ab with odd combined charge; the neutral degree-4 arrays are exactly the 4 plaquettes, 4 doubled windings, 2 pairs.
TrG2 = 1 + 2A + B, A = sum_{b!=0} lam_b M_0b^2, B = sum_{a,b!=0}.
- A: degree-4 neutral part exactly 4 r1^4 P^2 + 4 r2^2 e^2 + 2 r1^4 c^2; degree >= 6: lam <= r1^6 (r_n <= r1^n, termwise
  Bessel ratio) times Parseval remainder D2 - 1 - (degree-4 part). 2A <= .006670930727.
- B_WW exact: 4 r1^4 ((1+e)^2 + c^2) = .013579114893 (Gram of the 4 windings: diag 1+e, same-direction c, cross 0).
- 2 B_WX <= 2 * 4 r1^2 * r1^4 * (D2 (1 + e(beta=2)) - (1+e)^2 - c^2) = .002360071977 (Parseval, Lam_X = r1^4 >= r2^2).
- B_XX (degree >= 4 both) <= sum_a lam_a^2 ||mu2 phi_a||^2 (AM-GM) <= D2 sum_L lam_L^2 pin(L) = .004673164741, with
  pin(L) = min over the spanning trees of prod_chords (n_c+1)^2 >= sup_U sum_{a in L} |phi_a(U)|^2 (tree-gauge reproducing
  kernel). Exact per-array sums to degree 16; degree > 16 by #arrays <= C(k+7,7), lam^2 pin <= w^k, w = .13723
  (w^8 >= r1^16 4^5, min rank/|S| = 3/8): tail <= 1.8e-10.
- Lower bound: TrG2 >= 1 + 2(degree-4 part of A) + B_WW (drop nonnegative terms).
TrG2 in [1.020058771758, 1.027283282338]; times z2(1)^2 (outward), rounded outward at 12 digits.

## Truncations and tails (all explicit)
Bessel series 61 terms + geometric tail; r_n tables to n = 30; 2D sums to k = 25 with tail from
I_{n+1}(x) <= (x/2)^{n+1} e^{x^2/4}/(n+1)!; label arrays to degree 16 then the crude C(k+7,7) w^k tail.
The slack in the upper bound (.0072 in TrG2) is mostly B_XX (sup pin) and 2B_WX (Parseval); both could be cut further
by exact degree-4 matrix elements, not needed here.

## Consequence for M137
Using 1.034138138821 instead of 1.095746528579 makes the beta = 1/2 chain strictly better than our earlier replay, and
Dot's own numbers (which used 1.065142317390 as an upper bound) now rest on a proved input. Not re-run here.

Files: z3_bound.py/.out (rigorous, ~100 s, python3 -I), mc_2d_sanity.py/.out (non-rigorous sanity only).
