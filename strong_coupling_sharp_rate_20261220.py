#!/usr/bin/env python3
"""Constants and checks for SCQ.md (delta-free wrap rate, sharp signal rate, obstruction model).
Usage: python3 -I scq_constants.py        (~1 min, OMP_NUM_THREADS=1)
Part 1  CE constants (same code path as strong_coupling_ce_constants_20261220.py Part 1).
Part 2  envelopes and (N)-type quantities: E0, E1, T lower bound (Strong-Coupling-N Lemma N4, Props N(0), N(1)).
Part 3  rate margin mu(beta) = 2 g tau + log rho  (Theorem SC'), certified on log-intervals by monotone brackets;
        thresholds beta_SC'(g), theta, sup omega and q at b = 1.
Part 4  ceiling GUESS: beta where 2 g tau = 4 log(1/u) (best conceivable signal rate with CE's tau).
Part 5  obstruction model (Prop OB): readings obey the CE-type error bound for all 1<=t<=P-1, q -> sech(eps b).
"""
import math
import mpmath as mp
mp.mp.dps = 40

# ---------------- Part 1 ----------------
D = 20
def Tn(n): return mp.binomial(D * n, n - 1) / n
zc = mp.mpf(D - 1)**(D - 1) / mp.mpf(D)**D
def Tgf(z):
    t = mp.mpf(0)
    for _ in range(20000):
        t2 = z * (1 + t)**D
        if abs(t2 - t) < mp.mpf(10)**(-35): break
        t = t2
    return t2
def Phi0(z): return Tgf(z) - sum(Tn(n) * z**n for n in range(1, 6))
def u_gamma(beta):
    I1 = mp.besseli(1, beta)
    return mp.besseli(2, beta) / I1, mp.nsum(lambda n: n**2 * mp.besseli(n, beta) / I1, [2, mp.inf])
best = None
for k in range(1, 400):
    z = zc * k / 400; a = (12 + mp.mpf(1) / 3) * Phi0(z); val = mp.log(z) - a
    if best is None or val > best[0]: best = (val, z, a)
_, zeta, a = best
beta_cap = mp.mpf('1e-3'); u_c, g_c = u_gamma(beta_cap)
s = zeta * mp.e**(-a); R = (s - g_c) / (1 + g_c - u_c + s * u_c)
K_s = 22 * Phi0(zeta); C9 = K_s / R**2
print(f"[Part 1] zeta={mp.nstr(zeta,6)} a={mp.nstr(a,6)} R={mp.nstr(R,6)} K_s={mp.nstr(K_s,6)} C9=R^-2 K_s={mp.nstr(C9,6)}"
      f"  tau = log(1/gamma) - {mp.nstr(a - mp.log(zeta),6)}")

# ---------------- Part 2: envelopes (Lemma N4) and E0, E1 (Props N(0), N(1)) ----------------
def env(beta):
    e2 = mp.e**(beta**2 / 4)
    ub = e2 * beta / 4; ul = beta / (4 * e2)
    gb = e2 * mp.nsum(lambda n: n**2 * (beta / 2)**(n - 1) / mp.factorial(n), [2, mp.inf])
    eb = gb * mp.e**a / zeta
    return ub, ul, gb, eb
def shell(d): return 1 if d == 0 else 4 * d * d + 2
def ssum(eb, nfun, d0):
    tot = mp.mpf(0)
    for d in range(d0, 300): tot += shell(d) * eb**nfun(d)
    return tot * (1 + mp.mpf(10)**-6)
def n1(gp): return lambda d: max(7, math.ceil(gp * (d + 3) / 2) - 2)
def n0(gp): return lambda d: max(7, math.ceil(gp * (d + 2) / 2) - 2)
def E1f(beta, gp): return C9 * ssum(env(beta)[3], n1(gp), 0)
def E0f(beta, gp): eb = env(beta)[3]; return C9 * (2 * eb**4 + ssum(eb, n0(gp), 1))
def Tlow_parts(beta):   # T >= u^4 X - u_+^8 gamma_+^2 ; returns (X, u_+^8 gamma_+^2)
    ub, ul, gb, eb = env(beta)
    X = (mp.mpf(1) / 2 - 2 * ub**2)**2 / (1 + gb * ub**5)
    return X, ub**8 * gb**2

# ---------------- Part 3: Theorem SC' ----------------
def Pi_exact(n, q):     # sum_y q^{max(n, d-1) - n}, shells bounded by 4d^2+2
    Dd = n + 1
    head = 1 + 2 * Dd + mp.mpf(2) * Dd * (Dd + 1) * (2 * Dd + 1) / 3
    S0 = q / (1 - q); S1 = q / (1 - q)**2; S2 = q * (1 + q) / (1 - q)**3
    tail = 4 * (Dd**2 * S0 + 2 * Dd * S1 + S2) + 2 * S0
    return head + tail
def Aconst(q):          # Pi(n) <= A (n+2)^3 for n >= 0
    S0 = q / (1 - q); S2 = q * (1 + q) / (1 - q)**3
    return mp.mpf(4) / 3 + 4 * S2 / 2 + 2 * S0 / 8
# sanity: Pi_exact vs brute force, and Pi <= A (n+2)^3
for (n, q) in ((6, mp.mpf('0.06')), (40, mp.mpf('1e-3'))):
    bf = sum(shell(d) * q**(max(n, d - 1) - n) for d in range(0, 4000))
    assert abs(bf - Pi_exact(n, q)) / bf < 1e-20 and Pi_exact(n, q) <= Aconst(q) * (n + 2)**3
def mu_point(beta, g):   # value at a point (exact u, gamma; PROVED lower bound for T)
    u, gam = u_gamma(beta); tau = mp.log(zeta / gam) - a
    X, cor = Tlow_parts(beta); Tl = u**4 * X - cor; gp = g
    E1 = E1f(beta, gp); E0 = E0f(beta, gp); kap = mp.e**(12 * beta) / 4 + E0
    if Tl - E1 <= 0: return None
    return 2 * g * tau + mp.log((Tl - E1) / kap), tau, kap, (Tl - E1)
def mu_interval(b_lo, b_hi, g):  # certified lower bound of mu on [b_lo, b_hi] via monotone pieces
    ubh, ulh, gbh, ebh = env(b_hi); ubl, ull, gbl, ebl = env(b_lo)
    tau_lo = mp.log(zeta / gbh) - a                       # gamma <= gamma_+ increasing in beta
    X = (mp.mpf(1) / 2 - 2 * ubh**2)**2 / (1 + gbh * ubh**5)  # X decreasing
    Tl = ull**4 * X - ubh**8 * gbh**2                    # u >= u_-(b_lo)
    E1 = E1f(b_hi, g); kap = mp.e**(12 * b_hi) / 4 + E0f(b_hi, g)
    if Tl - E1 <= 0: return None
    return 2 * g * tau_lo + mp.log((Tl - E1) / kap)
def threshold(g):
    lo, hi = mp.log(mp.mpf('1e-12')), mp.log(beta_cap)
    for _ in range(80):
        mid = (lo + hi) / 2; v = mu_point(mp.e**mid, g)
        if v is not None and v[0] > 0: lo = mid
        else: hi = mid
    return mp.e**lo
def certify(bmax, g, bmin=mp.mpf('1e-40')):
    # cover [bmin, bmax] by intervals [lo, hi]; ratio lo/hi = 0.995 down to bmax*1e-3, then 0.8.
    # On each interval mu >= mu_interval(lo, hi) > 0 (monotone brackets).  Returns (ok, min bracket, #intervals)
    hi = bmax; mn = None; n = 0
    while hi > bmin:
        lo = hi * (mp.mpf('0.995') if hi > bmax * mp.mpf('1e-3') else mp.mpf('0.8'))
        v = mu_interval(lo, hi, g); n += 1
        if v is None or v <= 0: return False, hi, n
        mn = v if mn is None else min(mn, v)
        hi = lo
    return True, mn, n
def theta_sup(beta, g, b):
    v = mu_point(beta, g); mu, tau, kap, _ = v; q = mp.e**(-tau); A = Aconst(q)
    H0 = b + 1
    f = lambda H: (2 * g * H + 2)**3 * mp.e**(-mu * H)
    Hs = 3 / mu - mp.mpf(1) / g
    sup = f(H0) if Hs <= H0 else max(f(H0), (6 * g / mu)**3 * mp.e**(-3 + mu / g))
    return 3 * C9 / kap * A * sup, mu, tau
def q_bound(beta, g, b=1):
    th, mu, tau = theta_sup(beta, g, b); m = g * tau
    den = mp.cosh(b * m) - 1 - th
    if den <= 0: return None
    best = None
    for k in range(1, 2000):
        dl = m * k / 2000
        om = (mp.cosh(b * dl) - 1) * (1 + th / 2) / den
        if om >= 1: continue
        qq = 1 - (1 - mp.sech(dl * b)) * (1 - om)
        if best is None or qq < best[0]: best = (qq, dl, om)
    return best, th, mu, m
for g in (3, 4):
    bt = threshold(g)
    bc = bt * (1 - mp.mpf('0.05'))
    ok, mn, nint = certify(bc, g)
    qb, th, mu, m = q_bound(bc, g)
    v = mu_point(bc, g)
    print(f"[Part 3] g={g}: mu=0 at beta={mp.nstr(bt,5)};  certified mu>0 on (1e-40, {mp.nstr(bc,5)}]: {ok}"
          f" (min bracket {mp.nstr(mn,3)}, {nint} intervals)")
    print(f"         at beta={mp.nstr(bc,5)}: tau={mp.nstr(v[1],5)} m_g=g tau={mp.nstr(m,5)} mu={mp.nstr(mu,4)}"
          f" -log rho={mp.nstr(-mp.log(v[3]/v[2]),5)} (4log(1/u)={mp.nstr(4*mp.log(1/u_gamma(bc)[0]),5)})"
          f" theta<={mp.nstr(th,3)}  b=1: delta*={mp.nstr(qb[1],4)} omega<={mp.nstr(qb[2],3)} q<={mp.nstr(qb[0],6)}")
    for bb in (mp.mpf('1e-7'), mp.mpf('1e-9')):
        if bb < bc:
            qb2 = q_bound(bb, g)
            print(f"         at beta={mp.nstr(bb,2)}: b=1 q<={mp.nstr(qb2[0][0],6)}  theta<={mp.nstr(qb2[1],3)}")
# old thresholds for comparison (from the earlier notes): g=3: 3.60e-9 ; g=4: 3.56e-7 (N binds)
# also: where does T - E1 > 0 fail (signal lower bound lost)?
for g in (3, 4):
    lo, hi = mp.log(mp.mpf('1e-12')), mp.log(beta_cap)
    for _ in range(80):
        mid = (lo + hi) / 2; bm = mp.e**mid
        u, gam = u_gamma(bm); X, cor = Tlow_parts(bm)
        if u**4 * X - cor - E1f(bm, g) > 0: lo = mid
        else: hi = mid
    print(f"[Part 3] g'={g}: T_low - E1 > 0 (needed for any lower bound on C(1)) exactly for beta < {mp.nstr(mp.e**lo,5)}")

# ---------------- Part 4: ceiling GUESS ----------------
for g in (3, 4):
    lo, hi = mp.log(mp.mpf('1e-30')), mp.log(beta_cap)
    for _ in range(90):
        mid = (lo + hi) / 2; bm = mp.e**mid; u, gam = u_gamma(bm)
        if 2 * g * (mp.log(zeta / gam) - a) > 4 * mp.log(1 / u): lo = mid
        else: hi = mid
    bm = mp.mpf('1e-3'); u, gam = u_gamma(bm)
    print(f"[Part 4] g={g}: 2 g tau = 4 log(1/u) at beta={mp.nstr(mp.e**lo,4)};"
          f"  at beta=1e-3: 2 g tau={mp.nstr(2*g*(mp.log(zeta/gam)-a),4)} vs 4log(1/u)={mp.nstr(4*mp.log(1/u),4)};"
          f"  per-plaquette loss allowed at 1e-3: {mp.nstr((1-mp.mpf(2)/g)*mp.log(1/u),4)}"
          f" vs CE's log(gamma/u)+{mp.nstr(a-mp.log(zeta),4)} = {mp.nstr(mp.log(gam/u)+a-mp.log(zeta),4)}")

# ---------------- Part 5: obstruction model ----------------
def model_readings(P, t, m, r, eps, C0, w2):
    Z = 1 + mp.e**(-m * P) + mp.e**(-r * P) + mp.e**(-(r + eps) * P)
    vac = C0 * (mp.e**(-m * t) + mp.e**(-m * (P - t)))
    th = w2 * mp.e**(-r * P) * (mp.e**(-eps * t) + mp.e**(-eps * (P - t)))
    return (vac + th) / Z, C0 * (mp.e**(-m * t) + mp.e**(-m * (P - t)))
m, r, eps, b = mp.mpf('2.5'), mp.mpf(1), mp.mpf('0.05'), 1
KE = mp.mpf(1); C0 = KE / 12; w2 = KE / 4
worst = 0
for P in range(4, 201, 2):
    for t in range(1, P):
        B, Cp = model_readings(P, t, m, r, eps, C0, w2)
        worst = max(worst, abs(B - Cp) / (KE * mp.e**(-r * P)))
print(f"[Part 5] model m={m}, r={r}, eps={eps}: max_P<=200,t |B-C(t)-C(P-t)| / (K_E e^-rP) = {mp.nstr(worst,6)} (<= 1)")
for P in (10, 20, 40, 80, 160, 320):
    H = P // 2
    Bf = lambda t: model_readings(P, t, m, r, eps, C0, w2)[0]
    F = lambda x: Bf(H - x - b) + Bf(H - x + b) - 2 * Bf(H - x)
    print(f"         P={P}: latest-watchpoint ratio F(0)/F(b) = {mp.nstr(F(0)/F(b),8)}   (sech(eps b) = {mp.nstr(mp.sech(eps*b),8)})")
