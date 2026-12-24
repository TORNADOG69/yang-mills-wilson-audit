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
