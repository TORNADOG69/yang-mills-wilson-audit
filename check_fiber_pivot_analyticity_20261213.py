#!/usr/bin/env python3
"""Checker for Fiber-Pivot-Analyticity-2026-12-13.md (NumPy + SciPy, under a minute).

Uses only build() and the quaternion helpers of check_flat_harmonic_parity_20261213.py (#78) for the
independent Hessian comparison; everything else is rebuilt here from the comb-gauge block spin.
  1. structure: each pivot sits in exactly the r = 0 and r = e_m paths of its own coarse edge, once each,
     and in no other edge's paths
  2. closed-form pivot P = U_t^-1 V0 (x - a')/2 meets the block-spin constraint exactly (real, random)
  3. second derivative of the closed-form fiber action equals #78's fiber Hessian (theta = 0 and 0.7)
  4. Jacobian of P -> V equals 4 sqrt(D) / x^3 (finite differences)
  5. explicit polydisc: eta0, R; random and aligned complex fiber links inside it give d <= 1,
     |D - 4| <= d^2, the constraint holds, pivot deviation <= d + d^2/4
  6. cubic remainder of every plaquette on a complex line <= M t^3 / (1 - t)
  7. second root: flipping one pivot to the other root keeps the block spin and costs 12 at flat;
     every pivot has exactly 3 plaquettes with no other pivot; the GF(2) parity map is injective (L = 4, 6)
"""
import itertools, sys, os, time
import numpy as np
from scipy.optimize import brentq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_flat_harmonic_parity_20261213 as F
qmul = F.qmul
ONE = np.array([1.,0,0,0])
def qconj(a): return a*np.array([1,-1,-1,-1])
def qdet(a): return np.sum(a*a)            # det of the 2x2 representative (bilinear, also for complex)
def qexp(v):
    s2 = np.sum(v*v); s = np.sqrt(complex(s2)) if np.iscomplexobj(v) else np.sqrt(s2)
    if abs(s) < 1e-12: c, sn = 1-s2/2, 1-s2/6
    else: c, sn = np.cos(s), np.sin(s)/s
    out = np.zeros(4, dtype=complex if np.iscomplexobj(v) else float); out[0] = c; out[1:] = sn*v
    return out
SIG = [np.array([[0,1],[1,0]]), np.array([[0,-1j],[1j,0]]), np.array([[1,0],[0,-1]])]
def opn(q): return np.linalg.norm(q[0]*np.eye(2) - 1j*sum(q[k+1]*SIG[k] for k in range(3)), 2)

class Lat:
    def __init__(self, L, theta):
        self.L=L; L_=L
        self.sites = list(itertools.product(range(L), repeat=4))
        self.sid = {s:i for i,s in enumerate(self.sites)}
        self.U0 = np.tile(ONE,(len(self.sites)*4,1))
        T = np.array([np.cos(theta), np.sin(theta),0,0])
        for s in self.sites:
            if s[0]%2==1: self.U0[self.lid(s,0)] = T
        self.tree, self.pivot = set(), {}
        for Y in itertools.product(range(0,L,2), repeat=4):
            for r in itertools.product(range(2), repeat=4):
                x = tuple(Y[i]+r[i] for i in range(4))
                for i in range(4):
                    if r[i]==0 and sum(r[i+1:])==0: self.tree.add(self.lid(x,i))
            for m in range(4): self.pivot[(Y,m)] = self.lid(self.add(Y,m),m)
        self.piv = set(self.pivot.values())
        self.fiber = [l for l in range(len(self.U0)) if l not in self.tree and l not in self.piv]
        self.paths = {}
        for (Y,m),p in self.pivot.items():
            Y2 = self.add(Y,m,2); ps=[]
            for r in itertools.product(range(2), repeat=4):
                x = tuple(Y[i]+r[i] for i in range(4))
                ps.append([(l,1) for l in self.comb(Y,r)] + [(self.lid(x,m),1),(self.lid(self.add(x,m),m),1)] +
                          [(l,-1) for l in reversed(self.comb(Y2,r))])
            self.paths[(Y,m)] = ps
        self.Vt = {}
        for e in self.pivot:
            mm = sum(self.prod(pa,self.U0) for pa in self.paths[e])/16
            self.Vt[e] = mm/np.sqrt(qdet(mm))
        self.plaq = []
        for s in self.sites:
            for m,nu in itertools.combinations(range(4),2):
                self.plaq.append([(self.lid(s,m),1),(self.lid(self.add(s,m),nu),1),(self.lid(self.add(s,nu),m),-1),(self.lid(s,nu),-1)])
    def lid(self,s,m): return 4*self.sid[tuple(c%self.L for c in s)]+m
    def add(self,s,m,k=1): return tuple(c+(k if i==m else 0) for i,c in enumerate(s))
    def comb(self,Y,r):
        out,x=[],Y
        for i in range(4):
            if r[i]: out.append(self.lid(x,i)); x=self.add(x,i)
        return out
    def prod(self,path,U):
        P = np.array([1,0,0,0],dtype=U.dtype)
        for l,sg in path: P = qmul(P, U[l] if sg>0 else qconj(U[l]))
        return P
    def pivot_split(self,e,U):
        """a = sum of paths without the pivot (pivot set to zero there), and check structure"""
        p = self.pivot[e]; a = 0; cnt=[]
        for pa in self.paths[e]:
            k = sum(1 for l,_ in pa if l==p)
            if k==0: a = a + self.prod(pa,U)
            cnt.append(k)
        return a, cnt
    def solve_pivots(self,U,branch=+1):
        U = U.copy(); info={}
        for e,p in self.pivot.items():
            Y,m = e
            Ut = U[self.lid(Y,m)]
            a,_ = self.pivot_split(e,U)
            V0 = self.Vt[e]
            ap = qmul(qconj(V0),a)              # a' = V0^-1 a
            tr2 = ap[0]                          # tr a' / 2
            D = 4 - np.sum(ap[1:]*ap[1:])        # 4 - det(imaginary part of a')
            x = tr2 + branch*np.sqrt(D)
            Q = (x*ONE - ap)/2
            P = qmul(qconj(Ut), qmul(V0, Q))
            U[p] = P; info[e]=(x,D)
        return U, info
    def action(self,U):
        return sum(1 - self.prod(pl,U)[0] for pl in self.plaq)

PASS = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); PASS.append(ok)

def main():
    t0 = time.time(); rng = np.random.default_rng(13)
    lat = Lat(4, 0.7); fset = set(lat.fiber)
    rs = list(itertools.product(range(2), repeat=4))
    # 1. structure
    bad = 0
    for e, p in lat.pivot.items():
        Y, m = e
        cnt = [sum(1 for l,_ in pa if l == p) for pa in lat.paths[e]]
        want = {rs.index((0,0,0,0)), rs.index(tuple(int(i == m) for i in range(4)))}
        if {i for i,k in enumerate(cnt) if k} != want or max(cnt) != 1: bad += 1
        for e2 in lat.pivot:
            if e2 != e and any(l == p for pa in lat.paths[e2] for l,_ in pa): bad += 1
        for i in want:   # both pivot paths equal U_t P exactly
            U = lat.U0.copy(); U[p] = qexp(rng.normal(size=3)); U[lat.lid(Y,m)] = qexp(rng.normal(size=3))
            if np.abs(lat.prod(lat.paths[e][i], U) - qmul(U[lat.lid(Y,m)], U[p])).max() > 1e-12: bad += 1
    report(bad == 0, f"1 structure: pivot only in r=0 and r=e_m paths of its own edge, both = U_t P ({len(lat.pivot)} edges)")
    # 2. closed form meets the constraint
    U = lat.U0.copy()
    for l in lat.fiber: U[l] = qmul(qexp(0.08*rng.normal(size=3)), lat.U0[l])
    U, info = lat.solve_pivots(U); err = 0
    for e, p in lat.pivot.items():
        mm = sum(lat.prod(pa, U) for pa in lat.paths[e])/16
        err = max(err, np.abs(mm/np.sqrt(qdet(mm)) - lat.Vt[e]).max(), abs(qdet(U[p]) - 1))
    U3, _ = lat.solve_pivots(lat.U0.copy())
    err = max(err, np.abs(U3 - lat.U0).max())
    report(err < 1e-12, f"2 closed-form pivot meets V(U) = V0 and |P| = 1, flat pivot reproduced (max err {err:.1e})")
    # 3. Hessian vs #78 build()
    worst = 0
    for th in (0.0, 0.7):
        lt = Lat(4, th); H, fib = F.build(4, th, sparse_out=True); assert fib == lt.fiber
        def S_of(av):
            Uu = lt.U0.copy()
            for k, l in enumerate(lt.fiber): Uu[l] = qmul(qexp(av[3*k:3*k+3]), lt.U0[l])
            Uu, _ = lt.solve_pivots(Uu); return lt.action(Uu)
        S0 = S_of(np.zeros(3*len(lt.fiber)))
        for _ in range(2):
            u = rng.normal(size=3*len(lt.fiber)); h = 1e-3
            s1 = (S_of(h*u) + S_of(-h*u) - 2*S0)/h**2; s2 = (S_of(2*h*u) + S_of(-2*h*u) - 2*S0)/(4*h**2)
            worst = max(worst, abs((4*s1 - s2)/3/(u @ (H @ u)) - 1))
    report(worst < 1e-7, f"3 d^2 S of the closed-form fiber action = #78 fiber Hessian, theta 0 and 0.7 (rel err {worst:.1e})")
    # 4. Jacobian
    def Vof(e, P, Uu):
        Uu = Uu.copy(); Uu[lat.pivot[e]] = P
        mm = sum(lat.prod(pa, Uu) for pa in lat.paths[e])/16; return mm/np.sqrt(qdet(mm))
    worst = 0
    for e in list(lat.pivot)[:16]:
        P = U[lat.pivot[e]]; V = Vof(e, P, U); Jm = np.zeros((3,3)); h = 1e-6
        for k in range(3):
            xi = np.zeros(3); xi[k] = h
            Jm[:,k] = qmul((Vof(e, qmul(qexp(xi), P), U) - Vof(e, qmul(qexp(-xi), P), U))/(2*h), qconj(V))[1:]
        x, D = info[e]; worst = max(worst, abs(np.linalg.det(Jm)/(4*np.sqrt(D)/x**3) - 1))
    report(worst < 1e-7, f"4 Jacobian det dV/dP = 4 sqrt(D)/x^3 (rel err {worst:.1e}); flat value 1/512")
    # 5. explicit polydisc
    fr = set()
    for e, p in lat.pivot.items():
        fr.add(tuple(sorted(sum(1 for l,_ in pa if l in fset) for pa in lat.paths[e] if all(l != p for l,_ in pa))))
    fmax = max(max(f) for f in fr); npath = len(next(iter(fr)))
    eta0 = brentq(lambda t: npath*((1+t)**fmax - 1) - 1, 1e-9, 1); R = np.log1p(eta0)
    print(f"   non-pivot paths per edge {npath}, fiber links per path <= {fmax}: eta0 = {eta0:.5f}, R = {R:.5f}")
    def cconfig(dirs):
        Uc = lat.U0.astype(complex).copy()
        for l in lat.fiber: Uc[l] = qmul(qexp(dirs[l]), lat.U0[l].astype(complex))
        return Uc
    def randc(r):
        v = rng.normal(size=3) + 1j*rng.normal(size=3); return v*r/np.sum(np.abs(v))
    ok = True; wd = 0; wl = 0
    for trial in range(6):
        if trial < 4: dirs = {l: randc(0.999*R) for l in lat.fiber}
        else: dirs = {l: np.array([1j*(1 if trial == 4 else -1), 0, 0])*0.999*R for l in lat.fiber}
        Uc = cconfig(dirs)
        for l in lat.fiber: wl = max(wl, opn(Uc[l] - lat.U0[l]))
        Us, inf = lat.solve_pivots(Uc)
        for e, p in lat.pivot.items():
            a, _ = lat.pivot_split(e, Us); d = opn(a - 14*lat.Vt[e]); wd = max(wd, d)
            x, D = inf[e]
            mm = sum(lat.prod(pa, Us) for pa in lat.paths[e])/16
            ok &= d <= 1 + 1e-12 and abs(D - 4) <= d**2 + 1e-12 and abs(x) > 0
            ok &= np.abs(mm - x*lat.Vt[e]/16).max() < 1e-12 and abs(qdet(Us[p]) - 1) < 1e-12
            ok &= opn(Us[p] - lat.U0[p]) <= d + d*d/4 + 1e-12
    report(ok and wl <= eta0, f"5 complex polydisc |a_l|_1 <= R: link dev {wl:.4f} <= eta0, max d {wd:.4f} <= 1, |D-4| <= d^2, pivot dev <= d + d^2/4")
    # 6. cubic remainder
    comp = set()
    for pl in lat.plaq: comp.add((sum(1 for l,_ in pl if l in fset), sum(1 for l,_ in pl if l in lat.piv)))
    M = max((1+eta0)**k*(2.25)**j - 1 for k, j in comp)
    dirs = {l: randc(R) for l in lat.fiber}; N = 64; vals = []
    for z in np.exp(2j*np.pi*np.arange(N)/N):
        Uz, _ = lat.solve_pivots(cconfig({l: z*dirs[l] for l in lat.fiber}))
        vals.append([1 - lat.prod(pl, Uz)[0] for pl in lat.plaq])
    vals = np.array(vals); c = np.fft.fft(vals, axis=0)/N
    worst = 0
    for t in (0.1, 0.2, 0.4, 0.7):
        worst = max(worst, (np.abs(sum(c[k]*t**k for k in range(3, N//2)))/(M*t**3/(1-t))).max())
    report(np.abs(vals).max() <= M and np.abs(c[:2]).max() < 1e-12 and worst <= 1,
           f"6 per-plaquette sup {np.abs(vals).max():.3g} <= M = {M:.3f}; cubic remainder / (M t^3/(1-t)) <= {worst:.1e}")
    # 7. second root
    U2, _ = lat.solve_pivots(lat.U0.copy(), branch=-1); e0 = list(lat.pivot)[5]; p0 = lat.pivot[e0]
    Uo = lat.U0.copy(); Uo[p0] = U2[p0]
    ok = np.abs(Uo[p0] + lat.U0[p0]).max() < 1e-12 and np.abs(Vof(e0, Uo[p0], Uo) - lat.Vt[e0]).max() < 1e-12 \
         and abs(lat.action(Uo) - 12) < 1e-12
    for L in (4, 6):
        lt = Lat(L, 0.0); pv = sorted(lt.piv); ix = {p: i for i, p in enumerate(pv)}
        single = {p: 0 for p in pv}; rows = []
        for pl in lt.plaq:
            ps = [l for l,_ in pl if l in ix]
            if len(ps) == 1: single[ps[0]] += 1
            if ps:
                r = np.zeros(len(pv), dtype=np.uint8)
                for q in ps: r[ix[q]] ^= 1
                rows.append(r)
        Mx = np.array(rows); rk = 0
        for col in range(Mx.shape[1]):
            pr = next((i for i in range(rk, Mx.shape[0]) if Mx[i, col]), None)
            if pr is None: continue
            Mx[[rk, pr]] = Mx[[pr, rk]]
            for i in range(Mx.shape[0]):
                if i != rk and Mx[i, col]: Mx[i] ^= Mx[rk]
            rk += 1
        ok &= min(single.values()) == 3 and max(single.values()) == 3 and rk == len(pv)
        print(f"   L = {L}: {len(pv)} pivots, single-pivot plaquettes per pivot = 3, GF(2) rank {rk}")
    report(ok, "7 other root = -P0 keeps the block spin, costs 12 per flip at flat; >= 3 odd plaquettes per flipped pivot")
    print(f"\n{sum(PASS)}/{len(PASS)} checks, {time.time()-t0:.1f}s")
    print("All checks passed." if all(PASS) else "SOME CHECKS FAILED"); sys.exit(0 if all(PASS) else 1)

if __name__ == "__main__":
    main()
