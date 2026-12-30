# F27. The curvature of the effective action at a good output is the classical one, up to an error of order beta^(1/2)
Lane F, Dec 30 2026. For F26's map (evenly smearing step). Labels: V proved, C conditional or sketch, OPEN. **Not a gap proof.** Same in U(1).
Setting: original Wilson measure, SU(2), d = 4, L odd, beta >= 1, 0 < kappa <= 1. S_eff = -log output density. This writes out, for our map, the kind of statement that STATUS-DOT 13:45 section 3 reports for Dot's map at V = 1; here for every V that is good nearby.

## 1. Statement
Notation of F24: frames, link variables X_l (tree links 0), H(X) = sum of the terms given V, in units where H has a factor beta. Let
  M_V = (1/beta) Hess H at X = 0 (without the Haar term), a positive form of range one cell with M_V >= m_0 = c kappa L^(-a) where V is good (F24 Step 2);
  A_e(X) in R^3 = the first-order part of the average of q_e(z) V_e^(-1), a linear form in the X_l of the two cells of e;
  **K_V(e, e') = kappa delta_(ee') 1 - kappa^2 A_e M_V^(-1) A_(e')^T**, the classical Hessian of the quadratic action at X = 0. M_V^(-1) means the inverse with X = 0 outside the ball of R_2/2 cells around the supports (V may be bad further away).
  At V = 1 this is F26's kappa = 1 column. For V not 1 it differs from the Hessian of the true minimum of H by O(delta L^a), which is within the error below.
For an infinitesimal change V_e -> exp(t v_e) V_e, v_e in R^3, S''(v, v) = second derivative of S_eff at t = 0, and S''(v, v') is its polarisation (this fixes the order of factors when v, v' sit on the same link).
**Theorem (V).** There are C, c, a with the following property. Let R_2 = C (L/kappa)^a log(2 beta), and suppose
  (H2) beta >= (C L/kappa)^a (log 2 beta)^a and V good at level delta <= beta^(-1/2) within R_2 cells of the supports considered.
Then for v supported on links near one cell and v' on links near another,
  **| S''(v, v') - beta K_V(v, v') | <= C beta^(1/2) (L/kappa)^a (log 2 beta)^a |v| |v'|.**
At V = 1 on a torus of side at most exp(beta^c), the symbol of S'' on transverse fields satisfies, for |k| <= 1,
  S''^(k) = beta |k|^2 [1 + O(|k|^2)(L/kappa)^a + O(beta^(-1/2) (L/kappa)^a (log 2 beta)^a)].

## 2. Proof of the first part
**Exact formula.** With q = Q_e V_e^(-1) and f_v = kappa beta sum_e v_e . Im q_e (up to sign),
  S''(v, v') = kappa beta E[ sum_e v_e . v'_e Sc q_e ] - Cov(f_v, f_v')  (law given V).
(V_e -> exp(tv) V_e; the kernel is constant times exp(-kappa beta(1 - Sc(V_e^* Q_e))).)
**Good event.** Let G be the event that all cells within R_2/2 of the supports have action at most A_0 = C (L/kappa)^a (log 2 beta)^a. By F22 (delta <= beta^(-1/2) makes the V term harmless) with s = C' log 2 beta, 1 - P(G) <= beta^(-C''), C'' as large as we like. On G, |X_l| <= eps := beta^(-1/2)(L/kappa)^a (log 2 beta)^a there.
Take a smooth chi equal to 1 on G and 0 where some action exceeds 2 A_0, |grad chi| <= beta^C. Terms with 1 - chi or grad chi contribute at most beta^(-10), all functions being bounded by powers of beta.
**Linear part.** On supp chi: Sc q_e = 1 + O(L^a eps^2) and Im q_e = A_e(X) + O(L^a eps^2). So the first term is kappa beta v.v' + O(beta eps^2 L^a), and f_v = kappa beta v.A(X) + kappa beta O(L^a eps^2).
**Integration by parts.** On supp chi, grad_l H = beta (M_V X)_l + b_l + r_l, with b constant (V need not be a critical point) and |r_l| <= C beta L^a eps^2 (Haar contributes O(eps)). For g bounded by powers of beta: E[chi grad_l H g] = E[chi grad_l g] + O(beta^(-10)). Centering g,
  beta Cov((M_V X)_l, g) = E[grad_l g] - Cov(r_l, g) + O(beta^(-9)).
Apply (beta M_V)^(-1) on the ball D of R_2/2 cells, taken one layer inside the good region, with X = 0 outside. Its entries decay like e^(-c m_0 dist/L^a) (Combes-Thomas). The coupling to the links just outside D gives the extra term -M_DD^(-1) M_(D,dD) Cov(X_dD, g), at most beta^C e^(-c' m_0 R_2/L^a) <= beta^(-10) for l near the supports. Hence for such l
  Cov(X_l, g) = sum_l' (beta M_V)^(-1)_(ll') ( E[grad_l' g] - Cov(r_l', g) ) + O(beta^(-8)).
Take g = f_v' : E[grad g] = kappa beta A^T v' + O(kappa beta L^a eps), and |Cov(r_l', g)| <= C beta L^a eps^2 . kappa beta L^a eps.
Multiply by kappa beta v.A: the main term is kappa^2 beta v.A M_V^(-1) A^T v'. The errors are at most
  kappa beta . (beta m_0)^(-1) L^a [ kappa beta L^a eps + beta L^a eps^2 . kappa beta L^a eps ] and kappa beta L^a eps^2 . kappa beta L^a eps,
all at most beta^(1/2) (L/kappa)^a (log 2 beta)^a, since eps is beta^(-1/2) up to such factors. []

## 3. Proof of the second part (V = 1, torus side between C R_2 and exp(beta^c), k not 0)
- **Classical symbol.** K_1(v, v) = min over X of |curl X|^2 + kappa |v - A X|^2.
  Lower bound: curl A X is an average of fluxes through L x L squares (F26 Lemma 1), so |curl A X|^2 <= |curl X|^2 by Jensen in coarse units. So the minimum is at least that of k^2|w|^2 + kappa|v - w|^2, i.e. K_1^(k) >= k^2/(1 + k^2/kappa) on transverse v (k^2 the lattice value).
  Upper bound: take the slowly varying fine field with the same average; its cost differs by a real, even factor 1 + O((L/kappa)^a k^2). So K_1^(k) = |k|^2 (1 + O((L/kappa)^a |k|^2)).
  (Referee's numbers, L = 3, 5, k from .1: (K/k^2 - 1)/k^2 is about -.85 at kappa = 1 and about -9 at kappa = .1.)
- **Error kernel.** E(e, e') = S''(e, e') - beta K_1(e, e') is translation invariant, even about link midpoints, and annihilates pure gauges: V = 1 is critical (colour rotations) and both actions are gauge invariant.
  Size: C beta^(1/2)(L/kappa)^a(log 2 beta)^a for every pair, by the first part, which holds at any separation. Use this up to distance R_3 = C (L/kappa)^a (log 2 beta)^2.
  Beyond R_3 apply F24's Proposition to Cov(E[f_v | exterior], f_v'): at most C (kappa beta)^2 2^(-rho/(R_1 + 1)), which is below beta^(-10) there; K_1 decays by Combes-Thomas.
  So the sum over e' of (1 + rho^2)|E| is at most C beta^(1/2)(L/kappa)^a(log 2 beta)^a with a larger a.
- **From moments to the symbol.** E^ is even with bounded second derivatives, so E^(k) = E^(0) + O(|k|^2) times the moment. E^_mn(0): gauge annihilation gives E^_mn(t e_n) = 0 at t = 2 pi/side, so |E^_mn(0)| <= t^2 times the moment <= |k|^2 times the moment for every k not 0. []

## 4. Meaning
- After one step with L up to a power of beta, the stiffness of the output at long wavelength is beta (1 + O(beta^(-1/2+))). For V = 1 this gives for our map, with a written proof, what Dot's section 3 reports for the native map.
- At V = 1 the true correction should be of order 1, not beta^(1/2): the cubic terms enter with odd Gaussian moments (C). For V not 1 it is generically of order beta delta, up to beta^(1/2). The bound here is too weak to separate these.
- **So the SU(2)-specific part, a shift -(11/(3 pi^2)) log L of beta, is NOT reached.** It needs the next order of the same expansion: errors O(beta^(-1/2)) instead of O(beta^(1/2)), and the one-loop number for this map. The method (integration by parts on the good event, F22, F24) goes to any fixed order in principle (C).

## Referee note
One fresh pass, Dec 30: first part upheld (coupling at the edge of the region added); in the second part the splitting radius and the use of F24 were wrong and are replaced as the referee proposed; k = 0 on the torus treated separately. The comparison with Dot's section 3 is mine and only as good as the summary there.
