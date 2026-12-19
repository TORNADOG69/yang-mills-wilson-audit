"""Free Maxwell (beta->inf limit of U(1), = noncompact U(1) LGT) : #64 source q(B)=T_12.
Exact rational computation of the ordered-limit reading B(n) for a radial bump h,
via spherical-mean series.  t = n+4 = center separation.  Units: D(x)=1/x^2 (constants cancel in ratios).
Run: OMP_NUM_THREADS=1 python3 -I ab_continuum.py
"""
from fractions import Fraction as Fr
from math import factorial
import itertools, random
import mpmath as mp
mp.mp.dps = 60

def padd(a, b, c=1):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, 0) + c * v
        if r[k] == 0: del r[k]
    return r
def pmul(a, b):
    r = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = tuple(x + y for x, y in zip(ka, kb)); r[k] = r.get(k, 0) + va * vb
    return {k: v for k, v in r.items() if v != 0}
def pscale(a, c): return {k: c * v for k, v in a.items() if c * v != 0}
def mono(*e): return {tuple(e): Fr(1)}
def X(i): e = [0]*4; e[i] = 1; return {tuple(e): Fr(1)}
R2 = {}
for i in range(4): R2 = padd(R2, pmul(X(i), X(i)))
def plap(P):
    r = {}
    for k, v in P.items():
        for i in range(4):
            if k[i] >= 2:
                e = list(k); e[i] -= 2; e = tuple(e); r[e] = r.get(e, 0) + v * k[i] * (k[i]-1)
    return {k: v for k, v in r.items() if v != 0}
def deg(P): return sum(next(iter(P)))
d = lambda a, b: 1 if a == b else 0

# second derivative of 1/x^2 :  Dmr = (-2 delta r^2 + 8 x_m x_r) / r^6
def Dnum(m, r): return padd(pscale(R2, Fr(-2*d(m, r))), pscale(pmul(X(m), X(r)), Fr(8)))
# <F_mn(x) F_rs(0)> = -[d_ns D_mr - d_nr D_ms - d_ms D_nr + d_mr D_ns] D ; numerator over r^6
def Gnum(m, n, r, s):
    P = {}
    for c, (a, b) in ((d(n, s), (m, r)), (-d(n, r), (m, s)), (-d(m, s), (n, r)), (d(m, r), (n, s))):
        if c: P = padd(P, Dnum(a, b), Fr(-c))
    return P
# T12 = sum_al F_1al F_2al, al in {0,3}; <T(x)T(0)> = sum [G G + G G], numerator over r^12
W = {}
for al in (0, 3):
    for be in (0, 3):
        W = padd(W, pmul(Gnum(1, al, 1, be), Gnum(2, al, 2, be)))
        W = padd(W, pmul(Gnum(1, al, 2, be), Gnum(2, al, 1, be)))

def peval(P, x): return sum(float(v) * x[0]**k[0] * x[1]**k[1] * x[2]**k[2] * x[3]**k[3] for k, v in P.items())
# CHECK 1: conformal form W = C * I_{12,12} / x^8, I_{12,12} = (I11 I22 + I12^2)/2, I = delta - 2xx/x^2
random.seed(1); rat = []
for _ in range(8):
    x = [random.uniform(-1, 1) for _ in range(4)]; r2 = sum(v*v for v in x)
    I = lambda a, b: d(a, b) - 2*x[a]*x[b]/r2
    rat.append(peval(W, x) / r2**6 * r2**4 / (0.5*(I(1, 1)*I(2, 2) + I(1, 2)**2)))
print("CHECK conformal form, W*x^8/I_{12,12} at 8 random points:", ["%.12f" % v for v in rat])
CT = rat[0]

# Laplacian powers along e0: Delta^m W (te0) = c_m t^{-8-2m}
M = 40
c = []; P = W; s = 6
for m in range(M + 1):
    c.append(P.get((4, 0, 0, 0), Fr(0)))
    P = padd(pmul(plap(P), R2), pscale(P, Fr(4*s*(s-1) - 4*s*deg(P)))); s += 1
# bump h(r) ∝ (1-(r/R)^2)^3, R=1/4, mass one. mu_k = ∫ h (|y|/2)^{2k}
Rh = Fr(1, 4)
def mu(k): return (Rh/2)**(2*k) * Fr(factorial(k+1)*6, factorial(k+5)) / Fr(6, factorial(5))
a = [sum(mu(j)*mu(m-j)/(factorial(j)*factorial(j+1)*factorial(m-j)*factorial(m-j+1)) for j in range(m+1)) * c[m] for m in range(M+1)]
print("a_0 = W(e0) =", a[0], " (= C_T/2 =", CT/2, ")")
print("first a_m:", [str(x) for x in a[:4]])
print("|a_m| 4^-2m (convergence at t=4):", ["%.2e" % float(abs(a[m]) / Fr(4)**(2*m)) for m in range(0, M+1, 5)])

def B(t):
    t = mp.mpf(t); return sum(mp.mpf(a[m].numerator)/a[m].denominator * t**(-8-2*m) for m in range(M+1))
def G(n, b):  # ordered limit of F(n)/B(0)·B(0): B(n-b)+B(n+b)-2B(n), n is the #64 index, t=n+4
    return B(n-b+4) + B(n+b+4) - 2*B(n+4)
B0 = B(4)
print("\nD0 = B(0) = %s  (>0)" % mp.nstr(B0, 15))
print("R(n)=B(n)/B(0):", [(n, mp.nstr(B(n+4)/B0, 8)) for n in (1, 2, 4, 8, 16, 64)])
for b in (1, 2):
    print("\nb = %d : late filtered ratio G(u+b)/G(u) at watchpoints u=b+kb, vs (t/(t+b))^10 and #214 bound" % b)
    print("   k      u     G(u)/B0        G(u+b)/G(u)    (t/(t+b))^10   #214 bound (3)")
    for k in (1, 2, 4, 9, 19, 49, 99, 199, 499, 999, 4999):
        u = b + k*b; t = mp.mpf(u + 4)
        g, g2 = G(u, b), G(u+b, b)
        bound = 0.5*(1 + (t/(t+b))**mp.mpf(29)/4) if False else 0.5*(1 + (t/(t+b))**(mp.mpf(29)/4))
        print("%5d %6d   %.4e   %.10f   %.10f   %.10f" % (k, u, g/B0, g2/g, (t/(t+b))**10, bound))
# asymptotic check: G(u)·t^10 -> 72 b^2 a0
print("\nt^10 G(u)/(72 b^2 a0) at b=1, u=10,100,1000,10^4:",
      [mp.nstr(G(u, 1)*(u+4)**10/(72*a[0]), 10) for u in (10, 100, 1000, 10000)])
# telescoping contradiction for #210 hypothesis: needs G(b+kb) <= q^k G(b)
print("\nlog G(b+kb)/G(b) / k  (b=1)  [must be <= log q <0 for all k under #210 hypothesis]:",
      [(k, mp.nstr(mp.log(G(1+k, 1)/G(1, 1))/k, 6)) for k in (10, 100, 1000, 10**4, 10**5)])
# spectral density rho(E) = e^{-4E} sum a_m E^{7+2m}/(7+2m)!   (B(n) = ∫ e^{-nE} rho)
def rho(E):
    E = mp.mpf(E); return mp.e**(-4*E)*sum(mp.mpf(a[m].numerator)/a[m].denominator*E**(7+2*m)/mp.factorial(7+2*m) for m in range(M+1))
Es = [mp.mpf(i)/10 for i in range(1, 301)]
vals = [rho(E) for E in Es]
print("\nrho(E) on E=0.1..30 step .1: min = %s at E=%s ; all positive: %s" % (mp.nstr(min(vals), 5), mp.nstr(Es[vals.index(min(vals))], 3), all(v > 0 for v in vals)))
print("rho(E)/E^7 at E=1e-3, 1e-2, 0.1 (-> a0/7! = %s):" % mp.nstr(a[0]/mp.factorial(7), 8), [mp.nstr(rho(E)/mp.mpf(E)**7, 8) for E in ('1e-3', '1e-2', '0.1')])
print("nu-mass of E in (0,m) relative to B(0), m=0.01,0.1,1:", [mp.nstr(mp.quad(rho, [0, m])/B0, 6) for m in (0.01, 0.1, 1)])
print("check B(n) series vs ∫e^{-nE}rho at n=0,3:", [mp.nstr(B(n+4)/mp.quad(lambda E: mp.e**(-n*E)*rho(E), [0, 5, 20, 60]), 12) for n in (0, 3)])
