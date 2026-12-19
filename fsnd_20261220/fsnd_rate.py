#!/usr/bin/env python3
"""FSND track (copy of IC ic_rate.py with one change): for girth g = 4 the C(1) error E1 uses the size-10 search
(gamma_sets_pair.py 10 4 7: PASS): every cluster support containing A (time 0) and a parallel B (time 1) is the unit cube Q_x,
one of <= 20 (Sigma, B) closed 10-plaquette surfaces per x (handled exactly: each contributes |T_Sigma| <= 1.01 gamma_+^8),
or has >= 11 plaquettes (N >= 9).  So n1(d) = max(9, 2d+4) and E1 += 20*1.01*gamma_+^8.  Girth 3 unchanged.
IC track: new cluster constants (BFS potential count + Frobenius Haar bound + Fernandez-Procacci) and Theorem SC' ranges.
Usage: OMP_NUM_THREADS=1 python3 -u ic_rate.py   (~5-10 min). Output in ic_rate_output.txt.
"""
import sys, math, time
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ic'))
import mpmath as mp
import ic_count as ic
mp.mp.dps = 30
BCAP = float(sys.argv[1]) if len(sys.argv) > 1 else 1e-4
SAFE = 0.98
ic.BNH = 1.5
# Part 0: h-only optimum (from t6.py): (x_max, bT, bS) for Delta = 0 (uniform) and Delta = 3 (time-weighted)
SCHEMES = {'uniform': (0.0, 0.034843, 1.19, 1.19), 'time': (3.0, 0.042136, 1.42, 1.155)}

def aj(beta, jmax=40):   # a_j for 2j = 1..jmax ; d = 2j+1
    I1 = mp.besseli(1, beta)
    return {n: mp.besseli(n + 1, beta) / I1 for n in range(1, jmax + 1)}   # key n = 2j = d-1
def weights(beta):
    a = aj(beta); u = a[1]
    Whp = sum(mp.mpf(n + 1)**(mp.mpf(7) / 3) * a[n] for n in a if n % 2 == 1 and n >= 3)
    Wi = sum(mp.mpf(n + 1)**(mp.mpf(7) / 3) * a[n] for n in a if n % 2 == 0)
    return u, Whp, Wi, a
def zmap(beta, x, Delta):
    u, Whp, Wi, _ = weights(beta)
    xs = x * math.exp(-Delta)
    z = {}
    for ty, xx in (('t', x), ('s', xs)):
        z[(ty, 'h')] = 2 * xx; z[(ty, 'hp')] = float(Whp / u) * xx; z[(ty, 'i')] = float(Wi / u) * xx
    return z
def source_ok(beta, R, x_s):
    """source-plaquette Frobenius weights <= ordinary spatial weights of the same class (rho = 1)."""
    u, Whp, Wi, a = weights(beta); a = dict(a); a[0] = mp.mpf(1)
    da = lambda n: (n + 1) * a[n] if n in a else mp.mpf(0)
    den = 1 - R * u
    b = lambda n: (da(n) + (R / 2) * (da(n - 1) + (da(n + 1) if n + 1 in a else 0))) / den
    sh = b(1)
    shp = sum(b(n) * mp.mpf(n + 1)**(mp.mpf(4) / 3) for n in range(3, 39, 2))
    si = sum(b(n) * mp.mpf(n + 1)**(mp.mpf(4) / 3) for n in range(2, 39, 2))
    return sh <= 2 * u * (x_s / u) and shp <= Whp * x_s / u and si <= Wi * x_s / u
def Rmax(beta, x_s):
    lo, hi = mp.mpf(0), mp.mpf(1)
    for _ in range(50):
        mid = (lo + hi) / 2
        if source_ok(beta, mid, x_s): lo = mid
        else: hi = mid
    return lo
out = {}
for name, (Delta, xh, bT, bS) in SCHEMES.items():
    x = xh * SAFE
    t0 = time.time()
    z = zmap(BCAP, x, Delta)
    ok, ea, F, M, sl = ic.feasible_fixedB(z, bT, bS)
    zm = {k: mp.mpf(v) for k, v in z.items()}
    okm, eam, Fm, Mm, slm = ic.feasible_fixedB(zm, mp.mpf(bT), mp.mpf(bS), num=mp.mpf)
    print(f"         mp re-check ({mp.mp.dps} digits): feasible={okm} slack={mp.nstr(slm,6)} 1+F={ {k: mp.nstr(1+v,8) for k,v in Fm.items()} } e^alpha={ {k: mp.nstr(v,8) for k,v in eam.items()} }", flush=True)
    ok = ok and okm
    KA = sum(ic.plaquette_root('s', c, z, ic.Bdict(bT, bS), ea, M, float) for c in ic.CL)
    xs = x * math.exp(-Delta)
    R = Rmax(mp.mpf(BCAP), mp.mpf(xs)) * mp.mpf('0.99')
    grid_ok = all(source_ok(mp.mpf(10)**(-k / 4), R, mp.mpf(xs)) for k in range(int(-4 * math.log10(BCAP)) + 1, 49))
    C9 = mp.mpf(KA) / R**2
    out[name] = dict(Delta=Delta, x=x, c=math.log(1 / x), ok=ok, slack=sl, ea=ea, KA=KA, R=R, C9=C9, grid_ok=grid_ok)
    print(f"[Part 1] {name}: beta_cap={BCAP} Delta={Delta} x={x:.6f} c=log(1/x)={math.log(1/x):.4f} feasible(3 classes)={ok}"
          f" slack={sl:.3e} e^alpha={ {k: round(v, 5) for k, v in ea.items()} } K_A={KA:.5f} R={mp.nstr(R,5)}"
          f" (rho=1 on grid to 1e-12: {grid_ok}) C9=K_A/R^2={mp.nstr(C9,5)}  [{time.time()-t0:.0f}s]", flush=True)

# ---------------- Part 2: Theorem SC' with the new constants ----------------
U = out['uniform']; Tm = out['time']
def u_gamma(beta):
    I1 = mp.besseli(1, beta); return mp.besseli(2, beta) / I1
def env(beta):
    e2 = mp.e**(beta**2 / 4)
    ub = e2 * beta / 4; ul = beta / (4 * e2)
    gb = e2 * mp.nsum(lambda n: n**2 * (beta / 2)**(n - 1) / mp.factorial(n), [2, mp.inf])
    return ub, ul, gb
def shell(d): return 1 if d == 0 else 4 * d * d + 2
def ssum(eb, nfun, d0):
    tot = mp.mpf(0)
    for d in range(d0, 300): tot += shell(d) * eb**nfun(d)
    return tot * (1 + mp.mpf(10)**-6)
def n1(gp): return lambda d: max(9 if gp == 4 else 7, math.ceil(gp * (d + 3) / 2) - 2)
def n0(gp): return lambda d: max(7, math.ceil(gp * (d + 2) / 2) - 2)
def signal(beta_lo, beta_hi, g):
    """lower bound on rho = (T_low - E1)/kappa0 on [lo, hi]; uniform scheme e^{-tau} <= u_+(hi)/x_U, C9_U."""
    ubh, ulh, gbh = env(beta_hi); ubl, ull, gbl = env(beta_lo)
    eN = ubh / mp.mpf(U['x'])
    E1 = U['C9'] * ssum(eN, n1(g), 0) + (20 * mp.mpf('1.01') * gbh**8 if g == 4 else 0); E0 = U['C9'] * (2 * eN**4 + ssum(eN, n0(g), 1))
    X = (mp.mpf(1) / 2 - 2 * ubh**2)**2 / (1 + gbh * ubh**5)
    Tl = ull**4 * X - ubh**8 * gbh**2
    kap = mp.e**(12 * beta_hi) / 4 + E0
    return (Tl - E1) / kap if Tl > E1 else None, kap, E1, Tl
def tau_t(beta_hi):  # time-like decay per plaquette, valid on [.., hi]
    return mp.log(mp.mpf(Tm['x']) / env(beta_hi)[0])
def mu_int(lo, hi, g):
    r = signal(lo, hi, g)[0]
    if r is None: return None
    return 2 * g * tau_t(hi) + mp.log(r)
def Pi2(n, tt, ts):   # sum_y exp(-max(0, ts(d-1) - tt n)), shells 4d^2+2
    D0 = int(mp.floor(tt * n / ts)) + 1
    head = sum(shell(d) for d in range(0, D0 + 1))
    q = mp.e**(-ts); tail = mp.mpf(0); d = D0 + 1
    while True:
        tm = shell(d) * mp.e**(-(ts * (d - 1) - tt * n))
        tail += tm; d += 1
        if tm < mp.mpf(10)**-25 * (head + tail): break
    return head + tail
def theta(beta, g, b=1):
    mu = mu_int(beta, beta, g); _, kap, _, _ = signal(beta, beta, g)
    tt = tau_t(beta); ts = tt - Tm['Delta']
    best = mp.mpf(0)
    H = b + 1
    while H < 20000:
        v = 3 * Tm['C9'] / kap * Pi2(2 * g * H, tt, ts) * mp.e**(-mu * H)
        best = max(best, v)
        if H > 3 / mu + 50 and v < best * mp.mpf(10)**-6: break
        H += 1 if H < 200 else 10
    return best, mu, tt
def q_bound(beta, g, b=1):
    th, mu, tt = theta(beta, g, b); m = g * tt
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
def threshold(g):
    lo, hi = mp.log(mp.mpf('1e-10')), mp.log(mp.mpf(BCAP))
    for _ in range(60):
        mid = (lo + hi) / 2; bm = mp.e**mid; v = mu_int(bm, bm, g)
        if v is not None and v > 0: lo = mid
        else: hi = mid
    return mp.e**lo
def certify(bmax, g, bmin=mp.mpf('1e-40')):
    hi = bmax; n = 0; mn = None
    while hi > bmin:
        lo = hi * (mp.mpf('0.995') if hi > bmax * mp.mpf('1e-3') else mp.mpf('0.9'))
        v = mu_int(lo, hi, g); n += 1
        if v is None or v <= 0: return False, hi, n
        mn = v if mn is None else min(mn, v); hi = lo
    return True, mn, n
for g in (3, 4):
    bt = threshold(g); bc = bt * mp.mpf('0.95')
    ok, mn, nint = certify(bc, g)
    qb, th, mu, m = q_bound(bc, g)
    r, kap, E1, Tl = signal(bc, bc, g)
    print(f"[Part 2] g={g}: mu=0 at beta={mp.nstr(bt,5)}; certified mu>0 on (1e-40,{mp.nstr(bc,5)}]: {ok} ({nint} intervals, min {mp.nstr(mn,3)})")
    print(f"         at {mp.nstr(bc,5)}: tau_t={mp.nstr(tau_t(bc),5)} m_g={mp.nstr(m,5)} mu={mp.nstr(mu,4)} -log rho={mp.nstr(-mp.log(r),5)}"
          f" (4log(1/u)={mp.nstr(4*mp.log(1/u_gamma(bc)),5)}) E1/T_low={mp.nstr(E1/Tl,3)} theta={mp.nstr(th,3)}"
          f" b=1: omega<={mp.nstr(qb[2],3)} q<={mp.nstr(qb[0],5)}", flush=True)
    # which constraint binds: signal alone
    lo, hi = mp.log(mp.mpf('1e-10')), mp.log(mp.mpf(BCAP))
    for _ in range(60):
        mid = (lo + hi) / 2; bm = mp.e**mid
        if signal(bm, bm, g)[0] is not None: lo = mid
        else: hi = mid
    print(f"         signal bound T_low > E1 holds for beta < {mp.nstr(mp.e**lo,5)}", flush=True)
