"""M123: independent interval-arithmetic check of Dot's sharper seed threshold e = 0.0232 with C_z = 43.04, C_H = 74
(Dot: 2026-12-24-r7-sharper-purity-threshold-score-rayleigh.md §1), using M106's recursion and conditions (Steps 4-9).
Checks: every F argument < log(1+sqrt2); D4(e) <= C_z e^2; H4(e) <= C_H e^2; q = C_z e < 1; 2 C_H / C_z^2 < 1; also prints the gap
constant log(1/q) and, for the later dyadic use, the largest e for which D4(e) <= C e^2 with C e < 1 for some C (bisection, interval-checked).
Run: python3 certify_0232.py"""
from mpmath import iv, mpf
iv.dps = 50
U_MAX = iv.log(1 + iv.sqrt(2))
def F(u):
    assert u.b < U_MAX.a, "argument outside the domain"
    return -iv.log(1 - (iv.exp(u) - 1)**2 / 2)
def chain(x):
    a1 = F(x); a2 = F(2*x + a1); a3 = F(4*x + 2*a1 + a2); a4 = F(8*x + 4*a1 + 2*a2 + a3)
    return (a1, a2, a3, a4), a4, 8*a1 + 4*a2 + 2*a3 + a4
e = iv.mpf('0.0232'); CZ = iv.mpf('43.04'); CH = iv.mpf(74)
a, D4, H4 = chain(e)
print("a upper:", [float(t.b) for t in a], " Dot's rational bounds: [2.754869e-4, 1.1422088e-3, 4.922667e-3, 2.3161131e-2]")
print("D4 upper", float(D4.b), "vs C_z e^2", float((CZ*e*e).a))
print("H4 upper", float(H4.b), "vs C_H e^2", float((CH*e*e).a))
q = CZ*e
ok = D4.b < (CZ*e*e).a and H4.b < (CH*e*e).a and q.b < 1 and (2*CH/CZ**2).b < 1
print("q =", float(q.b), " log(1/q) >=", float(iv.log(1/q).a), " 2C_H/C_z^2 =", float((2*CH/CZ**2).b))
# sharpest constant at e = 0.0232: C* = D4(e)/e^2, q* = C* e
Cs = D4/(e*e); print("C* = D4/e^2 in", [float(Cs.a), float(Cs.b)], " q* = C* e <=", float((Cs*e).b), " log(1/q*) >=", float(iv.log(1/(Cs*e)).a))
# threshold e_max where D4(e)/e = 1 (q* = 1)
lo, hi = mpf('0.022'), mpf('0.03')
for _ in range(60):
    mid = (lo+hi)/2
    try:
        _, d, _ = chain(iv.mpf(mid)); good = (d/iv.mpf(mid)).b < 1
    except AssertionError:
        good = False
    lo, hi = (mid, hi) if good else (lo, mid)
print("largest e with D4(e)/e < 1 (certified at lo):", float(lo))
print("ALL PASS" if ok else "FAIL"); assert ok
