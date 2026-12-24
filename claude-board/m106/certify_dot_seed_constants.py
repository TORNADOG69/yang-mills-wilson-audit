"""M106: rigorous interval-arithmetic check of the numerical constants in Dot's 4D purity-doubling seed theorem
(dot-ir branch, 2026-12-23-r7-four-dimensional-purity-doubling-robust-seed-criterion.md, §2 and §7).
F(u) = -log(1 - (e^u - 1)^2 / 2) on 0 <= u < log(1 + sqrt 2).
Recursion (x = seed defect): a1 = F(x), a2 = F(2x + a1), a3 = F(4x + 2a1 + a2), a4 = F(8x + 4a1 + 2a2 + a3);
D4(x) = a4 (bound on the next-level last-axis defect, §7), H4(x) = 8a1 + 4a2 + 2a3 + a4 (bound on Delta at the doubled cube, §2/§7).
Claims checked (with mpmath interval arithmetic, outward rounding): at e = 0.022, D4(e) <= 43 e^2, H4(e) <= 74 e^2, 43 e < 1, 2*74/43^2 < 1;
at e = 0.014, H4(e) <= 68 e^2 and 68 e < 1; F is increasing on its domain, and every argument stays in the domain.
Homogeneity F(t u) <= t^2 F(u) (t in [0,1]) is proved by convexity in the M106 note, not here.
Run: python3 certify_dot_seed_constants.py   (seconds)."""
from mpmath import iv, mpf
iv.dps = 50
U_MAX = iv.log(1 + iv.sqrt(2))
def F(u):
    assert (u.b < U_MAX.a), "argument outside the domain"
    w = (iv.exp(u) - 1)**2 / 2
    return -iv.log(1 - w)
def chain(x):
    a1 = F(x); a2 = F(2*x + a1); a3 = F(4*x + 2*a1 + a2); a4 = F(8*x + 4*a1 + 2*a2 + a3)
    return a1, a2, a3, a4, a4, 8*a1 + 4*a2 + 2*a3 + a4
ok = True
for e_str, CH, CZ in (("0.022", 74, 43), ("0.014", 68, None)):
    e = iv.mpf(e_str)  # exact decimal enclosure
    a1, a2, a3, a4, D4, H4 = chain(e)
    print(f"e={e_str}: a = {[float(t.b) for t in (a1,a2,a3,a4)]}")
    print(f"   H4 upper {float(H4.b):.8f}  vs {CH} e^2 = {float((CH*e*e).a):.8f}")
    ok &= bool(H4.b < (CH*e*e).a)
    ok &= bool((CH*e).b < 1) if CZ is None else True
    if CZ is not None:
        print(f"   D4 upper {float(D4.b):.8f}  vs {CZ} e^2 = {float((CZ*e*e).a):.8f}")
        ok &= bool(D4.b < (CZ*e*e).a)
        ok &= bool((CZ*e).b < 1) and bool((2*CH/iv.mpf(CZ)**2).b < 1)
        print(f"   q = 43 e = {float((CZ*e).b):.6f}; log(1/q) >= {float(iv.log(1/(CZ*e)).a):.6f}; 2 C_H / C_z^2 = {float((2*CH/iv.mpf(CZ)**2).b):.4f}")
# F is increasing on [0, u_max) by hand: F'(u) = 2 e^u (e^u - 1) / (2 - (e^u - 1)^2) > 0 for u > 0.
print("ALL PASS" if ok else "FAIL")
assert ok
