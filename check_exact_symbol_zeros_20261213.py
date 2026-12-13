#!/usr/bin/env python3
"""Checker for Exact-Symbol-Zeros-2026-12-13.md (NumPy + SciPy for the kernel build, then exact integer
and Q(sqrt2) arithmetic; under a minute).

Uses build/kernel from check_flat_harmonic_parity_20261213.py (PR #78) to extract the 45 x 45 identity
fiber kernel K(R), then works exactly:
  1. K(R) entries are quarter-integers (exactly, as floats) and K(-R) = K(R)^T
  2. Schur-Cohn root counter agrees with numpy on random integer polynomials (self-test)
  3. on each transverse axis k_t = t e_j, an explicit vector v(w), w = e^{it}, with entries in Q(sqrt2)(w),
     satisfies h(-(3+2sqrt2), w) v(w) = 0 identically in w (polynomial identity, checked at 6 points)
  4. at the 8 corners k_t in {0, pi}^3: det(z h(z)) computed exactly, factored, and its zeros counted
     in |z| < rho and |z| < 1/rho with rho = 5.8285 > 3 + 2 sqrt2
"""
import itertools, sys
from fractions import Fraction as F
from math import gcd
import numpy as np
from check_flat_harmonic_parity_20261213 import kernel


class Q2:
    """a + b sqrt2, a and b rational"""
    __slots__ = ("a", "b")
    def __init__(s, a=0, b=0): s.a, s.b = F(a), F(b)
    def _c(o): return o if isinstance(o, Q2) else Q2(o)
    def __add__(s, o): o = Q2._c(o); return Q2(s.a+o.a, s.b+o.b)
    __radd__ = __add__
    def __neg__(s): return Q2(-s.a, -s.b)
    def __sub__(s, o): return s+(-Q2._c(o))
    def __rsub__(s, o): return Q2._c(o)-s
    def __mul__(s, o): o = Q2._c(o); return Q2(s.a*o.a+2*s.b*o.b, s.a*o.b+s.b*o.a)
    __rmul__ = __mul__
    def inv(s): n = s.a*s.a-2*s.b*s.b; return Q2(s.a/n, -s.b/n)
    def __pow__(s, k):
        if k < 0: return s.inv()**(-k)
        r = Q2(1)
        for _ in range(k): r = r*s
        return r
    def zero(s): return s.a == 0 and s.b == 0


def bareiss(M):
    M = [row[:] for row in M]; n = len(M); prev = 1; sign = 1
    for k in range(n-1):
        if M[k][k] == 0:
            for i in range(k+1, n):
                if M[i][k] != 0: M[k], M[i] = M[i], M[k]; sign = -sign; break
            else: return 0
        for i in range(k+1, n):
            for j in range(k+1, n):
                M[i][j] = (M[i][j]*M[k][k]-M[i][k]*M[k][j])//prev
        prev = M[k][k]
    return sign*M[n-1][n-1]


def interp(xs, ys):
    n = len(xs); d = [F(y) for y in ys]
    for j in range(1, n):
        for i in range(n-1, j-1, -1): d[i] = (d[i]-d[i-1])/(xs[i]-xs[i-j])
    c = [F(0)]*n
    for i in range(n-1, -1, -1):
        new = [F(0)]*n
        for k in range(n-1): new[k+1] += c[k]
        for k in range(n): new[k] -= xs[i]*c[k]
        new[0] += d[i]; c = new
    return c


def strip(p):
    while len(p) > 1 and p[-1] == 0: p = p[:-1]
    return p


def divide(p, d):
    p = [F(x) for x in p]; q = [F(0)]*(len(p)-len(d)+1)
    for i in range(len(q)-1, -1, -1):
        c = p[i+len(d)-1]/d[-1]; q[i] = c
        for j, dj in enumerate(d): p[i+j] -= c*dj
    return q, all(x == 0 for x in p)


def inside(p):
    """zeros of integer polynomial p (low to high) in |z| < 1, by Marden's form of Schur-Cohn.
    Raises if a step is degenerate (then no conclusion is drawn)."""
    p = strip([int(c) for c in p]); neg = 0; P = 1
    while len(p) > 1:
        rev = p[::-1]; a0, an = p[0], p[-1]
        t = [a0*p[i]-an*rev[i] for i in range(len(p))]
        assert t[-1] == 0
        t = t[:-1]                      # formal degree drops by exactly one
        if t[0] == 0: raise ValueError("degenerate Schur-Cohn step")
        P *= 1 if t[0] > 0 else -1
        neg += P < 0
        g = 0
        for c in t: g = gcd(g, c)
        p = [c//g for c in t]           # positive rescaling keeps every sign
    return neg


def count(P, r):
    n = len(P)-1; a, b = r.numerator, r.denominator
    return inside([P[i]*a**i*b**(n-i) for i in range(n+1)])


def main():
    K = kernel(10)
    K4 = {R: np.rint(4*M).astype(np.int64) for R, M in K.items()}
    assert all((K4[R] == 4*K[R]).all() for R in K)
    assert all((K[R] == K[tuple(-x for x in R)].T).all() for R in K)
    print(f"[ok] 1. kernel: {len(K)} offsets, every entry a quarter-integer exactly, K(-R) = K(R)^T")

    rng = np.random.default_rng(5); ok = 0
    for _ in range(300):
        p = [int(x) for x in rng.integers(-20, 21, size=int(rng.integers(3, 40)))]
        if p[0] == 0 or p[-1] == 0: continue
        r = np.roots(p[::-1])
        if np.min(abs(abs(r)-1)) < 1e-4: continue
        try: k = inside(p)
        except ValueError: continue
        assert k == np.sum(abs(r) < 1); ok += 1
    print(f"[ok] 2. Schur-Cohn counter agrees with numpy on {ok} random integer polynomials")

    labels = [(r, m) for r in itertools.product(range(2), repeat=4) for m in range(4)
              if not (r[m] == 0 and sum(r[m+1:]) == 0) and r != tuple(int(i == m) for i in range(4))]
    assert len(labels) == 45
    Kq = {R: [[F(int(x), 4) for x in row] for row in M] for R, M in K4.items()}
    s2, one, z = Q2(0, 1), Q2(1), -Q2(3, 2)
    for j in (1, 2, 3):
        alpha, beta = [Q2(0)]*45, [Q2(0)]*45
        for i, (r, m) in enumerate(labels):
            if r[j] != 1 or m not in (0, j): continue
            if m == 0: alpha[i] = one if r[0] == 1 else s2-1
            else:
                sg = 1 if r[0] == 1 else -1
                alpha[i] = sg*(one-s2); beta[i] = sg*(one-s2)*F(1, 2)
        for w in (F(2), F(3), F(-2), F(1, 2), F(5), F(-3, 7)):
            v = [alpha[i]*(w+1)+beta[i]*(w-1) for i in range(45)]
            out = [Q2(0)]*45
            for R, M in Kq.items():
                coef = (z**(-R[0]))*Q2(w**(1-R[j]))
                for i in range(45):
                    acc = Q2(0)
                    for jj in range(45):
                        if M[i][jj] != 0 and not v[jj].zero(): acc = acc+v[jj]*M[i][jj]
                    if not acc.zero(): out[i] = out[i]+acc*coef
            assert all(o.zero() for o in out), (j, w)
        assert any(not b.zero() for b in beta) and any(not a.zero() for a in alpha)
    print("[ok] 3. on each transverse axis k_t = t e_j: h(-(3+2 sqrt2), e^{it}) v(e^{it}) = 0 for all real t (exact)")

    rho = F(58285, 10000)
    assert rho > 3 and (rho-3)**2 > 8          # rho > 3 + 2 sqrt2
    print("[ok] 4. corners k_t in {0,pi}^3, exact det(z h(z)) (factor list as (cosh, multiplicity)):")
    for signs in itertools.product((1, -1), repeat=3):
        ys = []
        for x in range(91):
            M = np.zeros((45, 45), dtype=object)
            for R, A in K4.items():
                s = 1
                for i in range(3): s *= signs[i]**(R[i+1] % 2)
                M = M+A.astype(object)*(s*x**(1-R[0]))
            ys.append(bareiss([[int(v) for v in row] for row in M]))
        c = interp([F(x) for x in range(91)], ys)
        assert all(v.denominator == 1 for v in c)
        P = strip([int(v) for v in c]); low = 0
        while P[0] == 0: P = P[1:]; low += 1
        facs = []
        for C in range(3, 20, 2):
            m = 0
            while True:
                q, exact = divide(P, [1, 2*C, 1])
                if not exact: break
                P = [int(x) for x in q]; m += 1
            if m: facs.append((C, m))
        n = len(P)-1
        k_out, k_in = count(P, rho), count(P, 1/rho)
        assert facs[0][0] == 3 and k_out == k_in == n//2
        print(f"       {['0','pi'][signs[0]<0]:>2},{['0','pi'][signs[1]<0]:>2},{['0','pi'][signs[2]<0]:>2}: z^{low} x {facs} x cofactor of degree {n}; "
              f"cofactor zeros in |z|<1/rho: {k_in}, in |z|<rho: {k_out}")
    print("       so at every corner the only zeros with 1/rho < |z| < rho are those of z^2 + 6z + 1")
    print("\nall checks passed")


if __name__ == "__main__":
    main()
