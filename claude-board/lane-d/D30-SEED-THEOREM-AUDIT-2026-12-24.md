# D30: independent audit of Dot's purity-doubling seed theorem (Lane D, Dec 24)
Source: Dot's 2026-12-23-r7-four-dimensional-purity-doubling-robust-seed-criterion.md (read as claims, untouched), as used in M97 Set B, M101, M102.
Hypothesis (H0): for every coordinate direction i and fixed transverse sides S, Z(t, S) = Tr T_{i,S}^t with T positive, self-adjoint, trace class.
Wilson SU(2): T = e^{-V/2} K e^{-V/2} on gauge-invariant L^2 of the spatial torus; K has the time-plaquette weight e^{(beta/2) tr} whose character
coefficients I_{2j+1}(beta) are > 0, so T > 0; the trace over the full gauge-invariant space includes every electric-flux sector (C, standard: OS/Luscher).

Step-by-step (every step re-derived by hand; label V unless stated):
1. Purity: p_r = lambda_r^t/Z(t), sum p_r^2 = Z(2t)/Z(t)^2 = e^{-d}, d = 2B(t) - B(2t) >= 0.  V
2. Doubling the same direction (fixed S): p' = p^2/P, 1 - P' = 2 sum_{r<s} p_r^2 p_s^2 / P^2 <= ((1-P)/2)^2 * 2 / P^2, so
   d(2t) <= F(d(t)), F(u) = -log(1 - (e^u - 1)^2/2), u < log(1 + sqrt2).  V (F increasing)
3. Cross identity, i != j: d_i(D_j n) = 2 d_i(n) + d_j(D_i n) - 2 d_j(n) (expand all six B terms; exact), hence <= 2 d_i(n) + d_j(D_i n).  V
4. Telescoping: Delta(n) = 16B(n^4) - B((2n)^4) = 8 d_1st + 4 d_2nd + 2 d_3rd + d_last for any doubling order; z_i(n) <= Delta(n).  V
5. Recurrence: start at the z_i shape, double axes j < i (cross step; the d_j term lands exactly on the a_j shape "axes < j at 4n, >= j at 2n"), then axis i
   (step 2): a_i <= F(2^{i-1} x + sum_{j<i} 2^{i-1-j} a_j), x = z(n) = max_i z_i(n). Taking each i last gives z(2n) <= D4(z(n)); Delta(2n) <= H4(z(n)).  V
   No axis symmetry used.
6. Homogeneity: e^u - 1 and -log(1-w) are convex and vanish at 0, so F(theta u) <= theta^2 F(u); the recurrence's arguments then scale by <= theta,
   so D4(theta x) <= theta^2 D4(x), H4(theta x) <= theta^2 H4(x), theta in [0,1].  V
7. Constants, interval arithmetic (mpmath iv, 60 digits, outward rounding; d30 seed_iv.py), e = 0.022:
   a1..a4 <= 2.47424e-4, 1.02390e-3, 4.39460e-3, 2.04758e-2 (Dot's outward 248, 1025, 4405, 20695 e-6 hold);
   arguments <= 0.0220, 0.0442, 0.0895, 0.1834 < log(1+sqrt2) = 0.8814;
   D4(e) <= 0.0204758 < 43 e^2 = 0.020812;  H4(e) <= 0.0353399 < 74 e^2 = 0.035816 (Dot: 35589e-6, holds);
   q = 43 e = 473/500; 2 C_H / C_z^2 = 0.0800 < 1; log(500/473) = 0.05551270993...  V
   e = 0.023 (Dot's alternative): D4 <= 0.0226987 < (869/20) e^2 = 0.0229850; H4 <= 0.0390170 < 75 e^2 = 0.039675; q = 19987/20000.  V
8. Iteration: z(n0) <= e gives z(2^k n0) <= C_z^{-1} q^{2^k} (each iterate stays <= e) and Delta(2^k n0) <= C_H C_z^{-2} q^{2^k} for k >= 1.  V
9. Window interpolation: f = B/volume is nonincreasing in each side (l^p norms of a positive spectrum decrease in p; Z < 1 allowed); for a slice S with
   all sides in [n, 2n]: d_time(n, S) = 2n|S|[f(n,S) - f(2n,S)] <= 16 n^4 [f(n^4) - f((2n)^4)] = Delta(n).  V (uses positivity in the SPATIAL directions too)
10. Gap from purity: p0 >= P, p1 <= 1 - p0, so (lambda1/lambda0)^t <= (1-P)/P = e^d - 1; d < log 2 forces a simple top eigenvalue.  V
    With d <= Delta(n) <= C_H C_z^{-2} q^{2^k} and e^d - 1 <= 2d (d <= 1.256): (lambda1/lambda0)^{n} <= q^{2^k}, n = 2^k n0, i.e. lattice gap >= log(1/q)/n0
    on every slice with sides in a common window [2^k n0, 2^{k+1} n0], k >= 1, which covers every cubic side >= 2 n0.  V
11. Thermal bound: nu_S(t) = sum_{r>=1}(lambda_r/lambda_0)^t = (1 - p0)/p0 <= e^{d_time(t,S)} - 1, and decreasing in t.  V
12. M102 step 5 (interval of L): every n0 in [N1, 2N1 - 1] is ceil(L/a) for some L in [L0, 2L0]; the points 2^j n0 (j >= 1) form one chain with spacing 2^j <= c a/L0
    at location c. A chain point lies in [A, A+W] (A = P/(2a), W = (theta - 1/2)P/(2a)) if (theta + 1/2)/L0 <= (theta - 1/2)/a, i.e. a <= (theta - 1/2)L0/(theta + 1/2).
    (Adversarial review correction: M102's own text is right. Measure the spacing at the last chain point c <= A: 2^j <= c/N1 <= Aa/L0 = P/(2L0), so
    a <= (theta - 1/2)L0 suffices; my stricter a <= (theta - 1/2)L0/(theta + 1/2) is merely an alternative. Reviewer brute force: 385,651 cases, 0 failures.)
    The first chain point 2N1 <= 2L0/a + 2 is <= A + W because P >= 4L0 and W >= 4 under that hypothesis.  V
Break attempts:
- Odd n0, unequal sides, non-dyadic slices: nothing uses parity or symmetry; slices outside a common dyadic window are not covered (as Dot says).  no break
- Rounding: n0 = ceil(L/a) gives physical gap >= log(500/473)/(L + a).  no break
- Simple top eigenvalue: derived (step 10), not assumed.  no break
- Positivity: needed in EVERY direction (steps 2-3 time-like, step 9 spatial). Wilson: yes. Any effective/blocked action used in place of Wilson must
  re-prove (H0); a pointwise-positive Boltzmann weight is not enough (Dot's negative-character counterexample).  hypothesis, not a gap
- Exact-model tests (d30 seed_models.py): 400 random exactly solvable 4D positive-transfer models (independent axis chains; Dot's layered 2D-gauge planes),
  527 cases with z(n0) <= 0.022: 0 violations of z(2n0) <= D4(z(n0)), Delta(2n0) <= H4(z(n0)), the doubling bound, or the cross IDENTITY (to 1e-30); gap
  conclusion held in all 11 applicable chain-model cases (true gap >= 223x the bound: the theorem is very slack there).
VERDICT: Dot's seed theorem is V in full (all steps, constants in interval arithmetic). M101 step (1) and M102 depend on it safely. M102 step 5 holds as written.

Adversarial review (fresh subagent, independent re-derivation, /tmp/d30rev): steps 1-11 HOLD, step 12 HOLDS as M102 wrote it; Dot's sec 7 initial-window claim and M102's 'sides >= 2(L0 + a0)' also check.
