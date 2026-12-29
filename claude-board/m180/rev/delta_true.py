# True Delta in the free comparator for a rotation of the cut X by u in one transverse mode (one colour):
# Delta = log K_L(x+u,y)K_L(x,z)/(K_L(x,y)K_L(x+u,z)) = beta*B_L*u*(y-z). Exact Var under the quartet law W (P=4L).
import numpy as np
def chain_B(s,L):   # off-diagonal coefficient of L-step kernel (beta=1) via Schur complement of open chain
    n=L+1; Q=np.diag([2+s]*n)-np.diag([1]*(n-1),1)-np.diag([1]*(n-1),-1)
    Q[0,0]=Q[-1,-1]=1+s/2   # each endpoint's site term shared half with the neighbouring kernel
    inner=list(range(1,n-1)); ends=[0,n-1]
    if inner: Q=Q[np.ix_(ends,ends)]-Q[np.ix_(ends,inner)]@np.linalg.solve(Q[np.ix_(inner,inner)],Q[np.ix_(inner,ends)])
    else: Q=Q[np.ix_(ends,ends)]
    return -Q[0,1]
print("  L   s_low   B_L(schur)  sinhE/sinh(LE)   kappa=VarDelta*L/(beta u^2)  VarDelta/(beta Lam^2 om^2)")
for L in [4,8,16,32,64]:
    W=4*L; P=4*L; s=2-2*np.cos(2*np.pi/W); E=np.arccosh(1+s/2); rho=np.exp(-E)
    B=chain_B(s,L); Bf=np.sinh(E)/np.sinh(L*E)
    G=lambda t:(rho**t+rho**(P-t))/((1-rho**P)*2*np.sinh(E))
    var_yz=2*(G(0)-G(2*L))         # beta=1 units
    kappa=B**2*var_yz*L             # Var Delta = beta * B^2 u^2 * var_yz  (beta^2 B^2 u^2 * var/beta)
    print(f"{L:3d}  {s:.5f}  {B:.6f}   {Bf:.6f}        {kappa:.4f}                   {4*kappa:.4f}")
