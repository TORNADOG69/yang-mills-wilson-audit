"""Floating-point diagnostics, not certification; Python 3 + NumPy."""
import itertools
import numpy as np

def data(L, z):
    m = np.array(list(itertools.product(range(-(L//2), L-L//2), repeat=4)))
    iz = np.nonzero(np.all(m == 0, axis=1))[0][0]
    x = z + 2*np.pi*m
    g2 = (np.sinc(x/(2*np.pi))/np.sinc(x/(2*np.pi*L)))**2
    weights = np.prod(g2, axis=1)[:, None] * g2
    t = np.sum((2*L*np.sin(x/(2*L)))**2, axis=1)
    keep = np.arange(len(m)) != iz
    R = np.sum(weights[keep]/t[keep, None], axis=0)
    return x/L, t, weights, g2[iz], R, iz

def analytic(L,z):
    p,t,w,g,R,i = data(L,z)
    U = w[i]+t[i]*R
    v, vrow = np.expm1(1j*z), np.expm1(-1j*z)
    H = 1/np.prod(g) - np.sum(v*vrow*R/(w[i]*U))
    Q = t[i]*np.diag(1/U)-np.outer(v/U,vrow/U)/H
    return Q,H

rng = np.random.default_rng(161226)
count = 0
errs = np.zeros(5)
for L in (1,2,4,8,16):
    for trial in range(15):
        k = rng.uniform(-np.pi,np.pi,4)
        p,t,w,g,R,i = data(L,k)
        d = np.expm1(1j*k)
        V = np.linalg.svd(d.conj()[None,:],full_matrices=True)[2].conj().T[:,1:]
        Q,H = analytic(L,k)
        # Independent construction: compress each fine Maxwell inverse to
        # the coarse transverse directions, then invert the 3 x 3 covariance.
        if L <= 8:
            gp = np.exp(1j*p[:,:,None]*np.arange(L)).mean(2)
            B = gp.prod(1)[:,None]*gp/L
            C = np.zeros((3,3),complex)
            for j in range(len(p)):
                df = np.expm1(1j*p[j])
                lam = np.vdot(df,df).real
                Pf = np.eye(4)-np.outer(df,df.conj())/lam
                A = V.conj().T * B[j][None,:]
                C += A @ Pf @ A.conj().T / lam
            errs[0] = max(errs[0],np.max(abs(Q-V@np.linalg.inv(C)@V.conj().T)))
        W = np.vdot(d,d)*np.eye(4)-np.outer(d,d.conj())
        assert np.min(np.linalg.eigvalsh(Q-W)) > -1e-9
        assert np.min(np.linalg.eigvalsh((np.pi/2)**12*W-Q)) > -1e-8
        x = k + 0.012j*rng.uniform(-1,1,4)
        A,h = analytic(L,x)
        errs[1] = max(errs[1],np.max(abs(A@np.expm1(1j*x))))
        x[0] += 2*np.pi
        # Test periodicity across opposite chart seams instead of evaluating
        # the removable filter formula outside its local branch.
        y = k + 0.012j*rng.uniform(-1,1,4)
        y[0] = np.pi+0.006j
        y2 = y.copy(); y2[0] -= 2*np.pi
        errs[2] = max(errs[2],np.max(abs(analytic(L,y)[0]-analytic(L,y2)[0])))
        errs[3] = max(errs[3],abs(np.imag(H)))
        errs[4] = max(errs[4],np.max(abs(analytic(L,np.zeros(4))[0])))
        count += 1
print(count,'momentum/scale tuples; max residuals',errs)
assert max(errs) < 3e-10
