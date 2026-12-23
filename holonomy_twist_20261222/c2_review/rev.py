#!/usr/bin/env python3
# reviewer script: reuses sf_pt.py's lattice/heatbath/frames. Usage: python3 -I rev.py BETA L SWEEPS SEED
import sys, numpy as np, time
import scipy.sparse as sp, scipy.sparse.linalg as sla
argv = sys.argv
beta_, L_, sweeps_, seed_ = argv[1], argv[2], int(argv[3]), argv[4]
sys.argv = ['sf_pt.py', beta_, L_, L_, '0', '0', seed_]
src = open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'sf_pt.py')).read().split('kinds = [')[0]
exec(src)

def harm_w(ws, wt):
    """minimizer of ws*sum_spatial |Y(x)-Ad Y(x+j)|^2 + wt*sum_temporal |...|^2, same Dirichlet data"""
    rows = []; cols = []; vals = []; rhs = np.zeros(3*NI); ksT = np.array([0., 0., 1.])/L
    def edge(xi, yi, R, ybound, w):
        for a in range(3):
            rows.append(3*xi + a); cols.append(3*xi + a); vals.append(w*np.ones(xi.size))
        m = yi >= 0
        for a in range(3):
            rows.append(3*yi[m] + a); cols.append(3*yi[m] + a); vals.append(w*np.ones(m.sum()))
            for b in range(3):
                rows.append(3*xi[m] + a); cols.append(3*yi[m] + b); vals.append(-w*R[a, b][m])
                rows.append(3*yi[m] + b); cols.append(3*xi[m] + a); vals.append(-w*R[a, b][m])
        if ybound is not None:
            for a in range(3):
                np.add.at(rhs, 3*xi[ybound] + a, w*(R[a][:, ybound].T @ ksT))
    for j in (2, 3):
        Rq = admat(U[j][:, 1:T]).reshape(3, 3, -1)
        edge(sidx[1:T].ravel(), sh(sidx[None], j, 1)[0][1:T].ravel(), Rq, None, ws)
    Rq = admat(U[0][:, 1:T]).reshape(3, 3, -1)
    xi = sidx[1:T].ravel(); yi = sidx[2:T + 1].ravel(); yb = np.zeros(xi.size, bool); yb[-L**3:] = True
    edge(xi, yi, Rq, yb, wt)
    yi0 = sidx[1].ravel()
    for a in range(3):
        rows.append(3*yi0 + a); cols.append(3*yi0 + a); vals.append(wt*np.ones(yi0.size))
    M = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(3*NI, 3*NI))
    y = sla.spsolve(M.tocsc(), rhs)
    Y = np.zeros((4,) + shape); Y[1:, 1:T] = np.moveaxis(y.reshape((T - 1, L, L, L, 3)), -1, 0); Y[3, T] = 1.0/L
    return Y

def energy1(Y):  # P=1 covariant Dirichlet energy over (2,3,4)-edges incl. boundary edges
    e = 0.0
    for j in (2, 3):
        d = Ad(U[j], sh(Y, j, 1)); e += ((Y - d)[1:, 1:T]**2).sum()
    d = Ad(U[0], sh(Y, 0, 1)); e += ((Y - d)[1:, 0:T]**2).sum()
    return e

t0 = time.time()
for _ in range(300): sweep()
# (a) optimality of H for the P=1 energy, and harmonic-equation residual
YH = frame('H'); eH = energy1(YH); worse = 0
for i in range(20):
    Z = np.zeros_like(YH); Z[1:, 1:T] = rng.normal(size=(3, T - 1, L, L, L))
    for eta in (1e-2, 1e-4):
        worse += energy1(YH + eta*Z/L) >= eH - 1e-12
print(f"H optimality (P=1 energy): E_H={eH:.6f}; perturbed >= E_H in {worse}/40")
# (b) profile of |Y_H| * L vs t
prof = [np.sqrt((YH[1:, t]**2).sum(0)).mean()*L for t in range(T + 1)]
print("profile L*|Y_H|(t) =", " ".join(f"{p:.3f}" for p in prof))
kinds = ['B', 'S4', 'H', 'Hw0.5', 'Hw0.7', 'Hw1.4']
def fr(k):
    if k == 'Hw0.7': return harm_w(0.7, 1.0)
    if k == 'Hw0.5': return harm_w(0.5, 1.0)
    if k == 'Hw1.4': return harm_w(1.4, 1.0)
    return frame(k)
ser = {k: ([], []) for k in kinds}; plaq = []
for s in range(sweeps_):
    sweep()
    for k in kinds:
        d1, d2, _, _ = derivs(fr(k), 1e-3)
        ser[k][0].append(d1); ser[k][1].append(d2)
def tau_int(x, wmax=60):
    x = np.asarray(x) - np.mean(x); n = x.size; c0 = (x*x).mean(); tau = 0.5
    for w in range(1, wmax):
        c = (x[:-w]*x[w:]).mean()/c0
        tau += c
        if w >= 5*tau: break
    return tau
nb = 20; per = sweeps_//nb
for k in kinds:
    g1 = np.array(ser[k][0]); g2 = np.array(ser[k][1])
    wb = np.array([g1[i*per:(i+1)*per].var() for i in range(nb)])
    m0 = np.array([(g1[i*per:(i+1)*per]**2).mean() for i in range(nb)])
    bm2 = np.array([g2[i*per:(i+1)*per].mean() for i in range(nb)])
    se = lambda z: z.std(ddof=1)/np.sqrt(nb)
    print(f"{k:6s} delta=-E[G'']={-bm2.mean():.4f}+-{se(bm2):.4f}  Var_withinbatch={wb.mean():.4f}+-{se(wb):.4f}  "
          f"E[G'^2](mean0)={m0.mean():.4f}+-{se(m0):.4f}  mean G'={g1.mean():.4f}  tau(G')={tau_int(g1):.2f} tau(G'')={tau_int(g2):.2f}  "
          f"logZ''(mean0)={bm2.mean()+m0.mean():.4f}")
print(f"time {time.time()-t0:.0f}s")
