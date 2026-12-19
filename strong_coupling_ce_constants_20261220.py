#!/usr/bin/env python3
"""Explicit constants for (CE), see CE.md.  Usage: python3 ce_constants.py [delta]
Part 0  finite checks (PROVED by exhaustion): plaquette adjacency degree 20, two plaquettes share <= 1 link,
        no 5-plaquette set with every link doubly covered (so nonvanishing polymers have >= 6 plaquettes),
        Fuss-Catalan bound T_n >= true animal count for n <= 4, on tori with sides in {3,4,5}.
Part 1  KP parameters (zeta, a, R), tau(beta), K_s, K_2.
Part 2  beta_0 for the rate condition 2 g tau_1 > m_up = 4 log(1/u) + log 16, g = 3, 4.
"""
import sys, itertools
import mpmath as mp
mp.mp.dps = 40
delta = mp.mpf(sys.argv[1]) if len(sys.argv) > 1 else mp.mpf(1)

# ---------------- Part 0: lattice facts ----------------
def plaquettes_of_link(link, sides):
    (x, mu) = link; out = []
    for nu in range(4):
        if nu == mu: continue
        for s in (0, -1):                       # plaquette in plane (mu,nu) based at x or x - e_nu
            y = list(x); y[nu] = (y[nu] + s) % sides[nu]
            out.append(plaq(tuple(y), mu, nu))
    return out
def plaq(x, mu, nu):
    return (x, min(mu, nu), max(mu, nu))
def links_of(p, sides):
    x, mu, nu = p
    def sh(y, d): z = list(y); z[d] = (z[d] + 1) % sides[d]; return tuple(z)
    return [(x, mu), (x, nu), (sh(x, mu), nu), (sh(x, nu), mu)]
def check_lattice(sides):
    ok = True
    for (mu, nu) in itertools.combinations(range(4), 2):
        p0 = plaq((0, 0, 0, 0), mu, nu); L0 = links_of(p0, sides)
        nbrs = {}
        for l in L0:
            nbrs[l] = [q for q in plaquettes_of_link(l, sides) if q != p0]
            ok &= len(set(plaquettes_of_link(l, sides))) == 6
        allnb = set(q for l in L0 for q in nbrs[l])
        ok &= len(allnb) == 20                                   # Delta = 20
        for q in allnb:
            ok &= len(set(links_of(q, sides)) & set(L0)) == 1    # share <= 1 link
        # a nonvanishing 5-set containing p0 uses one other plaquette per link of p0
        for choice in itertools.product(*[nbrs[l] for l in L0]):
            Y = set(choice) | {p0}
            if len(Y) != 5: continue
            cnt = {}
            for p in Y:
                for l in links_of(p, sides): cnt[l] = cnt.get(l, 0) + 1
            if all(c >= 2 for c in cnt.values()): ok = False; print("5-set found", sides, Y)
    return ok
def animals(sides, nmax):
    p0 = plaq((0, 0, 0, 0), 0, 1)
    def nb(p): return set(q for l in links_of(p, sides) for q in plaquettes_of_link(l, sides)) - {p}
    level = {frozenset([p0])}; counts = [1]
    for n in range(2, nmax + 1):
        new = set()
        for S in level:
            for p in S:
                for q in nb(p):
                    if q not in S: new.add(S | {q})
        level = new; counts.append(len(level))
    return counts
ok0 = all(check_lattice(s) for s in itertools.product((3, 4, 5), (3, 4, 5), (3, 4, 5), (4, 5)))
D = 20
def Tn(n): return mp.binomial(D * n, n - 1) / n                  # Fuss-Catalan: Delta-ary trees, n nodes
an = animals((7, 7, 7, 7), 4)
ok0 &= all(an[n - 1] <= Tn(n) for n in range(1, 5))
print(f"[Part 0] lattice checks on 54 tori (sides 3..5, time 4..5): {'PASS' if ok0 else 'FAIL'};"
      f" animals n=1..4 through a plaquette: {an} <= T_n = {[int(Tn(n)) for n in range(1,5)]}")

# ---------------- Part 1: KP parameters ----------------
zc = mp.mpf(D - 1)**(D - 1) / mp.mpf(D)**D                      # radius of T = z (1+T)^D
def Tgf(z):                                                     # smallest root, monotone iteration from 0
    t = mp.mpf(0)
    for _ in range(20000):
        t2 = z * (1 + t)**D
        if abs(t2 - t) < mp.mpf(10)**(-35): break
        t = t2
    return t2
def Phi0(z):                                                    # sum_{n>=6} T_n z^n
    return Tgf(z) - sum(Tn(n) * z**n for n in range(1, 6))
def u_gamma(beta):
    I1 = mp.besseli(1, beta)
    u = mp.besseli(2, beta) / I1
    gam = mp.nsum(lambda n: n**2 * mp.besseli(n, beta) / I1, [2, mp.inf])
    return u, gam
def gamma_s(R, beta):                                            # source-plaquette activity bound, |lambda| <= R
    u, gam = u_gamma(beta)
    return (gam + R * (1 + gam - u)) / (1 - R * u)

# choose zeta to maximise log(zeta) - a(zeta) with rho = 1, a = (12 + 1/3) Phi0
best = None
for k in range(1, 400):
    z = zc * k / 400
    a = (12 + mp.mpf(1) / 3) * Phi0(z)
    val = mp.log(z) - a
    if best is None or val > best[0]: best = (val, z, a)
_, zeta, a = best
rho = 1
beta_cap = mp.mpf('1e-3')                                       # all statements below are for beta <= beta_cap
u_c, g_c = u_gamma(beta_cap)
s = zeta * mp.e**(-a)                                           # need gamma_s(R) e^a <= zeta  (rho = 1)
R = (s - g_c) / (1 + g_c - u_c + s * u_c)
assert gamma_s(R, beta_cap) * mp.e**a <= zeta * (1 + mp.mpf(10)**-30)
Ph = Phi0(zeta)
KP_lhs = (12 + mp.mpf(rho)**2 / 3) * Ph
K_s = (20 + 2 * rho**2) * Ph                                     # single-source cluster constant
K_2 = K_s / R**2 * mp.e**delta * mp.coth(delta / 2)**3           # summed two-point constant
print(f"[Part 1] Delta=20  z_c={mp.nstr(zc,6)}  zeta={mp.nstr(zeta,6)}  Phi0(zeta)={mp.nstr(Ph,6)}"
      f"  a={mp.nstr(a,6)}  KP: (12+rho^2/3)Phi0={mp.nstr(KP_lhs,6)} <= a: {KP_lhs <= a}")
print(f"         R={mp.nstr(R,6)} (valid for beta<={mp.nstr(beta_cap,2)})  rho={rho}"
      f"  K_s=(20+2rho^2)Phi0={mp.nstr(K_s,6)}  delta={mp.nstr(delta,3)}"
      f"  K_2=K_s e^delta coth(delta/2)^3/R^2={mp.nstr(K_2,6)}")
def tau(beta):
    u, gam = u_gamma(beta)
    return mp.log(zeta / gam) - a
print(f"         tau(beta) = log(1/gamma(beta)) + {mp.nstr(mp.log(zeta) - a, 6)};  tau_1 = tau - delta")

# ---------------- Part 2: rate condition ----------------
def margin(beta, g):
    u, gam = u_gamma(beta)
    t1 = tau(beta) - delta
    return 2 * g * t1 - (4 * mp.log(1 / u) + mp.log(16)), t1, u, gam
for g in (3, 4):
    lo, hi = mp.log(mp.mpf('1e-40')), mp.log(beta_cap)
    assert margin(mp.e**lo, g)[0] > 0
    if margin(mp.e**hi, g)[0] > 0: lo = hi
    else:
        for _ in range(100):
            mid = (lo + hi) / 2
            if margin(mp.e**mid, g)[0] > 0: lo = mid
            else: hi = mid
    b0 = mp.e**lo
    m, t1, u, gam = margin(b0, g)
    grid_ok = all(margin(b0 * mp.mpf(10)**(-k / 4), g)[0] > 0 for k in range(1, 81))
    print(f"[Part 2] g={g}: beta_0={mp.nstr(b0,5)}  u={mp.nstr(u,5)}  gamma={mp.nstr(gam,5)}"
          f"  tau_1={mp.nstr(t1,6)}  m_g=g tau_1={mp.nstr(g*t1,6)}"
          f"  m_up={mp.nstr(4*mp.log(1/u)+mp.log(16),6)}  margin={mp.nstr(m,3)}"
          f"  (margin>0 on grid beta_0*10^(-k/4), k=1..80: {grid_ok})")
    print(f"          at beta_0: K_s={mp.nstr(K_s,5)}  K_2={mp.nstr(K_2,5)}  eps=48 K_2={mp.nstr(48*K_2,5)}"
          f"  cosh(m_g)-1={mp.nstr(mp.cosh(g*t1)-1,5)}")

# ---------------- Part 3: what Theorem SC's bound gives at beta_0 (b = 1, delta_SC = m_g/2), eps = 48 K_2 ----------------
for g in (3, 4):
    lo, hi = mp.log(mp.mpf('1e-40')), mp.log(beta_cap)
    for _ in range(100):
        mid = (lo + hi) / 2
        if margin(mp.e**mid, g)[0] > 0: lo = mid
        else: hi = mid
    t1 = tau(mp.e**lo) - delta; y = g * t1; eps = 48 * K_2
    om = (mp.cosh(y / 2) - 1) * (1 + eps / 2) / (mp.cosh(y) - 1 - eps)
    q = 1 - (1 - mp.sech(y / 2)) * (1 - om)
    print(f"[Part 3] g={g}, b=1, beta=beta_0: sup omega <= {mp.nstr(om,4)}   q <= {mp.nstr(q,6)}")
