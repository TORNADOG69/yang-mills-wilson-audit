#!/usr/bin/env python3
"""Checker for All-Beta-Mixing-Target-2026-12-21.md.

Part G: Gaussian transfers. Theorem R is an equality per mode and for the whole
        multimode chain (the soft mode carries both maxima).
Part S: SU(2) one-link toy (nonabelian, every beta). Slice = one SU(2) link x,
        temporal kernel K(x,y)=exp((b/2)Re tr(x y^dag)), spatial weight
        M(x)=exp(alpha*Re tr(x)/2). Gauge sector = class functions.
        Computes lambda1, the Poincare constant of pi on class functions,
        sup_x I(x), the first-excitation quantities R(h1), I_pi(h1), and checks
          (R-sup)  lambda1^2 <= k/(1+k),       k = C_P * sup_x I(x)
          (R-h1)   lambda1^2 <= k1/(1+k1),     k1 = R(h1) * I_pi(h1)
        plus the gradient identity grad(Ph)(x) = Cov_x(s, h) by finite differences.
Run: python3 -I mix_20261221/check_theorem_r_20261221.py   (numpy, scipy; ~2 min)
"""
import numpy as np
from numpy.polynomial.legendre import leggauss

ok = True
def check(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ("  " + info if info else ""))

# ---------------- Part G: Gaussian ----------------
def gauss_mode(beta, g):
    # weight exp(-beta/2 (y-x)^2 - beta g (x^2+y^2)/4); psi = exp(-beta a x^2/2)
    # p(y|x): precision beta(1+g/2+a); rho = 1/(1+g/2+a); q = rho/beta
    # stationarity of pi = psi^2 (var 1/(2 beta a)): v = q/(1-rho^2)
    from scipy.optimize import brentq
    f = lambda a: 1.0/(2*beta*a) - (1.0/(beta*(1+g/2+a)))/(1-(1/(1+g/2+a))**2)
    a = brentq(f, 1e-12, 1e6)
    rho = 1/(1+g/2+a); q = rho/beta; v = q/(1-rho**2)
    return rho, q, v

for beta in [0.5, 1.0, 2.3, 6.0]:
    for g in [1e-3, 0.1, 1.0, 4.0]:
        rho, q, v = gauss_mode(beta, g)
        k = v*beta**2*q
        check(f"G1 mode equality beta={beta} g={g}", abs(k/(1+k) - rho**2) < 1e-9,
              f"rho^2={rho**2:.6f} bound={k/(1+k):.6f}")
# multimode periodic chain, n sites, mass^2 m2
for beta, n, m2 in [(1.0, 16, 0.01), (2.3, 32, 0.0), (6.0, 24, 0.05)]:
    ks = 2*np.pi*np.arange(n)/n
    gs = 4*np.sin(ks/2)**2 + m2
    gs = gs[gs > 1e-14]                      # drop exact zero mode (gapless)
    data = [gauss_mode(beta, g) for g in gs]
    rho1 = max(d[0] for d in data); Cp = max(d[2] for d in data); I = beta**2*max(d[1] for d in data)
    k = Cp*I
    check(f"G2 multimode equality beta={beta} n={n} m2={m2}", abs(k/(1+k) - rho1**2) < 1e-9,
          f"rho1^2={rho1**2:.6f} bound={k/(1+k):.6f}")

# G3: independent check, diagonalize a discretized one-mode Gaussian transfer
for beta, g in [(1.0, 0.3), (2.3, 0.05)]:
    xs = np.linspace(-14/np.sqrt(beta), 14/np.sqrt(beta), 1401); dx = xs[1]-xs[0]
    X, Y = np.meshgrid(xs, xs, indexing='ij')
    A = np.exp(-beta*(Y-X)**2/2 - beta*g*(X**2+Y**2)/4)*dx
    ev, V = np.linalg.eigh(A)
    rho = ev[-2]/ev[-1]
    psi = np.abs(V[:, -1]); pi = psi**2/np.sum(psi**2)
    v = np.sum(pi*xs**2) - np.sum(pi*xs)**2
    i0 = len(xs)//2; p0 = A[i0]*psi/(ev[-1]*psi[i0])            # Doob kernel row at x=0
    mu = np.sum(p0*xs); q = np.sum(p0*(xs-mu)**2)
    k = v*beta**2*q
    check(f"G3 discretized Gaussian beta={beta} g={g}", abs(k/(1+k) - rho**2) < 1e-6,
          f"rho^2={rho**2:.8f} bound={k/(1+k):.8f}")

# ---------------- Part S: SU(2) one-link toy ----------------
NT = 400
t, wt = leggauss(NT)
TH = (t+1)*np.pi/2; WT = wt*np.pi/2
HAAR = (2/np.pi)*np.sin(TH)**2*WT            # Haar measure on conjugacy classes
c, s = np.cos(TH), np.sin(TH)

def toy(beta, alpha):
    # class kernel w.r.t. Haar: average of exp(beta(cc'+ss'u)) over u in [-1,1]
    z = beta*np.outer(s, s)
    sh = np.where(z > 1e-12, np.sinh(z)/np.where(z > 1e-12, z, 1), 1.0)
    k = np.exp(beta*np.outer(c, c))*sh
    M = np.exp(alpha*c)
    A = np.sqrt(HAAR)[:, None]*M[:, None]*k*M[None, :]*np.sqrt(HAAR)[None, :]
    ev, V = np.linalg.eigh(A)
    lam0, lam1 = ev[-1], ev[-2]
    psi = V[:, -1]/np.sqrt(HAAR); psi *= np.sign(psi[NT//2])
    pi = psi**2*HAAR; pi /= pi.sum()
    h1 = V[:, -2]/np.sqrt(HAAR)/psi            # first excitation in Doob frame: T psi h1 = lam1 psi h1
    # Doob kernel on classes, w.r.t. Haar_y
    P = (k*M[:, None]*M[None, :]*psi[None, :]/(lam0*psi[:, None]))*HAAR[None, :]
    return dict(beta=beta, alpha=alpha, lam=lam1/lam0, psi=psi, pi=pi, P=P, M=M, h1=h1, k=k, lam0=lam0)

def poincare_class(pi, K=40):
    # sup Var_pi(g)/E_pi |g'|^2 over span{cos(j theta)}, j=1..K (Rayleigh-Ritz lower bound, converges)
    B = np.array([np.cos(j*TH) for j in range(1, K+1)])
    D = np.array([-j*np.sin(j*TH) for j in range(1, K+1)])
    Bm = B - (B*pi).sum(1, keepdims=True)
    C = (Bm*pi) @ Bm.T; G = (D*pi) @ D.T
    from scipy.linalg import eigh
    return eigh(C, G, eigvals_only=True)[-1]

# full-SU(2) y integration for the score covariance at a class-theta x
NU = 64
uu, wu = leggauss(NU)
def score_cov(T, ix, h=None):
    """Return (I(x), Var_x(h), Cov_x(s_par,h)) at x of class TH[ix]. y = (theta', u = m.n)."""
    beta = T['beta']; M = T['M']; psi = T['psi']
    cx, sx = c[ix], s[ix]
    # density of y over (theta',u) w.r.t. Haar_class(theta') * du/2
    Kfull = np.exp(beta*(cx*c[:, None] + sx*s[:, None]*uu[None, :]))
    w = Kfull*(M*psi*HAAR)[:, None]*(wu/2)[None, :]
    w /= w.sum()
    # score s = -beta w_vec, w_vec = c' s n - s' c m + s s'(m x n)
    spar = -beta*(c[:, None]*sx - s[:, None]*cx*uu[None, :])
    Epar = (w*spar).sum()
    Vpar = (w*(spar-Epar)**2).sum()
    Vperp = (w*(beta**2)*(s[:, None]**2)*(1-uu[None, :]**2)).sum()/2
    out = [max(Vpar, Vperp)]
    if h is not None:
        hy = h[:, None]*np.ones_like(uu)[None, :]
        Eh = (w*hy).sum()
        out += [(w*(hy-Eh)**2).sum(), (w*(spar-Epar)*(hy-Eh)).sum()]
    return out

for beta, alpha in [(0.5, 0.25), (1.0, 0.5), (1.0, 2.0), (2.3, 1.15), (4.0, 2.0), (6.0, 3.0)]:
    T = toy(beta, alpha)
    lam = T['lam']; pi = T['pi']; h1 = T['h1']
    Cp = poincare_class(pi)
    I = np.array([score_cov(T, i)[0] for i in range(NT)])
    Isup = I.max()
    k = Cp*Isup
    check(f"S1 (R-sup) beta={beta} alpha={alpha}", lam**2 <= k/(1+k)+1e-12,
          f"lam1^2={lam**2:.4f} bound={k/(1+k):.4f} C_P={Cp:.4f} supI/beta={Isup/beta:.3f}")
    # first-excitation form
    hm = h1 - (pi*h1).sum()
    var = (pi*hm**2).sum()
    dh = np.gradient(h1, TH)
    R = var/(pi*dh**2).sum()
    VI = np.array([score_cov(T, i, h1) for i in range(NT)])
    Iw = (pi*VI[:, 0]*VI[:, 1]).sum()/(pi*VI[:, 1]).sum()
    # exact identity E_pi Var_x(h1) = (1-lam^2) Var(h1)
    check(f"S2 total-variance identity beta={beta}", abs((pi*VI[:, 1]).sum() - (1-lam**2)*var) < 1e-6*var,
          f"{(pi*VI[:,1]).sum():.6e} vs {(1-lam**2)*var:.6e}")
    k1 = R*Iw
    check(f"S3 (R-h1) beta={beta} alpha={alpha}", lam**2 <= k1/(1+k1)+1e-9,
          f"lam1^2={lam**2:.4f} bound={k1/(1+k1):.4f} R={R:.4f} I_pi/beta={Iw/beta:.3f} slack(1-l^2)/(1-b)={(1-lam**2)/(1/(1+k1)):.3f}")
    # gradient identity: d/dtheta (P h1)(theta) = Cov_x(s_par, h1) (radial derivative = unit-speed along n)
    Ph = T['P'] @ h1
    dPh = np.gradient(Ph, TH)
    mid = slice(NT//8, 7*NT//8)
    err = np.max(np.abs(dPh[mid] - VI[mid, 2]))/np.max(np.abs(dPh[mid]))
    check(f"S4 gradient identity beta={beta}", err < 2e-3, f"rel err {err:.1e}")

# S5: a priori weighted factor I_hat = sup_h E_pi[I Var_x h]/E_pi[Var_x h] (generalized Rayleigh quotient), and the
# horizontal version (class x: the perpendicular directions are the conjugation orbit, so I_hor = Var_par).
from scipy.linalg import eigh as geigh
def ihat(T, Kb=30):
    beta = T['beta']; M = T['M']; psi = T['psi']; pi = T['pi']
    Bm = np.array([np.cos(j*TH) for j in range(1, Kb+1)])
    A = np.zeros((Kb, Kb)); B = np.zeros((Kb, Kb)); Ah = np.zeros((Kb, Kb)); Istar = 0
    for ix in range(NT):
        cx, sx = c[ix], s[ix]
        Kfull = np.exp(beta*(cx*c[:, None] + sx*s[:, None]*uu[None, :]))
        w = Kfull*(M*psi*HAAR)[:, None]*(wu/2)[None, :]; w /= w.sum()
        spar = -beta*(c[:, None]*sx - s[:, None]*cx*uu[None, :])
        Epar = (w*spar).sum(); Vpar = (w*(spar-Epar)**2).sum()
        Vperp = (w*(beta**2)*(s[:, None]**2)*(1-uu[None, :]**2)).sum()/2
        I = max(Vpar, Vperp); Istar = max(Istar, I)
        wm = w.sum(1); m = Bm @ wm
        Q = (Bm*wm) @ Bm.T - np.outer(m, m)
        A += pi[ix]*I*Q; Ah += pi[ix]*Vpar*Q; B += pi[ix]*Q
    return geigh(A, B, eigvals_only=True)[-1], geigh(Ah, B, eigvals_only=True)[-1], Istar

for beta, alpha in [(1.0, 0.5), (2.3, 1.15), (6.0, 3.0)]:
    T = toy(beta, alpha)
    Ih, Ihh, Is = ihat(T)
    Cp = poincare_class(T['pi']); k = Cp*Ih; lam = T['lam']
    check(f"S5 Theorem R' beta={beta} alpha={alpha}", lam**2 <= k/(1+k)+1e-9 and Ihh <= Ih+1e-12 and Ih <= Is+1e-12,
          f"I*/b={Is/beta:.3f} Ihat/b={Ih/beta:.3f} Ihat_hor/b={Ihh/beta:.3f} lam1^2={lam**2:.4f} R' bound={k/(1+k):.4f}")

print("ALL PASS" if ok else "SOME FAIL")
