"""Lane B: #317 Theorem R in a two-loop SU(2) toy (1x1 spatial torus of 2+1D, gauge = simultaneous conjugation;
gauge-reduced space is 3D). T = M K M, K = product link kernels exp(beta Re tr(x_e y_e^dag)/2), M = exp(alpha * half-trace
of the spatial plaquette x1 x2 x1^-1 x2^-1). Invariant basis phi_{j1 j2 J} = tr[P_J (D^j1(x1) (x) D^j2(x2))].
Compares the h1-form bound with raw-free gauge-averaged score s_bar = grad_x log K_bar, and the directional form.
Usage: python3 -I two_loop_toy.py [twojmax]"""
import sys, numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import ive
TJ = int(sys.argv[1]) if len(sys.argv) > 1 else 6
def spin(tj):
    j = tj/2; m = j-np.arange(tj+1)
    Sz = np.diag(m).astype(complex)
    Sp = np.zeros((tj+1, tj+1), complex)
    for k in range(1, tj+1): Sp[k-1, k] = np.sqrt(j*(j+1)-m[k]*(m[k]+1))
    return [(Sp+Sp.T.conj())/2, (Sp-Sp.T.conj())/(2j), Sz]
SP = [spin(t) for t in range(TJ+1)]
def Dmat(tj, th, n):           # D^j(exp(i th n.sigma)) = exp(2 i th n.S)
    S = SP[tj]; A = 2*th*(n[0]*S[0]+n[1]*S[1]+n[2]*S[2])
    w, V = np.linalg.eigh(A); return (V*np.exp(1j*w)) @ V.conj().T
# quadrature on reduced space (th1, th2 in [0,pi], u = cos(angle between axes))
n1, n3 = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (18, 14)
t, wt = leggauss(n1); TH = (t+1)*np.pi/2; WTH = wt*np.pi/2*(2/np.pi)*np.sin(TH)**2
u, wu = leggauss(n3); WU = wu/2
G = np.array([(a, b, c) for a in range(n1) for b in range(n1) for c in range(n3)])
W = WTH[G[:, 0]]*WTH[G[:, 1]]*WU[G[:, 2]]; NP = len(G)
pts = [(TH[a], TH[b], u[c]) for a, b, c in G]
# basis values and Lie gradients (6 components: link1 a=x,y,z then link2)
basis = []; vals = []; grads = []
Dcache = {}
for tj1 in range(TJ+1):
    for tj2 in range(TJ+1):
        d1, d2 = tj1+1, tj2+1
        S1 = [np.kron(s, np.eye(d2)) for s in SP[tj1]]; S2 = [np.kron(np.eye(d1), s) for s in SP[tj2]]
        C = sum((S1[k]+S2[k]) @ (S1[k]+S2[k]) for k in range(3)).real
        ev, V = np.linalg.eigh(C)
        Js = np.round((-1+np.sqrt(1+4*ev))*2)/2
        for J in sorted(set(Js)):
            Vj = V[:, np.abs(Js-J) < 1e-6]; basis.append((tj1, tj2, J, Vj @ Vj.T))
vals = np.zeros((NP, len(basis))); grads = np.zeros((NP, 6, len(basis)))
for p, (a, b, uc) in enumerate(pts):
    n2 = np.array([np.sqrt(1-uc*uc), 0, uc])
    for k, (tj1, tj2, J, P) in enumerate(basis):
        key1 = (1, tj1, p); key2 = (2, tj2, p)
        if key1 not in Dcache: Dcache[key1] = Dmat(tj1, a, np.array([0, 0, 1.]))
        if key2 not in Dcache: Dcache[key2] = Dmat(tj2, b, n2)
        D1, D2 = Dcache[key1], Dcache[key2]
        X = np.kron(D1, D2); vals[p, k] = np.trace(P @ X).real
        d2 = tj2+1; d1 = tj1+1
        for c in range(3):
            g1 = np.kron(D1 @ (2j*SP[tj1][c]), D2); g2 = np.kron(D1, D2 @ (2j*SP[tj2][c]))
            grads[p, c, k] = np.trace(P @ g1).real; grads[p, 3+c, k] = np.trace(P @ g2).real
    if p % 1000 == 0: Dcache = {}
# orthonormalize
Gram = vals.T @ (W[:, None]*vals)
ev, V = np.linalg.eigh(Gram); keep = ev > 1e-10*ev.max()
B = V[:, keep]/np.sqrt(ev[keep]); E = vals @ B; GE = np.einsum('pck,kl->pcl', grads, B)
cj = lambda tj, beta: ive(tj+1, beta)/ive(1, beta)         # normalized link character coefficient (ratio)
th1 = TH[G[:, 0]]; th2 = TH[G[:, 1]]; uu = u[G[:, 2]]
t3 = np.cos(th1)*np.cos(th2)-np.sin(th1)*np.sin(th2)*uu
plaq = 2*(np.cos(th1)**2+np.cos(th2)**2+t3**2)-4*np.cos(th1)*np.cos(th2)*t3-1
print(f"basis {len(basis)} kept {keep.sum()}, quad points {NP}, Gram cond ok")
CASES = [tuple(map(float, c.split(','))) for c in sys.argv[2].split(';')] if len(sys.argv) > 2 else [(0.5, .25), (1.0, .5), (2.3, 1.15)]
for beta, alpha in CASES:
    cvec = np.array([cj(tj1, beta)*cj(tj2, beta) for tj1, tj2, J, P in basis])
    Kb = B.T @ (cvec[:, None]*np.linalg.inv(B.T @ (Gram) @ B) @ np.eye(len(cvec))[:, :0].T) if False else None
    # K in orthonormal basis: K_on = B^T Gram diag(c) Gram B  (K e = sum c_k phi_k <phi_k, e>/||phi_k||^2 ... use exact: phi_k orthogonal, ||phi_k||^2 = Gram_kk)
    nrm = np.diag(Gram); Kon = (B.T*np.sqrt(1)) @ (Gram*0+np.diag(cvec*0)) if False else None
    Phi = vals/np.sqrt(nrm)                      # orthonormal phi (exactly orthogonal by Peter-Weyl)
    Mv = np.exp(alpha*plaq)
    Mon = Phi.T @ (W[:, None]*Mv[:, None]*Phi)
    T = Mon @ np.diag(cvec) @ Mon
    import os
    if os.environ.get('SECTOR0'):
        sec0 = np.array([tj1 % 2 == 0 and tj2 % 2 == 0 for tj1, tj2, J, P in basis])
        idx = np.where(sec0)[0]; lam0_, U0_ = np.linalg.eigh(T[np.ix_(idx, idx)])
        U = np.zeros((len(basis), 2)); U[idx, 1] = U0_[:, -1]; U[idx, 0] = U0_[:, -2]
        lam = np.array([lam0_[-2], lam0_[-1]]); l0, l1 = lam[-1], lam[-2]
    else:
        lam, U = np.linalg.eigh(T); l0, l1 = lam[-1], lam[-2]
    psi = Phi @ U[:, -1]; psi *= np.sign(psi[np.argmax(np.abs(psi))])
    h1 = (Phi @ U[:, -2])/psi
    gpsi = np.einsum('pck,k->pc', grads/np.sqrt(nrm), U[:, -1]); gv = np.einsum('pck,k->pc', grads/np.sqrt(nrm), U[:, -2])
    gh1 = (gv*psi[:, None]-(Phi @ U[:, -2])[:, None]*gpsi)/psi[:, None]**2
    pi = psi**2*W; pi /= pi.sum()
    hm = h1-(pi*h1).sum(); var = (pi*hm**2).sum(); R = var/(pi*(gh1**2).sum(1)).sum()
    # K_bar(x,y) = sum_k c_k phi_k(x) phi_k(y)/||phi_k||^2 ; Doob p(x,y) = Kbar M(x)M(y)psi(y)/(l psi(x)) w.r.t. W(y)
    Kbar = (Phi*cvec) @ Phi.T
    if Kbar.min() <= 0: print("  WARNING K_bar not positive, raise TJ", Kbar.min())
    gKbar = np.einsum('pck,k,qk->pcq', grads/np.sqrt(nrm), cvec, Phi)     # grad_x numerator
    sbar = gKbar/Kbar[:, None, :]
    Iavg = np.zeros(NP); Idir = np.zeros(NP); Vx = np.zeros(NP); err = 0
    for p in range(NP):
        w = Kbar[p]*Mv*psi*W; w /= w.sum()
        S = sbar[p]; Es = S @ w; Sc = S-Es[:, None]
        Cs = (Sc*w) @ Sc.T; Iavg[p] = np.linalg.eigvalsh(Cs)[-1]
        Eh = w @ h1; Vx[p] = w @ (h1-Eh)**2
        cov = Sc @ (w*(h1-Eh)); err = max(err, np.abs(cov-(l1/l0)*gh1[p]).max())
        v = gh1[p]/max(np.linalg.norm(gh1[p]), 1e-300); Idir[p] = v @ Cs @ v
    true = -np.log(l1/l0)
    out = [f"beta={beta} alpha={alpha}: true aDelta={true:.4f}"]
    for nm, I in [("avg op-norm", Iavg), ("avg directional", Idir)]:
        Ip = (pi*I*Vx).sum()/(pi*Vx).sum(); k = R*Ip
        out.append(f"{nm}: I_pi/beta={Ip/beta:.3f} bound={0.5*np.log(1+1/k):.4f} ok={(l1/l0)**2 <= k/(1+k)+1e-9}")
    out.append(f"supIbar/beta={Iavg.max()/beta:.3f} LemmaS-bar maxerr={err:.1e} (scale {np.abs(gh1).max():.2e})")
    print(" | ".join(out))
