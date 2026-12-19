# (N) for Theorem SC: non-degeneracy of the shear source, with explicit constants

Labels: **PROVED** (complete here), **PROVED (finite check)** (exhaustive search, `check_strong_coupling_gamma_sets_20261220.py`),
**STANDARD** (cited exactly), **CHECKED NUMERICALLY**, **GUESS**. Numbers: `python3 n_constants.py [--mc]` (~20 s).

## 0. Result

(N) holds as stated, with room to spare in the constants 1/16. For every lattice of Strong-Coupling-CE-2026-12-20.md §1 and 0 < beta <= beta_N:

    L^3/16 <= C_inf(0) <= L^3,      C_inf(1) >= L^3 u^4/16,
    beta_N = 1.71e-7  (any spatial sides >= 3),      beta_N = 3.56e-7  (all spatial sides >= 4).

Actually C_inf(0) = (L^3/8)(1 + O(beta)) and C_inf(1) = (L^3 u^4/8)(1 + O(beta)). Theorem SC is then fully proved
(given (TM), STANDARD) on

| girth | delta (CE split) | m_up | beta_0 of (R) | beta_N | **Theorem SC proved for** | sup omega at b = 1 |
|---|---|---|---|---|---|---|
| g = 3 | 1 (Strong-Coupling-CE-2026-12-20.md headline) | 4log(1/u)+log16 | 3.60e-9 | 1.71e-7 | **beta < 3.60e-9** ((R) binds) | <= 1.6e-4 |
| g = 4 | 1 | same | 4.70e-6 | 3.56e-7 | **beta < 3.56e-7** ((N) binds) | <= 1.2e-3 |
| g = 3 | 1/2 | sharp m_up' (Rem. N7) | 4.56e-8 | 1.71e-7 | beta < 4.56e-8 | <= 1.4e-2 |
| g = 4 | 1/2 | sharp | 2.15e-5 | 3.56e-7 | beta < 3.56e-7 | <= 1.8e-3 |

The CE track's guess "(N) binds near 1e-15" was too pessimistic. The report's sketch is corrected in §8.

## 1. Inputs, cited exactly from Strong-Coupling-CE-2026-12-20.md (data checked, used as stated)

- **Theorem CE (Strong-Coupling-CE-2026-12-20.md §4).** For any two distinct source plaquettes A, B, any lattice of §1, all |lambda_A|, |lambda_B| <= R
  and all n >= 0: sum over clusters C with A in supp C and N(C) >= n of |w^T(C)| <= K_s e^{-tau n}. Here N(C) is the number
  of **non-source** plaquettes of supp C, tau = log(zeta/gamma) - a, so e^{-tau} = 60.014 gamma, and K_s = 0.13486,
  R = 0.015651 (valid for beta <= 1e-3). Recomputed in `strong_coupling_n_constants_20261220.py` Part 1 with CE's own code path.
- **Lemma 9 (Strong-Coupling-CE-2026-12-20.md).** Any sub-sum F selected by supp C, with A, B in supp C and N(C) >= n, has |d_A d_B F(0)| <= R^{-2} K_s e^{-tau n}
  (R^{-2} K_s = 550.6), and <O_A O_B>_c = d_A d_B [sum over clusters with A, B in supp] at lambda = 0.
- **Lemma 2** (source coefficients b_k(lambda)), **Lemma 3** (Z = c_0^{|plaq|}(1+lambda_A u)(1+lambda_B u) Xi; compatible = link-disjoint),
  **Lemma 4** (polymers lie in Gamma = link-connected sets with every link in >= 2 of their plaquettes; cluster supports are
  link-connected Gamma-sets), **Lemma 6(a)** (each link in exactly 6 plaquettes; two plaquettes share <= 1 link), **Theorem KP**
  (including: for a finite polymer family log Xi = sum of its clusters, absolutely convergent).
- **(TM) STANDARD** (Osterwalder-Seiler, Ann. Phys. 110 (1978) 440; as in Strong-Coupling-CE-2026-12-20.md Lemma 12): Tr(K^{P-t} S K^t S)/Tr K^P -> <0|S K^t S|0>
  as P -> inf, for t >= 0 and bounded S.

## 2. Reduction to torus covariances. PROVED given (TM)

On the torus Lambda_L x Z_P, <S(0) S(t)>_P = Tr(K^{P-t} S K^t S)/Tr K^P (transfer-matrix identity, part of (TM)).
<O_x>_P does not depend on x (translation invariance, fixed orientation) and sum_x f(x) = 0 (L_1 >= 2), so
<S(0)S(t)>_P = sum_{x,y} f(x) f(y) c_P^t(x,y), with c_P^t(x,y) := Cov_P(O_x(0), O_y(t)). Since <0|S|0> = 0, C_inf(t) = lim_P of this.
So it suffices to prove the bounds for every P >= 4 with constants independent of P. Also sum_x f(x)^2 = L^3/2 for L_1 >= 3
(sum_{x_1} cos(4 pi (x_1+s)/L_1) = 0 unless L_1 | 2). **f-sum rule (PROVED):** for any kernel with |k(x,y)| <= kappa(d(x,y)),
|sum_{x,y} f(x) f(y) k(x,y)| <= (L^3/2) sum_{y} kappa(d(x,y)), using |f(x)f(y)| <= (f(x)^2 + f(y)^2)/2. The number of y at torus l1
distance d from x is <= #{z in Z^3 : |z|_1 = d} = 4d^2 + 2 (d >= 1), since nearest representatives give an injection.

## 3. Lemma N1 (slab bound in every direction). PROVED

Let Sigma be a link-connected Gamma-set. For a direction r (spatial or time), an r-slab [c, c+1] is *occupied* if Sigma has a
plaquette containing an r-link there. (a) Each occupied r-slab contains >= g' plaquettes of Sigma, where g' = 3 in general and
g' = 4 if all spatial sides are >= 4 (P >= 4). (b) 2|Sigma| >= g' S, with S := total number of occupied (direction, slab) pairs.
*Proof.* (a) is CE's Lemma 10 argument in direction r, with sources allowed: the r-links of Sigma in the slab are vertices of
the cross-section 3-torus; the plaquettes of Sigma with r-links there are its edges (an (r,nu) plaquette joins the r-links at v and
v + e_nu, both in the same slab). By Lemma 4 every such vertex has degree >= 2, the graph is simple (cross-section sides >= 3), so it
has a cycle, of length >= girth >= g'. (b) A (mu,nu) plaquette has its mu-links in one mu-slab and its nu-links in one nu-slab, so it
is counted exactly twice. ∎
**Corollary N1'.** Let A = p(x) at time 0, B = p(y) at time t in {0,1} (same orientation, normal direction r_A, A != B), both in Sigma,
d = d(x,y) = sum_i |Delta_i| (torus distances). Then S >= d + 2 + t, hence N(Sigma) >= ceil(g'(d+2+t)/2) - 2.
*Proof.* The vertex r-coordinates of a link-connected Sigma lie in one arc of occupied r-slabs (plaquettes sharing a link share its
vertices). Normal direction: x_r, y_r lie in the arc, >= |Delta_r| slabs. In-plane direction mu: the slabs [x_mu, x_mu+1] and
[y_mu, y_mu+1] are occupied (by A and B) and joined, >= |Delta_mu| + 1 slabs (the other way round is longer, |Delta| <= L/2).
Time: times 0 and t, >= t slabs. Sum; then N >= |Sigma| - 2. ∎

## 4. Lemma N2 (small Gamma-sets are cubes). PROVED (finite check)

On every lattice of §1, a link-connected Gamma-set Sigma containing a spatial plaquette A with |Sigma| <= 8 is one of the
4 unit 3-cube boundaries through A (3-space spanned by A's plane and the third spatial axis or time, on either side).
*Proof.* (i) *Search.* From S = {A}, repeatedly take the first link covered once in S and branch over its 5 other plaquettes;
stop when S is a Gamma-set; prune when #(once-covered links) > 4(8 - |S|). If Sigma is a Gamma-set containing A, the branch that
always picks a partner inside Sigma ends at a Gamma-set S ⊆ Sigma, so every such Sigma contains a set the search outputs.
`check_strong_coupling_gamma_sets_20261220.py` runs this on all tori L1 <= L2, L3 in {3..7}, P in {4..7} (A in plane (1,2); axes 1,2 are interchangeable; spatial
axis permutations cover the other orientations): 300 tori, output = exactly the 4 cubes through A every time: **PASS**.
(Sanity: at size 9 it finds the 3x3 plane torus on L1 = L2 = 3, as it should.)
(ii) *Extra plaquettes.* If Sigma ⊋ C (a cube) with |Sigma \ C| <= 2, pick p in Sigma \ C. Each link of p needs a second plaquette in
Sigma, and the other extra plaquette shares <= 1 link with p (Lemma 6(a)), so >= 3 links of p are cube links. Then all 4 vertices
of p are cube vertices, and with sides >= 3 this forces p to be a face of C, a contradiction. So Sigma = C.
(iii) *Large sides.* By Lemma N1(b), S <= 16/3, so each direction has <= 5 occupied slabs and the vertex coordinates lie in an arc of
<= 6 points. If a side is >= 7 (or infinite: cylinder, P = Z), shifting the arc to 0..5 of Z_7 is injective on Sigma's plaquettes and
links and preserves incidence both ways. A counterexample would therefore give one on a side-7 lattice, which (i)-(ii) exclude. ∎

**Corollary N2'.** If A = p(x) at time 0 and B = p(y) at time 1 are both in a cluster support Sigma, then either Sigma = Q_x (the time-like
unit cube on A, which requires y = x) or |Sigma| >= 9, i.e. N >= 7. If A = p(x), B = p(y) are both at time 0, then either Sigma is
the spatial cube between them (only y = x ± e_{r_A}) or N >= 7. *Proof:* only those cubes through A contain B. ∎

## 5. Lemma N3 (the cube clusters, exactly). PROVED

The clusters with support exactly Q_x consist only of copies of the polymer Q_x (a Gamma-subset of Q_x has >= 6 plaquettes).
They are the clusters of the one-polymer family {Q_x}, so by Theorem KP (finite family) their sum is log(1 + w_Q(lambda)).
**Activity.** With bottom links a_i, top links b_i and vertical links v_i, integrate a_1..a_4 with the STANDARD orthogonality
∫ chi_j(aX) chi_k(a^{-1}Y) da = delta_jk chi_j(XY)/d_j. Each side merges into the bottom loop, the v's cancel, and what is left is
∫ chi_j(b_1..b_4) chi_k(b_1..b_4) = delta_jk. SU(2) characters are real, so orientations do not matter. Hence
∫ prod_{p in Q} chi_{j_p}(U_p) = d_j^{-4} if all j_p = j, else 0, and

    w_Q(lambda) = sum_{j>=1/2} b_j(lambda_A) b_j(lambda_B) a_j^4.

(CHECKED NUMERICALLY by Monte Carlo: j = 1/2 gives 0.0626 ± 0.0016 vs 1/16; j = 1 gives 0.01233 ± 0.0005 vs 1/81 (`check_strong_coupling_mc_cube_20261220.py SEED`);
mixed j gives 0 within error.) With W = w_Q(0) = sum d_j^2 a_j^6, W_A = sum b_j'(0) d_j a_j^5, W_AB = sum b_j'(0)^2 a_j^4, and
b_j'(0) = s_j/2 - u d_j a_j, s_j = d_{j-1/2} a_{j-1/2} + d_{j+1/2} a_{j+1/2} (Lemma 2), the cube term is

    T := d_A d_B log(1 + w_Q)|_0 = W_AB/(1+W) - W_A^2/(1+W)^2,   T/u^4 = 0.24999994 at beta = 1e-3 (exact series, Part 2).

## 6. Lemma N4 (elementary envelopes). PROVED

From I_n(b) = sum_k (b/2)^{n+2k}/(k!(n+k)!): (b/2)^n/n! <= I_n <= (b/2)^n e^{b^2/4}/n!. Hence
u_- := (b/4)e^{-b^2/4} <= u <= u_+ := (b/4)e^{b^2/4}, a_j <= u_+ for all j >= 1/2, gamma <= gamma_+ := e^{b^2/4} sum_{n>=2} n^2 (b/2)^{n-1}/n!,
and e^{-tau} <= e_+ := 60.014 gamma_+. Also |b_j'(0)| <= (1+gamma)/2 + u gamma <= 1, and b_{1/2}'(0) = (1+3a_1)/2 - 2u^2 >= 1/2 - 2u_+^2.
Hence W <= gamma_+ u_+^5, |W_A| <= gamma_+ u_+^4, W_AB >= b_{1/2}'(0)^2 u^4 (all terms >= 0), and

    T >= u^4 X - u_+^8 gamma_+^2,   X := (1/2 - 2u_+^2)^2 / (1 + gamma_+ u_+^5).

## 7. The two estimates

**Lemma N5 (diagonal variance). PROVED.** e^{-12 beta}/4 <= Var_P(O_x) <= e^{12 beta}/4 on every torus.
*Proof.* Condition on all links except one link l of p(x). The conditional law of U_l has density e^h / ∫e^h with respect to Haar,
h = sum over the 6 plaquettes containing l of (beta/2)chi_{1/2}, so h in [-6 beta, 6 beta] and the density is in [e^{-12 beta}, e^{12 beta}].
O_x = (1/2)tr(U_l V) with V fixed, and under Haar U_l V is Haar, with E cos(theta) = 0 and E cos^2(theta) = 1/4. So
E[(O_x - c)^2 | rest] >= e^{-12 beta}/4 for every c, and Var >= E[Var(· | rest)]. The upper bound: Var <= E O_x^2 <= e^{12 beta}/4. ∎

**Proposition N(0). PROVED.** C_inf(0) = lim_P [ sum_x f^2 Var_P(O_x) + sum_{x≠y} f f c_P^0(x,y) ]. For x ≠ y, split the clusters
with A, B in supp by Corollary N2'. The spatial-cube part (y = x ± e_{r_A}) has N = 4. Every other part has
N >= n_0(d) := max(7, ceil(g'(d+2)/2) - 2). By Lemma 9 and the f-sum rule,
|offdiag| <= (L^3/2) E0, E0 := R^{-2}K_s [2 e_+^4 + sum_{d>=1} (4d^2+2) e_+^{n_0(d)}]. With Lemma N5:
(L^3/2)(e^{-12 beta}/4 - E0) <= C_inf(0) <= (L^3/2)(e^{12 beta}/4 + E0).
The conditions e^{-12 beta}/4 - E0 >= 1/8 and e^{12 beta}/4 + E0 <= 2 hold at beta_N with E0 <= 2.3e-16. ∎

**Proposition N(1). PROVED.** For t = 1, Corollary N2' gives c_P^1(x,y) = delta_{xy} T + rest(x,y). Here rest collects clusters
with N >= n_1(d) := max(7, ceil(g'(d+3)/2) - 2), including y = x. Note that T does not depend on P >= 4 or on x. Lemma 9 and the f-sum rule give
C_inf(1) >= (L^3/2)(T - E1), E1 := R^{-2}K_s sum_{d>=0} m_d e_+^{n_1(d)}, m_0 = 1, m_d = 4d^2+2.
By §6, C_inf(1) >= L^3 u^4/16 follows from
  (M1)  X - 1/8 >= (u_+^8 gamma_+^2 + E1)/u_-^4.
The leading count at e_+^7 is 63 sites (g' = 3) or 7 sites (g' = 4), so E1 ~ 550.6 · 63 · (60 beta)^7. The left side of (M1) is
decreasing in beta and the right side increasing (gamma_+/b and u_+/u_- increase, e_+^7/u_-^4 ~ b^3), so (M1) at beta_N gives it on (0, beta_N].
Bisection: beta_N = 1.7123e-7 (g' = 3) and 3.5617e-7 (g' = 4); a 40-point grid below beta_N is also checked. ∎
(The tail d >= 300 of the d-sums is bounded with relative error < 1e-6, since n >= 1.5d and e_+ < 1e-4.)

**Remark N7 (sharper m_up, optional). PROVED.** Lemma C only needs C_inf(H) >= C_inf(0)(C_inf(1)/C_inf(0))^H >= (L^3/16)e^{-m H}.
By N(0), C_inf(0) <= (L^3/16)kappa with kappa := 2e^{12 beta} + 8 E0 (≈ 2). So C_inf(1)/C_inf(0) >= u^4/kappa, and
m_up' = 4 log(1/u) + log kappa works in (R) instead of log 16. The constant 48 in eps = 48 K_2 is unchanged.

## 8. Assembly check and corrections

**Theorem SC assembly (PROVED given (TM)).** (N) enters only Lemma C, as C_inf(0) in [L^3/16, L^3] and C_inf(1) >= L^3 u^4/16, and
these are now proved for beta <= beta_N (g' = 3 for g = 3 tori, g' = 4 for g = 4 tori), P >= 4. (CE) holds for beta <= 1e-3, and (R) for beta < beta_0
(Strong-Coupling-CE-2026-12-20.md: margin decreasing in beta). So the theorem holds on beta < min(beta_0, beta_N), as tabulated in §0. At that beta, with b = 1 and delta_SC = m_g/2, the bound
sup omega <= (cosh(m_g/2) - 1)(1 + eps/2)/(cosh m_g - 1 - eps), eps = 48 K_2, is <= 1.4e-2 in all four rows (`strong_coupling_n_constants_20261220.py` Part 3),
so q < 1 as claimed. (With delta = 0.1, (R) would allow g = 3 up to 1.5e-7, but then eps = 2.3e8 and b = 1 no longer closes:
sup omega bound 3.7. A larger b is needed there; not pursued.)
**Corrections to REPORT.md §3.4 (N).**
1. The N = 4 clusters for C_inf(1) are exactly the repeated-cube clusters on Q_x, in all representations. They sum to log(1 + w_Q), handled exactly by Lemma N3,
   including the O(u^10) term -W_A^2. The report missed these.
2. Every other cluster has N >= 7, not >= 5 (Lemma N2: no Gamma-sets of size 7 or 8). This is why beta_N is ~1e-7 and not ~1e-15.
3. The diagonal x = y at t = 0 is not a two-source cluster quantity (CE needs A != B). It is handled by the conditional-variance Lemma N5, not by CE.
4. Error terms carry R^{-2}K_s (Lemma 9), and the sum over y uses Corollary N1' (in place of the report's "absorbed in tau_1").
5. C_inf(0) <= L^3 is now proved: in fact C_inf(0) <= (L^3/2)(e^{12 beta}/4 + E0) ≈ L^3/8.

## 9. Not done / caveats

- (TM) is STANDARD (cited), not re-proved. Odd P is untreated, as in the report. Theorem CE, Lemma 9 and Lemma 6 are used exactly as stated in Strong-Coupling-CE-2026-12-20.md,
  not re-derived. Their own finite checks pass (`strong_coupling_ce_constants_20261220.py` Part 0, re-run: PASS).
- Lemma N2's finite check is exhaustive only through the reduction (iii). The search itself is complete by construction (§4(i)).
- GUESS: pushing the search to size 10 (only the 3x3 planes, on side-3 tori, appear at 9) and using g' = 4 slabs would raise beta_N
  by a factor of a few. The rate condition (R) would still bind for g = 3.
