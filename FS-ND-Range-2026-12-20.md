# FSND: closing (FS), (ND), (R) of Theorem SZZ-shear, SU(2) 4D Wilson, fixed mesh, beta < 1/12 (repo convention)

Labels: **PROVED** (argument here), **STANDARD** (cited; [m] = theorem number from memory, not re-read), **EXT** (my reading
of a cited proof), **CHECKED** (script, output quoted), **GUESS**. Repo convention: weight exp((beta/2) chi(U_p)), chi = tr in
the fundamental, so O_p = chi/2 in [-1, 1]. Inputs as in SZZ = Shen-Zhu-Zhu-Shear, SDW, N, SR, IC (the *-2026-12-20.md notes).
Scripts (this folder): `gamma_sets_pair.py`, `fsnd_rate.py` (+ `ic/`), `fsnd_rates.py`. Outputs: `gs10_out.txt`,
`gs10_48_out.txt`, `rate_out_{3e-4,1e-3,2e-3}.txt`.

## 0. Result
1. **(FS) is PROVED for beta < artanh(1/18) = 0.0556**, uniformly in the torus side, by Dobrushin's theory, not by SZZ
   (Thm FSL-D, Cor FS-D below), together with an **explicit transfer gap** E_1(p) >= m_D := -log(18 tanh beta) for every
   spatial side p (Prop GAP-D). On 0.0556 <= beta < 1/12, (FS) stays open: SZZ prove LSI only on periodic tori, and the
   torus/cylinder comparison is a boundary-condition statement (Sec. 1c).
2. **(R) cannot be met by any SZZ- or Dobrushin-type rate.** These rates count link paths, about log(1/beta) per slab. The
   signal decays at a surface rate, at least 4 tau_t ~ 4 log(1/u) per slab. PROVED on (0, 2e-3]: 2 m_D < 4 tau_t <= inf supp sigma
   <= m*, so 2 m_g > m* fails whenever m_g <= m_D (table, Sec. 3). The SZZ rate (EXT) is smaller still. So Theorem
   SZZ-shear cannot be closed with SZZ's rate at any beta. The rate has to come from the cluster expansion.
3. **(ND) beyond the old range (PROVED, given a CHECKED finite search).** Every Gamma-set of size <= 10 that contains A and a
   parallel time-1 plaquette is the cube Q_x or a closed 10-plaquette surface (`gamma_sets_pair.py`). So the generic
   remainder in C(1) starts at N = 9, not N = 7, on girth-4 lattices.
4. **New proved range: Theorem SC' at girth 4 (all spatial sides >= 4, so every isotropic torus p >= 4) holds for
   0 < beta <= 1.488e-3**, up from 1.18e-4 (x12.6). At the endpoint, b = 1 gives q <= 0.079. PROVED given (TM) and the CHECKED
   certificates. Girth 3 is unchanged (5.59e-5). This is the **plane-wave model source**. For the registered #64 source,
   (N_q) is still missing (RS). Strong coupling only; the gap there is known since 1978. **Not a mass-gap result.**

## 1. (FS): thermal trace, uniform in volume
**1a. What SZZ give (STANDARD, arXiv:2204.12737; statements re-read this session via the PDF text).** Under Assumption 1.1
(beta_repo < 1/12): Cor 4.4 gives LSI(2/K_S) on each periodic torus with all sides L, L-free. The proof of Cor 4.11
((4.26)-(4.29)) gives Cov_{mu_L}(f,g) <= c_1 d(g) e^{-c d(Lambda_f,Lambda_g)} |||f||| |||g||| + e^{-2tK_S} ||f||_2 ||g||_2 with
t ~ d/B. Here f, g are smooth cylinder functions with disjoint edge supports, d is the vertex distance on the torus, and
c_1, c, B do not depend on L. So |B_p(t)| <= C_G e^{-m_0 min(t, p-t)}. **This does not bound B_p(t) - C(t) - C(p-t).**
That difference compares the torus with the cylinder Z x Z_p^3, a change of boundary condition, not a covariance of two fixed
local functions. "Clustering the long way round" bounds only the decay rate of the thermal trace g(s) = Tr(Q K_p^s),
which is SZZ Lemma Z2: rate E_1 >= m_0. It does not bound the prefactor g(s_0). That needs a finite-size estimate (FSL).
**1b. Dobrushin closes FSL and FS on beta < 0.0556.**
- *Lemma TV (PROVED).* If d nu/d mu is proportional to e^psi with osc psi <= delta, then ||nu - mu||_TV <= tanh(delta/4).
  *Proof.* For any A with p = mu(A), nu(A) <= p e^delta/(p e^delta + 1 - p). Maximize over p. ∎
- *Prop D (PROVED).* Single-link conditionals: changing link j changes the energy of U_i only through the single plaquette
  that contains both, by (beta/2)(chi(U V) - chi(U V')), with oscillation <= 4 beta. So C_ij <= tanh(beta). Each link has 18
  neighbours (6 plaquettes x 3 links). **Dobrushin's condition holds with alpha := 18 tanh(beta) < 1 iff beta < 0.05561.**
  Gauge invariance plays no role (no gauge fixing needed).
- STANDARD [m]: Georgii, *Gibbs Measures* (2nd ed.), Thm 8.7 (uniqueness) and Thm 8.20 (comparison:
  |mu(f) - mu~(f)| <= sum_{i,j} delta_i(f) D_ij b_j, D = sum_n C^n). Föllmer, J. Funct. Anal. 46 (1982) 387 (covariance:
  |Cov(f,g)| <= (1/4) sum delta_i(f) D_ij delta_j(g)). Both hold for compact single-spin spaces and for finite or countable
  index sets. Since C_ij = 0 unless i ~ j, sum_{j: dist(i,j) >= l} D_ij <= alpha^l/(1-alpha).
- *Thm FSL-D (PROVED given the above).* Fix a plaquette observable O_p. For every s >= 3 and every p >= 3 (any spatial sides),
  |E_{s x p^3}(O_p) - E_{Z x p^3}(O_p)| <= eps(s) := 8 alpha^{floor((s-1)/2)}/(1 - alpha).
  *Proof.* Give spatial links at time t the label t and temporal links [t, t+1] the label t + 1/2. Neighbours differ by
  <= 1. Let Lambda_r be the links with labels in [tau_0 - r, tau_0 + 1 + r], with r = floor((s-3)/2). The conditional kernel
  gamma_{Lambda_r}(.|xi) is the same local formula on the s-torus and on the cylinder, and the cylinder (TM) limit is Gibbs
  (Feller specification). So the difference is <= sup_{xi,eta} |gamma_{Lambda_r}(O|xi) - gamma_{Lambda_r}(O|eta)|. Apply Thm 8.20
  on Lambda_r with b_j <= sum_{k not in Lambda_r} C_jk, then sum paths to the exterior (length >= r + 1). Also
  delta_i(O_p) <= 2 on 4 links. ∎
- *Cor FS-D (PROVED).* 1 + g(s) = Z_{s x p^3}/lambda_0^s. d/dbeta log(1 + g(s)) = sum over the 6 s p^3 plaquettes of
  [E_s(O) - E_inf(O)]. The derivative of log lambda_0 is the limit of (1/T) d log Z_T; log Z_T is convex and lambda_0 is
  analytic and simple. g = 0 at beta = 0 (rank-one K), and alpha increases in beta. So
  **log(1 + g(s)) <= 48 beta s p^3 alpha^{floor((s-1)/2)}/(1 - alpha)**, uniformly in p. With Prop GAP-D,
  g(s) <= g(s_0) e^{-m_D (s - s_0)}. Taking s_0 ~ 8 log p / m_D gives (FS) with m_g = m_D and kappa <= 7 (polynomial with a
  log factor). Sample values (`fsnd_rates.py`): beta = 1e-2, p = 64: log(1 + g(p-2)) <= 4.3e-16; beta = 1e-3, p = 16: 9.5e-8.
- *Prop GAP-D (PROVED given Föllmer and (TM)).* For F a bounded function of the time-0 links,
  Cov_T(F, tau_t F) <= C_F alpha^{min(t, T-t)}, where C_F depends on p but not on T. The Laplace argument of SZZ Lemma Z2
  gives **spec(K_p | Omega^perp) in [0, 18 tanh beta]**, i.e. E_1(p) >= m_D = -log(18 tanh beta) for all p.
  This is explicit, unlike SZZ's c_N.
**1c. On [0.0556, 1/12): FSL is GUESS.** It would need a uniform LSI with boundary conditions, or a cross-volume Duhamel
estimate built on (4.28). SZZ prove neither (Remark 1.3 concerns the limit measure only). Not attempted.

## 2. (ND): signal lower bound
- **Why SZZ/Dobrushin cannot give it.** They give only upper bounds. Comparison theorems are first order in beta, so their
  error is O(beta) against a signal C(1) ~ u^4 ~ beta^4/256. At beta = 0, C = 0 (θG and τ_D G have disjoint supports
  under Haar). Any proof must compute the leading clusters exactly. Log-convexity (SR Lemma S) then needs only C(0)_up and
  C(1)_low.
- **Lemma N2+ (CHECKED, exhaustive).** Let A = p(0) be a (1,2)-plaquette at time 0. On every torus with all sides in
  {4, ..., 8} (375 tori), every link-connected Gamma-set Sigma with |Sigma| <= 10 that contains A and some parallel plaquette
  at time 1 is either the time-like cube Q_0 or a closed surface of exactly 10 plaquettes (every link in exactly 2 of them;
  2x1x1 boxes in the (1,2,t) directions and bent variants). There are none of size 7, 8 or 9. Over all tori there are at most
  **20 pairs (Sigma, B) per x** (`gs10_48_out.txt`: PASS, 109 s).
  *Completeness (PROVED):* the search branches on partners of a once-covered link. When S is already a Gamma-set and
  S != Sigma, it branches on every plaquette sharing a link with S (Sigma is link-connected). It prunes when the number of
  once-covered links exceeds 4(KMAX - |S|), and it memoizes. Every Sigma is therefore reached.
  *Large sides (PROVED):* N Lemma N1(b) with g' = 4 gives S <= 5. Since >= 2 directions are occupied, each direction has
  <= 4 slabs, so its vertex coordinates lie in an arc of <= 5 points. A side >= 6 (or Z) is then equivalent to side 6, as in
  N Lemma N2(iii).
- **Lemma X (PROVED).** Such a closed 10-surface Sigma_0 has no proper Gamma-subset (each link lies in exactly 2 of its
  plaquettes, and it is link-connected). So the clusters with support Sigma_0 sum to log(1 + w), as in N Lemma N3.
  Orthogonality forces one j on all faces, and Frobenius (IC Lemma H, m_l = 1) gives |Haar| <= 1. With |b_j'(0)| <= 1 (N4)
  and sum_j (d_j a_j)^k <= gamma^k: |d_A d_B log(1 + w)| <= 1.01 gamma_+^8 (gamma_+ < 0.5).
- **Prop N(1)+ (PROVED given TM, CE/IC Lemma 9, the f-sum rule).** At girth 4,
  C(1) >= (L^3/2)(T_low - E1+), with E1+ = C9_U sum_d m_d e_N^{max(9, 2d+4)} + 20 * 1.01 gamma_+^8. The old exponent was 7.
  C(0)_up is unchanged.

## 3. (R): explicit rates (`fsnd_rates.py`; m_SZZ is EXT, from (4.28)'s condition 2 - log B + log C0 + C0/B <= -2c, t = d/B)
| beta | m_D | m_SZZ | 2 m_D | 4 tau_t (proved <= inf supp sigma, girth 4) | 4 log(1/u) (GUESS m_true) |
|---|---|---|---|---|---|
| 1e-4 | 6.32 | 1.45 | 12.6 | 29.6 | 42.4 |
| 1e-3 | 4.02 | 0.67 | 8.0 | 20.4 | 33.2 |
| 1e-2 | 1.72 | 0.16 | 3.4 | - | 24.0 |
| 5e-2 | 0.11 | 0.02 | 0.2 | - | 17.5 |
PROVED on (0, 2e-3]: 2 m_D < 4 tau_t <= m*. So FS-D and GAP-D cannot satisfy (R) there. GUESS (true mass ~4 log(1/u)): the same
holds on all of (0, 1/12). Reason: link-path clustering pays about one factor beta per slab, while the source correlation
needs >= 4 plaquettes per slab (girth). That is a factor >= 4 in the exponent, and (R) tolerates only 2.
SDW/SR Prop OB already showed that (R) cannot be dropped. So the clustering rate must be >= half the signal rate.
Only cluster expansions give such a rate (m_g = g tau_t, IC).

## 4. Final range (Theorem SC', girth 4, with Prop N(1)+). PROVED given (TM) + CHECKED certificates
`fsnd_rate.py 2e-3` is IC's `ic_rate.py` with only n1 and E1 changed. Fernández–Procacci feasibility holds at beta_cap = 2e-3
in both schemes (30-digit re-check; uniform C9 = 67.1, time-weighted C9 = 1663). mu = 2 g tau_t + log rho > 0 is certified
on (1e-40, 1.4884e-3] (2126 log-intervals, monotone brackets, min mu = 4.5). mu = 0 at 1.5667e-3, and T_low > E1+ holds up
to 1.5676e-3, so the signal binds. At 1.4884e-3: tau_t = 4.71, m_g = 18.8, -log rho = 33.1 (4 log(1/u) = 31.6),
theta = 2.5e5, b = 1: omega <= 0.040, **q <= 0.079**. Cross-checks: cap 1e-3 certifies to 9.5e-4 (q <= 9.6e-4); cap 3e-4 to
2.85e-4 (q <= 8.4e-6). Girth 3 reproduces IC (5.52e-5 to 5.59e-5).
Caveats, all inherited from IC: rho = 1 for sources is checked on a grid only down to 1e-12; certificates use 30-digit
arithmetic, not interval arithmetic; odd P is untreated; (TM) is cited (Osterwalder–Seiler 1978). The new finite input is
the exhaustive search on sides 4..8 plus the arc reduction above.

## 5. Status and exact missing estimates
| item | label |
|---|---|
| Lemma TV, Prop D, Thm FSL-D, Cor FS-D, Prop GAP-D (beta < 0.0556) | PROVED (Georgii 8.7/8.20 [m], Föllmer 1982 [m]) |
| FSL / FS on [0.0556, 1/12) | GUESS (boundary-condition LSI needed) |
| (R) fails for SZZ/Dobrushin rates on (0, 2e-3] | PROVED (m_SZZ itself EXT) ; on (2e-3, 1/12): GUESS |
| Lemma N2+ (search) | CHECKED, exhaustive ; Lemma X, Prop N(1)+ PROVED |
| Theorem SC' girth 4, beta <= 1.488e-3, plane-wave source | PROVED given (TM) + CHECKED certificates |
| Theorem SZZ-shear beyond 1.5e-3 | OPEN |
**Exact missing estimates past 1.5e-3:** (a) a proved wrap/gap rate m_g with 2 m_g > m* at beta where the polymer
expansion still converges, i.e. a per-plaquette loss c < (1 - 2/g) log(1/u) (SR §7). No stochastic-analysis rate can supply
this. (b) C(1) > 0 quantitatively: E1+ is dominated by the N = 9, 10 clusters. Extending the search to size 12 would push
the remainder to N >= 11 (GUESS: about x2-3 more in beta, until the rate binds near IC's ceiling 6.8e-3). (c) For the
registered #64 source: (N_q) (RS). Beyond u ~ 0.034 (beta ~ 0.14) no convergent polymer expansion of this type exists,
so beta < 1/12 cannot be filled by this route.
**Handoff (Codex Astra 2):** proved here are FS-D, GAP-D and the girth-4 range 1.488e-3. Next piece: the size-11/12 search
(`python3 -I gamma_sets_pair.py 12 4 8`, extend classify) and exact surface terms, then rerun
`OMP_NUM_THREADS=1 python3 -u fsnd_rate.py 5e-3`.
