# Quadratic spectrum of the SU(2) Wilson magnetic energy beta*sum_p (1 - 1/2 Re tr(z_p U_p)) on a spatial L^3 torus with 't Hooft twist m=(1,1,1),
# around the twisted flat connection U_i(x) = Gamma_i on wrapping links (x_i = L-1), 1 elsewhere; Gamma = (i s1, i s2, i s3) anticommute.
# z_p = -1 on plaquettes with x_i = x_j = L-1 in plane (i,j). Horizontal (gauge-orthogonal) spectrum vs the analytic prediction
# (beta/4) * khat^2, khat^2 = sum_i 4 sin^2(k_i/2), color a periodic in direction a and antiperiodic in the other two; 2 transverse modes per k.
import numpy as np, sys
L=int(sys.argv[1]); beta=1.0; D=3; V=L**D
def qmul(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3=b
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0])
def qc(a): return np.stack([a[0],-a[1],-a[2],-a[3]])
def qexp(x):
    n=np.sqrt((x**2).sum(0)); s=np.where(n>1e-14, np.sin(n/2)/np.where(n>1e-14,n,1), 0.5)
    return np.concatenate([np.cos(n/2)[None], s*x])
shape=(L,)*D; X=np.indices(shape)
U=np.zeros((D,4)+shape); U[:,0]=1
for i in range(D):
    G=np.zeros(4); G[1+i]=1.0          # quaternion unit = i*sigma_i up to convention; units anticommute
    m=(X[i]==L-1); U[i][:,m]=G[:,None]
z={}
for i in range(D):
    for j in range(i+1,D): z[(i,j)]=np.where((X[i]==L-1)&(X[j]==L-1),-1.0,1.0)
sh=lambda a,mu,d: np.roll(a,-d,axis=mu-len(shape)) if False else np.roll(a,-d,axis=a.ndim-D+mu)
sites=np.arange(V).reshape(shape)
# check flatness: z_p * U_p == 1 everywhere
for (i,j),zz in z.items():
    Up=qmul(qmul(U[i],sh(U[j],i,1)),qmul(qc(sh(U[i],j,1)),qc(U[j])))
    assert np.allclose(zz*Up[0],1), (i,j)
E=D*V; H=np.zeros((3*E,3*E)); h=1e-4
for (i,j),zz in z.items():
    Ls=[U[i],sh(U[j],i,1),sh(U[i],j,1),U[j]]; ids=[i*V+sites, j*V+sh(sites,i,1), i*V+sh(sites,j,1), j*V+sites]
    Ls=[l.reshape(4,-1) for l in Ls]; ids=[q.reshape(-1) for q in ids]; zf=zz.reshape(-1); P=Ls[0].shape[1]
    def f(x):
        q=[qmul(qexp(x[3*k:3*k+3]),Ls[k]) for k in range(4)]
        return zf*qmul(qmul(q[0],q[1]),qmul(qc(q[2]),qc(q[3])))[0]
    for a in range(12):
        for b in range(a,12):
            def e(sa,sb):
                x=np.zeros((12,P)); x[a]+=sa*h; x[b]+=sb*h; return f(x)
            v=-beta*(e(1,1)-e(1,-1)-e(-1,1)+e(-1,-1))/(4*h*h)
            ga=3*ids[a//3]+a%3; gb=3*ids[b//3]+b%3
            np.add.at(H,(ga,gb),v)
            if a!=b: np.add.at(H,(gb,ga),v)
# gauge directions X_{x,mu} = w_x - Ad(U_{x,mu}) w_{x+mu}
Gm=np.zeros((3*E,3*V))
for mu in range(D):
    Um=U[mu].reshape(4,-1); xs=sites.reshape(-1); xp=sh(sites,mu,1).reshape(-1)
    for a in range(3):
        ep=qexp(1e-6*np.eye(3)[a][:,None]*np.ones((3,V)))
        Ad=qmul(qmul(Um,ep),qc(Um))[1:]/np.sin(0.5e-6)
        for b in range(3):
            Gm[3*(mu*V+xs)+b,3*xs+a]+=(a==b); Gm[3*(mu*V+xs)+b,3*xp+a]+=-Ad[b]
sv=np.linalg.svd(Gm,compute_uv=False)
Q,_=np.linalg.qr(Gm); Bh=np.linalg.svd(np.eye(3*E)-Q@Q.T)[0][:,:3*E-3*V]
w=np.sort(np.linalg.eigvalsh(Bh.T@H@Bh))
# analytic
pred=[]
for a in range(3):
    ks=[]
    for d in range(3):
        n=np.arange(L); ks.append(2*np.pi*n/L if d==a else 2*np.pi*(n+0.5)/L)
    K=np.meshgrid(*ks,indexing='ij'); kh=sum(4*np.sin(k/2)**2 for k in K).ravel()
    pred+= list(np.repeat(kh,2))
pred=np.sort(beta/4*np.array(pred))
print(f"L={L}: min gauge singular value {sv.min():.3e} (no gauge zero mode = isolated flat connection)")
print(f"  horizontal Hessian: min {w.min():.6f}  #neg {(w< -1e-9).sum()}  analytic min {pred.min():.6f} = 2 beta sin^2(pi/2L) = {2*beta*np.sin(np.pi/(2*L))**2:.6f}")
print(f"  max |numeric - analytic| over the full sorted spectrum: {np.abs(w-pred).max():.2e}  (dims {len(w)} vs {len(pred)})")
print(f"  omega_min * L in continuum units (omega = khat/a, P = L a): {np.sqrt(8)*L*np.sin(np.pi/(2*L)):.5f}  (limit sqrt2*pi = {np.sqrt(2)*np.pi:.5f}; bound 2*sqrt2 = {2*np.sqrt(2):.5f})")
