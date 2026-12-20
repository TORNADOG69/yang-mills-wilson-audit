# Joint face tail (JT): chessboard bound, entropy transfer to the marked law, two obstructions

20-21 Dec 2026, track for the center-frustration lane (input: Center-Frustration-Vortex-Filling-2026-12-21.md = "VF",
and #283 = Wilson-Marked-Folded-Temporal-Center-Ising). Labels: PROVED, STANDARD (cited), CHECKED (numerics, not proof),
GUESS, OPEN. No mass-gap claim.

## 0. Summary

1. **Literal (JT) is false for general cut-only marks (PROVED, Prop O1).** A mark can select bad cut plaquettes, and
   (JT)'s rho can never be below the single temporal-plaquette tail to the power 1/4 (Prop O2, any law). So VF's 1/4
   loss is intrinsic, not an artifact, and "rho = single-face probability" is not available.
2. **Unmarked face-level joint tail (PROVED given the standard chessboard inequality, Thm CB).** For the periodic SU(2)
   Wilson measure mu on an even torus, for EVERY set A (connected or not) of k bad-face candidates,
   mu(all of A bad) <= rho_F^k,  rho_F = 2 C0 beta^{9/2} exp(-beta eps/8),  C0 = e^{4.5}(3pi/2)^3 (32/3)^{4.5} ~ 4.0e8,
   eps = 1 - cos(eta). Face-level, so no 6^k and no 1/4 power on top of the 1/8.
3. **Marked transfer by relative entropy (PROVED, Thm EN).** With D := D(nu||mu) = E_nu log(|h|^2/||h||^2) (depends on the
   cut marginal only), for 1 <= m <= L_min and lambda rho_F <= 1/4,
   E_nu U_min/N_e <= C283/m + 2 C* m D /(N_e log(1/(lambda rho_F))) + (12/lambda) sqrt(lambda rho_F)
                    + (4 C283/lambda) m^2 (lambda rho_F)^{m/2},    lambda = 10e, C* = max(1, C283).
   The mark costs an ADDITIVE term D*L_min/N_e (take m = L_min), not a multiplicative one. If D = O(N_e/L_min^2) the
   center part is O(1/L_min + beta^{-N}) for every N (review fix E3: D = o(N_e/L_min) gives only o(1)).
4. **Hoelder form of (JT) (PROVED, Cor H):** nu(A bad) <= M_q rho_F^{k(1-1/q)}, M_q = ||h||_{2q}^2/||h||_2^2. Sharp.
5. **OPEN:** a bound D(nu_C||mu_C) = o(N_e/L_min) (or M_q = O(1)) for the actual registered forecast h = J/K. Also: the
   crude beta_0(eps): lambda rho_F <= 1/4 needs beta of about 3.7e3 (eps = 0.134, the largest eps allowed by 6 eta < pi) to 1.1e4 (eps = 0.05) (review fix E4).

## 1. Setting

mu = periodic Wilson measure on T = Z_T x (Z_{L1} x Z_{L2} x Z_{L3}), weight exp(beta sum_p t_p), t_p = ReTr U_p /2,
d_p = 1 - t_p. As in #283/#282, mu = K^2/Z on the cut data C and the bridge is mu(.|C), so "E_bridge,mu" is E_mu.
**Assume T, L_i even** (needed for reflections). nu = |h(C)|^2 mu / ||h||^2, h depending only on the spatial links of
the two antipodal cut slices t = 0, T/2. Hence dnu/dmu is C-measurable, nu(.|C) = mu(.|C) exactly, and
D(nu||mu) = D(nu_C||mu_C).
A candidate face f (spatial (i,j) face at t = 0, base x) has the 3-cube Q_f = f x [0,1]; its six plaquettes are the
cut plaquette, the inward plaquette (t = 1) and four temporal plaquettes. By #283 §3 a bad face has one of the six
with angle >= eta from +I (spatial) or from {+-I} (temporal), 6 eta < pi. Either way d_p >= eps := 1 - cos eta.
So "f bad" implies F_f := {some plaquette of Q_f has d_p >= eps}. All bounds below are for F_f (an upper event).

## 2. Obstructions to literal (JT). PROVED

**Prop O1.** Let A be any k faces, phi >= 0 smooth with support in [eps, 2], phi = 1 on [eps', 2] (eps' > eps), and
h(C) = prod_{f in A} phi(d_{cut}(f)). Then h is a smooth cut-only mark and nu(all of A bad) >= nu(cut deficits >= eps' on
A) = 1. So no rho < 1 works for all cut-only marks: (JT) must use quantitative information on h. Hoelder (Cor H) is
attained by h = 1_E (E C-measurable): nu(E) = 1 = M_q mu(E)^{1-1/q}. Here D = log(1/mu(supp h)), which is what Thm EN pays.

**Prop O2 (any law, marked or not).** A spatial edge e on the cut lies in four cut faces A_e, and the temporal plaquette
p_e over e lies in all four cubes Q_f. So {d_{p_e} >= eps} implies all of A_e bad (as candidates), and (JT) forces
rho >= P(d_{p_e} >= eps)^{1/4}. A row of k coplanar faces is covered by ceil(k/2) temporal plaquettes, so rho >= ~P_plaq^{1/2}
there. Hence (JT) with rho = O(beta^{-1}) needs the marked temporal-plaquette tail O(beta^{-4}), not O(beta^{-1}).
CHECKED (mc_faces.py, SU(2) heat bath on 4^4): adjacent coplanar faces are strongly correlated, P(pair)/P(face) =
0.12 at beta = 16, eps = 0.3 (P(face) = 1.3e-3), and 0.15 at beta = 8, eps = 0.5 (P(face) = 6.9e-3).

## 3. Thm CB (unmarked face-level chessboard). PROVED given STANDARD inputs

STANDARD: (i) site-reflection positivity of the Wilson action (condition on the reflection plane links; every plaquette
lies in one closed half; plane plaquettes are a theta-invariant positive factor; Osterwalder-Seiler 1978, Seiler LNP
159; the workspace already uses it in Fixed-Link-Staple-Errors.md). (ii) The chessboard inequality for block events
on blocks B = 1 (closed unit hypercubes, overlapping on boundaries), L/B even: Froehlich-Israel-Lieb-Simon (1978/80),
Biskup, Prague notes, Thm 5.8: P(cap_t theta_t(A_t)) <= prod_t P(cap_s theta_s(A_t))^{1/N}, N = number of sites.

**Statement.** For any set A of k candidate faces (any cuts, sides, orientations), mu(cap_{f in A} F_f) <= rho_F^k.

Proof. F_f depends only on links of Q_f, a 3-face of the hypercube block at base(f); assign f to that block. Faces in
one block have distinct orientations; let j_x in {1,2,3} be their number and A_x the block event (intersection).
Dissemination of a single (i,j)-face event: reflections reach every position in directions i, j, t and one parity
class in the transverse spatial direction k, so it is the event "every (i,j,t)-cube with x_k of fixed parity has a
plaquette with d >= eps". There are N/2 such cubes and each plaquette lies in exactly 2 of them, so at least N/4
plaquettes have d_p >= eps. For j orientations the families have j N/2 cubes and each plaquette is in at most 4 cubes
over all families, so at least max(N/4, jN/8) >= jN/8 plaquettes are bad. Energy: Z_dis <= exp(beta(6N - eps jN/8)).
Entropy: gauge-fix on a maximal tree (exact; 3N+1 free links), restrict every free link to the geodesic ball of radius
delta about I; each plaquette angle <= 4 delta, so d_p <= 8 delta^2, and the Haar ball fraction is
(2 delta - sin 2 delta)/(2 pi) >= (2/(3pi)) delta^3 (1 - delta^2/5). With delta^2 = 3/(32 beta),
Z >= exp(6 beta N) [C0^{-1} beta^{-9/2}]^N (c delta^3). So P(dis A_x)^{1/N} <= 2 C0 beta^{9/2} e^{-beta eps j_x/8} once
(c delta^3)^{-1/N}(1 - delta^2/5)^{-3} <= 2. Here (1 - delta^2/5)^{-3} <= 1.006 for beta >= 10 (review fix E5: it is 1.058 at beta = 1), and the root factor is <= 1.98
once N >= 1.02 log2(164 beta^{3/2}). Since 2 C0 beta^{9/2} >= 1, this is <= rho_F^{j_x}. Multiply over blocks. QED
Remarks. The beta^{9/2} is the true entropy exponent: 9 non-gauge modes per site, and equipartition gives
<d_p> ~ 3/(4 beta). CHECKED: <d> = 0.0963, 0.0474, 0.0236, 0.01173 against 3/(4beta) = 0.0938, 0.0469, 0.0234, 0.01172 at
beta = 8, 16, 32, 64. The rate 1/8 is crude. The measured face rate is about 2.4 per unit beta*eps (eps = 0.1,
beta 32 -> 64), so rho_F is very conservative.

## 4. Thm EN (marked center frustration via relative entropy). PROVED (uses Thm CB, VF Lemma VF, #283 §3)

Step 1 (deterministic, PROVED, variant of VF Thm VF). Cone-fill only components C of the bad set with |C| < m (they
have diam_inf <= |C|/2 < L_min/2), and apply #283's box repair to the rest (it holds for any cochain, windings included).
Then U_min <= Y + C283 N_e/m with Y = sum_C phi(C), phi(C) = |C|^2 if |C| < m and C283 m |C| if |C| >= m.
Step 2 (Gibbs variational, STANDARD). For s > 0, E_nu Y <= (1/s)[D(nu||mu) + log E_mu e^{sY}].
Step 3 (polymer domination, PROVED). With w(A) = e^{s phi(A)} - 1, expanding prod_C (1 + w(C)) over the components gives
e^{sY} <= sum over families of disjoint connected face sets {A_i}, all contained in the bad set, of prod w(A_i). By Thm
CB (valid for unions, no connectivity needed), E_mu e^{sY} <= sum prod w(A_i) rho_F^{|A_i|} <= exp(sum_A w(A) rho_F^{|A|}).
At most lambda^{k-1} connected k-sets contain a given face (lambda = 10e as in VF), and N_F = N_e candidate faces.
Step 4. Take s = log(1/(lambda rho_F))/(2 C* m). Then s phi_k <= (k/2) log(1/(lambda rho_F)) for all k, so
w_k <= s phi_k (lambda rho_F)^{-k/2}, and with y = sqrt(lambda rho_F) <= 1/2,
log E_mu e^{sY} <= (s N_e/lambda) sum_k phi_k y^k <= (s N_e/lambda)[12 y + 4 C283 m^2 y^m].
Dividing gives the bound in §0.3. QED
Feeding into #283 §2: the center term 2 E|h|^2 U_min/N_e is 2||h||^2 times this bound. With m = L_min and
N_e = 3 L1 L2 L3 >= 3 L_min^3, the mark term is <= 2 C* D/(3 L_min^2 log(1/(lambda rho_F))).
Density corollary (PROVED, same route with Y = B): E_nu B/N_e <= [D/N_e + (e^s - 1) rho_F]/s for every s > 0.

**Cor H (Hoelder form of JT, PROVED).** nu(E) <= M_q mu(E)^{1-1/q} for any event E. With Thm CB,
nu(A bad) <= M_q (rho_F^{1-1/q})^k for every set A, and VF Cor JT holds with its probabilistic terms times M_q.
Also D <= q' log M_q for 1/q + 1/q' = 1 (Jensen), so a bounded M_q gives D = O(1), and Thm EN needs only the weaker input.

## 5. Why route (b) (one-plaquette conditioning) was not used

The conditional law of one off-cut link is the von Mises-type density exp(beta k W_0) on S^3 relative to its staple sum.
Its tail for a given plaquette is small only when the other five staples are aligned, and a misaligned staple is itself
a joint bad event. So no bound uniform over the environment exists, and factorizing along separated plaquettes needs
the same joint input. Conditioning on the cut C does remove the mark exactly (nu(.|C) = mu(.|C)), and Thm EN uses
exactly that: the mark enters only through D(nu_C||mu_C). GUESS: a uniform-in-C off-cut bound fails, because wild cut
faces next to A force center flux through A's temporal plaquettes with probability of order one. Not needed above.

## 6. Status

- PROVED: Props O1, O2; Thm CB (given STANDARD RP + chessboard, even sides); Thm EN; Cor H; density corollary.
- CHECKED: <d_p> ~ 3/(4 beta) (entropy exponent 9/2); strong adjacent-face correlation (Prop O2 is real).
- OPEN: D(nu_C||mu_C) = o(N_e/L_min) for the actual registered forecast. A localized forecast plausibly has D = O(1)
  (GUESS). Better constants (rate 1/8 -> ~1, smaller C0) via side-4 blocks or Gaussian entropy in Z_dis.
- Not claimed: anything about #283's other terms (folded high tails, source derivatives, late shear), q < 1, or a gap.

Files: jt_20261221/JT.md, jt_20261221/mc_faces.py (usage: python3 -I mc_faces.py L beta sweeps seed), mc_b*.out.
