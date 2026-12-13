#!/usr/bin/env python3
"""Checker for Fixed-Order-Winding-2026-12-13.md (fixed-order persistence of the sharp strip rate).

  python3 check_fixed_order_winding_20261213.py          # all checks, about 3 minutes on 4 cores
  python3 check_fixed_order_winding_20261213.py --nmax 15 # longer sunset series

Checks
  1. momentum-space one-loop curvature on the coarse 3^4 torus equals #75's exact value
  2. the manifestly symmetric alias formula for det h (from #84's derivation) matches the kernel at complex k;
     det h is invariant under the 384 hyperoctahedral maps of k (randomized exact test mod p)
  3. leading coefficient of #84's P(t) is -8 prod_i (1 - sin^2(p_i/2)/2), in [-8, -1]
  4. Lemma A: |det h(k)| >= 2^46 (7/8)^14 ((3 - cosh y)/2)^3 for real p, Im k0 = y (random + near-boundary samples)
  5. a genuine two-loop graph (sunset, charges +2,-2,0) on the real kernel: twist curvature alternates in sign
     and decays at rate log(3+2 sqrt 2) times a power of n; derivative formulas checked by finite differences
  6. a two-point insertion I gives a first-order curvature growing like n times the free one: the rate shift
Needs numpy, scipy, mpmath; imports kernel from #78's checker.
"""
import sys, math, itertools, random
import numpy as np
from fractions import Fraction
from check_flat_harmonic_parity_20261213 import kernel

RHO = 3+2*math.sqrt(2); LOGRHO = math.log(RHO)
K = kernel(); RS = sorted(K); Ra = np.array(RS); Kst = np.array([K[R] for R in RS])

def H(k):
    return np.einsum('r,rab->ab', np.exp(-1j*(Ra@np.asarray(k))), Kst)

def symbols(k):
    ph = np.exp(-1j*(k@Ra.T))
    return (np.einsum('nr,rab->nab', ph, Kst),
            np.einsum('nr,rab->nab', ph*(-1j*Ra[:, 0]), Kst),
            np.einsum('nr,rab->nab', ph*(-(Ra[:, 0]**2)), Kst))

def grid(n, shift=0.0):
    ks = 2*np.pi*np.arange(n)/n
    k = np.array(list(itertools.product(ks, repeat=4)))
    k[:, 0] += shift
    return k

# ---------- 1
def check1():
    exact75 = Fraction(-163476895464581247869910535657, 12868734285624906066606228000)
    k = grid(3); h, h1, h2 = symbols(k); G = np.linalg.inv(h); A = G@h1
    C = 4*(np.einsum('nii->', G@h2)-np.einsum('nij,nji->', A, A)).real
    assert abs(C-float(exact75)) < 1e-9, C
    print(f"[ok] 1. one-loop curvature C(3) = 4 sum_k d0^2 log det h = {C:.12f} = #75 exact {float(exact75):.12f}")

# ---------- 2
def detmod(M, p):
    M = [row[:] for row in M]; n = len(M); d = 1
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] % p), None)
        if piv is None: return 0
        if piv != c: M[c], M[piv] = M[piv], M[c]; d = -d
        d = d*M[c][c] % p; inv = pow(M[c][c], p-2, p)
        for r in range(c+1, n):
            f = M[r][c]*inv % p
            if f:
                M[r] = [(a-f*b) % p for a, b in zip(M[r], M[c])]
    return d % p

def check2():
    p = 2**61-1; rnd = random.Random(5)
    K4 = {R: [[int(round(4*x)) for x in row] for row in K[R]] for R in RS}
    for R in RS: assert np.allclose(4*K[R], K4[R])
    def det4(z):  # det of 4h at z_mu = e^{i k_mu}, h = sum K(R) z^{-R}
        M = [[0]*45 for _ in range(45)]
        for R in RS:
            c = 1
            for mu in range(4): c = c*pow(z[mu], (-R[mu]) % (p-1), p) % p
            for a in range(45):
                ra = K4[R][a]
                for b in range(45):
                    if ra[b]: M[a][b] = (M[a][b]+c*ra[b]) % p
        return detmod(M, p)
    maps = [(perm, sg) for perm in itertools.permutations(range(4)) for sg in itertools.product((1, -1), repeat=4)]
    for trial in range(2):
        z = [rnd.randrange(2, p-1) for _ in range(4)]
        d0 = det4(z)
        for perm, sg in maps:
            w = [pow(z[perm[mu]], sg[mu] % (p-1), p) for mu in range(4)]
            assert det4(w) == d0
    # error probability per trial <= (total degree)/p < 2^10/2^61 after clearing denominators
    import itertools as it
    def symform(k):
        k = np.asarray(k, complex); pD = 1; C = np.zeros(4, complex)
        for sh in it.product((0, 1), repeat=4):
            q = k/2+np.pi*np.array(sh); D = 4*np.sum(np.sin(q/2)**2); pD *= D
            cc = np.cos(q/2)**2; C += 0.25*cc*np.prod(cc)/D
        g2 = 4*np.sin(k/2)**2
        return 8**8*pD**2*sum(g2[m]*np.prod([C[j] for j in range(4) if j != m]) for m in range(4))
    rng = np.random.default_rng(13); worst = 0
    for _ in range(20):
        k = rng.uniform(-np.pi, np.pi, 4)+1j*rng.uniform(-1, 1, 4)
        worst = max(worst, abs(symform(k)/np.linalg.det(H(k))-1))
    assert worst < 1e-11
    print(f"[ok] 2. det h = 8^8 (prod Delta_q)^2 sum_mu 4 sin^2(k_mu/2) prod_(nu != mu) C_nu at 20 complex k "
          f"(rel. err. {worst:.1e}); this form is visibly hyperoctahedral")
    print(f"[ok] 2'. det 4h(k) agrees mod 2^61-1 under all {len(maps)} coordinate permutations and reflections "
          f"at 2 random points (Schwartz-Zippel: per map a false pass has probability < 2^-100)")

# ---------- 3
def P84(t, p):
    sv = np.sin(np.asarray(p)/2); c0 = 0; c = np.zeros(3, complex); pf = 1
    for ch in itertools.product((0, 1), repeat=3):
        x = np.array([np.sin(p[i]/4)**2 if ch[i] == 0 else np.cos(p[i]/4)**2 for i in range(3)])
        a = x.sum(); B = 1-x; w = B.prod(); b = 4*a*(a+1)
        c0 += w*(4*(a+1)-(2*a+3)*t)/(t+b); c = c+w*B*(4*(a+1)-2*t)/(t+b); pf *= (t+b)**2
    return t*pf*np.linalg.det(np.diag(c)+c0/t*np.outer(sv, sv))

def lam(p):
    return -8*np.prod(1-np.sin(np.asarray(p)/2)**2/2)

def check3():
    rng = np.random.default_rng(11); worst = 0
    for _ in range(50):
        p = rng.uniform(-np.pi, np.pi, 3); T = 1e10
        worst = max(worst, abs(P84(T, p).real/T**17/lam(p)-1))
    assert worst < 1e-5
    print(f"[ok] 3. P(t)/t^17 -> -8 prod(1 - sin^2(p_i/2)/2) at 50 random p (rel. dev. {worst:.1e} at t = 1e10)")

# ---------- 4
def LB(y):
    return 2**46*(7/8)**14*((3-math.cosh(y))/2)**3

def check4():
    rng = np.random.default_rng(12); mn = np.inf
    for _ in range(400):
        y = rng.uniform(-LOGRHO, LOGRHO)*rng.choice([1, 0.999])
        k = np.r_[rng.uniform(-np.pi, np.pi)+1j*y, rng.uniform(-np.pi, np.pi, 3)]
        mn = min(mn, abs(np.linalg.det(H(k)))/LB(y))
    assert mn >= 1, mn
    rows = []
    for name, p in (("origin", [0, 0, 0]), ("axis", [1.3, 0, 0]), ("corner", [np.pi]*3), ("generic", [0.7, -1.1, 2.0])):
        r = []
        for eta in (1e-1, 1e-2, 1e-3):
            y = LOGRHO-eta; k = np.r_[np.pi+1j*y, p]
            r.append(abs(np.linalg.det(H(k)))/LB(y))
        assert min(r) >= 1
        rows.append(f"{name} " + "/".join(f"{x:.3g}" for x in r))
    print(f"[ok] 4. Lemma A holds at 400 random strip points (min ratio {mn:.3g}); near the edge, "
          f"ratio at eta = 1e-1/1e-2/1e-3: " + "; ".join(rows))

# ---------- 5
rng5 = np.random.default_rng(7); VEC = [rng5.normal(size=45) for _ in range(3)]

def sunset_lines(n, shifts=(0.0, 0.0)):
    """f_i(k) = v_i^T G(k) v_i and its k0-derivatives on the coarse grid (lines 1, 2 shifted by shifts)."""
    N = n**4; f = np.zeros((3, 3, N))
    for i, v in enumerate(VEC):
        k = grid(n, shifts[i] if i < 2 else 0.0)
        for s in range(0, N, 4096):
            h, h1, h2 = symbols(k[s:s+4096]); G = np.linalg.inv(h); A = G@h1
            for d, M in enumerate((G, -A@G, -G@h2@G+2*A@A@G)):
                f[i, d, s:s+4096] = np.einsum('a,nab,b->n', v, M, v).real
    return f

def sunset(n, shifts=(0.0, 0.0), curv=True):
    """W(alpha) = n^-4 sum_{k1+k2+k3=0} f1(k1+2a/n) f2(k2-2a/n) f3(k3) and its alpha-curvature at the given shift."""
    f = sunset_lines(n, shifts); sh = (n,)*4; N = n**4
    F = lambda a: np.fft.ifftn(a.reshape(sh))*N
    f1 = [F(f[0, d]) for d in range(3)]; f2 = [F(f[1, d]) for d in range(3)]; f3 = F(f[2, 0])
    S = lambda a, b: (a*b*f3).sum().real/n**8
    W = S(f1[0], f2[0])
    D2 = (4/n**2)*(S(f1[2], f2[0])+S(f1[0], f2[2])-2*S(f1[1], f2[1]))
    return W, D2

def check5(nmax):
    a = 0.05; n = 5
    Wp = sunset(n, (2*a/n, -2*a/n))[0]; Wm = sunset(n, (-2*a/n, 2*a/n))[0]; W0, D0 = sunset(n)
    a2 = 0.1
    Wp2 = sunset(n, (2*a2/n, -2*a2/n))[0]; Wm2 = sunset(n, (-2*a2/n, 2*a2/n))[0]
    fd = (4*(Wp+Wm-2*W0)/a**2-(Wp2+Wm2-2*W0)/a2**2)/3
    assert abs(fd/D0-1) < 1e-4, (fd, D0)
    ns = list(range(3, nmax+1)); D = []
    for n in ns:
        D.append(sunset(n)[1])
        assert (-1)**(n+1)*D[-1] > 0, n
    D = np.array(D); m = np.array(ns) >= 7
    A = np.c_[-np.array(ns)[m], np.log(np.array(ns)[m]), np.ones(m.sum())]
    r, k, c = np.linalg.lstsq(A, np.log(np.abs(D[m])), rcond=None)[0]
    assert abs(r-LOGRHO) < 0.02 and 2 < k < 6, (r, k)
    tab = ", ".join(f"{n}:{d*RHO**n:+.3g}" for n, d in zip(ns, D))
    print(f"[ok] 5. sunset twist curvature D(n) (derivatives agree with finite differences to {abs(fd/D0-1):.1e}); "
          f"sign (-1)^(n+1) for n = 3..{nmax}; fit on n >= 7: rate {r:.4f} (log rho = {LOGRHO:.4f}), power n^{k:.2f}")
    print(f"      D(n) rho^n: {tab}")

# ---------- 6
def check6():
    ns = list(range(5, 12)); ratio = []
    for n in ns:
        k = grid(n); C1 = 0; I1 = 0
        for s0 in range(0, len(k), 4096):
            h, h1, h2 = symbols(k[s0:s0+4096]); G = np.linalg.inv(h); A = G@h1
            C1 += 4*(np.einsum('nii->', G@h2)-np.einsum('nij,nji->', A, A)).real
            I1 += 4*np.einsum('nii->', -G@h2@G+2*A@A@G).real
        ratio.append(I1/C1)
    d = np.diff(ratio)
    assert all(-0.45 < x < -0.38 for x in d), d
    z0 = -RHO; sp = []
    for s0 in np.linspace(0, np.pi, 9)[1:]:
        p = np.array([s0, 0, 0])
        Hz = lambda der: sum((z0**(-R[0]) if der == 0 else -R[0]*z0**(-R[0]-1))*np.exp(-1j*np.dot(R[1:], p))*K[R] for R in RS)
        U, S, Vh = np.linalg.svd(Hz(0)); x = Vh[-1].conj(); w = U[:, -1].conj()
        sp.append(((-(w@x)/(w@Hz(1)@x))/z0).real)
    assert min(sp) > 0.3 and max(sp) < 0.62 and min(sp) < -d.mean() < max(sp)
    print(f"[ok] 6. insertion eps*I: first-order/free curvature ratio {ratio[0]:.3f} .. {ratio[-1]:.3f} for n = 5..11, "
          f"steps {d.min():.3f}..{d.max():.3f} (linear in n); axis zero speed d(log|z0|)/d eps in [{min(sp):.3f}, {max(sp):.3f}]")

def main():
    nmax = 11
    if "--nmax" in sys.argv: nmax = int(sys.argv[sys.argv.index("--nmax")+1])
    check1(); check2(); check3(); check4(); check5(nmax); check6()
    print("All checks passed.")

if __name__ == "__main__":
    main()
