"""Checker for Small-Field-Region-Transported-Floor-2026-12-12.md.

Checks, using NumPy (and SciPy for Bessel functions):
  1. PR #27's floor (1), its line estimate (4) and the commutator bound,
     independently of Astra's checker, in d = 2 and 3.
  2. The local (Dirichlet) floor of Theorem 1 with a strongly curved region.
  3. eps_p = 2 sqrt(E_p (2 - E_p)) <= 2 sqrt(2 E_p) on SU(2).
  4. z(b) = 2 e^{-b} I_1(b)/b and the optimized tail q(beta, delta).
  5. The counting constants M_H and 144 by brute force.
  6. The thresholds quoted in Section 5.
  Optional (--mc, a few minutes): Monte Carlo sanity check of PR #36's bound
  on a 3^4 SU(2) Wilson lattice. No gap or continuum claim is tested.
"""
import sys
from itertools import product
import numpy as np
from scipy.special import iv, ive
from scipy.integrate import quad
from scipy.optimize import brentq


rng = np.random.default_rng(20261212)
mc_rng = np.random.default_rng(7)
E3 = np.eye(3)


def rot(t, ax):
    ax = ax/np.linalg.norm(ax)
    k = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]])
    return E3+np.sin(t)*k+(1-np.cos(t))*k@k


def rrot(t):
    return rot(rng.uniform(-t, t), rng.normal(size=3))


class Lat:
    def __init__(s, d, n, scale, gauge=True):
        s.d, s.n = d, n
        s.sites = list(product(range(n), repeat=d))
        s.idx = {x: i for i, x in enumerate(s.sites)}
        s.U = {}
        g = {x: rrot(3.) if gauge else E3 for x in s.sites}
        for x in s.sites:
            for mu in range(d):
                y = s.step(x, mu)
                s.U[x, mu] = g[x]@rrot(scale)@g[y].T

    def step(s, x, mu, sgn=1):
        y = list(x); y[mu] = (y[mu]+sgn) % s.n
        return tuple(y)

    def walk(s, x, runs):
        t = E3
        for mu, ln in runs:
            for _ in range(ln):
                t = t@s.U[x, mu]; x = s.step(x, mu)
        return x, t

    def blk(s, i):
        return slice(3*i, 3*i+3)

    def D(s, mu):
        m = len(s.sites)*3
        a = -np.eye(m)
        for x in s.sites:
            a[s.blk(s.idx[x]), s.blk(s.idx[s.step(x, mu)])] += s.U[x, mu]
        return a

    def eps(s):
        w = 0
        for x in s.sites:
            for mu in range(s.d):
                for nu in range(mu+1, s.d):
                    p = s.walk(x, [(mu, 1), (nu, 1)])[1]
                    q = s.walk(x, [(nu, 1), (mu, 1)])[1]
                    w = max(w, np.linalg.norm(p-q, 2))
        return w

    def Q(s, H, mu):
        m = s.n//H
        cs = list(product(range(m), repeat=s.d))
        out = np.zeros((3*len(cs), 3*len(s.sites)))
        for b, y in enumerate(cs):
            corner = tuple(H*v for v in y)
            for r in product(range(H), repeat=s.d):
                for j in range(H):
                    runs = [(nu, r[nu]) for nu in range(s.d)]+[(mu, j)]
                    p, t = s.walk(corner, runs)
                    out[3*b:3*b+3, s.blk(s.idx[p])] += t/H**(s.d/2+1)
        return out

    def P(s, H, eta):
        """Orthogonal projection onto fields covariantly constant on eta-segments."""
        m = len(s.sites)*3
        out = np.zeros((m, m))
        for x in s.sites:
            base = list(x); base[eta] -= x[eta] % H
            off = x[eta] % H
            # transport from x down to base, then up to each segment site
            _, tdown = s.walk(tuple(base), [(eta, off)])  # base->x
            for t in range(H):
                y = list(base); y[eta] += t; y = tuple(y)
                _, tup = s.walk(tuple(base), [(eta, t)])   # base->y
                out[s.blk(s.idx[x]), s.blk(s.idx[y])] += tdown.T@tup/H
        return out


def floor(d, H, eps, alpha=1.):
    c = 4*np.sin(np.pi/(2*H))**2
    s = min(1., (H*H+2)/(3*H*H)+4/(c*H*H))
    lam = min(c, alpha*s)
    J = sum(j*j for j in range(d)); A = (d-1)*(d+2)
    K = np.sqrt(J*(H-1)**2+lam/s*A*A*(H-1)**4)
    return max(np.sqrt(lam)-K*eps, 0)**2-(d-1)*eps


def full_check(d, n, H, scale, alpha=1.):
    L = Lat(d, n, scale)
    eps = L.eps()
    Ds = [L.D(mu) for mu in range(d)]
    m = Ds[0].shape[0]
    Z = np.zeros((m, m))
    curl = []
    for mu in range(d):
        for nu in range(mu+1, d):
            row = [Z]*d; row[nu] = Ds[mu]; row[mu] = -Ds[nu]
            curl.append(np.hstack(row))
    curl = np.vstack(curl)
    div = np.hstack([D.T for D in Ds])
    F = curl.T@curl+div.T@div
    for mu in range(d):
        q = L.Q(H, mu)
        sl = slice(mu*m, (mu+1)*m)
        F[sl, sl] += alpha*q.T@q
        assert np.linalg.norm(q, 2) <= 1+1e-10
    lo = np.linalg.eigvalsh(F)[0]
    fl = floor(d, H, eps, alpha)
    assert fl <= lo+1e-10, (fl, lo)
    # commutator bound [D_nu, P_eta] <= (H-1) eps
    worst = 0
    for nu in range(d):
        for eta in range(d):
            if nu != eta:
                P = L.P(H, eta)
                assert np.allclose(P, P.T) and np.allclose(P@P, P)
                cm = np.linalg.norm(Ds[nu]@P-P@Ds[nu], 2)
                worst = max(worst, cm/max(eps, 1e-300))
                assert cm <= (H-1)*eps+1e-10
    return eps, lo, fl, worst


def line_check(H, M, scale, trials=40):
    c = 4*np.sin(np.pi/(2*H))**2
    s = min(1., (H*H+2)/(3*H*H)+4/(c*H*H))
    n = H*M
    worst = np.inf
    for _ in range(trials):
        U = [rrot(scale) for _ in range(n)]
        D = -np.eye(3*n)
        for x in range(n):
            D[3*x:3*x+3, 3*((x+1) % n):3*((x+1) % n)+3] += U[x]
        R = np.zeros((3*M, 3*n))
        for b in range(M):
            for i in range(H):
                for j in range(H):
                    t = E3; x = b*H
                    for _ in range(i+j):
                        t = t@U[x % n]; x += 1
                    R[3*b:3*b+3, 3*(x % n):3*(x % n)+3] += t/H**1.5
        G = D.T@D+(c/s)*R.T@R-c*np.eye(3*n)
        worst = min(worst, np.linalg.eigvalsh(G)[0])
    assert worst >= -1e-10, worst
    return worst




def Qdig(L, H, mu, Lb):
    """Composed Q^{[k]} via digit paths, H = Lb**k."""
    k = round(np.log(H)/np.log(Lb)); assert Lb**k == H
    m = L.n//H
    cs = list(product(range(m), repeat=L.d))
    out = np.zeros((3*len(cs), 3*len(L.sites)))
    for b, y in enumerate(cs):
        corner = tuple(H*v for v in y)
        for r in product(range(H), repeat=L.d):
            for j in range(H):
                runs = []
                for i in reversed(range(k)):
                    dig = lambda t: (t//Lb**i) % Lb*Lb**i
                    runs += [(nu, dig(r[nu])) for nu in range(L.d)] + [(mu, dig(j))]
                p, t = L.walk(corner, runs)
                out[3*b:3*b+3, L.blk(L.idx[p])] += t/H**(L.d/2+1)
    return out

def make(d, n, H, good, bad):
    L = Lat(d, n, good)
    # big random rotations on links in a bad corner region (first blocks)
    # big random rotations on links strictly inside the bad region (2^d blocks
    # at the origin), away from its boundary layer
    inside = lambda x: all(1 <= v <= 2*H-2 for v in x)
    for x in L.sites:
        for mu in range(d):
            if inside(x) and inside(L.step(x, mu)):
                L.U[x, mu] = L.U[x, mu] @ rrot(bad)
    return L

def eps_region(L, verts):
    w = 0
    vs = set(verts)
    for x in L.sites:
        for mu in range(L.d):
            for nu in range(mu+1, L.d):
                pts = [x, L.step(x, mu), L.step(x, nu), L.step(L.step(x, mu), nu)]
                if any(p in vs for p in pts):
                    p1 = L.walk(x, [(mu, 1), (nu, 1)])[1]
                    q1 = L.walk(x, [(nu, 1), (mu, 1)])[1]
                    w = max(w, np.linalg.norm(p1-q1, 2))
    return w

def run(d, n, H, Lb, good, bad, alpha=1.):
    L = make(d, n, H, good, bad)
    m = n//H
    blocks = list(product(range(m), repeat=d))
    def dist(b):  # l_inf block distance to bad region {0,1}^d
        cd = lambda v, r: min((v-r) % m, (r-v) % m)
        return min(max(cd(v, r[i]) for i, v in enumerate(b))
                   for r in product((0, 1), repeat=d))
    lam = [b for b in blocks if dist(b) >= 2]
    lamplus = [b for b in blocks if dist(b) >= 1]
    sites_in = lambda bl: [x for x in L.sites if tuple(v//H for v in x) in set(bl)]
    S = sites_in(lam); Splus = sites_in(lamplus)
    eloc = eps_region(L, Splus); eglob = L.eps()
    Ds = [L.D(mu) for mu in range(d)]
    msz = Ds[0].shape[0]; Z = np.zeros((msz, msz))
    curl = []
    for mu in range(d):
        for nu in range(mu+1, d):
            row = [Z]*d; row[nu] = Ds[mu]; row[mu] = -Ds[nu]
            curl.append(np.hstack(row))
    curl = np.vstack(curl); div = np.hstack([D.T for D in Ds])
    F = curl.T@curl + div.T@div
    for mu in range(d):
        q = Qdig(L, H, mu, Lb)
        sl = slice(mu*msz, (mu+1)*msz); F[sl, sl] += alpha*q.T@q
    idx = []
    for mu in range(d):
        for x in S:
            i = L.idx[x]; idx += [mu*msz+3*i+c for c in range(3)]
    Fl = F[np.ix_(idx, idx)]
    lo = np.linalg.eigvalsh(Fl)[0]; loglob = np.linalg.eigvalsh(F)[0] if F.shape[0] < 5000 else float('nan')
    fl = floor(d, H, eloc, alpha); flg = floor(d, H, eglob, alpha)
    assert fl <= lo + 1e-10, (fl, lo)
    print(f"d={d} N={n} H={H} (L={Lb}) global eps={eglob:.3f} local eps={eloc:.4f} "
          f"|Lambda|={len(S)} sites | local floor={lo:.4f} >= bound {fl:.4f} | global bound {flg:.3f}, global floor {loglob:.4f}")


n, d = 3, 4

def qm(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return np.array([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0-a2*b3+a3*b2,
                     a0*b2+a2*b0-a3*b1+a1*b3, a0*b3+a3*b0-a1*b2+a2*b1])
def qc(a): return a*np.array([1, -1, -1, -1])
def sh(x, mu, s=1):
    y = list(x); y[mu] = (y[mu]+s) % n; return tuple(y)
sites = list(product(range(n), repeat=d))

def plaq(U, x, mu, nu):
    return qm(qm(U[x, mu], U[sh(x, mu), nu]), qm(qc(U[sh(x, nu), mu]), qc(U[x, nu])))

def staple(U, x, mu):
    A = np.zeros(4)
    for nu in range(d):
        if nu == mu: continue
        A += qm(U[sh(x, mu), nu], qm(qc(U[sh(x, nu), mu]), qc(U[x, nu])))
        y = sh(x, nu, -1)
        A += qm(qc(U[sh(y, mu), nu]), qm(qc(U[y, mu]), U[y, nu]))
    return A

def kp(alpha):
    while True:
        r1, r2, r3, r4 = 1-rng.random(4)
        dl = -(np.log(r1)+np.cos(2*np.pi*r2)**2*np.log(r3))/alpha
        if r4**2 <= 1-dl/2: return 1-dl

def sweep(U, beta):
    for x in sites:
        for mu in range(d):
            A = staple(U, x, mu); k = np.linalg.norm(A); V = A/k
            x0 = kp(beta*k)
            v = rng.normal(size=3); v *= np.sqrt(max(1-x0*x0, 0))/np.linalg.norm(v)
            U[x, mu] = qm(np.r_[x0, v], qc(V))

def z_(b): return 2*np.exp(-b)*iv(1, b)/b if b > 0 else 1.0


def mc36():
    for beta in (1.0, 2.5):
        U = {(x, mu): np.array([1., 0, 0, 0]) for x in sites for mu in range(d)}
        for _ in range(100): sweep(U, beta)
        s1, s2 = beta/2, 0.9*beta
        acc1 = []; acc2 = []; accpair = []
        for it in range(600):
            sweep(U, beta)
            Es = {}
            for x in sites:
                for mu in range(d):
                    for nu in range(mu+1, d):
                        Es[x, mu, nu] = 1-plaq(U, x, mu, nu)[0]
            e = np.array(list(Es.values()))
            acc1.append(np.mean(np.exp(s1*e))); acc2.append(np.mean(np.exp(s2*e)))
            # pair sharing link (x,0): plaquettes (x,0,1) and (x,0,2)
            accpair.append(np.mean([np.exp(s1*(Es[x, 0, 1]+Es[x, 0, 2])) for x in sites]))
        for s, acc, k in ((s1, acc1, 1), (s2, acc2, 1), (s1, accpair, 2)):
            a = np.array(acc); m = a.mean(); se = a.std()/np.sqrt(len(a)/5)
            bound = (z_(beta-s)/z_(beta))**k
            print(f"beta={beta} s={s:.2f} |X|={k}: MC {m:.4f} +- {se:.4f}  bound {bound:.4f}  "
                  f"{'OK' if m <= bound+3*se else 'VIOLATED'}")
    

def check_identity():
    for _ in range(2000):
        q = rng.normal(size=4); q /= np.linalg.norm(q)
        a0, v = q[0], q[1:]
        U = a0*np.eye(2) + 1j*sum(c*s for c, s in zip(v, SIG))
        Ead = adjoint(U)
        eps = np.linalg.norm(Ead-np.eye(3), 2)
        E = 1-np.real(np.trace(U))/2
        assert abs(eps-2*np.sqrt(E*(2-E))) < 1e-9
        assert eps <= 2*np.sqrt(2*E)+1e-12
    print("eps_p = 2 sqrt(E(2-E)) <= 2 sqrt(2E): ok on 2000 random SU(2)")


SIG = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]])]


def adjoint(U):
    return np.array([[np.real(np.trace(SIG[a]@U@SIG[b]@U.conj().T))/2 for b in range(3)]
                     for a in range(3)])


def z(b):
    return 2*ive(1, b)/b if b > 1e-8 else 1.0


def logq_bound(x):
    return 1.5+1.5*np.log(2*x/3)-x


def check_tail():
    for b in (0.5, 2., 10., 40.):
        num = quad(lambda t: np.exp(-b*(1-np.cos(t)))*np.sin(t)**2, 0, np.pi)[0]*2/np.pi
        assert abs(num-z(b)) < 1e-10*max(1, z(b))
        for s in np.linspace(0, b*0.99, 20):
            assert z(b-s)/z(b) <= (1-s/b)**-1.5*(1+1e-12)
    for beta in (10., 100., 1e4):
        for delta in (0.05, 0.5):
            x = beta*delta
            if x < 1.5:
                continue
            st = beta-1.5/delta
            exact = -st*delta+np.log(z(beta-st)/z(beta))
            assert exact <= logq_bound(x)+1e-9
    print("z(b), z ratio <= (1-s/b)^(-3/2), optimized tail bound: ok")


def check_counting(H=2, d=4):
    # M_H: plaquettes with a vertex in a cube of side 3H sites
    cube = set(product(range(3*H), repeat=d))
    cnt = 0
    for x in product(range(-1, 3*H), repeat=d):
        for mu in range(d):
            for nu in range(mu+1, d):
                pts = [x, tuple(v+(i == mu) for i, v in enumerate(x)),
                       tuple(v+(i == nu) for i, v in enumerate(x)),
                       tuple(v+(i in (mu, nu)) for i, v in enumerate(x))]
                cnt += any(p in cube for p in pts)
    MH = 6*(3*H+1)**2*(3*H)**2
    assert cnt <= MH, (cnt, MH)
    # multiplicity: blocks b whose neighbourhood N(b) holds a vertex of p
    m, worst = 8, 0
    for x in product(range(H), repeat=d):
        for mu in range(d):
            for nu in range(mu+1, d):
                pts = [x, tuple(v+(i == mu) for i, v in enumerate(x)),
                       tuple(v+(i == nu) for i, v in enumerate(x)),
                       tuple(v+(i in (mu, nu)) for i, v in enumerate(x))]
                pb = {tuple((v//H) % m for v in p) for p in pts}
                bs = {b for b in product(range(m), repeat=d)
                      if any(all(min((b[i]-c[i]) % m, (c[i]-b[i]) % m) <= 1 for i in range(d))
                             for c in pb)}
                worst = max(worst, len(bs))
    assert worst <= 144, worst
    print(f"counting: plaquettes meeting N(b) = {cnt} <= M_H = {MH}; max blocks per plaquette = {worst} <= 144")
    return MH


def check_thresholds():
    H = 2
    MH = 6*(3*H+1)**2*(3*H)**2
    f = floor(4, 2, 0.02)
    assert abs(f-0.3398) < 1e-3
    d0 = 0.02**2/8
    x1 = brentq(lambda x: np.log(MH)+logq_bound(x)-np.log(1e-2), 2, 1e4)
    x2 = brentq(lambda x: np.log(144*np.e*MH)+logq_bound(x)+144*np.log(2*np.e*80), 2, 1e5)
    assert 3.8e5 < x1/d0 < 3.9e5 and 1.79e7 < x2/d0 < 1.81e7
    print(f"d=4 H=2 eps0=0.02: floor {f:.4f}; block bad <= 1% for beta >= {x1/d0:.3g}; "
          f"bad clusters subcritical for beta >= {x2/d0:.3g}")


def main():
    for H in (2, 3, 4, 5, 8):
        for M in (1, 2, 3):
            for scale in (0.1, 1.0, 3.14):
                line_check(H, M, scale, trials=6)
    print("#27 line estimate (4): ok for H = 2,3,4,5,8 with random holonomy")
    for d, n, H in [(2, 4, 2), (3, 4, 2), (2, 6, 3)]:
        for scale in (0.003, 0.06, 0.3):
            eps, lo, fl, _ = full_check(d, n, H, scale)
            print(f"#27 floor (1): d={d} N={n} H={H} eps={eps:.4f} floor={lo:.4f} >= bound {fl:.4f}")
    for args in [(2, 16, 2, 2), (2, 24, 4, 2), (3, 10, 2, 2)]:
        run(*args, good=0.01, bad=3.0)
    check_identity()
    check_tail()
    check_counting()
    check_thresholds()
    if "--mc" in sys.argv:
        mc36()
    print("All checks passed.")


if __name__ == "__main__":
    main()
