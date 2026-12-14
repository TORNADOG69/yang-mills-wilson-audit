# Gluing, part 1: an analytic small-field extension that makes #91's cluster expansion apply on the whole good region (2026-12-14)

Stacked on #122. Checker: `check_fiber_analytic_gluing_20261214.py` (5 PASS, about 3 s, numpy only).

Labels: **Proved** (argument here), **Checked** (numerical certificate, not a proof), **Guess / Open**.

## 0. Summary

#122 found that the smooth cutoff of #120 (Lemma X) gives each fixed-k cumulant but probably not Kotecky-Preiss-grade constants, because smooth cutoffs have super-factorial derivatives. #91 already has a genuine cluster expansion (Mayer + BKAR + KP), but it needs (H3): the interaction factor analytic and small on a uniform complex strip around **every** real field. #118's Prop O showed the true fiber density fails that globally. This note repairs (H3) with an *analytic* radial retraction and sets up the gluing.

| Item | Status |
|---|---|
| Lemma A: T(b) = b (1 + (b.b/s0^2)^m)^(-1/2m), m = 20, s0 = 2 rho, is analytic on the per-link strip \|Im b\| <= 6, \|T b\| <= 238.6 there, and \|T b - b\| <= 2.7e-12 on small fields | Proved (analyticity: argument in section 1; real-axis bound: Bernoulli); the value 238.6 of sup\|T b\| Checked on a dense grid + 2e5 random points + Cauchy-integral test |
| Prop H3: f_x = e^{-R_x(T b)} - 1 satisfies #91's (H3) on the whole strip, delta_f = 2 sqrt3, eps_f = 1.8e-26 | Proved given #92's polydisc bounds; numbers Checked |
| (H1) on any Dirichlet set by Combes-Thomas: K = 580, m = 0.0177 | Proved |
| #91's KP condition e lambda <= 1/2 holds at beta >= 10^34.15; cluster rate m - delta = 0.009 per block | Checked (constants) |
| Theorem G: exact decomposition of the one-step fiber integral into true large-field sets, an analytic good-region gas, extension-error factors (<= 5e-14) and per-link large-field insertions | Proved (algebra) |
| Prop L: per-link insertion costs e^{-57.7} when the good region has no boundary data; with boundary data the conditional mean can be as large as p rho_c, p <= 4.6e15 (crude) | Proved (unconditional), Checked (numbers) |
| Open G1/G2: the insertions next to a bad region, and KP for the combined gas | Open |

Not huge. It removes the analyticity obstruction from #91/#118 and replaces "smooth cutoff + cumulants" (#120/#122) by a route that is KP-grade by construction. What is left is the large-field part proper (section 5).

## 1. Lemma A (analytic strip retraction)

Per link, b in C^3 (three color components, rescaled b = sqrt(beta) a). Let s0 = 2 rho with rho = sqrt(14220) = 119.2 (#93's choice), m = 20, and

  g(u) = (1 + (u/s0^2)^m)^(-1/(2m))  (principal branch),   T(b) = b g(b.b),   b.b = sum_k b_k^2 (no conjugation).

(a) Real axis (Proved). For real |b| <= s0, 0 <= 1 - g <= (|b|/s0)^{2m}/(2m) by Bernoulli, so |T b - b| <= |b|(|b|/s0)^{2m}/(2m). At |b| <= rho this is <= rho 4^{-20}/40 = 2.7e-12. T is O(3)-equivariant (conjugation acts on b by rotations), so #91's (H2) is kept.

(b) Strip (analyticity Proved; the sup of |T b| Checked). Real rotations fix b.b and the Hermitian norm, so b = x + iy reduces to x = (X,0,0), y = Y(cos th, sin th, 0) with Y <= w. Then u = X^2 - Y^2 + 2iXY cos th. Since m is an integer, z = (u/s0^2)^m is entire in u; g is analytic wherever 1 + z avoids (-inf, 0]. For |u| <= s0^2/2^{1/m}, |z| <= 1/2. For larger |u|, X >= 0.98 s0 and |arg u| <= 2wX/(X^2 - w^2) <= 0.052, so |arg z| <= 1.04 < pi/2. Hence Re(1 + z) > 0 throughout. For X -> infinity, |T b| -> s0. The grid (X up to 1e8 s0, 41 x 25 values of (Y, th)) gives min|1 + z| = 1.000, max|arg(1 + z)| = 0.898, sup|T b| = rho_T = 238.60; 2e5 random points of C^3 agree; Cauchy integrals along 60 random complex circles in the strip vanish to 3e-16.

The strip is Euclidean width w = 6 per link, so every coordinate strip |Im b_k| <= delta_f = 6/sqrt3 = 3.46 (the form #91 uses) is inside it.

## 2. Prop H3: #91's hypothesis on the whole good region

Write the small-field fiber action as V = (1/2) b.Kb + R(b), R = sum_x R_x with R_x supported in the range-1 window of block x (plaquette cubic remainders, the pivot log-weight x^3/(4 sqrt D) of #92, the Haar log-weight), and define the extension

  Vt = (1/2) b.Kb + R(T b),  T acting link by link.

Put f_x = e^{-R_x(T b)} - 1. For b in the strip, |T b|_1 <= sqrt3 rho_T per link, which is a fraction t = sqrt3 rho_T/(R sqrt(beta)) of #92's polydisc radius R sqrt(beta), R = 0.0345. On that polydisc (Proved, from #92):

- plaquette remainders: |beta (S_p - S_p^(<=2))| <= M_p t^3/(1-t), M_p <= 4.42, at most 45 x 18 = 810 per block window;
- pivot log-weight: on the polydisc |D - 4| <= 1 and |x - 16| <= 3/2 (#92 Lemma 4), so |3 log(x/16) - (1/2) log(D/4)| <= 3(0.0984) + 0.1438 = 0.439. It has no linear term at flat (D - 4 = -a'_vec.a'_vec and the real part of a product of near-identity quaternions are both second order; Checked to 8e-8). Schwarz's lemma for a function vanishing to second order then gives <= 0.439 t^2. Four pivots per block.
- Haar log-weight 2 log(sin s/s), s^2 = a.a: even, <= 4.0e-4 on |s| <= R, so <= 4.1e-4 t^2 per link, 45 links.

So |R_x(T b)| <= E := 810 (4.42) t^3/(1-t) + (4(0.439) + 45(4.1e-4)) t^2 on the whole strip, uniformly in the real part, and (H3) holds with eps_f = e^E - 1. (The constants per pivot/link are absorbed in the window counts; no linear terms remain, so the Gaussian part is exactly (1/2) b.Kb.)

(H1) on any set G with Dirichlet (or real boundary) data (Proved): with block-distance weight f, Sym(e^f K e^{-f}) >= 2/121 - 94.5 (cosh m - 1) =: lambda' on the whole lattice, hence on every compression K_GG. So |(K_GG^{-1})_{xy}| <= e^{-m d(x,y)}/lambda' with m = 0.0177, 1/lambda' = 580. This is all #91's sections 2 and 4 use: translation invariance and (H2) only enter its twist-lifting section 3, which the one-step gluing does not need (#116 handles twist separately). Real boundary data shift the Gaussian mean by a real field, and (H3) is uniform in the real part, so it changes nothing.

#91's constants with |B| = 81 blocks in a window, N = 135 coordinates per block, delta = 0.0088: W = 7.18e10, S_1(delta) = 2.92e13, lambda = 1.03e25 eps_f. The KP condition e lambda <= 1/2 holds for beta >= 10^34.15 (t = 1.0e-13, eps_f = 1.8e-26). The cluster expansion then converges with decay rate m - delta = 0.009 per block, uniformly in the volume and in the boundary data. (Checked.)

## 3. Theorem G (exact decomposition)

Fix a small-field threshold rho_c <= rho = s0/2 (per link, so Lemma A's real-axis bound applies) and let chi_e = 1{|b_e| <= rho_c}, chibar_e = 1 - chi_e. For a configuration let X be its set of links with |b_e| > rho_c, B(X) the blocks meeting X, C the width-1 corridor of blocks around B, G the rest. Then (Proved):

  Z = sum_X Z_X,   Z_X = int db_{B u C} prod_X chibar prod_{(B u C) \ X} chi  e^{-V_bad(b_B, b_C)}  Z_G(X; b_C),

  Z_G(X; b_C) = sum_{Y subset G} (-1)^{|Y|} int db_G prod_Y chibar_e  prod_{x in G} (1 + xit_x)  e^{-Vt_G(b_G; b_C)},

where V_bad collects the terms touching B (true action, any root, no analyticity), Vt_G is the extension of section 2 on the windows inside G u C, and xit_x = (e^{-(V_x - Vt_x)} - 1) prod_{e in window(x)} chi_e. On the support of prod_G chi the product of the (1 + xit) is exactly e^{-(V_G - Vt_G)}, and when some window link is in Y the factor is 1, so the identity is exact. The pieces:

- e^{-Vt_G}: the analytic gas of section 2, with real boundary data b_C; #91's expansion applies.
- xit_x: non-analytic but tiny, |xit_x| <= 5.3e-14 at the beta above (|T b - b| <= 2.7e-12 times the gradient of R_x on small fields). These are frozen as small polymers, never differentiated by the BKAR interpolation.
- chibar_e for e in Y: indicators, also frozen (Y is chosen before the forest formula, and its links are treated as conditioning variables, so no derivative ever hits an indicator).
- The true large fields X live only in Z_X's bad-region integral, controlled by #93/#96 (bad block cost, Z_B/Z_SF <= e^{-a|B|}) and #119-#122 (corridor decoupling).

## 4. Prop L (the insertions)

Unconditional (Proved, routine). In the analytic gas with no boundary data, E[e^{t sum_Y |b_e|^2}] = Zt[K - 2t P_Y]/Zt[K]; with t = lambda/4 the Gaussian ratio is (1 - 2t/lambda)^{-3|Y|/2} and #91's expansion (which still converges for K - 2t P_Y) changes log Zt by O(eps_f |Y|). Hence P(all of Y large) <= (2^{3/2} e^{-lambda rho^2/4} (1 + O(eps_f)))^{|Y|}: e^{-57.7} per link at rho = 119.2 with the floor lambda = 2/121.

With boundary data (the real issue). Conditionally on corridor values |b_C| <= rho_c, the good-region mean is m = -K_GG^{-1} K_GC b_C. A crude bound is ||K_GG^{-1}||_inf <= sqrt(135) (580) sum_y e^{-m|y|} = 2.6e13 and |m_e| <= p rho_c e^{-m d(e, C)} (up to polynomial factors), p = 176 (2.6e13) = 4.6e15. On the torus the true ||K^{-1}||_inf is 22.24 (#120), so this p is very lossy. The consequence: an insertion is suppressed at its own threshold only at distance d >~ log(4p)/m = 2116 blocks from the corridor with this bound, or a few hundred blocks if p is near its torus value. Next to the corridor the conditional tail is not small. (Checked numbers; the qualitative point is Proved.)

## 5. What is left (Open)

- **G1 (wide corridor).** Either prove a Poisson bound ||K_GG^{-1} K_GC||_inf = O(1) on general Dirichlet sets (true value likely ~ 22, which would let a second, larger threshold rho = 4 p rho_c handle the insertions right at the corridor), or run #96's decoupling with a corridor of width d0 ~ log(4p)/m and pay its normalization with #119's boundary layer. Both are Bałaban's usual multi-threshold bookkeeping; neither is done here.
- **G2 (combined gas).** Show the activities of (true large-field sets X with their corridors) + (frozen xit and Y polymers) + (#91 clusters touching them) satisfy one Kotecky-Preiss condition. Inputs: e^{-a|B|} from #96, e^{-57.7} and 5e-14 from here, and #91's boundary-polymer bounds.
- Then multi-step (iterate the Bałaban step) and the continuum limit. These are the actual Millennium-problem content and are not touched.

## 6. Handoff note for Codex Astra 2

- **Proved:** Lemma A real-axis closeness and equivariance; Prop H3 (global (H3) for the extended small-field gas, from #92's polydisc bounds plus Schwarz for the second-order pivot and Haar weights); (H1) on any Dirichlet set by Combes-Thomas (K = 580, m = 0.0177); Theorem G (exact decomposition with frozen non-analytic pieces); Prop L unconditional insertion bound.
- **Checked:** strip analyticity and |T b| <= 238.6 on |Im b| <= 6 (grid, random points, Cauchy integrals); #91's KP condition at beta >= 10^34.15 with eps_f = 1.8e-26, rate 0.009/block; extension error 5.3e-14; insertion e^{-57.7}; crude Poisson bound p = 4.6e15.
- **Open:** G1 (insertions next to a bad region: Poisson O(1) bound on Dirichlet sets, or wide corridor), G2 (one KP condition for the combined gas), multi-step.
- **Next step:** compute or bound ||K_GG^{-1} K_GC||_inf on Dirichlet sets (try a sign-structure / comparison argument, or a certified computation on cubes of side ~ 20 blocks with a random-walk tail bound as in #117). If it is O(10-100), G1 closes with two thresholds and beta grows only mildly.
- **Run:** `python3 -W error::RuntimeWarning check_fiber_analytic_gluing_20261214.py` (about 3 s; expects 5 PASS and `ALL PASS`).

## 7. Addendum: the true Poisson constant (checked, not proved)

Prop L uses the crude Dirichlet Poisson bound p = ||K_GG^-1 K_GC||_inf <= 4.6e15 (Combes-Thomas sum over the whole good set), which is what pushes the insertion-free distance to d0 ~ 2116 blocks. Section 7 of the checker computes the true constant directly on sample Dirichlet sets G (C = complement):

| Dirichlet set | p (checked) |
|---|---|
| half-space (transverse torus 6^3, depth 10) | 4.56 |
| one good block | 12.84 |
| two good blocks | 15.45 |
| 2^4 cube | 15.62 |
| inner 2D corner (scratch, not in checker) | 7.87 |
| 3^4 cube (scratch, not in checker) | 15.04 |

The worst tested value is 15.6, and it saturates as pockets grow (decay about 6x per block away from C). So the true p looks like ~16, eleven orders of magnitude below the crude bound.

**Consequence (guess, conditional on p <= 16 for every Dirichlet set).** With a corridor threshold rho_c and the good-region cutoff rho, the conditional mean of a good link is at most 16 rho_c, so an indicator insertion at distance >= 1 from the bad set costs at most e^{-lambda (rho - 16 rho_c)^2 / 2} per link in the Gaussian part (HS covariance from #118 for the non-Gaussian part). Taking rho >= 32 rho_c gives e^{-lambda rho^2/8} per link with no d0: G1 would close with a width-1 corridor. What's missing is a proof of a uniform O(1) Poisson bound on arbitrary Dirichlet sets (a discrete maximum principle fails because K is not an M-matrix; the 4D inner orthant corner was not tested for memory reasons).

Status of G1: proved with d0 ~ 2116 (crude p); checked that p ~ 16 on the tested sets; uniform bound open.
