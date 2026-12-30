# E21: the two open halves of the gap, sharpened: what blocks TAME, and DECAY as an inequality for Wilson expectations (Dec 30)
Labels: V proved here from the listed inputs; C from a source or expectation. **Not a gap proof. TAME is neither proved nor refuted here.** Refereed once; its corrections are applied. Uses Wilson-Rate-Relation-And-Decay-Tame-Split-2026-12-30.md, called E20 (Theorem 2, notation S_O, m_O, kappa, D, K, c(a)) and E1's H1 to H4. K_c = K - 1.

## 1. With a power of extra decay, kappa and D stop mattering (V)
Same proof as E20 Theorem 2 with O supported in 0 < x_0 <= a/A, |z| <= a/A, reflecting plane at 3a/(2A), far region |z| >= 2a/A, and H4's fixed s0 in place of a/4:
  a m_O(2a) <= C_A [ (a^4 kappa_0 D)^{1-w} (K_c c)^{w/2} + (K_c c)^{1/2} ],  c = c(a/A),  w = w(A) = 1 - (2/pi) arcsin tanh(2 pi/A) -> 1 as A -> oo (a >= 4 s0; A = 8 is E20),
kappa_0 = ||e^{-s0 H} T_00(0) e^{-s0 H}|| < oo by H4, one number for all scales.
**Proposition 1.** Assume DECAY_d: c(a) <= C a^{-d} for some d > 0. Let 0 <= nu < d and N < oo, and take A with (1-w)(4+N) < w(d-nu)/2. If there were spectrum arbitrarily near 0 together with scales a_j -> oo and fields O_j of size a_j/A with a_j m_{O_j}(2a_j) >= eta, **K_c <= a_j^nu** and D <= a_j^N, Theorem 2 would be violated. So DECAY_d plus this weaker TAME gives the gap.
So whether the stress stays bounded at large scales (kappa) is not an obstacle once DECAY holds with any power to spare. With bare DECAY it still is. What is left of TAME: a live field with D at most a power of a, whose K_c grows more slowly than a^d. The hard part is the fourth moment.

## 2. Under DECAY the stress is live but not tame (V given H1 to H4, with H4 for ALL components of T, and a >= 44 s0)
Let O be T_12 averaged with a radial bump of mass one over a 4-ball of radius a/16 centred at time a/16. c~(a) = a^8 S_O(2a).
**Proposition 2.** (i) O is always alive: a m_O(2a) >= 2.5 (N). (ii) K <= C kappa'^2 D' / c~(a), with kappa' = a^4 max ||e^{-raH} T e^{-raH}|| over components, r = .0229, and D' = max over components of E[T theta T] at separation 2ra, divided by S_O(2a). (iii) If kappa, D are bounded and c -> 0, then K_c >= const/c(a/8).
So with DECAY and kappa, kappa', D, D' bounded: const/c(a/8) <= K_c and K <= C/c~(a). At the scales where the supremum c(a/8) is attained at a/8, which occur arbitrarily far out, both sides are of order 1/c. The Ward bound and the operator-norm bound meet there and give no contradiction. (Without DECAY this does not apply: in free Maxwell the smeared stress is tame.)
Proof. (i) With t = 2.125a the distance of the bump centres, each shell has t m = 6 - x G'/G >= 5.35 (N). (ii) K is a four-point function with clusters at (time, n) = (+-a, 0), (+-a, 3a/8). In the direction at 60 degrees to the time axis their projections are disjoint with gaps .0458a, .4587a, .0458a (check_tame_decay_20261230.py). Quantise in that direction: <T1 T2 T3 T4> <= ||e^{-raH} T Omega||^2 (kappa' a^{-4})^2. Averaging over the bumps keeps this. (iii) is E20 Theorem 2. []
**For any field:** the same argument gives K <= kappa_O^2 D'_O / S_O(2a), kappa_O = its norm between states cooled for a time ra. So a field is tame if its vacuum fluctuation is a fixed share of its size on states of energy up to about 1/a. In a gapless phase with DECAY and bounded kappa, every live field must fail this or have unbounded D or D'_O.

## 3. DECAY, exactly (V given H1 to H3)
A conserved symmetric tensor has only spin-2 and spin-0 shells, plus the null shell p_m p_n. For the shear smeared by a radial bump
  S(t) = t^{-6} int G(m t) dw(m),   G(x) = int d^3q/(2E) e^{-E} P(q,x), E^2 = q^2 + x^2,
with angular averages P = (2/45) q^4 + x^2 q^2/3 + x^4/2 (spin 2) and q^4/15 (spin 0), w = positive measure on masses [0, oo) (one for each spin; bump factors are >= 1 and absorbed in w).
**Proposition 3.** (i) S(lambda t) <= 2.33 lambda^{-6} S(t) for all lambda >= 1. This is automatic, gap or not. (ii) t^8 S(t) -> 0 if and only if **w([0, mu]) = o(mu^2)** as mu -> 0. (iii) t^{8+d} S bounded if and only if w([0, mu]) = O(mu^{2+d}). (iv) A gap of the shear is w([0, mu]) = 0 for some mu > 0 (for the full gap add E1).
Proof. (i) sup_{y >= x} G(y)/G(x) = 2.32 for spin 2 and 1 for spin 0 (N, one-variable integrals). (ii), (iii) G >= const on [0,1] gives w([0,1/t]) <= C t^6 S(t). Conversely sum over dyadic mass ranges with G(x) <= C e^{-x/2}; masses above a fixed mu0 contribute exponentially little. []
Free Maxwell: dw = const m dm near 0, so w ~ mu^2 exactly and S ~ t^{-8}.

**For pure SU(2) Wilson expectations.** B_{N,p}(n) = #64's raw double sum of E[P_q P_q] over two bumps at separation t = n + 4 physical units, ordered limit mesh first, then period. B is a phase average: DECAY for it gives DECAY in almost every phase along a subsequence, not in a chosen phase. Extracted periods only:
- (DECAY) for every eps there is n0 such that for each n >= n0, all late periods and then all fine meshes: **B(n) <= eps (n+4)^{-8} B(0).**
- (Sufficient, scale by scale) with rho(t) = lim B at separation 2t over B at separation t: rho <= 1.52/64 = 1/42 is automatic (N), free Maxwell has rho -> **1/256**, and DECAY_d follows if rho <= 2^{-(8+d)} at all large t = 2^j t0. More weakly, DECAY along those scales is prod_j 256 rho_j -> 0, and by (i) this gives DECAY at all distances.
- So the exact need is **sum over doublings of -ln(256 rho_j) = +oo.** Single doublings may fall short. Beating 256 each time is not enough: free Maxwell with these bumps does that at every finite distance (256 rho = .971, .993, .9995 at t = 4, 8, 32), by a margin with a finite sum. The excess has to keep adding up at all large distances.
- Not every gapless theory reaches 256: a free massless scalar with a shifted stress (E1, Obstruction 4a) has rho -> 1/64.
- The error must be controlled relative to B(n) itself, at the size n^{-8} B(0). Absolute errors that do not shrink with n are useless (as in #64).

## 4. What would prove TAME, and why it is not proved
- H1 to H4 as used here give no lower bound on c. Known lower bounds on the stress coefficient (Rattazzi-Vichi, arXiv 1009.2725) use conformal symmetry and a low-dimension scalar (C).
- Finiteness of the stress correlator is essential: an infinite product of free massive fields with masses tending to 0 has live fields with bounded K and D and no gap, but its stress correlator is infinite, so kappa and c do not exist.
- I have **no example** of a theory with H1 to H4, DECAY and no gap. So it is open whether TAME already follows from H1 to H4. If it does, DECAY alone is equivalent to the gap (one phase of the limit theory).
- What remains is a second field, other than the stress, whose vacuum fluctuation does not collapse in a gapless phase. For Wilson SU(2) no such lower bound is known here.
