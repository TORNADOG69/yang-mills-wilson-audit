import sys; sys.argv=['x','1.0','4','0','3']
exec(open('b4_hess.py').read().split("for s in range(150)")[0])
for s in range(40): heatbath()
# gradient of S by finite differences in link coords; check G^T grad = 0
E=D*V
def S():
    s=0
    for mu in range(D):
        for nu in range(mu+1,D):
            s+=qmul(qmul(U[mu],sh(U[nu],mu,1)),qmul(qc(sh(U[mu],nu,1)),qc(U[nu])))[0].sum()
    return -s
rng2=np.random.default_rng(5); G=gauge_dirs()
w=rng2.normal(size=3*V); X=G@w
h=1e-5; U0=U.copy()
def apply(X,eps):
    global U
    U=U0.copy()
    for mu in range(D):
        x=X.reshape(D,V,3)[mu].T.reshape((3,)+shape)*eps
        U[mu]=qmul(qexp(x),U0[mu])
dS=(lambda: (apply(X,h),S())[1])()-(lambda: (apply(X,-h),S())[1])()
print("directional derivative of S along gauge direction (should be ~0):",dS/(2*h))
Y=rng2.normal(size=3*E)
dSy=(lambda: (apply(Y,h),S())[1])()-(lambda: (apply(Y,-h),S())[1])()
print("along random direction (scale):",dSy/(2*h))
# identity config: Hessian kernel = gauge dirs
U=np.zeros((D,4)+shape); U[:,0]=1
H=hessian(); w=np.linalg.eigvalsh(H); print("identity: min eig",w.min()," #zero",(abs(w)<1e-6).sum()," expected 3V-3 =",3*V-3)
