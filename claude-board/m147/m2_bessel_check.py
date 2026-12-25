"""M147 item 1 (own code). Checks of the "M2" step in Dot's beta=.785 note.
(a) r1(k) = I2(k)/I1(k) <= k/4 for all k > 0  [proof: recurrence I1 - I3 = (4/k) I2, so I1/I2 = 4/k + I3/I2 > 4/k].
    Numerical check on a fine log grid 1e-8 .. 1e6 (mpmath, 50 digits), plus the asymptotics.
(b) r1 increasing in k (so r1(kappa) <= rho := r1(4 beta) when kappa <= 4 beta) -- numerical check on the grid.
(c) Dot's staple-M2-785.json: rho, Ekap2 = 5.2 beta^2, C_p >= true sup_{0<k<=4beta} r1(k)^p / k^2, and
    M_p = min(rho^p, Ekap2*C_p, Ekap2*rho^(p-2)/16) re-evaluated.
Run: python3 -I m2_bessel_check.py <path to staple-M2-785.json>
"""
import sys, json
import mpmath as mp
mp.mp.dps = 50

def r1(k):
    k = mp.mpf(k)
    return mp.besseli(2, k) / mp.besseli(1, k)

# (a),(b)
worst = mp.mpf(0); worst_at = None; prev = mp.mpf(0); mono = True
pts = [mp.mpf(10) ** (mp.mpf(e) / 200) for e in range(-1600, 1201)]  # 1e-8 .. 1e6, 2801 points
for k in pts:
    v = r1(k)
    ratio = v / (k / 4)
    if ratio > worst:
        worst, worst_at = ratio, k
    if v < prev:
        mono = False
    prev = v
print("(a) max of r1(k)/(k/4) on grid 1e-8..1e6:", mp.nstr(worst, 20), "at k =", mp.nstr(worst_at, 6), "(must be < 1)")
print("    small k: r1(k) = k/4 - k^3/96 + ..., check k=1e-3:", mp.nstr(r1(mp.mpf('1e-3')) - mp.mpf('1e-3') / 4, 10))
print("    large k: r1(1e6) =", mp.nstr(r1(10**6), 15), " (-> 1, while k/4 = 250000)")
print("(b) r1 nondecreasing on grid:", mono)
# recurrence identity numerically
k = mp.mpf('2.7')
print("    recurrence check I1-I3-(4/k)I2 at k=2.7:", mp.nstr(mp.besseli(1, k) - mp.besseli(3, k) - 4 / k * mp.besseli(2, k), 5))

# (c)
if len(sys.argv) > 1:
    d = json.load(open(sys.argv[1]))
    sc = mp.mpf(10) ** 24
    beta = mp.mpf(157) / 200
    rho = r1(4 * beta)
    print("(c) beta =", d["beta"], " rho(Dot) =", mp.nstr(mp.mpf(d["rho"]) / sc, 15), " r1(4beta) =", mp.nstr(rho, 15))
    Ek = mp.mpf(d["Ekap2"]) / sc
    print("    Ekap2(Dot) =", mp.nstr(Ek, 15), " 5.2 beta^2 =", mp.nstr(5.2 * beta ** 2, 15), " beta^2(4+12 rho^2) =", mp.nstr(beta ** 2 * (4 + 12 * rho ** 2), 15))
    # true sup of r1^p/k^2 over (0,4beta], fine grid + small-k limit (p=2 -> 1/16 at k->0)
    grid = [4 * beta * mp.mpf(i) / 20000 for i in range(1, 20001)]
    vals = [(g, r1(g)) for g in grid]
    bad = []
    for p in range(2, 41):
        sup = max(v ** p / g ** 2 for g, v in vals)
        if p == 2:
            sup = max(sup, mp.mpf(1) / 16)
        Cd = mp.mpf(d["C"][p]) / sc
        if Cd < sup * (1 - mp.mpf('1e-12')):
            bad.append((p, Cd, sup))
        if p in (2, 3, 4, 6, 10, 20, 40):
            print(f"    p={p:2d}  C_p(Dot)={mp.nstr(Cd, 12):>18}  true sup~{mp.nstr(sup, 12):>18}")
    print("    C_p below true sup for p:", [b[0] for b in bad] if bad else "none")
    badM = []
    for p in range(2, 41):
        Cd = mp.mpf(d["C"][p]) / sc
        Mp = min(rho ** p, Ek * Cd, Ek * rho ** (p - 2) / 16)
        Md = mp.mpf(d["M"][p]) / sc
        if abs(Md - Mp) > mp.mpf('1e-20') * max(1, Mp) and Md < Mp:
            badM.append((p, Md, Mp))
    print("    M_p(Dot) below re-evaluated min(...) for p:", [b[0] for b in badM] if badM else "none")
    print("    M2(Dot) =", mp.nstr(mp.mpf(d["M"][2]) / sc, 15), " Ekap2/16 =", mp.nstr(Ek / 16, 15), " rho^2 =", mp.nstr(rho ** 2, 15))
    print("    M1(Dot) =", mp.nstr(mp.mpf(d["M"][1]) / sc, 15), " sqrt(M2) =", mp.nstr(mp.sqrt(mp.mpf(d["M"][2]) / sc), 15))
