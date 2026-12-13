"""Near-axis excess of the nearest zero of det h (follow-up to #78 and #79).

On the axis kt = (t,0,0) (and its two rotations) det h has the zero z0 = -(3+2 sqrt2) for every t
(#79). This checker proves, for each axis and every t in (0, pi], that the zero moves strictly outward
to second order in every transverse direction:

    log|z*(t, s, s')| = log(3+2 sqrt2) + c(t) (s^2 + s'^2) + o(s^2 + s'^2),   c(t) > 0,

with c(t) = G_vv / (2 z0 G_z) an explicit rational function of cos t with integer Z[sqrt2] coefficients.

Method (all exact):
  G(z,w,v,v') = det(4h) with w the phase on the axis direction, v, v' on the two others.
  G is a Laurent polynomial of degree <= 45 in each variable, integer coefficients.
  For 16 primes p = +-1 mod 8 and both square roots of 2 mod p, we evaluate G mod p, interpolate,
  and read off G(z0), dG/dz, dG/dv, d2G/dv2, dG/dv', d2G/dv'2, d2G/dv dv' at v = v' = 1, as Laurent
  polynomials in w. Splitting the two embeddings gives a + b sqrt2 mod p; CRT over 15 primes
  recovers a and b exactly, because a Hadamard-Cauchy bound gives |a|, |b| < 10^122 (computed below),
  and the 15-prime product exceeds 2*10^122. The 16th prime is an independent consistency check.
  Then: G(z0) = G_v = G_v' = 0 identically (z0 stays a zero, first-order shift vanishes),
  G_vv' = 0, G_vv = G_v'v', and z0 * G_z * G_vv = (1-x)^4 * (positive on [-1,1]), x = cos t,
  G_z = (1-x)^2 * (positive), proved with mpmath interval arithmetic (300 digits) by bisection.

Usage:
  python3 check_near_axis_excess_20261213.py            full proof, all three axes (about 30 min on 4 cores)
  python3 check_near_axis_excess_20261213.py --axes 1   one axis (about 10 min on 4 cores)
  python3 check_near_axis_excess_20261213.py --quick    loads the certificate json, re-checks it at one
                                                        fresh prime per axis (a spot check, not the proof),
                                                        then reruns the positivity proof (a few minutes)
"""
import sys, json, math, itertools
from math import prod
from multiprocessing import Pool
import numpy as np
from mpmath import iv
from check_flat_harmonic_parity_20261213 import kernel

CERT = "near_axis_excess_certificate_20261213.json"
BOUND_LOG10 = 122            # |a|,|b| < 10^122, verified by hadamard_bound()

# ---------- primes, sqrt2 mod p ----------
def isprime(n):
    if n < 2: return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0: return n == q
    d, s = n-1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

def primes(k, start=2**31-1):
    out, n = [], start
    while len(out) < k:
        if isprime(n) and n % 8 in (1, 7): out.append(n)
        n -= 2
    return out

def sqrt2_mod(p):
    if p % 4 == 3: r = pow(2, (p+1)//4, p)
    else:
        q, s = p-1, 0
        while q % 2 == 0: q //= 2; s += 1
        zz = 2
        while pow(zz, (p-1)//2, p) != p-1: zz += 1
        m, c, t, r = s, pow(zz, q, p), pow(2, q, p), pow(2, (q+1)//2, p)
        while t != 1:
            i, tt = 0, t
            while tt != 1: tt = tt*tt % p; i += 1
            b = pow(c, 1 << (m-i-1), p); m, c, t, r = i, b*b % p, t*b*b % p, r*b % p
    assert r*r % p == 2
    return min(r, p-r)

# ---------- mod p linear algebra and interpolation ----------
K = None; RS = None; K4 = None
def init():
    global K, RS, K4
    K = kernel(10)
    RS = list(K.keys())
    K4 = [np.rint(4*K[R]).astype(np.int64) for R in RS]
    assert all((K4[i] == 4*K[R]).all() for i, R in enumerate(RS))

def detp(A, p):
    A = A.copy() % p; n = A.shape[0]; d = 1
    for i in range(n):
        piv = np.nonzero(A[i:, i])[0]
        if len(piv) == 0: return 0
        j = i+piv[0]
        if j != i: A[[i, j]] = A[[j, i]]; d = -d
        d = d*int(A[i, i]) % p
        inv = pow(int(A[i, i]), p-2, p)
        f = (A[i+1:, i]*inv) % p
        A[i+1:, i:] = (A[i+1:, i:]-(f[:, None]*A[i, i:][None, :]) % p) % p
    return d % p

def Hmod(z, ph, p):
    # 4h = sum_R 4K(R) z^-R0 ph1^-R1 ph2^-R2 ph3^-R3 mod p
    out = np.zeros((45, 45), dtype=np.int64)
    for i, R in enumerate(RS):
        c = pow(z, (-R[0]) % (p-1), p)
        for d in (1, 2, 3): c = c*pow(ph[d], (-R[d]) % (p-1), p) % p
        out = (out + c*(K4[i] % p)) % p
    return out

def interp(xs, ys, p):
    n = len(xs); c = list(ys)
    for k in range(1, n):
        for i in range(n-1, k-1, -1):
            c[i] = (c[i]-c[i-1])*pow((xs[i]-xs[i-k]) % p, p-2, p) % p
    poly = [c[n-1]]
    for k in range(n-2, -1, -1):
        new = [0]*(len(poly)+1)
        for i, a in enumerate(poly):
            new[i+1] = (new[i+1]+a) % p; new[i] = (new[i]-a*xs[k]) % p
        new[0] = (new[0]+c[k]) % p; poly = new
    return poly

def ders(poly, x0, p):
    v = d1 = d2 = 0
    for a in reversed(poly):
        d2 = (d2*x0+2*d1) % p; d1 = (d1*x0+v) % p; v = (v*x0+a) % p
    return v, d1, d2

KEYS = ("P0", "Gz", "G2", "G22", "G3", "G33", "Gd1", "Gd2")
def job(args):
    """Laurent coefficients in w (w^-45..w^45) mod p of the derivative data, axis ax, embedding sgn."""
    p, sgn, ax = args
    if K is None: init()
    r = sqrt2_mod(p); r = r if sgn > 0 else p-r
    z0 = (-(3+2*r)) % p; z0i = pow(z0, p-2, p)
    oth = [d for d in (1, 2, 3) if d != ax]
    def G(z, w, v, vp):
        ph = {ax: w, oth[0]: v, oth[1]: vp}
        return detp(Hmod(z, ph, p), p)
    n1 = [j+2 for j in range(91)]; n2 = [j+2 for j in range(181)]
    rows = {k: [] for k in KEYS}
    for w in n1:
        ys = [G(z, w, 1, 1)*pow(z, 45, p) % p for z in n1]          # z^45 G, degree <= 90
        P, P1, _ = ders(interp(n1, ys, p), z0, p)
        rows["P0"].append(P*pow(z0i, 45, p) % p)
        rows["Gz"].append((P1-45*P*z0i) % p*pow(z0i, 45, p) % p)
        def vdir(f, deg, nd):
            ys = [f(v)*pow(v, deg, p) % p for v in nd]
            Q, Q1, Q2 = ders(interp(nd, ys, p), 1, p)
            return (Q1-deg*Q) % p, (Q2-2*deg*Q1+deg*(deg+1)*Q) % p
        a, b = vdir(lambda v: G(z0, w, v, 1), 45, n1); rows["G2"].append(a); rows["G22"].append(b)
        a, b = vdir(lambda v: G(z0, w, 1, v), 45, n1); rows["G3"].append(a); rows["G33"].append(b)
        a, b = vdir(lambda v: G(z0, w, v, v), 90, n2); rows["Gd1"].append(a); rows["Gd2"].append(b)
    out = {k: interp(n1, [y*pow(w, 45, p) % p for y, w in zip(ys, n1)], p) for k, ys in rows.items()}
    return (p, sgn, ax, r, out)

# ---------- coefficient bound ----------
def hadamard_bound():
    """log10 bound on |a|, |b| for every Laurent coefficient of every quantity, all axes."""
    if K is None: init()
    worst = 0
    for ax in (1, 2, 3):
        oth = [d for d in (1, 2, 3) if d != ax]
        def had(zr, vr, vpr):
            mx = lambda rng, e: max(rng[0]**(-e), rng[1]**(-e))
            A = sum(np.abs(K4[i]).astype(float)*mx(zr, R[0])*mx(vr, R[oth[0]])*mx(vpr, R[oth[1]])
                    for i, R in enumerate(RS))
            return float(np.sum(0.5*np.log(np.sum(A**2, axis=1))))
        logs = []
        for z0 in (3+2*math.sqrt(2), 3-2*math.sqrt(2)):       # both real embeddings, |z0|
            rz = 0.8*z0 if z0 < 1 else 2.0; rv = 0.5; V = (1-rv, 1+rv); one = (1, 1)
            # Cauchy estimates on circles around z0 (radius rz) and v = 1 (radius rv), |w| = 1
            logs.append(had((z0-rz, z0+rz), one, one)-math.log(rz))                       # G_z
            logs.append(had((z0, z0), V, one)+math.log(2/rv**2))                          # G_v, G_vv
            logs.append(had((z0, z0), one, V)+math.log(2/rv**2))                          # G_v', G_v'v'
            logs.append(had((z0, z0), V, V)+math.log(2/rv**2))                            # diagonal
        # |a|,|b| <= (|X| + |X'|)/2 over the two embeddings; G_vv' = (Gd2 - G22 - G33)/2: factor 4 margin
        worst = max(worst, (max(logs)+math.log(4))/math.log(10))
    return worst

# ---------- reconstruction ----------
def crt(res, mods):
    M = prod(mods); x = 0
    for r, m in zip(res, mods):
        Mi = M//m; x = (x+r*Mi*pow(Mi, -1, m)) % M
    return x if x <= M//2 else x-M

def split(d1, d2, key, i):
    p, r = d1[0], d1[3]
    X1, X2 = d1[4][key][i], d2[4][key][i]
    return (X1+X2)*pow(2, p-2, p) % p, (X1-X2)*pow(2*r, p-2, p) % p

def chebT(n):
    T = [[1], [0, 1]]
    for k in range(2, n+1):
        a = [0]+[2*c for c in T[k-1]]; b = T[k-2]+[0]*(len(a)-len(T[k-2]))
        T.append([x-y for x, y in zip(a, b)])
    return T
TCH = chebT(45)

def to_x(L):
    """symmetric Laurent polynomial in w (index 45 = w^0) -> polynomial in x = (w+1/w)/2."""
    assert all(L[45+j] == L[45-j] for j in range(46)), "not symmetric in w <-> 1/w"
    out = [0]*46; out[0] += L[45]
    for j in range(1, 46):
        for k, c in enumerate(TCH[j]): out[k] += 2*L[45+j]*c
    return trim1(out)
def trim1(L):
    L = list(L)
    while len(L) > 1 and L[-1] == 0: L.pop()
    return L

def reconstruct(data, ax, use, chk):
    by = {(d[0], d[1]): d for d in data if d[2] == ax}
    exact = {}
    for key in KEYS:
        A, B = [], []
        for i in range(91):
            ab = [split(by[(p, 1)], by[(p, -1)], key, i) for p in use]
            a = crt([x[0] for x in ab], use); b = crt([x[1] for x in ab], use)
            assert abs(a) < 10**BOUND_LOG10 and abs(b) < 10**BOUND_LOG10
            if chk is not None:
                ca, cb = split(by[(chk, 1)], by[(chk, -1)], key, i)
                assert a % chk == ca and b % chk == cb, "independent prime disagrees"
            A.append(a); B.append(b)
        exact[key] = (A, B)
    A, B = [], []
    for i in range(91):
        a = exact["Gd2"][0][i]-exact["G22"][0][i]-exact["G33"][0][i]
        b = exact["Gd2"][1][i]-exact["G22"][1][i]-exact["G33"][1][i]
        assert a % 2 == 0 and b % 2 == 0; A.append(a//2); B.append(b//2)
    exact["G23"] = (A, B)
    return exact

# ---------- Z[sqrt2][x] arithmetic and interval positivity ----------
def trim(P):
    A, B = list(P[0]), list(P[1]); n = max(len(A), len(B)); A += [0]*(n-len(A)); B += [0]*(n-len(B))
    while n > 1 and A[-1] == 0 and B[-1] == 0: A.pop(); B.pop(); n -= 1
    return (A, B)
def pmul(P, Q):
    (A, B), (C, D) = P, Q; n = max(len(A), len(B))+max(len(C), len(D))-1
    a, b = [0]*n, [0]*n
    for i, x in enumerate(A):
        for j, y in enumerate(C): a[i+j] += x*y
        for j, y in enumerate(D): b[i+j] += x*y
    for i, x in enumerate(B):
        for j, y in enumerate(D): a[i+j] += 2*x*y
        for j, y in enumerate(C): b[i+j] += x*y
    return trim((a, b))
def iszero(P): return all(x == 0 for x in P[0]) and all(x == 0 for x in P[1])
def div1mx(P):
    out = []
    for L in P:
        q, acc = [0]*(len(L)-1), 0
        for k in range(len(L)-1, 0, -1): acc += L[k]; q[k-1] = acc
        assert acc+L[0] == 0
        out.append([-c for c in q])
    return trim(tuple(out))
def strip1(P):
    k = 0
    while sum(P[0]) == 0 and sum(P[1]) == 0: P = div1mx(P); k += 1
    return P, k

iv.dps = 300
S2 = iv.sqrt(iv.mpf(2))
def prove_positive(P, maxint=100000):
    c = [iv.mpf(a)+iv.mpf(b)*S2 for a, b in zip(*P)]
    dc = [k*a for k, a in enumerate(c)][1:]
    def horner(cs, x):
        r = iv.mpf(0)
        for a in reversed(cs): r = r*x+a
        return r
    stack, n = [(iv.mpf(-1), iv.mpf(1))], 0
    while stack:
        l, u = stack.pop(); n += 1
        if n > maxint: return False, n
        m = (l+u)/2; X = iv.mpf([l.a, u.b])
        val = horner(c, m)+horner(dc, X)*(X-m)        # mean value form, rigorous enclosure
        if val.a > 0: continue
        if val.b < 0: return False, n
        stack += [(l, m), (m, u)]
    return True, n

def fval(P, x):
    """float value of a Z[sqrt2][x] polynomial (exact integers summed first, then one rounding)"""
    from fractions import Fraction
    X = Fraction(x)
    a = sum(c*X**k for k, c in enumerate(P[0])); b = sum(c*X**k for k, c in enumerate(P[1]))
    return float(a)+math.sqrt(2)*float(b)

def c_exact(poly, t):
    x = math.cos(t)
    return fval(poly["G22"], x)/(2*(-(3+2*math.sqrt(2)))*fval(poly["Gz"], x))

def analyze(ax, ex):
    """ex: dict of Laurent (A,B). Returns polys in x and asserts the theorem for this axis."""
    for key in ("P0", "G2", "G3", "Gd1"):
        assert all(x == 0 for x in ex[key][0]+ex[key][1]), key
    poly = {k: (to_x(ex[k][0]), to_x(ex[k][1])) for k in ("Gz", "G22", "G33", "G23")}
    poly = {k: trim(v) for k, v in poly.items()}
    assert iszero(poly["G23"]) and poly["G22"] == poly["G33"]
    z0 = ([-3], [-2])
    S = pmul(pmul(poly["G22"], z0), poly["Gz"])
    res = {}
    for name, P in (("Gz", poly["Gz"]), ("z0*Gz*Gvv", S)):
        Q, k = strip1(P)
        ok, n = prove_positive(Q)
        assert ok, (ax, name)
        res[name] = (k, n, len(P[0])-1)
    return poly, res

def c_numeric(ax, t):
    """independent float check: second-order perturbation of the null vector, c(t) for this axis."""
    if K is None: init()
    z0 = -(3+2*math.sqrt(2)); oth = [d for d in (1, 2, 3) if d != ax]
    def M(der):
        A = np.zeros((45, 45), complex)
        for i, R in enumerate(RS):
            e = -R[oth[0]]
            c = z0**(-R[0])*np.exp(-1j*t*R[ax])*(1 if der == 0 else (e if der == 1 else e*(e-1)))
            A += c*K[R]
        return A
    def Mz():
        A = np.zeros((45, 45), complex)
        for i, R in enumerate(RS): A += (-R[0])*z0**(-R[0]-1)*np.exp(-1j*t*R[ax])*K[R]
        return A
    A = M(0); U, s, Vh = np.linalg.svd(A); x = Vh[-1].conj(); w = U[:, -1].conj()
    xp = np.linalg.lstsq(A, -M(1)@x, rcond=None)[0]
    Gvv_over_Gz = (w@M(2)@x+2*w@M(1)@xp)/(w@Mz()@x)
    return (Gvv_over_Gz/(2*z0)).real          # z'' = G_vv/G_z and c = z''/(2 z0)

def P84(t, p):
    """#84's closed form: det h = 2^46 P(t), t = sin^2(k0/2) (float, for the cross-check only)."""
    sv = np.sin(np.asarray(p)/2); c0 = 0; c = np.zeros(3, complex); pf = 1
    for ch in itertools.product((0, 1), repeat=3):
        x = np.array([np.sin(p[i]/4)**2 if ch[i] == 0 else np.cos(p[i]/4)**2 for i in range(3)])
        a = x.sum(); B = 1-x; w = B.prod(); b = 4*a*(a+1)
        c0 += w*(4*(a+1)-(2*a+3)*t)/(t+b); c = c+w*B*(4*(a+1)-2*t)/(t+b); pf *= (t+b)**2
    return t*pf*np.linalg.det(np.diag(c)+c0/t*np.outer(sv, sv))

def cross_check_84(poly1):
    from scipy.optimize import brentq
    rng = np.random.default_rng(3); worst = 0
    for _ in range(8):
        k = rng.uniform(-np.pi, np.pi, 4)
        H = sum(np.exp(-1j*np.dot(R, k))*K[R] for R in RS)
        worst = max(worst, abs(np.linalg.det(H)/(2**46*P84(np.sin(k[0]/2)**2, k[1:]))-1))
    assert worst < 1e-8
    s = 1e-3; errs = []
    for t in (0.5, 1.5, math.pi):
        T = brentq(lambda T: P84(T, [t, s, 0.0]).real, 2+1e-12, 2.5)
        errs.append(abs((math.acosh(2*T-1)-math.log(3+2*math.sqrt(2)))/s**2-c_exact(poly1, t)))
    assert max(errs) < 1e-5
    return worst, max(errs)

def main():
    args = sys.argv[1:]
    axes = [1, 2, 3]
    if "--axes" in args: axes = [int(a) for a in args[args.index("--axes")+1].split(",")]
    init()
    hb = hadamard_bound()
    assert hb < BOUND_LOG10
    print(f"[ok] 1. kernel: {len(K)} offsets, quarter-integers; Hadamard-Cauchy bound |a|,|b| < 10^{hb:.1f} < 10^{BOUND_LOG10}")
    if "--quick" in args:
        cert = json.load(open(CERT))
        pf = primes(17)[16]
        data = Pool(min(4, 2*len(axes))).map(job, [(pf, s, ax) for ax in axes for s in (1, -1)])
        for ax in axes:
            ex = {k: tuple(v) for k, v in cert[str(ax)]["laurent"].items()}
            by = {(d[1]): d for d in data if d[2] == ax}
            for key in KEYS:
                for i in range(91):
                    a, b = split(by[1], by[-1], key, i)
                    assert ex[key][0][i] % pf == a and ex[key][1][i] % pf == b
            print(f"[ok] 2. axis {ax}: stored certificate agrees at a fresh prime {pf} (spot check, not the proof)")
            exs = {ax: ex}
    else:
        ps = primes(16); use, chk = ps[:15], ps[15]
        assert prod(use) > 2*10**BOUND_LOG10
        jobs = [(p, s, ax) for ax in axes for p in ps for s in (1, -1)]
        data = Pool(4).map(job, jobs, chunksize=1)
        exs = {}
        for ax in axes:
            exs[ax] = reconstruct(data, ax, use, chk)
            print(f"[ok] 2. axis {ax}: exact Z[sqrt2] coefficients by CRT over 15 primes, 16th prime agrees")
        cert = {}
        try: cert = json.load(open(CERT))
        except FileNotFoundError: pass
        for ax in axes: cert[str(ax)] = {"laurent": {k: [list(map(int, v[0])), list(map(int, v[1]))] for k, v in exs[ax].items()}}
        json.dump(cert, open(CERT, "w"))
    if "--quick" in args:
        exs = {ax: {k: tuple(v) for k, v in json.load(open(CERT))[str(ax)]["laurent"].items()} for ax in axes}
    for ax in axes:
        poly, res = analyze(ax, exs[ax])
        k1, n1, d1 = res["Gz"]; k2, n2, d2 = res["z0*Gz*Gvv"]
        print(f"[ok] 3. axis {ax}: G(z0) = G_v = G_v' = 0 and G_vv' = 0 identically, G_vv = G_v'v'; "
              f"G_z = (1-x)^{k1} * (positive on [-1,1]) [deg {d1}, {n1} intervals]; "
              f"z0 G_z G_vv = (1-x)^{k2} * (positive) [deg {d2}, {n2} intervals]")
        for t in (0.3, 1.5, math.pi):
            assert abs(c_exact(poly, t)-c_numeric(ax, t)) < 1e-8, (ax, t)
        cs = [c_exact(poly, t) for t in np.linspace(1e-3, math.pi, 400)]
        print(f"[ok] 4. axis {ax}: c(t) = G_vv/(2 z0 G_z) matches the float null-vector perturbation formula at "
              f"t = 0.3, 1.5, pi; c ranges over [{min(cs):.5f}, {max(cs):.5f}] on (0, pi], c(pi) = {c_exact(poly, math.pi):.6f}")
    w84, e84 = cross_check_84(poly)
    print(f"[ok] 5. cross-check of #84: det h = 2^46 P(t) to relative error {w84:.1e} at 8 random k; "
          f"the smallest root of #84's P off the axis reproduces c(t) to {e84:.1e} (s = 1e-3)")
    print("All checks passed.")

if __name__ == "__main__":
    main()
