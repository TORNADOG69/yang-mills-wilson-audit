# One-loop RG for SU(2) + one real adjoint scalar, V = (1/4!) lam_abcd phi^4, lam_abcd = lam*(d_ab d_cd + d_ac d_bd + d_ad d_bc)
# Machacek-Vaughn: 16pi^2 beta_lam_abcd = Lam2 - 3 g^2 LamS + 3 g^4 A (no fermions)
import numpy as np, itertools
n=3
eps=np.zeros((3,3,3))
for a,b,c in itertools.permutations(range(3)):
    eps[a,b,c]=np.linalg.det(np.eye(3)[[a,b,c]])
th=np.array([-1j*eps[A] for A in range(3)])  # (theta^A)_{bc}
C2=np.einsum('Aab,Abc->ac',th,th).real; S2=np.einsum('Aab,Bba->AB',th,th).real
print("C2(adj) =",C2[0,0]," S2 =",S2[0,0])
b0=11/3*2-1/6*S2[0,0]; print("b0 (16pi^2 beta_g=-b0 g^3) =",b0)
d=np.eye(n)
T=np.einsum('ab,cd->abcd',d,d)+np.einsum('ac,bd->abcd',d,d)+np.einsum('ad,bc->abcd',d,d)
def sym(X):
    out=np.zeros_like(X)
    for p in itertools.permutations(range(4)):
        out+=np.transpose(X,p)
    return out
lam=1.0
L=lam*T
Lam2=sym(np.einsum('abef,efcd->abcd',L,L))/8
anti=np.einsum('Aab,Bbc->ABac',th,th)+np.einsum('Bab,Abc->ABac',th,th)
A=sym(np.einsum('ABab,ABcd->abcd',anti,anti).real)/8
LamS=4*C2[0,0]*L
# project onto T
proj=lambda X: np.sum(X*T)/np.sum(T*T)
a=proj(Lam2); bb=3*proj(LamS); c=3*proj(A)
print("16pi^2 beta_lam = %.4f lam^2 - %.4f g^2 lam + %.4f g^4"%(a,bb,c))
# residual check that each term is proportional to T
for X in (Lam2,LamS,A): print(" residual",np.abs(X-proj(X)*T).max())
# x = lam/g^2 fixed points: a x^2 + (2 b0 - bb) x + c = 0
disc=(2*b0-bb)**2-4*a*c
print("2b0-b =",2*b0-bb," discriminant =",disc)
print("real AF ratio exists:",disc>=0 and (2*b0-bb)<0)
