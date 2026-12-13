#!/usr/bin/env python3
"""Checker for Fiber-Pivot-Weight-Bound-2026-12-13.md (NumPy + SciPy, about 1 min).

Proves (with explicit constants) the hypothesis (H_J) that #96 assumed: the Haar integral over the
fiber links of a set B of bad blocks of the product of the pivot weights touching B is at most
K^{3|B|}, uniformly in everything outside B.

  1. structure on 6^4 (flat): Sigma_e = 2P + sum_k (I_k C_k + C_k J_k) exactly; crossing links C_k are
     in one edge only; internal links I, J are in exactly two edges of the same direction; every link
     of edge (Y,m) is an m-link; non-tree internal counts 7, 6, 4, 0
  2. the invariance identity: averaging the weight over the pivot, the crossing links and one side's
     internal links gives exactly 1, for any value of the other side (Monte Carlo, both sides)
  3. singular values of X -> I X + X J are 2|cos((alpha -+ gamma)/2)|; the degeneracy probability
     p(delta) <= (16/pi) arcsin(delta) (exact Haar measure of the set, on a grid of gamma)
  4. the universal law (sum of two independent uniform unit quaternions): radial density
     sqrt(1 - r^2/4)/(pi^3 r) (Monte Carlo histogram) and ||f||_2^2 = 2/pi^4
  5. Bessel envelope: 2 t^{1/2} |J_1(t)| <= K = 1.7933 (Nicholson at t = 1; numeric sup 1.650)
  6. closed forms: I_s (bound on the integral of h^s) dominates the true integral; Phi(eps) closed form
     equals quadrature
  7. the chain constants K_m for m = 0, 1, 2 (s = 1.8, s' = 2.25, with the geometric tail bound)
  8. evidence: Monte Carlo of the 7-weight product of one bad block (finite, far below K^3)
  9. #96's closing with (H_J) now proved: a(beta) > log 10 per bad block from the same beta
"""
import itertools, sys, os, time
import numpy as np
from scipy import special as sps, integrate as si
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_pivot_analyticity_20261213 as G
import check_fiber_decoupling_20261213 as DC
qmul, qconj = G.qmul, G.qconj

PASS = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); PASS.append(bool(ok))

def qm(a, b):
    """batched quaternion product, arrays (...,4)"""
    a0, a1, a2, a3 = np.moveaxis(a, -1, 0); b0, b1, b2, b3 = np.moveaxis(b, -1, 0)
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2,
                     a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0], -1)

def haar(rng, *shape):
    q = rng.normal(size=shape+(4,)); return q/np.linalg.norm(q, axis=-1, keepdims=True)

def weight(ap):
    """sum over the roots with x > 0 of x^3/(4 sqrt D), a' = V0^{-1} a in the V0 frame, batched"""
    D = 4 - np.sum(ap[..., 1:]**2, -1); w = np.zeros(D.shape); ok = D > 0; sD = np.sqrt(np.where(ok, D, 1))
    for sg in (1, -1):
        x = ap[..., 0] + sg*sD; w += np.where(ok & (x > 0), np.maximum(x, 0)**3/(4*sD), 0)
    return w

# ---- constants of the proof ----
FU2 = 2/np.pi**4                       # ||f_U||_2^2, also sup density of any sum containing two universal laws
KB = 2*np.sqrt(1.0*(sps.j1(1.0)**2 + sps.y1(1.0)**2))   # Bessel envelope via Nicholson's theorem
SIG = 16.0                             # |Sigma| <= 16
A_MAX = 14.0                           # |a| <= 14

def I_s(s):
    """proved upper bound on int_{|a| <= 14} h(a)^s da: h <= 2048/sqrt(D), a0-range 28, |v| < 2"""
    return 2048**s*28*4*np.pi*8*2**(-s)*0.5*sps.beta(1.5, 1-s/2)

def Phi(eps, K=KB):
    """int_0^inf g(2r) g(2 eps r)^2 r^3 dr, g(t) = min(1, K t^{-3/2}), 0 < eps <= 1"""
    r1 = K**(2/3)/2; r2 = r1/eps
    return r1**4/4 + K*2**-1.5*0.4*(r2**2.5 - r1**2.5) + K**3*2**-4.5*eps**-3*2*r2**-0.5

def Phi_lead(K=KB):
    """Phi(eps) <= r1^4/4 + C eps^{-5/2} for all eps <= 1"""
    r1 = K**(2/3)/2
    return r1**4/4, K*2**-1.5*0.4*r1**2.5 + K**3*2**-3.5*r1**-0.5

PREF_F = (np.pi**2/2*SIG**4)/(8*np.pi**2)   # dir density <= (pi^2/2) R^4 sup f ; sup f <= Phi/(8 pi^2)

def p_deg(d):
    return min(1.0, 16/np.pi*np.arcsin(min(d, 1.0)))

def E_Phi(sp_, m, J=60):
    """E[Phi(eps_*)^{s'}], eps_* = second largest c_min over the 7 offsets; dyadic sum + geometric tail"""
    if m == 2: return Phi(1.0)**sp_
    mult = 8 if m == 0 else 1
    tot = 0.0
    for j in range(J):
        d = 2.0**-j; tot += Phi(d/2)**sp_*min(1.0, mult*p_deg(d)**6)
    # tail j >= J: Phi(d/2) <= c0 + C (d/2)^{-5/2} <= 2 C (d/2)^{-5/2}; p <= 8 d
    c0, C = Phi_lead(); assert c0 <= C*(2.0**-(J+1))**-2.5
    expo = 6 - 2.5*sp_; assert expo > 0
    t0 = (2*C)**sp_*2**(2.5*sp_)*mult*8**6*2.0**(-J*expo)
    return tot + t0/(1 - 2**-expo)

def chain_K(s=1.8):
    sp_ = s/(s-1); ws = (FU2*I_s(s))**(1/s); w1 = FU2*I_s(1.0); out = {}
    for m in (0, 1, 2):
        Fn = PREF_F*E_Phi(sp_, m)**(1/sp_)
        out[m] = dict(ws=ws, w1=w1, F=Fn, K=max(w1*ws*Fn, ws*Fn))
    return out, sp_

def main():
    t0 = time.time(); rng = np.random.default_rng(17)
    lat = G.Lat(6, 0.0)
    # 1. structure
    from collections import defaultdict
    inE = defaultdict(set); err = 0; mlinks = True; priv_ok = True; ntree = {}
    for e in lat.pivot:
        for pa in lat.paths[e]:
            for l, _ in pa:
                if l not in lat.tree and l != lat.pivot[e]: inE[l].add(e)
    U = lat.U0.copy()
    for l in lat.fiber: U[l] = haar(rng)
    for e in lat.pivot:
        Y, m = e; a, _ = lat.pivot_split(e, U); s = 0; nt = 0
        for l, _ in (x for pa in lat.paths[e] for x in pa):
            mlinks &= (l in lat.tree) or (l % 4 == m)
        for rp in itertools.product((0, 1), repeat=4):
            if rp[m]: continue
            x = tuple(Y[i]+rp[i] for i in range(4))
            I, C, J = lat.lid(x, m), lat.lid(lat.add(x, m), m), lat.lid(lat.add(x, m, 2), m)
            if C == lat.pivot[e]:
                priv_ok &= I in lat.tree and J in lat.tree; continue
            priv_ok &= inE[C] == {e} and (I in lat.tree) == (J in lat.tree)
            if I not in lat.tree:
                nt += 1
                priv_ok &= len(inE[I]) == 2 and len(inE[J]) == 2 and all(f[1] == m for f in inE[I] | inE[J])
            s = s + qmul(U[I], U[C]) + qmul(U[C], U[J])
        err = max(err, np.abs(a - s).max()); ntree[m] = nt
    report(err < 1e-12 and mlinks and priv_ok and ntree == {0: 7, 1: 6, 2: 4, 3: 0},
           f"1 structure on 6^4: |Sigma - 2P - sum(I C + C J)| = {err:.1e}; crossing links private; internal links in "
           f"two edges of one direction; every non-tree link of edge (Y,m) is an m-link; non-tree internal counts {ntree}")
    # 2. invariance identity
    n = 400_000; msgs = []; ok2 = True
    for side in ("J", "I"):
        for trial in range(3):
            Ifix = haar(rng, 7)                       # the side held fixed, arbitrary (far from flat)
            C = haar(rng, n, 7); R = haar(rng, n, 7); P = haar(rng, n)
            q = qm(Ifix[None], C) + qm(C, R) if side == "J" else qm(R, C) + qm(C, Ifix[None])
            V0 = haar(rng); Sig = 2*P + q.sum(1)     # pivot uniform: Sigma's direction density = weight of a
            a = q.sum(1); ap = qm(qconj(V0)[None], a); w = weight(ap)
            mu, se = w.mean(), w.std()/np.sqrt(n); ok2 &= abs(mu-1) < 5*se + 0.03; msgs.append(f"{mu:.3f}")
    report(ok2, f"2 averaging the weight over pivot, crossing links and one side gives 1 for any fixed other side: "
                f"means {', '.join(msgs)} (heavy tails, 4e5 samples each)")
    # 3. singular values and degeneracy probability
    worst = 0
    for _ in range(200):
        I, J = haar(rng), haar(rng)
        Lm = np.array([qmul(I, e_) + qmul(e_, J) for e_ in np.eye(4)]).T
        sv = np.sort(np.linalg.svd(Lm, compute_uv=False)); al, ga = np.arccos(np.clip(I[0], -1, 1)), np.arccos(np.clip(J[0], -1, 1))
        pred = np.sort([2*abs(np.cos((al-ga)/2))]*2 + [2*abs(np.cos((al+ga)/2))]*2)
        worst = max(worst, np.abs(sv - pred).max())
    al = np.linspace(0, np.pi, 400001); dens = 2/np.pi*np.sin(al)**2; pmax = 0
    for ga in np.linspace(0, np.pi, 61):
        cmin = np.minimum(np.abs(np.cos((al-ga)/2)), np.abs(np.cos((al+ga)/2)))
        for d in (1e-3, 1e-2, 0.05, 0.1, 0.3):
            pr = np.trapezoid(dens*(cmin < d), al); pmax = max(pmax, pr/p_deg(d))
    report(worst < 1e-12 and pmax <= 1.0, f"3 singular values of X -> I X + X J are 2|cos((alpha -+ gamma)/2)| (err {worst:.1e}); "
           f"Haar P(c_min < delta) / ((16/pi) arcsin delta) <= {pmax:.3f} over gamma and delta")
    # 4. universal law
    U1, U2 = haar(rng, 2_000_000), haar(rng, 2_000_000); r = np.linalg.norm(U1+U2, axis=1)
    edges = np.linspace(0, 2, 21); emp = np.histogram(r, bins=edges)[0]/len(r)
    radial = lambda x: 2*np.pi**2*x**3*np.sqrt(max(0.0, 1-x*x/4))/(np.pi**3*x) if x > 0 else 0.0
    exact = np.array([si.quad(radial, edges[i], edges[i+1])[0] for i in range(20)])
    dev = np.abs(emp-exact).max()
    norm2 = si.quad(lambda x: (np.sqrt(1-x*x/4)/(np.pi**3*x))**2*2*np.pi**2*x**3, 0, 2)[0]
    report(dev < 2e-3 and abs(exact.sum()-1) < 1e-9 and abs(norm2 - FU2) < 1e-12,
           f"4 universal law: radial density matches sqrt(1-r^2/4)/(pi^3 r) (bin probabilities, max dev {dev:.1e}); "
           f"||f_U||_2^2 = {norm2:.6f} = 2/pi^4")
    # 5. Bessel envelope
    tt = np.linspace(1e-9, 5000, 5_000_001); ksup = np.max(2*np.sqrt(tt)*np.abs(sps.j1(tt)))
    report(ksup <= KB and KB < 1.8, f"5 2 t^(1/2) |J_1(t)| <= K = {KB:.4f} (Nicholson at t = 1, |J_1(t)| <= t/2 below); numeric sup {ksup:.4f}")
    # 6. closed forms
    def h_true(s):
        f = lambda v, a0: 4*np.pi*v*v*weight(np.array([a0, v, 0, 0]))**s if a0*a0+v*v <= A_MAX**2 else 0.0
        return si.dblquad(f, -A_MAX, A_MAX, 0, 2, epsabs=1e-3, epsrel=1e-6)[0]
    errP = max(abs(Phi(e_) - si.quad(lambda r: min(1, KB*(2*r)**-1.5)*min(1, KB*(2*e_*r)**-1.5)**2*r**3, 0, np.inf, limit=500)[0])/Phi(e_)
               for e_ in (1.0, 0.2, 0.01))
    ht1, ht18 = h_true(1.0), h_true(1.8)
    report(errP < 1e-6 and ht1 <= I_s(1.0) and ht18 <= I_s(1.8),
           f"6 Phi closed form = quadrature (rel {errP:.1e}); true int h = {ht1:.3e} <= I_1 = {I_s(1.0):.3e}; "
           f"true int h^1.8 = {ht18:.3e} <= I_1.8 = {I_s(1.8):.3e}")
    # 7. chain constants
    ck, sp_ = chain_K(1.8); Kmax = max(v["K"] for v in ck.values())
    report(np.isfinite(Kmax), f"7 chain constants (s = 1.8, s' = {sp_:.2f}): " +
           "; ".join(f"m={m}: ||w||_s <= {v['ws']:.2e}, ||F_end||_s' <= {v['F']:.2e}, K_m <= {v['K']:.2e}" for m, v in ck.items()) +
           f"; so int prod w <= K^(3|B|), K = {Kmax:.2e} (log K = {np.log(Kmax):.1f})")
    # 8. evidence: one bad block, corridor at flat
    Y = (0, 0, 0, 0); edges = []
    for e in lat.pivot:
        Ye, m = e; Y2 = tuple(c % 6 for c in lat.add(Ye, m, 2))
        if Ye == Y or (Y2 == Y and m < 3): edges.append(e)
    site_of = {idx: site for site, idx in lat.sid.items()}
    owner = lambda l: tuple((c//2)*2 for c in site_of[l//4])
    Bl = [l for l in lat.fiber if owner(l) == Y]
    vals = []
    for _ in range(3000):
        U = lat.U0.copy()
        for l in Bl: U[l] = haar(rng)
        pr = 1.0
        for e in edges:
            a, _ = lat.pivot_split(e, U); pr *= weight(qmul(qconj(lat.Vt[e]), a)[None])[0]
        vals.append(pr)
    vals = np.array(vals)
    report(len(edges) == 7 and len(Bl) == 45 and vals.mean() < Kmax**3,
           f"8 evidence: one bad block on 6^4 (45 links, 7 edges), Haar mean of the 7-weight product = {vals.mean():.3g} "
           f"({int(np.sum(vals > 0))} of 3000 samples nonzero, so the mean is noisy); proved bound K^3 = {Kmax**3:.1e}")
    # 9. closing of #96 with (H_J) proved: cJ_eff = K^{3/7}
    kmax, LAM = 176.0, DC.LAM; res = {}
    for name, nEv in (("proved", kmax/LAM), ("checked", 4.244)):
        for lb in np.arange(10, 120, 0.25):
            best = max((DC.a_block(10.0**lb, 10.0**lr, nEv, kmax, cJ=Kmax**(3/7)), lr) for lr in np.arange(0, lb/2, 0.05))
            if best[0] > np.log(10): res[name] = (lb, best[1]); break
    report("proved" in res and "checked" in res,
           f"9 #96 closing with (H_J) proved (c_J -> K^(3/7) = {Kmax**(3/7):.2e}): a > log 10 per bad block from log10 beta = "
           f"{res['proved'][0]:.2f} (proved constants), {res['checked'][0]:.2f} (checked corridor norm)")
    print(f"{sum(PASS)}/{len(PASS)} checks passed, {time.time()-t0:.0f} s")
    return all(PASS)

if __name__ == "__main__":
    sys.exit(0 if main() else 1)
