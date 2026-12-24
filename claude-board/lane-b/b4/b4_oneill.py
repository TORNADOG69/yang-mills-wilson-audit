# Quotient Bakry-Emery along the worst horizontal directions: R(v) = <v,(beta Hess S + Ric)v> + 3 sum_j |A_v E_j|^2 (O'Neill),
# an upper bound on lambda_min of the quotient Bakry-Emery tensor. Both signs of the connection term reported (max used).
import sys
beta=float(sys.argv[1]); seed=int(sys.argv[2]); nv=int(sys.argv[3])
sys.argv=['x',str(beta),'4','0',str(seed)]
exec(open('b4_hess.py').read().split("for s in range(150)")[0])
for s in range(170): heatbath()
print(f"beta={beta} plaq={plaq():.4f}",flush=True)
E=D*V
def Ph_of():
    G=gauge_dirs(); Q,_=np.linalg.qr(G); return np.eye(3*E)-Q@Q.T
H=hessian(); P=Ph_of(); Pv=np.eye(3*E)-P
B=np.linalg.svd(P)[0][:, :3*E-3*V]; w,Wv=np.linalg.eigh(B.T@H@B)
U0=U.copy()
def setU(X,eps):
    global U
    for mu in range(D):
        x=X.reshape(D,V,3)[mu].T.reshape((3,)+shape)*eps
        U[mu]=qmul(qexp(x),U0[mu])
def adv(v):
    # matrix y -> per-link v_l x y_l
    M=np.zeros((3*E,3*E)); vv=v.reshape(E,3)
    for l in range(E):
        a=vv[l]; C=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]); M[3*l:3*l+3,3*l:3*l+3]=C
    return M
for k in range(nv):
    v=B@Wv[:,k]; lam=w[k]+0.5
    h=1e-5; setU(v,h); Pp=Ph_of(); setU(v,-h); Pm=Ph_of(); U=U0.copy()
    DP=(Pp-Pm)/(2*h); A=adv(v)
    gains=[3*np.linalg.norm(Pv@(DP+s*0.5*A)@P)**2 for s in (1,-1)]
    print(f"dir {k}: horizontal BE eig {lam:.3f}  O'Neill 3|A_v|^2 = {gains[0]:.3f} / {gains[1]:.3f}  ->  R(v) <= {lam+max(gains):.3f}",flush=True)
