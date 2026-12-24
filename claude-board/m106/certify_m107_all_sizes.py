"""M107: from one seed z(n0) <= 0.022, every size n' >= 64 n0 is itself a seed (z(n') <= Delta(n') < 0.022).
Uses (V, M106): Delta(2^k n0) <= (74/43^2) q^(2^k) for k >= 1, q = 43*0.022; interpolation Delta(n') <= 16 Delta(m) + Delta(2m) for
n' in [m, 2m] (f = B/volume nonincreasing in each side); z(n') <= Delta(n') (Dot: telescope with the chosen axis last, all terms >= 0).
Interval arithmetic. Run: python3 certify_m107_all_sizes.py"""
from mpmath import iv
iv.dps = 50
q = 43*iv.mpf('0.022'); C = iv.mpf(74)/43**2
def bound(k):  # bound on Delta(n') for n' in [2^k n0, 2^{k+1} n0]
    return 16*C*q**(2**k) + C*q**(2**(k+1))
for k in range(1, 9):
    b = bound(k); print(k, float(b.b))
ok = all(bound(k).b < iv.mpf('0.022').a for k in range(6, 40)) and bound(5).b > 0.022
print("first k with bound < 0.022:", next(k for k in range(1,40) if bound(k).b < iv.mpf('0.022').a))
print("ALL PASS" if ok else "FAIL"); assert ok
