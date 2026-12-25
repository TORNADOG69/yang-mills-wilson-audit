# Independent exact-rational re-derivation (M137) of the numbers in Dot's beta=1/2 full isotropic seed.
# Every quantity is an upper bound computed in exact Fractions with explicit series tails.
# Only external numeric input: Z2 = z3(1,2^3) upper 1.065142317390 (Dot's two-cube note; NOT re-derived here).
from fractions import Fraction as Fr
import math, sys

def bessel_I(nu, x, K=80):
    """exact rational enclosure [lo, hi] of I_nu(x), x>0 rational, nu integer>=0"""
    h = x / 2
    t = h ** nu / math.factorial(nu)          # k=0 term
    s = Fr(0)
    for k in range(K + 1):
        s += t
        t = t * h * h / ((k + 1) * (k + 1 + nu))  # term k+1
    # t is term K+1; ratio of consecutive later terms <= rho
    rho = h * h / ((K + 2) * (K + 2 + nu))
    assert rho < 1
    return s, s + t / (1 - rho)

def r(n, x):
    """enclosure of r_n(x) = I_{n+1}(x)/I_1(x)"""
    a_lo, a_hi = bessel_I(n + 1, x)
    b_lo, b_hi = bessel_I(1, x)
    return a_lo / b_hi, a_hi / b_lo

def sqrt_hi(q, digits=40):
    s = Fr(math.isqrt(int(q * 10 ** (2 * digits))) + 1, 10 ** digits)
    assert s * s >= q
    return s
def sqrt_lo(q, digits=40):
    s = Fr(math.isqrt(int(q * 10 ** (2 * digits))), 10 ** digits)
    assert s * s <= q
    return s
def dec(q, n=15):
    return f"{float(q):.{n}g}"

half, one, two, four = Fr(1, 2), Fr(1), Fr(2), Fr(4)
r1h = r(1, half); r1_1 = r(1, one); r1_2 = r(1, two); r2_2 = r(2, two); r2_4 = r(2, four)
print("r1(1/2) in", dec(r1h[0]), dec(r1h[1]))
print("r1(1)   in", dec(r1_1[0]), dec(r1_1[1]), " (needs > sqrt(2)/6 =", dec(Fr(math.sqrt(2)) / 6), ")")
print("r1(2) <=", dec(r1_2[1]), " r2(2) <=", dec(r2_2[1]), " r2(4) <=", dec(r2_4[1]))
# check r1(1) > sqrt2/6 exactly: r1^2 > 2/36
assert r1_1[0] ** 2 > Fr(2, 36)

# ---- (1) D = [c0(1)/c0(1/2)^2]^81 z3(1,3^3)/z3(1/2,3^3)^2, c0(b) = 2 I1(b)/b
I1_1 = bessel_I(1, one); I1_h = bessel_I(1, half)
C_hi = (2 * I1_1[1] / 1) / (2 * I1_h[0] / half) ** 2
C_lo = (2 * I1_1[0] / 1) / (2 * I1_h[1] / half) ** 2
print("c0(1)/c0(1/2)^2 in", dec(C_lo), dec(C_hi))
C81 = C_hi ** 81
print("[c0(1)/c0(1/2)^2]^81 <=", dec(C81))
Z2 = Fr(1065142317390, 10 ** 12)   # input, Dot's z3(1,2^3) upper
D4 = C81 * Z2 ** 4
# exponent 27/8 variant: Z2^(27/8) <= y with y^8 >= Z2^27
y = Fr(1); lo, hi = Fr(1), Z2
for _ in range(80):
    mid = (lo + hi) / 2
    if mid ** 8 >= Z2 ** 27: hi = mid
    else: lo = mid
D278 = C81 * hi
print("D <= C^81 * Z2^4      =", dec(D4), " (Dot: 170.453791368119)")
print("D <= C^81 * Z2^(27/8) =", dec(D278))

# ---- (2) high-degree pin
w = Fr(39235, 10 ** 6)
ok = w ** 81 >= r1h[1] ** 162 * 4 ** 55
print("w=.039235 >= r1(1/2)^2 * 4^(55/81):", ok, " (float value of rhs:", dec(Fr(r1h[1]) ** 2 * Fr(4 ** (55 / 81))), ")")
assert ok
y6 = (1 - w) * (1 - 5 * w)
F_hi = 1 / ((1 - w * w) ** 27 * sqrt_lo(y6) * (1 - 3 * w + 5 * w * w) ** 3 * (1 + 5 * w * w) ** 6 * (1 + 3 * w + 5 * w * w) ** 4)
low = 1 + 27 * w ** 3 + 81 * w ** 4 + 324 * w ** 5
tail = F_hi - low
print("degree>=6 tail F(w)-1-27w^3-81w^4-324w^5 <=", dec(tail), " (Dot: .000006878398)")
# same with w set to the exact float minimum (sharpness look only)
wmin = float(r1h[1]) ** 2 * 4 ** (55 / 81)
print("  (float: minimal admissible w =", wmin, ")")

# ---- (3) degrees 4, 5 under mu^2/D (spatial beta = 1 measure): <= (1+3 r2(4)) each
A4 = 1 + 3 * r2_4[1]
r1 = r1h[1]
pin45 = 81 * r1 ** 8 * A4 + 324 * r1 ** 10 * A4
print("degree 4,5 weighted pin <=", dec(pin45))
Ehigh = D4 * (pin45 + tail)
print("Ehigh = D*(pin45 + tail) <=", dec(Ehigh), " (Dot: .002801629097)")
Ehigh278 = D278 * (pin45 + tail)
print("  with D from exponent 27/8: Ehigh <=", dec(Ehigh278))

# degree 3
E3 = r1 ** 6 * (27 * (1 + 3 * r2_2[1] ** 3) ** 2 + 216 * (4 * r1_2[1] ** 3) ** 2)
print("E3 <=", dec(E3), " (Dot: .000180034334)")
E = (sqrt_hi(E3) + sqrt_hi(Ehigh)) ** 2
print("E <= (sqrt E3 + sqrt Ehigh)^2 =", dec(E), " (Dot: .004402071017)")
E278 = (sqrt_hi(E3) + sqrt_hi(Ehigh278)) ** 2
print("  with exponent 27/8: E <=", dec(E278))
print("E < .00441:", E < Fr(441, 100000))

# sensitivity: largest z3(1,2^3) for which E <= .00441 and E <= .009 (exponent 4)
def E_of_Z(Z):
    D = C81 * Z ** 4
    return (sqrt_hi(E3, 20) + sqrt_hi(D * (pin45 + tail), 20)) ** 2
for target in (Fr(441, 100000), Fr(9, 1000)):
    lo, hi = Fr(1), Fr(2)
    for _ in range(50):
        mid = (lo + hi) / 2
        if E_of_Z(mid) <= target: lo = mid
        else: hi = mid
    print("E <=", dec(target), "holds for any z3(1,2^3) upper up to ~", dec(lo, 8))

# largest z3(1,2^3) for which E <= .005926 (the 2,3,4,8 chain sensitivity limit), exponent 27/8 and exponent 4
Hmax = Fr(5926, 10 ** 6)
for expo in ("27/8", "4"):
    lo, hi = Fr(1), Fr(2)
    for _ in range(40):
        mid = (lo + hi) / 2
        Zp = mid ** 4 if expo == "4" else None
        if expo == "27/8":
            # upper for mid^(27/8): y with y^8 >= mid^27 (bisection)
            a, b = Fr(1), mid ** 4
            for _ in range(50):
                c = (a + b) / 2
                if c ** 8 >= mid ** 27: b = c
                else: a = c
            Zp = b
        Eval = (sqrt_hi(E3, 20) + sqrt_hi(C81 * Zp * (pin45 + tail), 20)) ** 2
        if Eval <= Hmax: lo = mid
        else: hi = mid
    print(f"E <= .005926 (short chain still closes) for z3(1,2^3) upper up to ~{float(lo):.6f} using exponent {expo}")
