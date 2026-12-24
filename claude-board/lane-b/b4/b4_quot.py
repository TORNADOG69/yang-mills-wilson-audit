# Quotient Bakry-Emery tensor along worst horizontal directions (Besse 9.36 + pushforward density e^{-beta S} vol(orbit)):
#   BE_B(X,X) = <X,(beta Hess S + Ric_M)X> + 2|A_X|^2 + |T X|^2    (the mean-curvature / orbit-volume terms cancel exactly)
# Levi-Civita in the right-invariant frame: nabla_X Y = D_X Y - (1/2) X x Y per link (sign fixed by the flow-commutator check).
import sys
beta=float(sys.argv[1]); seed=int(sys.argv[2]); nv=int(sys.argv[3])
sys.argv=['x',str(beta),'4','0',str(seed)]
exec(open('b4_hess.py').read().split("for s in range(150)")[0])
for s in range(170): heatbath()
print(f"beta={beta} plaq={plaq():.4f}",flush=True)
E=D*V; c=-0.5
G0=gauge_dirs(); Q,_=np.linalg.qr(G0); P=np.eye(3*E)-Q@Q.T; Pv=Q@Q.T
H=hessian(); B=np.linalg.svd(P)[0][:, :3*E-3*V]; w,Wv=np.linalg.eigh(B.T@H@B)
U0=U.copy()
def setU(X,eps):
    for mu in range(D):
        x=X.reshape(D,V,3)[mu].T.reshape((3,)+shape)*eps
        U[mu]=qmul(qexp(x),U0[mu])
def Ph_of():
    G=gauge_dirs(); Q,_=np.linalg.qr(G); return np.eye(3*E)-Q@Q.T
def cross_links(a,b):  # per-link a_l x b_l for stacked vectors (3E,) or (3E,k)
    A=a.reshape(E,3,-1); Bm=b.reshape(E,3,-1); return np.cross(A,Bm,axis=1).reshape(3*E,-1)
h=1e-5
# derivative of G along each gauge direction g_a (needed for T): DG[a] = d/de G(exp(e g_a) U)
Gam=G0.T@G0; ev,EV=np.linalg.eigh(Gam); Gm12=EV@np.diag(ev**-0.5)@EV.T
dirs=[B@Wv[:,k] for k in range(nv)]
S=[np.zeros((3*V,3*V)) for _ in range(nv)]
for a in range(3*V):
    ga=G0[:,a]
    setU(ga,h); Gp=gauge_dirs(); setU(ga,-h); Gm=gauge_dirs(); U[:]=U0
    DGa=(Gp-Gm)/(2*h)                       # (3E,3V): column b = D_{g_a}(G e_b)
    nab=DGa + c*cross_links(np.repeat(ga[:,None],3*V,1),G0)   # nabla_{g_a} g_b
    for k,X in enumerate(dirs): S[k][a]=X@nab
for k,X in enumerate(dirs):
    lam=w[k]+0.5
    setU(X,h); Pp=Ph_of(); setU(X,-h); Pm=Ph_of(); U[:]=U0
    DP=(Pp-Pm)/(2*h); Ad=np.zeros((3*E,3*E))
    Xl=X.reshape(E,3)
    for l in range(E):
        a=Xl[l]; Ad[3*l:3*l+3,3*l:3*l+3]=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]])
    A2=np.linalg.norm(Pv@(DP+c*Ad)@P)**2
    Sk=S[k]; asym=np.abs(Sk-Sk.T).max()/max(np.abs(Sk).max(),1e-30)
    T2=np.linalg.norm(Gm12@(0.5*(Sk+Sk.T))@Gm12)**2
    print(f"dir {k}: horiz (beta Hess S + Ric) {lam:.3f}  2|A_X|^2 {2*A2:.3f}  |T X|^2 {T2:.3f}  (II asym rel {asym:.1e})  ->  BE_B(X,X) = {lam+2*A2+T2:.3f}",flush=True)
