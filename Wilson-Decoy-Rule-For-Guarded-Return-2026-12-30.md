# E27: when a decoy can defeat the guarded return, exactly (Dec 30)
Labels: V proved here; C expectation or conditional; N numeric. **Not a gap proof. Refereed once: Theorems 1 and 2 hold; one proof line, section 5 and hypothesis (P) were corrected.** Uses E25 (M*) and E26.
Notation of E25: h = P_C f/|P_C f| the normalised cut forecast; Q = P_J - P_D the inner box; R the outer box with collar E, H = (C n R) u E; S the closed span of the cut codes in R. A **decoy** is y in L2(H), |y| <= 1, with the code moments of h. M* = least |Qy|^2 over decoys = the best margin the test can certify. "Quarter box": R has w = s = i/4, i = time distance source to cut.

**Verdict.**
- **Exact rule (V).** For a unit code z of the box (z in S) let a(z) = <h,z>^2 (share seen) and k(z) = |Qz|^2 (local gain of the code). If a + k > 1 for one such z, no decoy defeats the test, for any R whose cut part contains z. With k replaced by the squared distance from z to ker Q in L2(H) this is if and only if.
- **Free Maxwell, quarter box: the decoy wins (N).** rho < 1 (E26), so P_E f itself is a decoy and M* = 0 at i = 4, 8, 12 (trivially at i = 4, where the box contains no closed cut loop). That rho < 1 for all larger i is C.
- **SU(2), strong coupling, fixed geometry and torus (V): the decoy loses,** M* -> 1 as beta -> 0.
- **SU(2), late T, quarter box: undecided without further input. If local fields create an isolated lightest particle and collars at diffusive distance decouple, the decoy loses:** M* -> 1 at fixed mesh (implication, section 4). Those inputs contain the gap, so this is no route to it.
- **SU(2), beta 2.2 and 2.4, i = 2 (N): a + k = 1.24(7) and 1.22(3)**, so |Qh|^2 >= .16(6) and .12(2) directly. No outer box fits at i = 2, so M* is not at issue there. Free Maxwell has 1.13 on the same torus: no evidence of a gap.

## 1. The rule (V)
**Theorem 1.** If a + k > 1 for a unit z in S, then M* >= ( sqrt(a k) - sqrt((1-a)(1-k)) )^2 > 0. For ANY unit cut function z, in S or not, the same number bounds |Qh|^2 (take y = h; no outer box enters).
Proof. Q is an orthogonal projection. Let cos t = |Qz| = sqrt k. A decoy y has <y,z> = sqrt a (sign of z chosen), |y| <= 1. Write y = sqrt a z + v with v orthogonal to z, |v|^2 <= 1 - a. If k > 0 put e = Qz/|Qz|; then |Qy| >= <y,e> = sqrt a sqrt k + <v,e>, and the part of e orthogonal to z has norm sqrt(1-k). So |Qy| >= sqrt(ak) - sqrt((1-a)(1-k)), positive iff a + k > 1. h is itself admissible. []
Given only a and k, one code and an abstract projection, the bound is best possible (rank-one Q). This is the triangle inequality for angles, cos^2(s + t) with a = cos^2 s, k = cos^2 t. Nothing in it is new or uses Yang-Mills. Over all cut functions it restates the gain (z = h); its content is that a guessed z may do.
**Theorem 2 (iff).** M* > 0 iff some unit z in S has <h,z>^2 > |P_K z|^2, K = ker Q in L2(H), that is a(z) + dist(z,K)^2 > 1. Proof: M* is attained, so M* = 0 iff some y in K, |y| <= 1, has the moments of h. y0 = P_E f/|P_C f| lies in K and has them; the shortest such y is P_M y0, M the closure of P_K S. For z in S, <P_M y0, P_K z> = <y0,z> = <h,z>, so its norm is sup_z |<h,z>|/|P_K z| (infinite if P_K z = 0 and <h,z> != 0). Norm > 1 iff the stated z exists; norm exactly 1 leaves P_M y0 as a decoy. []
**Theorem 2b (V, referee).** If M* > 0 then M* <= 1 - 1/rho. Proof. Let y* attain M*. Along y* + s(y0 - y*) the value |Qy|^2 is (1-s)^2 M* < M*, so no such point with 0 < s <= 1 is admissible; hence |y*| = 1 and <y*,y0> >= 1. As y0 is in K, 1 <= |P_K y*| sqrt rho, and |P_K y*|^2 <= 1 - |Qy*|^2 = 1 - M*. [] This sharpens E25's bound rho - 1.
**Consequences.**
1. Always k <= dist(z,K)^2, so failure of a + k > 1 does not prove a decoy exists; rho <= 1 does.
2. **A simpler test (V).** a = <f,z>^2/F and 1 - k = |P_D z|^2 (when z is a function of J). Both are ordinary measurements. Theorem 1 gives |Qh|^2 > 0 from them with no outer box, no iteration and no tau. For positivity alone the guarded return is only needed when a + k <= 1 for every available code.
3. The decoy lives entirely on what the box does not see: if a(z) -> 1 then M* >= |Qz|^2 - o(1).

## 2. Free Maxwell (N, exact linear algebra, 64^4; decoy_maxwell_visible.py)
Largest share a over ALL codes made of cut links strictly inside |x| < s:
| (i,s) | (4,2) | (8,2) | (12,3) | (16,4) | (8,4) | (8,8) |
|---|---|---|---|---|---|---|
| a_max | .015 | .0001 | .0003 | .0002 | .042 | .58 |
In the quarter box codes strictly inside the box see less than .1% of the forecast from i = 8 on: a massless forecast spreads over a width of order i. Together with rho = .0043, .058, .092 (E26: i = 4, 8, 12) the decoy P_E f is feasible and M* = 0. That rho stays below 1 for all larger i is C.

## 3. Strong coupling (V given the leading order of the character expansion)
Fixed geometry, fixed finite torus, 0 < i < half the spacing of the cuts, inner box containing the footprint of the plaquettes of f near its centre, w_in >= 1. Let f have a nonzero component v on single spin-1/2 plaquette characters at beta = 0 (assumed for the smeared shear, not computed). A function depending on the cut needs nontrivial flux through each of the i layers, so at least 4 temporal plaquettes per layer, with equality only for the straight tube over one plaquette (spatial side >= 5). Hence P_C f = c^i v(cut) (1 + O(beta)), c ~ beta^4, in L2, and with z = the copy of v on the cut: a = 1 - O(beta^2). P_D z = O(beta), so k = 1 - O(beta^2). Theorem 1: **M* = 1 - O(beta^2).** No uniformity in i or in the volume is claimed.

## 4. Late T at fixed mesh, infinite volume and period (V as an implication)
Inputs, none proved for SU(2) at weak coupling:
- (P) correlations of centred local functions are absolutely summable; in the space of ALL centred local functions the transfer matrix at momentum p near 0 has a lowest group of finitely many eigenvalues, separated from the rest by a gap, with projection and matrix analytic in p; the infimum of the spectrum over all p is m, reached only at p = 0 and only by this group, with positive definite second derivative on every branch; the coupling of f to the branches of mass m is not identically zero near p = 0. (It may vanish at p = 0 to finite order: a local shear is expected to couple to a lighter scalar only through p1^2 - p2^2.)
- (D) for centred normalised codes, uniformly in i, in the inner box and in the code, supported at distance >= C sqrt i from the collar D, |P_D z|^2 <= eps(C) with eps(C) -> 0.
**Theorem 3.** With (P), (D), the quarter box (or any fixed fraction) and inner boxes of width c sqrt i in space and time: liminf over i of M* -> 1 as c -> oo.
Limits in this order: infinite volume and period, i -> oo with eps and c fixed, eps -> 0, c -> oo.
Proof. (a) The forecast T^i f is carried, up to a relative error e^{-ci}, by the lowest group near p = 0, and there by |p| <= A i^{-1/2} up to a tail that vanishes as A -> oo. (b) Local functions are dense in the zero-momentum space with norm^2 = sum_x <g, g_x>, so finitely many local g_a approximate the lowest group at p = 0, scalar states included, within eps; by continuity also for small p. (c) Put z = sum_x sum_a c_a(x) g_a(x), with Fourier coefficients read off from T(p)^i on the group times a smooth cutoff. These vary on the scale i^{-1/2}, so c_a(x) decays faster than any power of |x|/sqrt i. Cutting at |x| = i/4 costs o(1), and a(z) >= 1 - C eps - o(1). (d) Cutting z once more at half the inner box costs little for large c; (D) gives |P_D z|^2 <= eps(c), so k >= 1 - eps'(c). Theorem 1. []
- (P) contains the gap. (D) follows from a gap of local updates (E28) and is itself strong (E29). It does not follow from a transfer-matrix gap by any argument I have: D surrounds the code, and the gap controls half-spaces, not unions of them.
- Mesh first, then i: would need (P), (D) with constants in physical units.
- Contrast: massless spreading is of order i, so a fixed fraction misses a fixed share; a massive packet has width sqrt(i/m), so any fixed fraction sees all of it. That is the whole reason why the quarter box separates the two cases.

## 5. What a uniform quarter-box margin would give (V, from E25 and Theorem 2b)
w = T/8. A margin delta < 1 at all late T forces rho >= 1/(1-delta), hence decay with power at least ln(1/(1-delta))/ln(4/3), up to an arbitrarily small loss. That exceeds 10 (DECAY) only for delta > .944. For every fixed delta < 1 it is a power, not a gap; the 7C route (E18, with its hypotheses) is still needed for that.

## 6. SU(2) numbers (N; decoy_gain.c, decoy_boot.py; 8^3 x 12, i = 2, smeared shear, z = its copy on the cut, inner box w = 1, s = 3)
| | beta 2.2 | beta 2.4 | Maxwell, same source |
|---|---|---|---|
| a = A(2)^2/(A(0) F) | .25(7) | .24(3) | .14 |
| 1 - k = |P_D z|^2/A(0) | .0125(14) | .027(4) | .016 |
| a + k | 1.24(7) | 1.22(3) | 1.13 |
| certified gain (Theorem 1) | .16(6) | .12(2) | |
F from E26's cut runs (its error at beta 2.2 enlarged to the seed scatter). Maxwell on 8^3 x 12 (referee); on 64^4: .11, .019, 1.09. One small box whose periodic image is 2 sites away. Short distance only.
## Open
1. (D) for SU(2), or a replacement for the union of faces. 2. (P): this is the gap plus particle structure. 3. a + k at larger i needs codes better than the copy of f: in Maxwell the copy's a falls like i^{-8} (C).
