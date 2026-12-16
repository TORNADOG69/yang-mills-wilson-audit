#!/usr/bin/env python3
"""Checker for Fiber-Weighted-Floor-2026-12-16.md: rigorous certificate of #148's shifted symbol floor.

#148 needs lambda_min Herm(H^(k - i gamma e_mu)) >= lambda_s for all k and mu at gamma = 0.1 (it CHECKED 0.09 by
sampling). Herm of the shifted symbol is D_c(k)* D_c(k) - E(k)* E(k), with D_c, E the 96-plaquette curl symbol with
coefficients D_s cosh(gamma s_mu), D_s sinh(gamma s_mu) (#151). With a range-4 real left inverse B of D_c,
B D_c = I + R, rho = ||Sum|R_u|||, q = ||Sum|E_s||| rho, b = sup||B(k)||, p = sup||E(k) B(k)||:
    lambda >= s^2 (1 - p^2) - 2 p q s - q^2,  s = (1 - rho)/b      (Lemma WF).
b and p are bounded by a 32^4 grid plus the second-moment interpolation term, every norm rigorous under IEEE double
(no eigensolver or SVD: repeated squaring with Higham error bounds, as in check_fiber_floor_rigorous_20261216.py).
Lines:
  1. per direction: rigorous rho, q, interpolation moments; grid sup bounds b, p; certified floor >= 0.069.
  2. sampled true minimum >= certified floor (consistency, float).
  3. #150's route with the certified floor: flat and twisted (#152 Lemma S, R/sqrt2) thresholds.
Run: python3 check_fiber_weighted_floor_20261216.py   (4 processes, about 10.5 minutes on 4 cores)
"""
import sys, os, math, time, itertools
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ.setdefault(_v, "1")  # one thread per worker
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_floor_left_inverse_20261216 as FL

FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)

# ---- rigorous norm bounds (copied from #151's check_fiber_floor_rigorous_20261216.py, which is on #151's branch) ----
U = 2.0**-53
def gam(n): return n*U/(1 - n*U)
def gc(n): return 2*math.sqrt(2)*gam(n + 2)          # complex inner products of length n (Higham 3.6, doubled)
def frob_up(M):                                     # upper bound on ||M||_F (batched over leading axes)
    s = np.sum((M*M.conj()).real if np.iscomplexobj(M) else M*M, axis=(-2, -1))
    return np.sqrt(s*(1 + gam(M.shape[-1]*M.shape[-2] + 2)))*(1 + 2*U)
def gnb(A, E0, J=12):
    """A: batch of computed square matrices approximating P with ||P - A||_F <= E0. Returns an upper bound on the
    spectral radius of P (= ||P|| for PSD P), via rho(P) <= ||P^(2^J)||_F^(1/2^J) with tracked squaring error."""
    n = A.shape[-1]; g = gc(n)
    M = A.copy(); E = np.array(E0, float); Lg = np.zeros(E.shape)
    for j in range(J):
        F = frob_up(M); e = np.ceil(np.log2(np.maximum(F, 1e-300)))
        sc = 2.0**(-e); M = M*sc[..., None, None]; E = E*sc; F = F*sc; Lg = Lg + e
        Mn = M @ M
        E = E*(2*F + E) + g*F*F
        E = E*(1 + 4*U); M = Mn; Lg = 2*Lg
    F = frob_up(M)
    return np.exp((Lg*math.log(2) + np.log(F + E))/2.0**J)*(1 + 1e-12)
def ropn(M):                                        # rigorous upper bound on ||M||_2 for a real matrix
    A = M @ M.T; return math.sqrt(float(gnb(A[None], np.array([gam(M.shape[1]+2)*float(frob_up(M))**2]))[0]))
N, NR = 45, 96
OFF = FL.OFF; OI = OFF.astype(int)
GS, LSC = 0.1, 0.069                      # rate and the certified floor
TB, TP = 2.9952, 0.5584                   # grid thresholds for sup||B(k)|| and sup||E(k)B(k)|| (same for every mu)
NGRID = 32

def coefs(g, mu):
    w = OFF[:, mu]
    return FL.DC*np.cosh(g*w)[:, None, None], FL.DC*np.sinh(g*w)[:, None, None]
def Dsym(C, K): return np.einsum('ks,spj->kpj', np.exp(-1j*K@OFF.T), C)
def left_inv(Cc, n=12, rad=4):
    """Real range-4 approximate left inverse of D_c (Fourier coefficients of the pseudo-inverse, truncated).
    Any real coefficients would do: the certificate only uses the computed remainder R."""
    gr = np.arange(n)*2*np.pi/n; tl = list(range(-rad, rad+1)); sel = [v % n for v in tl]
    out = np.zeros((n, len(tl), len(tl), len(tl), N, NR), complex)
    K3 = np.array(list(itertools.product(gr, repeat=3)))
    for a, k0 in enumerate(gr):
        K = np.column_stack([np.full(len(K3), k0), K3]); Dk = Dsym(Cc, K)
        B = np.linalg.solve(Dk.conj().transpose(0, 2, 1)@Dk, Dk.conj().transpose(0, 2, 1)).reshape(n, n, n, N, NR)
        out[a] = np.fft.fftn(B, axes=(0, 1, 2))[np.ix_(sel, sel, sel)]
    out = np.fft.fft(out, axis=0)[sel]/n**4
    return {t: out[tuple(x + rad for x in t)].real.copy() for t in itertools.product(tl, repeat=4)}, rad

def setup_rig(g, mu):
    Cc, Ce = coefs(g, mu); Bt, rad = left_inv(Cc)
    Q = {}; Ab = {}; G = {}; Ga = {}
    for t, v in Bt.items():
        for si, s in enumerate(OI):
            u = tuple(int(x) for x in np.array(t) - s)
            Q[u] = Q.get(u, 0) + v@Cc[si]; Ab[u] = Ab.get(u, 0) + np.abs(v)@np.abs(Cc[si])
            G[u] = G.get(u, 0) + Ce[si]@v; Ga[u] = Ga.get(u, 0) + np.abs(Ce[si])@np.abs(v)
    Q[(0,0,0,0)] = Q[(0,0,0,0)] - np.eye(N)
    # gamma_410: products of inner length 96 plus the 4u relative error of the computed cosh / sinh factors
    Qs = sum(np.abs(Q[u]) + gam(410)*Ab[u]*(1 + gam(200)) for u in Q)*(1 + gam(4*len(Q)))
    rho = ropn(Qs)
    Es = sum(np.abs(c) for c in Ce)*(1 + gam(30)); Eabs = ropn(Es); q = Eabs*rho*(1 + 1e-12)
    mom = lambda D, pw, extra=None: sum(ropn(sum(abs(t[i])**pw*(np.abs(v) + (0 if extra is None else gam(410)*extra[t]))
                                                for t, v in D.items())*(1 + gam(4*len(D)))) for i in range(4))
    aB, m1B = mom(Bt, 2), mom(Bt, 1); aG, m1G = mom(G, 2, Ga), mom(G, 1, Ga)
    dB = 1e-10*float(frob_up(sum(np.abs(v) for v in Bt.values())))   # FFT error allowance (as in #151)
    dE = 1e-13*float(frob_up(Es))                                    # phase and summation error of E(k)
    return Ce, Bt, rad, dict(rho=rho, q=q, aB=aB, aG=aG, m1B=m1B, m1G=m1G, dB=dB, dE=dE)

def grid_rig(Ce, Bt, rad, n, dB, dE, Tb, Tp):
    """Rigorous upper bounds for max over the n^4 grid of ||B(k)|| and ||E(k)B(k)||.
    ||B||^2 = lambda_max(B B*); ||E B||^2 = spectral radius of (E*E)(B B*) (similar to a PSD matrix), bounded by
    ||P^(2^J)||_F^(1/2^J) with tracked error. Cheap J first; points above the threshold are redone with large J."""
    C = np.zeros((2*rad+1,)*4 + (N, NR))
    for t, v in Bt.items(): C[tuple(x + rad for x in t)] = v
    gr = np.arange(n)*2*np.pi/n; ph = np.exp(1j*np.outer(gr, np.arange(-rad, rad+1)))
    K23 = np.array(list(itertools.product(gr, repeat=2)))
    bb, pb, nb, npp = Tb, Tp, 0, 0
    for j0 in range(n//2 + 1):              # real coefficients: ||X(-k)|| = ||X(k)||, half the grid suffices
        C0 = np.tensordot(ph[j0], C, axes=(0, 0))
        for j1 in range(n):
            C1 = np.tensordot(ph[j1], C0, axes=(0, 0))
            P = np.zeros((n, n, N, NR), complex)
            for i2 in range(2*rad+1):
                for i3 in range(2*rad+1): P[(i2-rad) % n, (i3-rad) % n] = C1[i2, i3]
            Bk = (np.fft.ifftn(P, axes=(0, 1))*n*n).reshape(n*n, N, NR)
            K = np.column_stack([np.full(n*n, gr[j0]), np.full(n*n, gr[j1]), K23]); Ek = Dsym(Ce, K)
            A = Bk@Bk.conj().transpose(0, 2, 1); FB = frob_up(Bk); EA = (2*FB + dB)*dB + gc(NR)*FB**2
            Wm = Ek.conj().transpose(0, 2, 1)@Ek; FE = frob_up(Ek); EW = (2*FE + dE)*dE + gc(NR)*FE**2
            FA, FW = frob_up(A), frob_up(Wm); M = Wm@A; EM = EW*(FA + EA) + FW*EA + gc(N)*FW*FA
            lb = np.sqrt(gnb(A, EA, J=5)); sel = np.nonzero(lb > Tb)[0]
            if len(sel): nb += len(sel); bb = max(bb, float(np.sqrt(gnb(A[sel], EA[sel], J=12)).max()))
            lp = np.sqrt(gnb(M, EM, J=6)); sel = np.nonzero(lp > Tp)[0]
            if len(sel): npp += len(sel); pb = max(pb, float(np.sqrt(gnb(M[sel], EM[sel], J=14)).max()))
    return bb, pb, nb, npp

def floor_from(b, p, rho, q):
    s = (1 - rho)/b
    return s*s*(1 - p*p) - 2*p*q*s - q*q

def certify_mu(mu, g=GS, n=NGRID):
    t0 = time.time()
    Ce, Bt, rad, c = setup_rig(g, mu)
    bb, pb, nb, npp = grid_rig(Ce, Bt, rad, n, c['dB'], c['dE'], TB, TP)
    d = (2*math.pi/n)**2/8; eps = 16e-15          # grid points are float values of 2 pi j/n, off by < 4e-15 each
    b = (bb + c['dB'] + d*c['aB'] + eps*c['m1B'])*(1 + 1e-12)
    p = (pb + d*c['aG'] + eps*c['m1G'])*(1 + 1e-12)
    lam = floor_from(b, p, c['rho'], c['q'])*(1 - 1e-12)
    return mu, dict(c, b=b, p=p, grid_b=bb, grid_p=pb, refined=(nb, npp), lam=lam, t=time.time() - t0)

def check_certificate():
    with Pool(4) as pool: res = dict(pool.map(certify_mu, range(4)))
    for mu in range(4):
        r = res[mu]
        print(f"     mu {mu}: rho {r['rho']:.6f}, q {r['q']:.6f}, a_B {r['aB']:.3f}, a_G {r['aG']:.3f}; grid sup ||B|| <= {r['grid_b']:.5f}, "
              f"||EB|| <= {r['grid_p']:.5f} (refined {r['refined'][0]}, {r['refined'][1]}); b {r['b']:.5f}, p {r['p']:.5f}; "
              f"floor >= {r['lam']:.5f} ({r['t']:.0f}s)")
    lm = min(r['lam'] for r in res.values())
    report(lm >= LSC, f"Lemma WF certificate (rigorous rounding, 32^4 grid): shifted symbol floor at gamma {GS} >= {lm:.5f} >= {LSC} for every mu")
    return res

def check_samples(res, ns=20000):
    rng = np.random.default_rng(1); worst = []
    for mu in range(4):
        Cc, Ce = coefs(GS, mu); K = rng.random((ns, 4))*2*np.pi
        Dc, E = Dsym(Cc, K), Dsym(Ce, K)
        H = Dc.conj().transpose(0, 2, 1)@Dc - E.conj().transpose(0, 2, 1)@E
        worst.append(float(np.linalg.eigvalsh(H)[:, 0].min()))
    report(all(w >= res[mu]['lam'] for mu, w in enumerate(worst)),
           "sampled true minima (float, 20000 random k each) " + ", ".join(f"{w:.4f}" for w in worst) +
           f" sit above the certified floors (#148 checked 0.0909)")

def check_route():
    import check_fiber_symbol_decay_20261216 as S, check_fiber_strip_split_20261216 as SS
    import check_fiber_ng_bookkeeping_20261216 as NB, check_fiber_twisted_floor_20261216 as TW
    m123 = 0.0177; K123 = 1/(2/121 - 94.5*(math.cosh(m123) - 1)); DF = SS.DF
    bp = SS.lref_123(m123, K123, DF)
    def route(ls, R):
        best = None
        for r in (0.03, 0.05, 0.1):
            c = S.Consts("C", GS, 1/ls, 8, GS/2, GS, 1/ls, 34.15 + TW.lref_R(GS, 1/ls, DF - r, R) - bp, cs=True)
            res = NB.route_full(c, 2*c.d0 + 1, r)
            if best is None or res['logb'] < best[0]['logb']: best = (res, r)
        return best
    old, _ = route(S.LS, 0.0345); fl, rf = route(LSC, 0.0345); tw, rt = route(LSC, 0.0345/math.sqrt(2))
    report(fl['nu'] <= 1e-7 and tw['nu'] <= 1e-7 and abs(old['logb'] - 40.54) < 0.01,
           f"one step with the certified floor {LSC}: flat 10^{fl['logb']:.2f} (rho {rf}, A_NG {fl['ANG']:.1f}, d* {fl['dstar']}), "
           f"twisted 10^{tw['logb']:.2f} (polydisc R/sqrt2); #150's checked route at floor 0.09 reproduced at 10^{old['logb']:.2f}")

if __name__ == "__main__":
    t0 = time.time()
    res = check_certificate(); check_samples(res); check_route()
    print(f"\nALL PASS ({time.time()-t0:.0f}s)" if not FAIL else f"\n{len(FAIL)} FAIL")
    sys.exit(1 if FAIL else 0)
