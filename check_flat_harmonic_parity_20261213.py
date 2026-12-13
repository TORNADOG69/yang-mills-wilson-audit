#!/usr/bin/env python3
"""Checker for Flat-Harmonic-Curvature-Parity-2026-12-13.md (NumPy + SciPy, about 2.5 minutes).

Independent of the #75 and #77 code: builds the fine lattice from quaternion links, comb gauge,
the normalized comb-path averages of #59/#66 and exact first-order left-tangent formulas, then
  1. real-space dense check on the fine 6^4 torus: d^2/dtheta^2 of (1/2) log det of the fiber Hessian
  2. identity-background fiber Hessian kernel from the fine 10^4 torus (range, color structure, floor)
  3. twisted-symbol harmonic curvature on coarse n^4 tori, n = 3..14 (sign alternates with n)
  4. Fourier coefficients of the log-det symbol along one axis (decay rate, alternating sign)
  5. decay of the fiber covariance G = H^-1 along a coarse axis (same rate)
  6. the exact Poisson identity C(n) = -4 n^6 sum_m m_0^2 ghat(n m), and dominance of the m = +-e_0 term
  7. zeros of det h in z = e^{i k_0} at fixed transverse k: the nearest one is real negative, never closer
     than 3 + 2 sqrt 2, and exactly at -(3 + 2 sqrt 2) on the transverse axes and at the corners {0, pi}^3
"""
import itertools, sys, time
import numpy as np, scipy.sparse as sp, scipy.linalg as sl

def qmul(a, b):
    a0,a1,a2,a3 = a; b0,b1,b2,b3 = b
    return np.array([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2,
                     a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0])
def qinv(a): return a*np.array([1,-1,-1,-1])
def Ad(q):
    # rotation matrix of v -> q v q^-1 on imaginary quaternions
    M = np.zeros((3,3))
    for k in range(3):
        e = np.zeros(4); e[k+1] = 1
        M[:,k] = qmul(qmul(q,e),qinv(q))[1:]
    return M
ONE = np.array([1.,0,0,0])

def build(L, theta, sparse_out=False):
    n = L//2
    sites = list(itertools.product(range(L), repeat=4))
    sid = {s:i for i,s in enumerate(sites)}
    lid = lambda s,m: 4*sid[tuple(c%L for c in s)]+m
    U = np.tile(ONE,(len(sites)*4,1))
    T = np.array([np.cos(theta), np.sin(theta),0,0])
    for s in sites:
        if s[0]%2==1: U[lid(s,0)] = T          # direction-0 crossings
    add = lambda s,m,k=1: tuple(c+(k if i==m else 0) for i,c in enumerate(s))
    # classify links
    tree, pivot = set(), {}
    for Y in itertools.product(range(0,L,2), repeat=4):
        for r in itertools.product(range(2), repeat=4):
            x = tuple(Y[i]+r[i] for i in range(4))
            for i in range(4):
                if r[i]==0 and sum(r[i+1:])==0: tree.add(lid(x,i))
        for m in range(4): pivot[(Y,m)] = lid(add(Y,m),m)
    piv = set(pivot.values())
    fiber = [l for l in range(len(U)) if l not in tree and l not in piv]
    col = {l:3*k for k,l in enumerate(fiber)}
    def comb(Y, r):
        out, x = [], Y
        for i in range(4):
            if r[i]: out.append(lid(x,i)); x = add(x,i)
        return out
    # path as list of (link, sign); compute product and tangent coefficients
    def tangent(path):
        # returns product P and list of (link, 3x3 matrix) with dP P^-1 = sum M a_link
        pref, terms = ONE.copy(), []
        for l,sg in path:
            u = U[l] if sg>0 else qinv(U[l])
            if sg>0: terms.append((l, Ad(pref)))
            else: terms.append((l, -Ad(qmul(pref,u))))
            pref = qmul(pref,u)
        return pref, terms
    # constraint rows for each coarse edge: dV V^-1 = sum W_l a_l
    rows = {}
    for (Y,m),p in pivot.items():
        acc, ms = {}, []
        Pr = []
        for r in itertools.product(range(2), repeat=4):
            x = tuple(Y[i]+r[i] for i in range(4))
            Y2 = add(Y,m,2)
            path = [(l,1) for l in comb(Y,r)] + [(lid(x,m),1),(lid(add(x,m),m),1)] + \
                   [(l,-1) for l in reversed(comb(Y2,r))]
            P, terms = tangent(path)
            Pr.append((P,terms))
        mm = sum(P for P,_ in Pr)/16; nm = np.linalg.norm(mm); V = mm/nm
        for P,terms in Pr:
            # dP = (sum M a) P ; dm += dP/16 ; dV = (dm - V<V,dm>)/|m| ; tangent dV V^-1
            for l,M in terms:
                # map a -> Im( ((M a as quaternion) * P - V<V,(M a)P>) * V^-1 )/|m| /16
                B = np.zeros((3,3))
                for k in range(3):
                    v = np.zeros(4); v[1:] = M[:,k]
                    dP = qmul(v,P); dV = (dP - V*np.dot(V,dP))/nm
                    B[:,k] = qmul(dV,qinv(V))[1:]/16
                acc[l] = acc.get(l,0)+B
        rows[(Y,m)] = acc
    # pivot tangent = -Wp^-1 sum_{l != p} W_l a_l ; build map fiber -> all link tangents
    Pm = sp.lil_matrix((3*len(U), 3*len(fiber)))
    for l in fiber:
        for k in range(3): Pm[3*l+k, col[l]+k] = 1
    for e,acc in rows.items():
        p = pivot[e]; Wi = np.linalg.inv(acc[p])
        for l,W in acc.items():
            if l==p or l in tree: continue
            Mx = -Wi@W
            for a in range(3):
                for b in range(3): Pm[3*p+a, col[l]+b] += Mx[a,b]
    # plaquette differentials
    J = sp.lil_matrix((3*6*len(sites), 3*len(U)))
    row = 0
    for s in sites:
        for m,nu in itertools.combinations(range(4),2):
            path = [(lid(s,m),1),(lid(add(s,m),nu),1),(lid(add(s,nu),m),-1),(lid(s,nu),-1)]
            P, terms = tangent(path)
            assert np.allclose(P, ONE)
            for l,M in terms:
                for a in range(3):
                    for b in range(3): J[row+a, 3*l+b] += M[a,b]
            row += 3
    A = (J.tocsr() @ Pm.tocsr())
    if sparse_out: return (A.T @ A).tocsr(), fiber
    return (A.T @ A).toarray(), len(fiber)



def kernel(L=10):
    n = L//2
    H, fiber = build(L, 0.0, sparse_out=True)
    sites = list(itertools.product(range(L), repeat=4))
    blk = [tuple(c//2 for c in sites[l//4]) for l in fiber]
    loc = {}
    for k, b in enumerate(blk): loc.setdefault(b, []).append(k)
    cols = [3*k+c for k in loc[(0, 0, 0, 0)] for c in range(3)]
    Hc = H[:, cols].toarray()
    K = {}
    for b, ks in loc.items():
        M = Hc[[3*k+c for k in ks for c in range(3)], :]
        if np.abs(M).max() > 1e-12:
            M3 = M.reshape(45, 3, 45, 3)
            assert np.allclose(M3, np.einsum('ab,cd->acbd', M3[:, 0, :, 0], np.eye(3)), atol=1e-12)
            K[tuple(((x+n//2) % n)-n//2 for x in b)] = M3[:, 0, :, 0]
    return K


def main():
    exact75 = -163476895464581247869910535657/12868734285624906066606228000
    hh, vals = 0.02, {}
    for t in (0, hh, -hh, 2*hh, -2*hh):
        Hd, nf = build(6, t)
        vals[t] = np.log(np.diag(np.linalg.cholesky(Hd))).sum()
    d1 = (vals[hh]+vals[-hh]-2*vals[0])/hh**2
    d2 = (vals[2*hh]+vals[-2*hh]-2*vals[0])/(2*hh)**2
    rich = (4*d1-d2)/3
    assert 3*nf == Hd.shape[0] == 10935 and abs(rich-exact75) < 1e-3
    print(f"[ok] 1. real space, fine 6^4, dim {3*nf}: curvature {rich:.6f} (#75 exact {exact75:.6f})")

    K = kernel(10)
    Rs = np.array(list(K.keys()), float); Ms = np.array(list(K.values()))
    assert max(np.abs(Rs).max(axis=1)) == 1

    def hsym(k):
        return np.tensordot(np.exp(-1j*np.tensordot(k, Rs.T, axes=1)), Ms, axes=1)

    def gpp(k):
        ph = np.exp(-1j*np.tensordot(k, Rs.T, axes=1))
        H0 = np.tensordot(ph, Ms, axes=1)
        X = np.linalg.solve(H0, np.tensordot(ph*(-1j*Rs[:, 0]), Ms, axes=1))
        Y = np.linalg.solve(H0, np.tensordot(ph*(-Rs[:, 0]**2), Ms, axes=1))
        return (np.trace(Y, axis1=-2, axis2=-1)-np.einsum('...ij,...ji->...', X, X)).real

    def grid(n):
        return 2*np.pi/n*np.array(list(itertools.product(range(n), repeat=4)))

    ev = np.linalg.eigvalsh(hsym(grid(8)))
    print(f"[ok] 2. kernel: {len(K)} coarse offsets, sup range 1, color diagonal; "
          f"symbol eigenvalues in [{ev[:, 0].min():.4f}, {ev[:, -1].max():.2f}] on the 8^4 grid")

    c = {n: 4*gpp(grid(n)).sum() for n in range(3, 15)}
    assert abs(c[3]-exact75) < 1e-9
    for n in range(3, 15):
        assert np.sign(c[n]) == (-1 if n % 2 else 1)
    rate = np.log(abs(c[13]/13**4)/abs(c[14]/14**4))
    print("[ok] 3. harmonic curvature on coarse n^4 tori (n: total, per coarse site):")
    for n in range(3, 15):
        print(f"       {n:2d}  {c[n]:+.6e}  {c[n]/n**4:+.3e}")
    print(f"       n=3 matches #75 to {abs(c[3]-exact75):.1e}; sign is (-1)^n; per-site log ratio 13->14: {rate:.3f}")

    m0, mt = 48, 12
    k0 = 2*np.pi*np.arange(m0)/m0; kt = 2*np.pi*np.arange(mt)/mt
    acc = np.zeros(m0)
    for a in kt:
        for b in kt:
            kk = np.array([[x, a, b, cc] for x in k0 for cc in kt])
            acc += np.linalg.slogdet(hsym(kk))[1].reshape(m0, mt).mean(1)
    gh = np.fft.fft(acc/mt**2).real/m0
    for l in range(1, 12):
        assert np.sign(gh[l]) == (1 if l % 2 else -1)
    print("[ok] 4. ghat(l,0,0,0), l=1..12: " + " ".join(f"{gh[l]:+.2e}" for l in range(1, 13))
          + f"; log ratio 11->12: {np.log(abs(gh[11]/gh[12])):.3f}")
    n0, nt = 32, 10
    ktr = 2*np.pi/nt*np.array(list(itertools.product(range(nt), repeat=3)))
    Gs = np.array([np.linalg.inv(hsym(np.concatenate([np.full((len(ktr), 1), 2*np.pi*i/n0), ktr], 1))).mean(0)
                   for i in range(n0)])
    nr = np.sqrt((np.abs(np.fft.ifft(Gs, axis=0))**2).sum(axis=(1, 2)))
    rates = [np.log(nr[d]/nr[d+1]) for d in range(14)]
    assert 1.7 < rates[12] < 1.9
    print("[ok] 5. |G(d e_0)|, d=0..13: " + " ".join(f"{x:.1e}" for x in nr[:14])
          + f"; log ratio 12->13: {rates[12]:.3f}")
    N = 28
    kk1 = 2*np.pi*np.arange(N)/N
    kt3 = np.array(list(itertools.product(kk1, repeat=3)))
    F = np.empty((N, N, N, N))
    for i, a in enumerate(kk1):
        F[i] = np.linalg.slogdet(hsym(np.hstack([np.full((len(kt3), 1), a), kt3])))[1].reshape(N, N, N)
    G4 = np.fft.fftn(F).real/N**4
    print("[ok] 6. C(n) vs -4 n^6 sum_m m0^2 ghat(n m) (FFT on 28^4), and lead term -8 n^6 ghat(n e0):")
    for n in range(3, 10):
        M = (N//2-1)//n
        S = -4*n**4*sum((n*m[0])**2*G4[tuple(np.mod(n*np.array(m), N))]
                        for m in itertools.product(range(-M, M+1), repeat=4))
        lead = -8*n**6*G4[n, 0, 0, 0]
        if n <= 6:
            assert abs(S-c[n]) < 1e-5*abs(c[n])
        assert abs(lead/c[n]-1) < 0.01
        print(f"       {n}  C {c[n]:+.6e}  identity {S:+.6e} (rel. diff {abs(S/c[n]-1):.1e})  lead/C {lead/c[n]:.4f}")
    def zroots(kt):
        P = {d: sum(np.exp(-1j*np.dot(kt, R[1:]))*M for R, M in zip(Rs, Ms) if R[0] == d) for d in (-1, 0, 1)}
        Z, I = np.zeros((45, 45)), np.eye(45)   # z h(z) = P[-1] z^2 + P[0] z + P[1]
        w = sl.eigvals(np.block([[Z, I], [-P[1], -P[0]]]), np.block([[I, Z], [Z, P[-1]]]))
        w = w[np.isfinite(w)]
        out = w[np.abs(w) > 1+1e-9]
        return out[np.argmin(np.abs(out))]
    a = np.log(3+2*np.sqrt(2))
    rng = np.random.default_rng(7)
    zs = [zroots(rng.uniform(0, 2*np.pi, 3)) for _ in range(200)]
    zs += [zroots(np.array(kt, float)) for t in (0.0, 0.4, 1.3, 2.5, np.pi)
           for kt in ([t, 0, 0], [0, t, np.pi], [np.pi, np.pi, t], [t, t, 0], [t, 1.1, 0.7])]
    ex = np.array([np.log(abs(z))-a for z in zs]); dev = max(abs(abs(np.angle(z))-np.pi) for z in zs)
    assert dev < 1e-8 and ex.min() > -1e-10
    lines = [zroots(np.array(kt, float)) for t in (0.4, 1.3, 2.5) for kt in ([t, 0, 0], [0, t, 0], [0, 0, t])]
    lines += [zroots(np.array(kt, float)) for kt in itertools.product((0, np.pi), repeat=3)]
    assert max(abs(np.log(abs(z))-a) for z in lines) < 1e-10
    print(f"[ok] 7. nearest zero of det h in z = e^(i k0), {len(zs)} transverse momenta: real negative (|arg| = pi to {dev:.0e}), "
          f"log|z| - log(3+2 sqrt2) >= {ex.min():.0e}; equal to it (to 1e-10) on the transverse axes and the 8 corners")
    print("\nall checks passed")


if __name__ == "__main__":
    main()
