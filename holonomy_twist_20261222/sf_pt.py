#!/usr/bin/env python3
"""C2: configuration-dependent (temporally transported) twist frames for the #318 holonomy family.
Same lattice as sf_mc.py (spatial L^3 torus, Dirichlet slices t=0 (links 1) and t=T (x1 links exp(alpha k/L))).
Exact reparametrization Psi_eps: U_1(x,t) -> exp(eps Y(x,t)) U_1(x,t) for t=1..T, with Y(x,T)=k/L (this IS the
boundary shift alpha -> alpha+eps) and Y(x,0)=0. Y depends only on temporal links and on direction-2,3 links, never on
direction-1 links, so each substituted link is left-translated by an element independent of it: Jacobian 1 exactly.
Then (log Z)''(alpha) = E[G''] + Var(G') with G(eps) = -S(Psi_eps U) (exact, frame independent), and E[G''] is the
Jensen lower bound for this frame. Frames:
  B  boundary only (Y=0 for t<T)                       -- reproduces sf_curv.py
  A  abelian linear  Y(x,t) = (t/T) k/L
  P  transported     Y(x,t) = (t/T) Ad(W(x,t)) k/L,  W(x,t) = U_4(x,t) U_4(x,t+1) ... U_4(x,T-1)
  Sn P followed by n steps of covariant smoothing in directions 2,3 only (weight s=1/2)
  H  covariant-harmonic: minimizer of sum over (2,3,4)-edges |Y(x) - Ad(U_mu(x)) Y(x+mu)|^2 with the Dirichlet data
     (no direction-1 links enter, so still Jacobian 1); this is the best frame for the large-beta quadratic part.
G' and G'' by central differences in eps (h, checked against 2h).
Usage: python3 -I sf_pt.py BETA L T ALPHA SWEEPS SEED [NSMOOTH]"""
import sys, numpy as np, time
import scipy.sparse as sp, scipy.sparse.linalg as sla
beta, L, T, alpha, sweeps, seed = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
nsm = int(sys.argv[7]) if len(sys.argv) > 7 else 4
rng = np.random.default_rng(seed)
assert L % 2 == 0, 'checkerboard update needs even L'
shape = (T + 1, L, L, L)
def qmul(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return np.stack([a0*b0 - a1*b1 - a2*b2 - a3*b3, a0*b1 + a1*b0 + a2*b3 - a3*b2,
                     a0*b2 - a1*b3 + a2*b0 + a3*b1, a0*b3 + a1*b2 - a2*b1 + a3*b0])
def qconj(a): return np.stack([a[0], -a[1], -a[2], -a[3]])
def sh(a, mu, d): return np.roll(a, -d, axis=1 + mu)
U = np.zeros((4, 4) + shape); U[:, 0] = 1.0
U[0, :, T] = 0.0
th = alpha/L
U[1, :, T] = 0.0; U[1, 0, T] = np.cos(th); U[1, 3, T] = np.sin(th)
fixed = np.zeros((4,) + shape, bool)
fixed[1:, 0] = True; fixed[1:, T] = True; fixed[0, T] = True
par = np.indices(shape).sum(0) % 2
def staple(mu):
    A = np.zeros((4,) + shape)
    for nu in range(4):
        if nu == mu: continue
        A += qmul(qmul(sh(U[nu], mu, 1), qconj(sh(U[mu], nu, 1))), qconj(U[nu]))
        Ub = sh(U[nu], nu, -1)
        A += qmul(qmul(qconj(sh(Ub, mu, 1)), qconj(sh(U[mu], nu, -1))), Ub)
    return A
def heatbath(mu, p):
    A = staple(mu); Ab = qconj(A)
    k = np.sqrt((Ab**2).sum(0)); mask = (par == p) & ~fixed[mu] & (k > 1e-12)
    kk = beta*k[mask]; n = Ab[:, mask]/k[mask]
    x = np.empty(kk.size); todo = np.arange(kk.size)
    while todo.size:
        u = rng.random(todo.size); kt = kk[todo]
        xt = 1 + np.log1p(-u*(-np.expm1(-2*kt)))/kt
        acc = rng.random(todo.size) < np.sqrt(np.clip(1 - xt**2, 0, 1))
        x[todo[acc]] = xt[acc]; todo = todo[~acc]
    v = rng.normal(size=(3, kk.size)); v /= np.linalg.norm(v, axis=0)
    new = qmul(np.vstack([x, np.sqrt(1 - x**2)*v]), n)
    for c in range(4):
        Uc = U[mu, c]; Uc[mask] = new[c]
def sweep():
    for mu in range(4):
        for p in (0, 1): heatbath(mu, p)
# --- frames -------------------------------------------------------------------------------------------------
kq = np.zeros((4,) + shape); kq[3] = 1.0                       # imaginary unit k at every site
f = (np.arange(T + 1)/T)[None, :, None, None, None]
def Ad(q, v): return qmul(qmul(q, v), qconj(q))
def frame(kind):
    if kind == 'H':
        return harmonic()
    if kind == 'B':
        Y = np.zeros((4,) + shape); Y[:, T] = kq[:, T]
    elif kind == 'A':
        Y = f*kq
    else:
        W = np.zeros((4,) + shape); W[0, T] = 1.0
        for t in range(T - 1, -1, -1):
            W[:, t] = qmul(U[0][:, t], W[:, t + 1])
        Y = f*Ad(W, kq)
        if kind.startswith('S'):
            n = int(kind[1:])
            for _ in range(n):
                acc = np.zeros_like(Y)
                for j in (2, 3):
                    acc += Ad(U[j], sh(Y, j, 1))                  # Ad(U_j(x)) Y(x+j)
                    Ub = sh(U[j], j, -1)
                    acc += Ad(qconj(Ub), sh(Y, j, -1))            # Ad(U_j(x-j)^dag) Y(x-j)
                Yn = 0.5*Y + 0.5*acc/4
                Yn[:, T] = kq[:, T]; Yn[:, 0] = 0.0               # keep boundary data exact
                Y = Yn
    return Y/L
def admat(q):                                                    # (3,3,...) matrix of v -> q v qbar
    a, b, c, d = q
    return np.array([[a*a+b*b-c*c-d*d, 2*(b*c-a*d), 2*(b*d+a*c)],
                     [2*(b*c+a*d), a*a-b*b+c*c-d*d, 2*(c*d-a*b)],
                     [2*(b*d-a*c), 2*(c*d+a*b), a*a-b*b-c*c+d*d]])
NI = (T - 1)*L**3
sidx = np.full(shape, -1); sidx[1:T] = np.arange(NI).reshape((T - 1, L, L, L))
def harmonic():
    rows = []; cols = []; vals = []; rhs = np.zeros(3*NI)
    ksT = np.array([0.0, 0.0, 1.0])/L
    def edge(xi, yi, R, ybound):                                # xi, yi index arrays (flattened), R (3,3,n)
        for a in range(3):
            rows.append(3*xi + a); cols.append(3*xi + a); vals.append(np.ones(xi.size))
        m = yi >= 0
        for a in range(3):
            rows.append(3*yi[m] + a); cols.append(3*yi[m] + a); vals.append(np.ones(m.sum()))
            for b in range(3):
                rows.append(3*xi[m] + a); cols.append(3*yi[m] + b); vals.append(-R[a, b][m])
                rows.append(3*yi[m] + b); cols.append(3*xi[m] + a); vals.append(-R[a, b][m])
        if ybound is not None:                                  # y on slice T: Y_y = k/L known
            mb = ybound
            for a in range(3):
                np.add.at(rhs, 3*xi[mb] + a, (R[a, :, mb] @ ksT) if R[a].ndim == 1 else (R[a][:, mb].T @ ksT))
    # spatial edges j=2,3 within slices 1..T-1
    for j in (2, 3):
        Rq = admat(U[j][:, 1:T]).reshape(3, 3, -1)
        xi = sidx[1:T].ravel(); yi = sh(sidx[None], j, 1)[0][1:T].ravel()
        edge(xi, yi, Rq, None)
    # temporal edges (x,t)->(x,t+1), t=0..T-1 ; x at t=0 is fixed 0 (drop), y at T is boundary
    Rq = admat(U[0][:, 1:T]).reshape(3, 3, -1)
    xi = sidx[1:T].ravel(); yi = sidx[2:T + 1].ravel()
    yb = np.zeros(xi.size, bool); yb[-L**3:] = True
    edge(xi, yi, Rq, yb)
    Rq0 = admat(U[0][:, 0]).reshape(3, 3, -1)                    # edges from fixed t=0 (Y=0) to t=1: only diag on y
    yi0 = sidx[1].ravel()
    for a in range(3):
        rows.append(3*yi0 + a); cols.append(3*yi0 + a); vals.append(np.ones(yi0.size))
    M = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(3*NI, 3*NI))
    y = sla.spsolve(M.tocsc(), rhs)
    Y = np.zeros((4,) + shape); Y[1:, 1:T] = np.moveaxis(y.reshape((T - 1, L, L, L, 3)), -1, 0)
    Y[3, T] = 1.0/L
    return Y
def qexp_im(v):                                                  # exp of imaginary quaternion field v
    n = np.sqrt((v[1:]**2).sum(0)); s = np.where(n > 1e-300, np.sin(n)/np.where(n > 0, n, 1), 1.0)
    return np.stack([np.cos(n), s*v[1], s*v[2], s*v[3]])
def G_of(U1):                                                    # -S restricted to plaquettes containing x1 links
    g = 0.0
    for nu in (2, 3, 0):
        P = qmul(qmul(U1, sh(U[nu], 1, 1)), qmul(qconj(sh(U1, nu, 1)), qconj(U[nu])))
        if nu == 0:
            g += P[0][:T].sum()                                    # (1,4) plaquettes, t = 0..T-1
        else:
            g += P[0].sum()
    return beta*g
def derivs(Y, h):
    g = []
    for e in (-2*h, -h, 0.0, h, 2*h):
        g.append(G_of(qmul(qexp_im(e*Y), U[1])))
    gm2, gm1, g0, gp1, gp2 = g
    d1 = (gp1 - gm1)/(2*h); d1b = (gp2 - gm2)/(4*h)
    d2 = (gp1 + gm1 - 2*g0)/h**2; d2b = (gp2 + gm2 - 2*g0)/(4*h**2)
    return d1, d2, d1b, d2b
kinds = ['B', 'P', f'S{nsm}', 'H']
t0 = time.time(); therm = max(300, sweeps//4)
for _ in range(therm): sweep()
nb = 20; per = sweeps//nb
res = {k: [] for k in kinds}; maxdev = 0.0
for b in range(nb):
    acc = {k: ([], []) for k in kinds}
    for _ in range(per):
        sweep()
        for k in kinds:
            d1, d2, d1b, d2b = derivs(frame(k), 1e-3)
            maxdev = max(maxdev, abs(d2 - d2b)/(1 + abs(d2)))
            acc[k][0].append(d1); acc[k][1].append(d2)
    for k in kinds:
        g1 = np.array(acc[k][0]); g2 = np.array(acc[k][1])
        res[k].append((g2.mean(), g1.var(), g2.mean() + g1.var()))
se = lambda x: x.std(ddof=1)/np.sqrt(nb)
for k in kinds:
    r = np.array(res[k])
    print(f"PT beta={beta} L={L} T={T} alpha={alpha:.3f} frame={k:3s}  E[G'']={r[:,0].mean():9.4f}+-{se(r[:,0]):.4f}  "
          f"Var(G')={r[:,1].mean():9.4f}+-{se(r[:,1]):.4f}  (logZ)''={r[:,2].mean():8.4f}+-{se(r[:,2]):.4f}", flush=True)
print(f"PT beta={beta} L={L} T={T} fd-check max rel dev h vs 2h = {maxdev:.2e}  time={time.time()-t0:.0f}s", flush=True)
