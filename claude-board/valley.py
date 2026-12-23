# M32 step: the constant-mode (valley) quantum mechanics for SU(2) on T^3 of size P, untwisted, classical part only:
# H = (g^2/(2P)) * sum_{i,a} p_{ia}^2 + (1/(g^2 P)) * V(C), V = (1/2) sum_{i<j} |C_i x C_j|^2 (su(2) cross product = commutator),
# C_i in R^3 (i = 1..3 spatial). Rescale C = g^{2/3} x: H = (g^{4/3}/P) [ (1/2) sum p_x^2 + (1/2) sum_{i<j} |x_i x x_j|^2 ],
# so E_n = (g^{4/3}/P) e_n ... wait: careful, check exponents numerically by computing e_1-e_0 of h = 1/2 p^2 + V(x).
# Here we just estimate the gap of h = -1/2 Lap + 1/2 sum_{i<j}|x_i x x_j|^2 in the gauge-invariant (rotation-singlet, W-invariant) sector
# by a variational/diagonalization on a reduced model: restrict to C_i = x_i * e_i (diagonal "box" ansatz, the
# standard 3-variable reduction of Luscher's model): V = 1/2 (x1^2 x2^2 + x2^2 x3^2 + x1^2 x3^2), with the correct measure jacobian ignored.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
n=40; Lx=6.0; x=np.linspace(-Lx,Lx,n); h=x[1]-x[0]
D2=(np.diag(-2*np.ones(n))+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1))/h**2
I=sp.eye(n); K=sp.csr_matrix(-0.5*D2)
H=sp.kron(sp.kron(K,I),I)+sp.kron(sp.kron(I,K),I)+sp.kron(sp.kron(I,I),K)
X1,X2,X3=np.meshgrid(x,x,x,indexing='ij')
V=0.5*(X1**2*X2**2+X2**2*X3**2+X1**2*X3**2)
H=H+sp.diags(V.ravel())
w=np.sort(sla.eigsh(H,k=6,sigma=0,which='LM',return_eigenvectors=False))
print("reduced 3-variable valley model h = -1/2 Lap + 1/2 sum x_i^2 x_j^2: lowest levels",np.round(w,4),"gap e1-e0 =",round(w[1]-w[0],4))
