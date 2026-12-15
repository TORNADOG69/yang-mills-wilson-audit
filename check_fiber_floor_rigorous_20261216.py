"""Rigorous version of the grid step in check_fiber_floor_left_inverse_20261216.py (#151).
The plain checker takes the largest eigenvalue from LAPACK in double precision with a 1e-9 margin. This one never
calls an eigensolver or SVD. For every matrix whose norm enters the floor it gives an upper bound that is rigorous
under IEEE double rounding, using only these standard facts (Higham, Accuracy and Stability, 2nd ed.):
  * |fl(AB) - AB| <= gamma |A||B| entrywise for (real or complex) matrix products, gamma_n = n u/(1 - n u), u = 2^-53,
    complex inner products with 2 sqrt2 gamma_{n+2} (Sec. 3.6, doubled for safety);
  * sums of nonnegative numbers have relative error <= gamma_n;
  * scaling by a power of 2 is exact.
Norm bound (repeated squaring): for a PSD matrix P with a computed approximation M_0, ||P - M_0||_F <= E_0, put
M_{j+1} = fl(M_j M_j). Then ||P^{2^{j+1}} - M_{j+1}||_F <= E_{j+1} := E_j (2 ||M_j||_F + E_j) + gamma ||M_j||_F^2, and
lambda_max(P) <= (||M_J||_F + E_J)^{1/2^J}. J = 12 loses at most a factor 45^{1/8192} = 1.0005 even with no spectral gap.
The grid values of B~(k) come from small dot products and a 32 x 32 radix-2 FFT. Higham's Thm 24.2 bounds the FFT
error by about 4e-13 Sum_t |B_t| per entry if the library's twiddle factors are accurate to 10 u (the one library
assumption); we add 1e-10 ||Sum_t |B_t| ||_F instead, 250 times that.
Run: python3 check_fiber_floor_rigorous_20261216.py [n]   (n = 32 is the certificate, about 5 minutes)."""
import sys, os, math, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_floor_left_inverse_20261216 as FL
U = 2.0**-53
def gam(n): return n*U/(1 - n*U)
def gc(n): return 2*math.sqrt(2)*gam(n + 2)          # complex inner products of length n (Higham 3.6, doubled)
def frob_up(M):                                     # upper bound on ||M||_F (batched over leading axes)
    s = np.sum((M*M.conj()).real if np.iscomplexobj(M) else M*M, axis=(-2, -1))
    return np.sqrt(s*(1 + gam(M.shape[-1]*M.shape[-2] + 2)))*(1 + 2*U)
def gram_norm_bound(A, E0, J=12):
    """A: batch of computed n x n matrices approximating PSD P with ||P - A||_F <= E0 (batched).
    Returns upper bound on ||P||_2 (rigorous given IEEE double)."""
    n = A.shape[-1]; g = gc(n)
    M = A.copy(); E = np.array(E0, float); Lg = np.zeros(E.shape)    # P_j = 2^Lg * (true scaled), M approximates it
    for j in range(J):
        F = frob_up(M); e = np.ceil(np.log2(np.maximum(F, 1e-300)))
        sc = 2.0**(-e); M = M*sc[..., None, None]; E = E*sc; F = F*sc; Lg = Lg + e
        # now ||M||_F <= 1 approx; square
        Mn = M @ M
        E = E*(2*F + E) + g*F*F
        E = E*(1 + 4*U); M = Mn; Lg = 2*Lg
    F = frob_up(M)
    logl = (Lg*math.log(2) + np.log(F + E))/2.0**J
    return np.exp(logl)*(1 + 1e-12)
N = 45; NR = 96
def rig_opnorm_real(M):
    A = M @ M.T; return math.sqrt(float(gram_norm_bound(A[None], np.array([gam(M.shape[1]+2)*float(frob_up(M))**2]))[0]))
def certify(n, T=2.99435):
    t0 = time.time()
    Bt, r_float, a2_float, rad = FL.left_inverse()
    # r
    Q = {}; Ab = {}
    for t, v in Bt.items():
        for si, s in enumerate(FL.OFF.astype(int)):
            u = tuple(int(x) for x in np.array(t) - s)
            Q[u] = Q.get(u, 0) + v @ FL.DC[si]; Ab[u] = Ab.get(u, 0) + np.abs(v) @ np.abs(FL.DC[si])
    Q[(0,0,0,0)] = Q[(0,0,0,0)] - np.eye(N)
    Qs = sum(np.abs(Q[u]) + gam(400)*Ab[u]*(1 + gam(200)) for u in Q)*(1 + gam(4*len(Q)))
    r = rig_opnorm_real(Qs)
    a2 = [rig_opnorm_real(sum(t[i]**2*np.abs(v) for t, v in Bt.items())*(1 + gam(2*len(Bt)))) for i in range(4)]
    S = sum(np.abs(v) for v in Bt.values()); delta = 1e-10*float(frob_up(S))
    print(f"r {r:.6f} (float {r_float:.6f}); a2 {[round(x,4) for x in a2]}; delta {delta:.2e}; {time.time()-t0:.0f}s", flush=True)
    # grid
    C = np.zeros((2*rad+1,)*4 + (N, NR))
    for t, v in Bt.items(): C[tuple(x + rad for x in t)] = v
    g = np.arange(n)*2*np.pi/n; ph = np.exp(1j*np.outer(g, np.arange(-rad, rad+1)))
    best = T; nref = 0; bmax_float = 0.0
    for j0 in range(n//2 + 1):
        C0 = np.tensordot(ph[j0], C, axes=(0, 0))
        for j1 in range(n):
            C1 = np.tensordot(ph[j1], C0, axes=(0, 0))
            P = np.zeros((n, n, N, NR), complex)
            for i2 in range(2*rad+1):
                for i3 in range(2*rad+1): P[(i2-rad) % n, (i3-rad) % n] = C1[i2, i3]
            Bk = (np.fft.ifftn(P, axes=(0, 1))*n*n).reshape(n*n, N, NR)
            A = Bk @ Bk.conj().transpose(0, 2, 1); E0 = gc(NR)*frob_up(Bk)**2
            lb = np.sqrt(gram_norm_bound(A, E0, J=5))
            sel = np.nonzero(lb > T)[0]
            if len(sel):
                nref += len(sel)
                best = max(best, float(np.sqrt(gram_norm_bound(A[sel], E0[sel], J=12)).max()))
        if j0 % 4 == 0: print(f"  slice {j0}/{n//2}: best {best:.6f}, refined {nref}, {time.time()-t0:.0f}s", flush=True)
    b = (best + delta + (2*math.pi/n)**2/8*sum(a2))*(1 + 1e-12)
    lam0 = ((1 - r)/b)**2*(1 - 1e-12)
    print(f"n {n}: grid bound {best:.6f}, b {b:.6f}, lam0 {lam0:.6f}, {time.time()-t0:.0f}s")
    return lam0
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 32
    lam0 = certify(n)
    ok = lam0 >= 0.1047 if n >= 32 else lam0 > 2/121
    print(("PASS" if ok else "FAIL") + f" rigorous floor H >= {lam0:.6f}" + (" >= 0.1047 (the value #151 and #152 use)" if n >= 32 else ""))
    sys.exit(0 if ok else 1)
