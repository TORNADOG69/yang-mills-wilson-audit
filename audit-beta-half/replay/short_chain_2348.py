# Independent exact re-implementation (M137) of the mixed-aspect binary-escort chain 2,3,4,8 started from h2 <= H
# on spatial 3^3, with the first-cross cancellation u_1 = (k/n) log(1+h_n) - log(1+h_k) <= (k/n) log(1+H).
# Lemmas used (re-derived in REPLAY-M137.md):
#  (a) cross identity d_r^i(D_j^s x) = s d_r^i(x) + d_s^j(D_i^r x) - r d_s^j(x) <= s d_r^i(x) + d_s^j(D_i^r x)
#  (b) binary escort: if d_r <= u < (r-1) log 2 and g_r(nu) := r log(1+nu) - log(1+nu^r) >= u then the escort defect
#      at the r-enlarged shape satisfies d_s <= s log(1+nu^r) - log(1+nu^{rs}).
# All decisions in exact Fractions; logs by alternating series (0 <= x < 1).
from fractions import Fraction as Fr
import mpmath as mp
import math, sys
mp.mp.dps = 60

def log1p_lo(x, N=40):
    s = Fr(0); p = Fr(1)
    for j in range(1, N + 1):
        p *= x; s += p / j if j % 2 else -p / j
    return s  # N even -> lower
def log1p_hi(x, N=41):
    s = Fr(0); p = Fr(1)
    for j in range(1, N + 1):
        p *= x; s += p / j if j % 2 else -p / j
    return s  # N odd -> upper
LOG2_LO = Fr(6931471805, 10 ** 10)

def g_lo(n, m, tau):   # lower bound on g_r(nu), nu = tau^n, r=m/n
    return Fr(m, n) * log1p_lo(tau ** n) - log1p_hi(tau ** m)

def pick_tau(n, m, u):
    # float root of g_r(tau^n) = u, then round up and verify exactly
    f = lambda t: mp.mpf(m) / n * mp.log1p(t ** n) - mp.log1p(t ** m) - mp.mpf(u.numerator) / u.denominator
    t0 = mp.findroot(f, (mp.mpf(0) + mp.mpf(10) ** -12, mp.mpf('0.99')), solver='bisect', tol=mp.mpf(10) ** -50)
    den = 10 ** 24
    tau = Fr(int(mp.ceil(t0 * den)) + 1, den)
    while not g_lo(n, m, tau) > u:
        tau += Fr(1, den)
    assert tau < 1
    return tau

def chain(seq, H, verbose=True):
    z = None; out = []
    for j in range(len(seq) - 2):
        n, m, k = seq[j:j + 3]
        r, s = Fr(m, n), Fr(k, m)
        u = z
        a = [None] * 4
        for i in range(4):
            if j == 0 and i == 0:
                # first cross cancellation: u_1 = s*z + a_0 = (k/n) log(1+h_n) - log(1+h_k) <= (k/n) log(1+H)
                u = Fr(k, n) * log1p_hi(H)
                continue
            assert u < (r - 1) * LOG2_LO, "log 2 guard"
            tau = pick_tau(n, m, u)
            ai = s * log1p_hi(tau ** m) - log1p_lo(tau ** k)
            a[i] = ai
            if verbose:
                print(f"  step {(n,m,k)} axis {i}: u={float(u):.15g} nu<= {float(tau**n):.15g} a={float(ai):.15g}")
            u = s * u + ai
        z = a[3]
        out.append(((n, m, k), z))
        if verbose:
            print(f"z({m},{k}) <= {float(z):.15g}")
    return z, out

if __name__ == "__main__":
    for H in (Fr(441, 100000), Fr(4402071017, 10 ** 12)):
        print("H =", float(H))
        z, out = chain([2, 3, 4, 8], H)
        assert z < Fr(232, 10000)
        q = Fr(4304, 100) * z
        print("  q = 43.04*z(4,8) =", float(q), " gap >= log(1/q)/4 =", math.log(1 / float(q)) / 4)
        # rigorous: log(1/q) lower via log1p on (1-q)/q? use mpmath interval
        qi = mp.iv.mpf([float(q), float(q)]) if False else None
    # Dot's rounded figure
    q = Fr(4304, 100) * Fr(102, 10000)
    print("Dot's q = 43.04*.0102 =", float(q), " log(1/q)/4 =", math.log(1 / float(q)) / 4)
    # exact check log(1/q) > 4*.205 = .82  <=>  1/q > e^.82 ; e^.82 upper by series
    def exp_hi(x, N=40):
        s = Fr(0); t = Fr(1)
        for j in range(N):
            s += t; t = t * x / (j + 1)
        return s + 2 * t  # crude tail bound, x<1
    print("exact: 1/q > exp(.82):", 1 / q > exp_hi(Fr(82, 100)))

# sensitivity: largest H (to 1e-6) for which the 2,3,4,8 chain still ends below .0232
if __name__ == "__main__" and "--sens" in sys.argv:
    lo, hi = Fr(441, 100000), Fr(2, 100)
    for _ in range(25):
        mid = (lo + hi) / 2
        try:
            zz, _o = chain([2, 3, 4, 8], mid, verbose=False); good = zz < Fr(232, 10000)
        except AssertionError:
            good = False
        if good: lo = mid
        else: hi = mid
    print("2,3,4,8 chain ends < .0232 for all H up to ~", float(lo))
