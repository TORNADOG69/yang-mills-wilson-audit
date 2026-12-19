#!/usr/bin/env python3
"""Constants for RS.md (Theorem RS: strong coupling for the registered #64 source, fixed mesh).
Usage: OMP_NUM_THREADS=1 python3 -I rs_constants.py
Inputs per row (source data at a FIXED mesh): ell = |Lambda| (links in the support of one smeared source),
W = time slabs spanned by one window, b = filter step (lattice units), gam1 = gap used for the signal,
k1 = order in beta of the leading Taylor coefficient of the normalized cylinder covariance at gap gam1,
ct = that coefficient (normalized by M^2 = sup|G|^2).  (k1, ct) are hypothesis (N_q): the script does NOT
derive them; the sample values are GUESSES (ct = h 4^-k1, k1 = 4 gam1 + kappa).
Outputs: R, K_s', K_2 = K_s'/R^2; beta_rate (mu > 0), beta_N (Taylor/Schwarz signal bound), beta_* = min;
at beta = beta_*/2: tau, m*, mu, P_0 (theta <= 1), q_* bound.
"""
import mpmath as mp
mp.mp.dps = 40
D = 20
def Tn(n): return mp.binomial(D * n, n - 1) / n
zc = mp.mpf(D - 1)**(D - 1) / mp.mpf(D)**D
def Tgf(z):
    t = mp.mpf(0)
    for _ in range(100000):
        t2 = z * (1 + t)**D
        if abs(t2 - t) < mp.mpf(10)**(-35): break
        t = t2
    return t2
def Phi0(z): return Tgf(z) - sum(Tn(n) * z**n for n in range(1, 6))
def u_gamma(beta):
    I1 = mp.besseli(1, beta)
    return mp.besseli(2, beta) / I1, mp.nsum(lambda n: n**2 * mp.besseli(n, beta) / I1, [2, mp.inf])
def kappa(r):                      # |a_j(beta)| <= kappa(|beta|) a_j(|beta|) for complex beta
    eps = (r**2 / 8) * mp.e**(r**2 / 4)
    assert eps < 1
    return (1 + eps) / (1 - eps)

# --- KP parameters (CE's zeta; a raised by 1/2 Phi0 to absorb the source polymers) ---
zeta = mp.mpf('0.017972')
Ph = Phi0(zeta); T = Tgf(zeta)
a = mp.mpf(12.5) * Ph               # KP needs a >= 12 Phi0 + sigma/3 with sigma <= 1.5 Phi0
sig = mp.mpf(1.5) * Ph
print(f"zeta={mp.nstr(zeta,6)} (z_c={mp.nstr(zc,6)})  T(zeta)={mp.nstr(T,6)}  Phi0={mp.nstr(Ph,6)}  a={mp.nstr(a,6)}")
assert a >= 12 * Ph + sig / 3

def source_constants(ell):
    a_s = 6 * ell * Ph + 2 * sig     # also = K_s' (ghost bound)
    A1 = mp.e**a_s * (1 + T)**(6 * ell); A2 = mp.e**(2 * a_s) * (1 + T)**(12 * ell)
    R = (-A1 + mp.sqrt(A1**2 + 4 * A2 * sig)) / (2 * A2)   # R A1 + R^2 A2 = sigma
    assert abs(R * A1 + R**2 * A2 - sig) < mp.mpf(10)**-30 * sig
    Ks = a_s
    return R, Ks, Ks / R**2

def tau(beta):
    u, g = u_gamma(beta); return mp.log(zeta / g) - a
def tau_c(r):                       # complex disc |beta| = r
    u, g = u_gamma(r); return mp.log(zeta / (kappa(r) * g)) - a

def beta_N(K2, gam1, k1, ct):       # Schwarz: f = C/beta^k1, |f - f(0)| <= 2 Mf |beta|/rhat on |beta| <= rhat
    best = mp.mpf(0)
    for e in range(1, 400):
        rhat = mp.mpf(10)**(-mp.mpf(e) / 40)
        th = tau_c(rhat)
        if th < 0: continue
        Mf = K2 * mp.e**(-4 * th * gam1) / rhat**k1
        bN = min(rhat / 2, rhat * ct / (4 * Mf))
        best = max(best, bN)
    return best

def mstar(beta, gam1, k1, ct): return (mp.log(2 / ct) + k1 * mp.log(1 / beta)) / gam1
def mu(beta, gam1, k1, ct): return 8 * tau(beta) - mstar(beta, gam1, k1, ct)

def beta_rate(gam1, k1, ct):
    lo, hi = mp.log(mp.mpf('1e-300')), mp.log(mp.mpf('1e-3'))
    assert mu(mp.e**lo, gam1, k1, ct) > 0
    if mu(mp.e**hi, gam1, k1, ct) > 0: return mp.e**hi
    for _ in range(200):
        mid = (lo + hi) / 2
        if mu(mp.e**mid, gam1, k1, ct) > 0: lo = mid
        else: hi = mid
    br = mp.e**lo
    assert all(mu(br * mp.mpf(10)**(-mp.mpf(k) / 4), gam1, k1, ct) > 0 for k in range(1, 200))
    return br

def row(ell, W, b, gam1, kap, h):
    k1 = 4 * gam1 + kap; ct = h * mp.mpf(4)**(-k1)
    assert k1 < 8 * gam1, "rate condition can never hold: need k1 < 8 gam1"
    R, Ks, K2 = source_constants(ell)
    bN = beta_N(K2, gam1, k1, ct); br = beta_rate(gam1, k1, ct)
    bs = min(bN, br); beta = bs / 2
    t = tau(beta); ms = mstar(beta, gam1, k1, ct); m_ = 8 * t - ms
    gH0 = max(gam1 + b, int(mp.ceil(mp.log(3 * K2) / m_)))
    P0 = 2 * (W + gH0)
    theta = 3 * K2 * mp.e**(-m_ * gH0)
    dl = 2 * t
    om = (mp.cosh(b * dl) - 1) * (1 + theta / 2) / (mp.cosh(4 * t * b) - 1 - theta)
    q = mp.sech(dl * b) + om * (1 - mp.sech(dl * b))   # = 1-(1-sech)(1-om), no cancellation
    print(f"ell={ell:4d} W={W} b={b} gam1={gam1} kappa={kap} h={h:g}: R={mp.nstr(R,3)} K2={mp.nstr(K2,3)}"
          f" | beta_rate={mp.nstr(br,3)} beta_N={mp.nstr(bN,3)} beta_*={mp.nstr(bs,3)}"
          f" | at beta_*/2: tau={mp.nstr(t,4)} m*={mp.nstr(ms,4)} mu={mp.nstr(m_,4)} P0={P0}"
          f" theta<={mp.nstr(theta,2)} q*<={mp.nstr(q,3)}")
    return bs, q

print("--- sample rows (k1, ct are GUESSES; everything else follows) ---")
for (ell, W, b, gam1, kap, h) in [(8, 1, 1, 1, 2, 1e-2), (8, 1, 1, 2, 2, 1e-2), (24, 2, 1, 1, 2, 1e-2),
                                  (24, 2, 1, 2, 4, 1e-4), (64, 3, 1, 2, 4, 1e-4), (64, 3, 2, 3, 6, 1e-4),
                                  (256, 4, 1, 3, 8, 1e-6)]:
    row(ell, W, b, gam1, kap, h)
# ceiling: with perfect signal (m* = 4 log(1/u)), mu = 8 tau - 4 log(1/u) = 0 at:
lo, hi = mp.log(mp.mpf('1e-30')), mp.log(mp.mpf('1e-3'))
f = lambda lb: 8 * tau(mp.e**lb) - 4 * mp.log(1 / u_gamma(mp.e**lb)[0])
for _ in range(200):
    mid = (lo + hi) / 2
    if f(mid) > 0: lo = mid
    else: hi = mid
print(f"ceiling of any CE-rate argument (wrap rate 4 tau vs true tube rate 4 log 1/u): beta = {mp.nstr(mp.e**lo,4)}")
