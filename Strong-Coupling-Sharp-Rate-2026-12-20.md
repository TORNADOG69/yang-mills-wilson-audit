# SCQ: the rate condition of Theorem SC, weakened to its sharp form, and why it cannot be removed

Labels: **PROVED** (full argument here), **PROVED|IN** (full argument here from the inputs of §1, cited exactly),
**STANDARD** (cited, not re-derived), **CHECKED** (script output quoted), **GUESS**.
Numbers: `OMP_NUM_THREADS=1 python3 -I strong_coupling_sharp_rate_20261220.py` (output in `scq_constants_output.txt`, about 3 min).
Setting and notation as in Small-Delta-Weight-2026-12-20.md (SDW), Strong-Coupling-CE-2026-12-20.md (CE),
Strong-Coupling-N-2026-12-20.md (N). SU(2) Wilson action, spatial sides L_i >= 3, girth g = min(4, min L_i),
plaquette shear source S = sum_x f(x) O_x, f = sin(2 pi (x_1+s)/L_1), u = a_{1/2}, gamma = sum d_j^2 a_j.

## 0. Result

1. **Theorem SC' (PROVED given (TM)).** Uniform q < 1 for every integer b >= 1, every even P >= 2b+2, all spatial
   sides >= 3, on
   - girth 3 (some side = 3): 0 < beta <= 1.7313e-7  (was 3.60e-9: x48), q <= 6.9e-4 at the endpoint;
   - girth 4 (all sides >= 4): 0 < beta <= 4.263e-7  (was 3.56e-7), q <= 1.9e-9 at the endpoint.
   Two changes: the wrap-around rate is g tau, not g(tau - delta) (the delta split is replaced by a cubic
   polynomial), and the signal rate is the sharp -log rho with rho = C(1)_low / C(0)_up, not 4 log(1/u) + log 16.
2. **The rate condition cannot be removed (Prop OB, PROVED).** With exactly the proved inputs (CE wrap rate g tau,
   cylinder support, (N) values, (TM)), the condition mu := 2 g tau + log rho > 0 is **sharp**: when mu < 0 there is
   a PSD reversible model satisfying every input with sup q -> 1. Ideas (i) (Theorem SQ), (ii) (cosh-moment comparison
   with the cylinder measure) and (iii) (better signal lower bound) are all functionals of the same inputs, so none of them
   can pass mu = 0. Idea (iii) can only move -log rho down to the true signal rate, which buys at most a factor 1.6 in
   beta at girth 3 (ceiling GUESS 2.9e-7).
3. **What beta ~ 1e-3 would need (quantified).** A proved wrap rate r with 2r > m_true ~ 4 log(1/u), i.e. a
   per-plaquette loss below 2.77 (girth 3) or 4.15 (girth 4) at beta = 1e-3. CE's loss is log(gamma/u) + 4.0946 = 5.48.
   At girth 4 one also needs a lower bound on C(1) beyond the (N) range (it is lost at beta = 4.49e-7).

## 1. Inputs, cited exactly (not re-derived)

- (TM) STANDARD: Osterwalder-Seiler, Ann. Phys. 110 (1978) 440. K positive, self-adjoint, trace class, simple top
  eigenvalue; C(t) := C_inf(t) = <0|S K^t S|0> = int e^{-Et} d sigma(E), sigma >= 0 the spectral measure of S|0>.
- CE Theorem CE and Lemma 9: any sub-sum of clusters through A, B selected by support with N(C) >= n has
  |d_A d_B F(0)| <= C9 e^{-tau n}, C9 = R^{-2} K_s = 550.594, tau = log(1/gamma) - 4.09458, beta <= 1e-3.
- CE Lemma 10 (slab, N >= g per occupied time slab), Lemma 11 (N >= d(x,y) - 1), Lemma 12 (lift, given (TM)): for
  1 <= t <= P-1, B_P(t) = C(t) + C(P-t) + E_P(t), with E_P(t) = sum_{x,y} f f [-R_0 - R_{-1} + R_T](x,y), each
  remainder a support-selected sub-sum with N >= max(gP, d-1). Also: on the cylinder, the clusters through
  A = p(x) at time 0 and p(y) at time t >= 1 have N >= max(gt, d-1).
- N §2 f-sum rule: |sum_{x,y} f(x)f(y)k(x,y)| <= (L^3/2) sup_x sum_y |k(x,y)|; #{y : d(x,y) = d} <= 4d^2+2 (d >= 1).
- N Prop N(0) upper half: C(0) <= (L^3/2) kappa0, kappa0 = e^{12 beta}/4 + E0. N Prop N(1) and Lemma N4:
  C(1) >= (L^3/2)(T_low - E1), T_low = u^4 X - u_+^8 gamma_+^2 (E0, E1, X, u_pm, gamma_+ as defined there, with g' = g).
- SDW Prop SW: for x >= b, r(x) <= 1 - (1 - sech(delta b))(1 - omega_delta(x)). SDW Lemma MP:
  omega_delta(x) <= omega_delta(0) <= 2(cosh b delta - 1) B(H)/F(H).

## 2. Lemma W (delta-free wrap and cylinder bounds). PROVED|IN

Let q = e^{-tau} and Pi(n) := sum_{d>=0} s(d) q^{max(n, d-1) - n}, s(0) = 1, s(d) = 4d^2+2. Then
(a) |E_P(t)| <= eta_P := (3/2) L^3 C9 Pi(gP) e^{-g tau P} for 1 <= t <= P-1;
(b) |C(t)| <= (L^3/2) C9 Pi(gt) e^{-g tau t} for t >= 1;
(c) supp sigma is contained in [m_g, inf) with m_g := g tau (not g tau_1).
*Proof.* (a) By Lemma 9, each of the three remainders at (x,y) is <= C9 e^{-tau max(gP, d-1)}. Apply the f-sum rule and
the shell count: sum_y e^{-tau max(gP, d-1)} <= e^{-g tau P} Pi(gP). (b) Same with the cylinder clusters, n = max(gt, d-1).
(c) If sigma([0, m_g - eta]) = c > 0 for some eta > 0, then C(t) >= c e^{-(m_g - eta)t}, against (b), since Pi is
polynomial. ∎
*Closed form (PROVED, arithmetic):* with D = n+1, Pi(n) = 1 + 2D + 2D(D+1)(2D+1)/3 + 4(D^2 S0 + 2D S1 + S2) + 2 S0, where
S0 = q/(1-q), S1 = q/(1-q)^2, S2 = q(1+q)/(1-q)^3. Also Pi(n) <= A(q)(n+2)^3, A = 4/3 + 2 S2 + S0/4
(script asserts both against brute force).
This replaces CE Corollary CE1's split tau = tau_1 + delta. That split cost delta per plaquette in the **rate** (6 units
of 2g tau_1 at girth 3). Here the cost is a polynomial prefactor, which a strict rate margin absorbs.

## 3. Lemma S (sharp signal lower bound). PROVED|IN

For H >= 1: C(H) >= C(1)^H / C(0)^{H-1} >= (L^3/2) kappa0 rho^H, with rho := (T_low - E1)/kappa0, whenever T_low > E1.
*Proof.* t -> log C(t) is convex (Hölder on int e^{-Et} d sigma), so log C(1) <= (1 - 1/H) log C(0) + (1/H) log C(H). Then
insert N(1) below and N(0) above. ∎
Only C(0) <= ... and C(1) >= ... are used. The lower bound C(0) >= L^3/16 of (N) is not needed. -log rho is
within 0.73 (girth 3) and 1.95 (girth 4) of 4 log(1/u) at the endpoints (output, Part 3). The old m_up = 4 log(1/u) + log 16.

## 4. Theorem SC'. PROVED given (TM)

Let mu(beta) := 2 g tau(beta) + log rho(beta) > 0 and theta := sup_{H >= b+1} (3 C9/kappa0) Pi(2gH) e^{-mu H}.
If cosh(b m_g) - 1 > theta, then for every L_i >= 3, every even P >= 2b+2 and every x >= b,
    omega_delta(x) <= (cosh b delta - 1)(1 + theta/2) / (cosh(b m_g) - 1 - theta),
and r(x) <= q := 1 - (1 - sech(delta b))(1 - that bound), for every delta in (0, m_g).
*Proof.* Lemma MP gives omega_delta(x) <= 2(cosh b delta - 1) B(H)/F(H). Lemma W(a) at t = H gives B(H) <= 2C(H) + eta_P.
At t = H, H +- b (all in [1, P-1]), F(H) = 2[C(H-b) + C(H+b) - 2C(H)] + (E(H-b) + E(H+b) - 2E(H)), and
C(H-b) + C(H+b) - 2C(H) = int e^{-EH} 2(cosh bE - 1) d sigma >= 2(cosh(b m_g) - 1) C(H) by Lemma W(c). So
F(H) >= 4(cosh(b m_g) - 1) C(H) - 4 eta_P. Divide by C(H). By Lemma S, eta_P/C(H) <= (3 C9/kappa0) Pi(2gH) e^{-mu H} <= theta.
L^3 cancels, so nothing depends on volume. Finish with Prop SW. ∎
*Uniform in b.* theta_b <= theta_1, and delta = delta_1*/b gives the b = 1 bound for q, so q(beta, b) <= q(beta, 1).
*sup over H (PROVED).* (2gH+2)^3 e^{-mu H} has its only maximum at H* = 3/mu - 1/g, so theta <= (3C9 A/kappa0) max over
{H = b+1, H*} of the explicit envelope.
*Range (CHECKED, certified).* mu > 0 is certified on all of (1e-40, beta_g'] by 1692 to 1696 log-intervals. On each interval
[lo, hi], monotone brackets are used: gamma <= gamma_+(hi), u >= u_-(lo), X >= X(hi), and E1, E0, kappa0 at hi. These
brackets are monotone because u_pm, gamma_+ and e_+ increase in beta and X decreases.

| girth | mu = 0 at | proved range | at endpoint: tau, m_g, mu | theta | b=1: delta*, omega, q | old range |
|---|---|---|---|---|---|---|
| 3 | 1.8224e-7 | beta <= 1.7313e-7 | 11.48, 34.42, 0.30 | 1.06e8 | 8.66, 3.4e-4, **6.9e-4** | 3.60e-9 |
| 4 | 4.4874e-7 (T_low = E1) | beta <= 4.263e-7 | 10.57, 42.29, 18.4 | 5.1e-9 | 21.5, 9.2e-10, **1.9e-9** | 3.56e-7 |

At girth 3 the rate binds (T_low - E1 > 0 holds up to 2.157e-7). At girth 4 the signal binds: mu -> -inf as T_low -> E1.
At beta = 1e-7: q <= 1.9e-5 (g = 3), 1.0e-10 (g = 4). At 1e-9: 4.2e-11 and 1.0e-14.
Like Theorem SC, this is strong coupling only (gap known since 1978). It is not a new mass-gap result.

## 5. Prop OB (the obstruction). PROVED

Fix r > 0, m > 2r, eps in (0, m - 2r), b >= 1, C0 > 0 and K_E >= 6C0 + 2w^2 with w > 0. Take K = diag(1, e^{-m}, e^{-r},
e^{-(r+eps)}) on states |0>, |s>, |a>, |a'>, and S = sqrt(C0)(|0><s| + |s><0|) + w(|a><a'| + |a'><a|). Then:
(I1) <0|S|0> = 0, K is PSD and reversible, C(t) = C0 e^{-mt}, and supp sigma = {m};
(I2) |B_P(t) - C(t) - C(P-t)| <= K_E e^{-rP} for every P >= 2 and 1 <= t <= P-1;
(I3) as P -> inf, the latest-watchpoint ratio r(b) = F(0)/F(b) -> sech(eps b), so sup_x r(x) -> 1 as eps -> 0.
*Proof.* Z_P = 1 + e^{-mP} + e^{-rP} + e^{-(r+eps)P} <= 1 + 3e^{-rP}. B_P(t) = [C(t) + C(P-t) + w^2 e^{-rP}(e^{-eps t} + e^{-eps(P-t)})]/Z_P,
so the error is <= (Z_P - 1) 2C0 + 2w^2 e^{-rP} <= (6C0 + 2w^2) e^{-rP}. The F-measure has two atoms: Delta = m with
phi_s = 4(cosh bm - 1) C0 e^{-mH}/Z_P, and Delta = eps with phi_a = 4(cosh b eps - 1) w^2 e^{-(2r+eps)H}/Z_P.
phi_a/phi_s grows like e^{(m - 2r - eps)H}, so F(0)/F(b) = (phi_a + phi_s)/(phi_a cosh(b eps) + phi_s cosh(bm)) -> sech(eps b). ∎
CHECKED (Part 5; m = 2.5, r = 1, eps = 0.05, K_E = 1, C0 = 1/12, w^2 = 1/4): max over P <= 200 and all t of
error/(K_E e^{-rP}) is 0.436. r(b) = 0.164, 0.172, 0.574, 0.99864, 0.9987513 at P = 10, 20, 40, 80, 160 (sech = 0.9987513).

**Corollary OB (the threshold mu = 0 is sharp for the inputs). PROVED.** Fix beta and a lattice, and let m* := -log rho
(rho as in Lemma S), C0 := (L^3/2) kappa0, r := g tau, w^2 := (L^3/2) C9. The model of Prop OB satisfies every input
used in §§2-4:
- (b) of Lemma W, since m* > g tau and C0 <= (L^3/2) C9;
- (c), since m* >= g tau;
- C(0) <= (L^3/2) kappa0, and C(1) = C0 e^{-m*} = (L^3/2)(T_low - E1);
- (a) of Lemma W, since 6C0 + 2w^2 = L^3(3 kappa0 + C9) <= (3/2) L^3 C9 <= (3/2) L^3 C9 Pi(gP).
So if mu < 0, i.e. 2 g tau < m*, then no argument that uses only these facts yields q < 1, not even at fixed volume.
The volume L^3 cancels, so the same family works for every L.

## 6. Why ideas (i)-(iii) cannot remove the condition. PROVED (from Prop OB) unless marked

(i) **Theorem SQ in place of MP.** SQ bounds omega_delta(0) from above using readings B(t), 0 <= t <= P. In the OB model the true
omega -> 1, so every valid upper bound -> 1 too. SQ sharpens the constant inside the admissible region (SDW §4 toy), but
it cannot cross mu = 0. (Also SQ needs t = 0 and t = P readings, where the lift lemma is not stated; not needed here.)
(ii) **Comparing torus and cylinder cosh-moments.** The torus F-measure minus the cylinder F-measure is the wrap error. Its
only proved control is (I2), sign-free, of size e^{-g tau P}. The OB pair (a, a') is exactly such an error, but
concentrated at Delta = eps. Any polynomial R with R^2 >= 1 on [1, cosh delta] picks up R(cosh eps)^2 phi_a >= phi_a, which is
not small against the signal ~ e^{-m* H} unless 2 g tau > m*. The cylinder decay controls R^2's growth at large Delta. It does
not control this low-Delta thermal atom, because that atom is not in the cylinder measure at all.
(iii) **Better signal lower bound.** Any valid lower bound C(H) >= c L^3 e^{-m' H} has m' >= m_true := inf supp sigma
(PROVED: let H -> inf). Lemma S already reaches m' = -log rho. So (iii) can gain at most -log rho - m_true. Avoiding large H,
for example by working at fixed separation, is not possible either: the target includes the late watchpoint x = b, which
OB drives to 1. Early watchpoints (x near H) are already harmless. A "multiplicative per-slab" relative error bound,
|E_P| <= eta (C(t) + C(P-t)), is false in the OB model and does not follow from (CE). Proving it is equivalent to a new
input: a wrap rate above m_true/2.
GUESS (standard strong-coupling series, e.g. Münster, Nucl. Phys. B190 (1981) 439; not checked here): m_true = 4 log(1/u) + O(u).
With CE's tau, 2 g tau = 4 log(1/u) at beta = 2.89e-7 (girth 3) and 6.94e-5 (girth 4). Those are the ceilings of
any (CE)-rate argument, even with a perfect signal bound. The girth-3 proved range 1.73e-7 is within a factor 1.7 of its ceiling.
The physical picture behind OB (GUESS): at girth 3 the pair (a, a') is a side-3 torelon, energy about 3 log(1/u), moved by
the source's momentum with a tiny energy change. The real Wilson theory has 2E_tor ~ 6 log(1/u) > m_true ~ 4 log(1/u).
So the obstruction is to the method's constants, not (we expect) to the target.

## 7. What would reach beta ~ 1e-3 (quantified; routes are GUESS)

Need a proved wrap rate r = g(log(1/u) - c) with 2r > m_true, i.e. c < (1 - 2/g) log(1/u) = 2.77 (g = 3) or 4.15 (g = 4)
at beta = 1e-3. CE has c = log(gamma/u) + log(1/zeta) + a = 1.386 + 4.019 + 0.076 = 5.48 (output, Part 4).
Candidate savings, none proved here:
(a) decay weight only on time-like plaquettes, with a two-type animal count. A time-like plaquette has 12 time-like and
8 spatial neighbours, and spatial plaquettes carry activity ~beta. So z_c rises from 19^19/20^20 = 0.0189 to about
11^11/12^12 = 0.0320 (saves about 0.53);
(b) Haar-integral bounds sharper than |chi_j| <= d_j. For a closed surface the true activity is a_j^F d_j^{chi}, i.e. u per plaquette,
not 4u (N Lemma N3, cube); this could save up to log 4 = 1.39;
(c) a slab transfer operator for time-wrapping supports, with per-slab entropy O(1) instead of e^{4.02 g}.
(a) and (b) would give c ~ 3.6. That clears girth 4 (4.15) but not girth 3 (2.77). At girth 3, beta ~ 1e-3 needs (c), i.e.
essentially a sharp torelon free energy. At girth 4 one also needs C(1) > 0 quantitatively past beta = 4.49e-7. E1 there is
~ C9 * 7 * (60 gamma)^7 against T ~ u^4/4. Options: exact treatment of the N = 7..10 clusters, or a Jensen bound
C(1) >= C(0) exp(-<E>_sigma) with a proved bound on the mean energy of S|0> (GUESS, not attempted).

## 8. Not done, caveats

- (TM) is cited, not re-proved. Odd P is untreated. CE Lemmas 9-12 and N's E0, E1, T_low are used exactly as stated there.
  Their scripts were not re-run here; the constants were recomputed by the same code path (Part 1 matches C9 = 550.6, tau offset 4.0946).
- The certified range uses the PROVED envelopes for T and gamma and exact Bessel ratios only through monotone brackets.
- Prop OB is an obstruction for arguments built on the listed inputs. It says nothing against the target for the real
  Wilson measure, and it does not exclude sharper cluster-expansion inputs (§7).

## Handoff (for Codex Astra 2)

Proved: Lemma W (delta-free wrap and cylinder bounds), Lemma S, Theorem SC' (ranges in §4), Prop OB and Corollary OB
(mu = 0 is sharp for these inputs). Open: any wrap rate sharper than CE's g tau (§7 a-c). At girth 4, also a lower bound
on C(1) past 4.49e-7. Next provable piece: §7(a), the two-type Kotecky-Preiss count with decay on time-like plaquettes only.
It is a mechanical change to CE §4 and should move the girth-4 ceiling toward ~1e-4.
Run: `OMP_NUM_THREADS=1 python3 -I strong_coupling_sharp_rate_20261220.py`.
