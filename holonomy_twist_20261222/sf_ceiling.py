#!/usr/bin/env python3
"""C2/C3 ceiling: for every configuration U, the frozen second variation q_U(Y) = d^2/de^2 G(e) of the substitution
U_1(x,t) -> exp(e Y(x,t)) U_1(x,t) is an explicit quadratic function of Y:
  per (1,nu) plaquette P (nu = 2,3,4), with a = Y(x), c = Y(x+nu), R = Ad(U_nu(x)):
     q_p = beta * [ -Re P (|a|^2 + |c|^2) - 2 a^T B_P R c ],   (B_P)_ij = Re(e_i P e_j).
Any CAUSAL frame (Y(x,t) a function of U that is triangular in the substituted links, e.g. depends only on non-x1 links
and on x1 links at later times) has Jacobian 1 and E[G''] = E[q_U(Y(U))] <= E[max_Y q_U(Y)] (Dirichlet data fixed).
This script checks q against finite differences, evaluates q at the harmonic frame, and tests whether the assembled form
A is negative definite (it is NOT: lambda_max(A) > 0 on every sampled configuration at beta 2.4, L 4, so sup_Y q_U = +inf and
there is no pointwise ceiling; the printed 'stationary value' c0 - g.A^-1.g is a saddle value, not a maximum).  Usage: python3 -I sf_ceiling.py BETA L T SWEEPS SEED"""
import sys, numpy as np, time
import scipy.sparse as sp, scipy.sparse.linalg as sla
argv = sys.argv
beta, L, T, sweeps, seed = float(argv[1]), int(argv[2]), int(argv[3]), int(argv[4]), int(argv[5])
sys.argv = ['sf_pt.py', argv[1], argv[2], argv[3], '0', '0', argv[5]]
src = open(__file__.replace('sf_ceiling.py', 'sf_pt.py')).read().split('kinds = [')[0]
exec(src)
E = [np.array([0., 1, 0, 0]), np.array([0., 0, 1, 0]), np.array([0., 0, 0, 1])]
def Bmat(P):                                                     # (3,3,...) Re(e_i P e_j)
    out = np.empty((3, 3) + P.shape[1:])
    for i in range(3):
        ei = E[i].reshape((4,) + (1,)*(P.ndim - 1)) * np.ones_like(P)
        for j in range(3):
            ej = E[j].reshape((4,) + (1,)*(P.ndim - 1)) * np.ones_like(P)
            out[i, j] = qmul(qmul(ei, P), ej)[0]
    return out
kT = np.array([0., 0., 1.])/L
def form():
    """returns A (sparse, sym), g, c0 with q(y) = y.A.y + 2 g.y + c0"""
    rows = []; cols = []; vals = []; g = np.zeros(3*NI); c0 = 0.0
    def add(xi, yi, P, R, ybnd):
        nonlocal c0
        n = xi.size; rp = P[0].reshape(-1); B = Bmat(P).reshape(3, 3, -1); R = R.reshape(3, 3, -1)
        BR = np.einsum('ikn,kjn->ijn', B, R)
        xm = xi >= 0
        for a_ in range(3):
            rows.append(3*xi[xm] + a_); cols.append(3*xi[xm] + a_); vals.append(-beta*rp[xm])
        ym = yi >= 0
        for a_ in range(3):
            rows.append(3*yi[ym] + a_); cols.append(3*yi[ym] + a_); vals.append(-beta*rp[ym])
        m = xm & ym
        for a_ in range(3):
            for b_ in range(3):
                rows.append(3*xi[m] + a_); cols.append(3*yi[m] + b_); vals.append(-beta*BR[a_, b_][m])
                rows.append(3*yi[m] + b_); cols.append(3*xi[m] + a_); vals.append(-beta*BR[a_, b_][m])
        if ybnd is not None:                                     # c = k/L known on slice T
            mb = ybnd
            c0 += -beta*rp[mb].sum()*(kT @ kT)
            lin = -beta*np.einsum('ijn,j->in', BR[:, :, mb], kT)    # coefficient of a: -2 a.BRc -> g gets -BRc
            m2 = mb & xm
            lin2 = -beta*np.einsum('ijn,j->in', BR[:, :, m2], kT)
            for a_ in range(3):
                np.add.at(g, 3*xi[m2] + a_, lin2[a_])
    for j in (2, 3):
        P = qmul(qmul(U[1], sh(U[j], 1, 1)), qmul(qconj(sh(U[1], j, 1)), qconj(U[j])))[:, 1:T]
        add(sidx[1:T].ravel(), sh(sidx[None], j, 1)[0][1:T].ravel(), P.reshape(4, -1), admat(U[j][:, 1:T]), None)
    P = qmul(qmul(U[1], sh(U[0], 1, 1)), qmul(qconj(sh(U[1], 0, 1)), qconj(U[0])))[:, 0:T]
    xi = sidx[0:T].ravel(); yi = sidx[1:T + 1].ravel()
    yb = np.zeros(xi.size, bool); yb[-L**3:] = True
    add(xi, yi, P.reshape(4, -1), admat(U[0][:, 0:T]), yb)
    A = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(3*NI, 3*NI))
    return A, g, c0
def yvec(Y): return np.moveaxis(Y[1:, 1:T], 0, -1).reshape(-1)
def qval(A, g, c0, y): return y @ (A @ y) + 2*g @ y + c0
t0 = time.time(); therm = max(300, sweeps//4)
for _ in range(therm): sweep()
# exactness check of the quadratic form against finite differences (two frames)
A, g, c0 = form(); chk = 0.0
for k in ('H', 'S4'):
    Y = frame(k); fd = derivs(Y, 1e-3)[1]; qq = qval(A, g, c0, yvec(Y)*1.0)
    chk = max(chk, abs(fd - qq)/(1 + abs(fd)))
nb = 20; per = max(1, sweeps//nb); cm = []; hm = []; posfrac = []; lam = []
for b in range(nb):
    cs = []; hs = []; pf = 0
    for i in range(per):
        sweep(); A, g, c0 = form()
        ystar = sla.spsolve(A.tocsc(), -g); cs.append(c0 - g @ sla.spsolve(A.tocsc(), g))
        hs.append(qval(A, g, c0, yvec(frame('H'))))
        if i == 0:
            lmax = sla.eigsh(A, k=1, which='LA', return_eigenvectors=False, tol=1e-4)[0]; lam.append(lmax)
            pf += lmax > 0
    cm.append(np.mean(cs)); hm.append(np.mean(hs)); posfrac.append(pf)
cm, hm = np.array(cm), np.array(hm); se = lambda x: x.std(ddof=1)/np.sqrt(nb)
print(f"CEIL beta={beta} L={L} T={T}  stationary (saddle) value={cm.mean():.4f}+-{se(cm):.4f}  harmonic E[q(Y_H)]={hm.mean():.4f}+-{se(hm):.4f}  "
      f"lambda_max(A) max over samples={max(lam):.3e} (>0 in {sum(posfrac)}/{nb})  fd-vs-form rel dev={chk:.1e}  time={time.time()-t0:.0f}s", flush=True)
