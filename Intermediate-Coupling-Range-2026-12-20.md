# IC: sharper cluster inputs for Theorem SC' (SU(2) 4D Wilson, volume-uniform q < 1)

Labels: **PROVED** (argument here), **STANDARD** (cited, statement given), **CHECKED** (computer arithmetic, script
named, 30-digit mpmath re-check, not interval arithmetic), **GUESS**. Setting and notation as in
Strong-Coupling-CE / -N / -Sharp-Rate-2026-12-20.md (CE, N, SR): sides L_i >= 3, girth g = min(4, min L_i),
u = a_{1/2} = I_2/I_1, a_j = I_{2j+1}/I_1, polymers = link-connected Gamma-sets, compatibility = link-disjoint.

## 0. Result

| girth | old proved range (SR Thm SC') | **new proved range** | gain | what binds now | rate-only ceiling (this tau_t) |
|---|---|---|---|---|---|
| 3 | beta <= 1.73e-7 | **beta <= 5.59e-5** (q <= 0.032 at endpoint) | x323 | signal: T_low > E1 lost at 5.98e-5 | 2.8e-4 |
| 4 | beta <= 4.26e-7 | **beta <= 1.18e-4** (q <= 1.4e-6 at endpoint) | x277 | signal: T_low > E1 lost at 1.24e-4 | 6.8e-3 |

Status: PROVED given (TM) and given the CHECKED feasibility certificates of §4 (finite arithmetic). Strong coupling
only: beta ~ 1e-4 is still ~4 orders of magnitude below the scaling region (beta ~ 2.2-2.6, u ~ 0.46-0.52).
Not a new mass-gap result (gap at small beta known since Osterwalder-Seiler 1978).

Per-plaquette loss c (wrap rate r = g(log(1/u) - c)): **CE 5.48 -> 3.19** (time-weighted) / 3.38 (uniform).
SR's targets at beta = 1e-3 were c < 2.77 (g = 3) and c < 4.15 (g = 4): girth 4 is now met at 1e-3 by the rate;
girth 3 is not. At both girths the binding constraint moved from the rate to the C(1) lower bound of (N).

Where the savings come from (c in log units): Haar/Frobenius bound log(4u/2u) = 0.69; parity + link-BFS counting
(growth bound ~ 1/0.042-ish instead of 20e = 54) ~ 1.0; FP in place of KP and link-rooted sums ~ 0.3;
decay only weakly on spatial plaquettes ~ 0.2.

## 1. Fernandez-Procacci criterion (replaces KP). STANDARD + PROVED corollary

**Theorem FP (STANDARD).** Fernandez-Procacci, CMP 274 (2007) 123 (arXiv math-ph/0605041), Thm 1 (statement read
from the arXiv text). Polymer set P, symmetric reflexive incompatibility ≁, rho in [0,inf)^P. For gamma_0 let
N*(gamma_0) = {gamma : gamma ≁ gamma_0} (gamma_0 included) and Xi_{N*}(mu) = sum over finite families of pairwise
compatible polymers in N*(gamma_0) of prod mu. If some mu in [0,inf)^P satisfies
    rho_{gamma_0} Xi_{N*(gamma_0)}(mu) <= mu_{gamma_0}  for all gamma_0,
then Pi_{gamma_0}(rho) := 1 + sum_{n>=1} (1/n!) sum_{(gamma_1..gamma_n)} |phi^T(gamma_0,...,gamma_n)| prod rho_{gamma_i}
converges and rho_{gamma_0} Pi_{gamma_0}(rho) <= mu_{gamma_0}. (phi^T = Ursell function, as in CE Theorem KP.)
Bissacot-Fernandez-Procacci (J. Stat. Phys. 139 (2010) 598) is not needed: for hard-core link sets the
improvement uses only (3.3)-type products, below.

**Corollary FP' (PROVED).** Polymers = link sets (incompatible iff they share a link). (a) Xi_{N*(Y)}(mu) <= prod_{l in L(Y)}
(1 + sum_{Y' ∋ l} mu_{Y'}): each member of a compatible family in N*(Y) contains a link of L(Y); assign it its first
such link; distinct members get distinct links (they are link-disjoint). (b) Take mu_Y = rho_Y prod_{l in L(Y)} e^{alpha_{lt(l)}}
(lt = link type, §2). If 1 + sum_{Y' ∋ l} mu_{Y'} <= e^{alpha_{lt(l)}} for every link l, FP holds. (c) For a plaquette A,
sum_{k} (1/k!) sum_{(Y_1..Y_k): some Y_i ∋ A} |phi^T| prod rho <= sum_{Y ∋ A} rho_Y Pi_Y(rho) <= K_A := sum_{Y ∋ A} mu_Y
(symmetrise over the position i, then 1/(k-1)! = 1/n!).
With rho_Y = |w(Y)|-majorant x e^{d(Y)}, d(Y) = tau_t N_t(Y\S) + tau_s N_s(Y\S) (time-like / spatial non-source
plaquettes), (c) gives the CE-form bound: clusters through A with d(supp) >= x have sum |w^T| <= K_A e^{-x}.
Lemma 9 (Cauchy) then gives C9 := K_A / R^2.

## 2. Activities: centre parity and the Frobenius bound

Labels per plaquette: class h (j = 1/2), hp (half-integer j >= 3/2), i (integer j >= 1).
**Lemma Z (PROVED).** A labelled polymer has zero Haar integral unless, at every link, the number of half-integer
plaquettes is even. *Proof:* U_l -> -U_l (Haar-invariant) multiplies chi_j(U_p) by (-1)^{2j} for each p ∋ l.
So the half-integer plaquettes form a mod-2 cycle; with Lemma 4 of CE, every link of the support has k >= 2 plaquettes.

**Lemma H (Frobenius bound, PROVED).** For a labelled polymer (X, j), |∫ prod_p chi_{j_p}(U_p) dU| <= prod_{l in L(X)} sqrt(m_l),
m_l = multiplicity of the trivial rep in ⊗_{p ∋ l} V_{j_p}. *Proof:* write each chi as a trace; U^{-1} entries are
U entries conjugated by the unitary C with C D^j(U) C^{-1} = conj D^j(U) (SU(2) irreps are self-conjugate). Then the
integral is a full contraction of the tensors P_l := E[⊗_{p∋l} D^{j_p}(U_l)], each the orthogonal projector onto
invariants (rank m_l, ||P_l||_F = sqrt(m_l)), with legs paired by unitary 2-leg maps between factors of *different*
links (consecutive links of a plaquette). Absorb the unitaries into one endpoint (Frobenius-preserving) and contract
link by link: each step contracts the current blob with one new tensor along all legs between them, a matrix product
after reshaping, so ||XY||_F <= ||X||_F ||Y||_F. The final scalar is <= prod sqrt(m_l). ∎
Bounds used: pure-h link with k plaquettes: m = Catalan(k/2) = 1, 2, 5 (k = 2, 4, 6). Any other link:
m <= prod_i d_i / d_max^2 <= (prod_i d_i)^{1 - 2/k} (V_{i*} multiplicity in the other factors <= their dimension / d_{i*}),
so sqrt(m) <= prod_i d_i^{(k-2)/(2k)} <= 2^{n_h(k-2)/(2k)} prod_{non-h} d_i^{1/3}.
Per-plaquette coefficients: h: d a = 2u (no |chi| <= d loss); hp/i: sum d_j a_j d_j^{4/3} (all four incidences worst
case), W_hp = sum_{half j>=3/2} d^{7/3} a_j ~ 8.5 u^3, W_i = sum_{int j>=1} d^{7/3} a_j ~ 8.7 u^2.
Check against exact: the cube with all j = 1/2 has true weight 4u^6; CE's crude bound (4u)^6 = 4096 u^6; Lemma H gives
(2u)^6 = 64 u^6. Exact surfaces have u^F 2^chi, so Lemma H still leaves log 2 per plaquette (GUESS: recoverable by a
vertex-local contraction bound; not attempted).
Source plaquettes: coefficient |b_k(lambda)| (CE Lemma 2) times the same link factors; R is chosen so that each source
class weight is <= the ordinary spatial weight of the same class (rho = 1 in CE's notation). CHECKED on a log grid
beta in [1e-12, beta_cap] (`ic_rate.py`, "rho=1 on grid"); below 1e-12 by the leading-order beta-independence of the
ratios (GUESS-level gap; the certified mu > 0 range below 1e-12 uses it).

## 3. Counting: BFS on links with potentials. PROVED

Plaquette types t (time-like), s (spatial); link types T (6 time-like plaquettes) and S (2 time-like + 4 spatial).
Encoding: from the root (a link or a plaquette), process queued links in a fixed order; at link l record the set T of
not-yet-discovered plaquettes of X at l (with labels), discover them, queue their links not yet queued. Every link of X
is processed exactly once, and the record determines (X, j) (link-connectedness gives completeness). Injective.
A new plaquette has 3 other links ("positions"): time-like via T -> 1 T + 2 S, via S -> 2 T + 1 S; spatial -> 3 S.
A position is either fresh (link queued now, state = that plaquette) or old (link already queued, its discovered
count rises). It is never an already-processed link (that processing would have discovered the plaquette).
**Lemma P.** Let z_{ty,c} be per-plaquette weights (coefficient x tilt e^{tau_ty}), and per processed link the factor
e^{alpha_lt} LF (LF = Lemma H link factor; zero unless k >= 2 and half-parity even). Let M_sigma (sigma = discovered
composition of a queued link) and B_{ty,c,lt} satisfy
  (i) M_sigma >= sum_{admissible T} e^{alpha} LF(sigma+T) prod_{p in T} z_p prod_{positions of p} B,
  (ii) B_{ty,c,lt} >= M_{fresh(ty,c),lt},  (iii) B_{ty,c,lt} >= M_{sigma+(ty,c)} / M_sigma.
Then sum over labelled polymers through a plaquette p0 of (weight x prod_l e^{alpha} LF) <= z_{p0} prod_{4 links} M_fresh,
and through a link l (state empty, |T| >= 2) <= M_empty(lt).
*Proof:* potential Phi = (weights so far) x prod_{queued l} M_{sigma_l}. Processing a link with state sigma and
summing over its admissible T does not increase Phi by (i)-(iii) (a fresh position contributes M_fresh <= B, an old
one replaces M_sigma' by M_{sigma'+c}, ratio <= B). At the end Phi is the polymer weight. Truncate at |X| <= N and
use backward induction over the finitely many steps; let N -> inf. ∎
Construction (`ic_count.py`): fix scalar B per link type (x1.5 for classes hp, i), compute M top-down by
M_sigma = max(RHS_sigma, max_c M_{sigma+c}/B) (so (iii) holds by construction), iterate alpha to a fixed point, step
above it by 1e-8, then check FP (1 + M_empty <= e^alpha) and (ii) exactly in 30-digit arithmetic.
Gain over CE Lemma 7: the 20-ary animal tree has growth 20e ~ 54; here parity kills the "fresh link, no partner" option
and each link is counted once, giving effective radius x_max = e^{-c}.

## 4. New constants. CHECKED (`ic_rate.py`, outputs `ic_rate_output_bcap{1e-4,3e-4}.txt`, `h_only_optimum_output.txt`)

Weights z_{t,h} = 2x, z_{s,h} = 2x e^{-Delta}, i.e. tau_t = log(x/u), tau_s = tau_t - Delta; x = 0.98 x_max(h-only).
| scheme | Delta | x | c = log(1/x) | e^{alpha_T}, e^{alpha_S} | (ii)-slack | K_A | R | C9 = K_A/R^2 |
|---|---|---|---|---|---|---|---|---|
| uniform (used for (N)) | 0 | 0.034146 | 3.377 | 1.2539, 1.2539 | 0.0150 | 0.1303 | 0.04497 | 64.4 |
| time-weighted (used for rate) | 3 | 0.041293 | 3.187 | 1.6134, 1.0493 | 0.0135 | 0.00699 | 0.00261 | 1022 |
Feasibility is certified at beta_cap = 3e-4 with all three classes; all weights increase with beta (a_j/u
increase), so it holds for every beta <= beta_cap. Compare CE: e^{-tau} = 60.0 gamma ~ 240 u; here e^{-tau_N} = 29.3 u.
x_max(h-only) for Delta = 0, 1, 3, 50: 0.03484, 0.04106, 0.04214, 0.04213 (time-weighting saves 0.19).

## 5. Theorem SC' re-assembled. PROVED given (TM) and §4

Unchanged: SR Lemma S, Theorem SC' algebra, SDW Prop SW / Lemma MP, CE Lemmas 9-12 (with C9 and decay replaced), N's
geometric facts (N >= 7 off the cube, Lemma N1, N3 exact cube term, N4 envelopes, N5 diagonal).
Changed inputs: (1) wrap/cylinder decay e^{-tau_t g t} from the time-weighted scheme, with the y-sum
Pi'(n) = sum_d (4d^2+2) exp(-max(0, tau_s(d-1) - tau_t n)) (PROVED: d(C) >= max(tau_t N_t, tau_s(N_t+N_s)) since
tau_s <= tau_t, N_t >= g t (slab), N >= d-1); a cubic polynomial in n, absorbed by mu > 0 as in SR Lemma W.
(2) E0, E1 of (N) from the uniform scheme: e_N = u_+/x_U, C9 = 64.4. mu = 2 g tau_t + log((T_low - E1)/kappa0).
Certified mu > 0 on (1e-40, beta*] by 2095-2102 log-intervals with monotone brackets (SR method):
- g = 3: beta* = 5.5934e-5: tau_t = 7.99, m_g = 23.97, mu = 1.52, -log rho = 46.43 (4log(1/u) = 44.71), theta = 6.8e6,
  b = 1: omega <= 0.016, **q <= 0.032**. mu = 0 at 5.888e-5; T_low = E1 at 5.976e-5 (signal binds).
- g = 4: beta* = 1.18e-4: tau_t = 7.24, m_g = 28.98, mu = 14.3, theta = 1.5e-4, **q <= 1.4e-6**; T_low = E1 at 1.242e-4.
Uniform in b >= 1, even P >= 2b+2, all L_i >= 3, as in SR.

## 6. Honest ceilings (GUESS unless marked; `ceiling.py`)

- With this tau_t and a perfect signal rate m_true ~ 4 log(1/u): rate ceiling 2.8e-4 (g = 3), 6.8e-3 (g = 4).
- Even a perfect Gamma-count (c = log mu_Gamma, true surface growth mu ~ 6-10, GUESS) gives rate ceilings
  0.004-0.019 (g = 3) and 0.04-0.11 (g = 4): the requirement 2 g tau_t > m_true ~ 4 log(1/u) forces u << 1.
- The polymer expansion itself (tau = 0, uniform scheme) is certified here only for u <= x_U = 0.034 (beta ~ 0.14);
  with a perfect count, u <~ 1/mu ~ 0.1-0.17 (beta ~ 0.4-0.7). The scaling region needs u ~ 0.46-0.52: no
  convergent polymer expansion of this type reaches it. The method is strong-coupling-only by construction.
- The next binding constraint is (N)'s E1 (C(1) lower bound). Options: exact treatment of the N = 7..10 clusters,
  a smaller Cauchy loss (Lemma 9 costs R^{-2} = 494), or the Jensen route of SR §7. GUESS: removing E1 entirely moves
  girth 3 to the rate ceiling 2.8e-4 (x5).

## 7. Not done / caveats

- Requested exact enumeration of small Gamma-polymers was not redone; N Lemma N2 (only cubes up to size 8) stands.
  It would only change constants, not c (the rate is set by the large-size growth in Lemma P).
- B is optimized in floating point; the final certificates are re-checked in 30-digit mpmath, not interval arithmetic.
  Bessel sums truncated at 2j <= 40 (tail < 1e-150 at beta <= 3e-4).
- rho = 1 for sources is checked on a grid only (§2). (TM) is cited (Osterwalder-Seiler 1978). Odd P untreated.
- No literature check of newer explicit strong-coupling thresholds was made.

## Handoff (for Codex Astra 2)

Proved here: Corollary FP', Lemma Z, Lemma H, Lemma P; with §4 certificates, Theorem SC' for beta <= 5.59e-5
(girth 3) and <= 1.18e-4 (girth 4). Open: (N)'s E1 now binds at both girths; the girth-3 rate needs c < 2.77.
Next piece: exact N = 7..10 cluster terms in C(1), or a vertex-local Haar bound (saves up to log 2 per plaquette).
Run: `cd intermediate_coupling_20261220 && OMP_NUM_THREADS=1 python3 -u ic_rate.py 3e-4` (~1 min); `python3 t6.py` (h-only optimum, ~40 s).
