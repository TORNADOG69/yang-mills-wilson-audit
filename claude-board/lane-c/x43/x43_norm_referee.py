# free lattice scalar, A = sum_x phi_x^2 (zero momentum). Per-mode factorization: U = sum_k U_k prod_{j!=k} Z_j(N), N = l+s+2b.
import numpy as np
def single(w,c,nmax,b,s,l,pair):
    a1=np.diag(np.sqrt(np.arange(1,nmax+1)),1)
    if pair:
        I=np.eye(nmax+1); a=np.kron(a1,I); bb=np.kron(I,a1); H=w*(a.T@a+bb.T@bb); A=c*(a@bb+a.T@bb.T)
    else:
        a=a1; H=w*a.T@a; A=c*(a@a+a.T@a.T)
    E=np.diag(H); Tb=np.diag(np.exp(-b*E)); D=Tb@A-A@Tb; Ds=D.T
    e=lambda x: np.diag(np.exp(-x*E))
    U=np.trace(e(l)@D@e(s)@Ds); V=(D@e(s)@Ds)[0,0]; Z=np.exp(-(l+s+2*b)*E).sum()
    return U,V,Z
def run(P,m,b,s,l,nmax=8):
    k=2*np.pi*np.arange(P)/P; sh=4*np.sin(k/2)**2
    ks=[(i,j,q) for i in range(P) for j in range(P) for q in range(P)]
    seen=set(); groups={}
    for (i,j,q) in ks:
        if (i,j,q) in seen: continue
        mi=((-i)%P,(-j)%P,(-q)%P); seen.add((i,j,q)); seen.add(mi)
        w2=m*m+sh[i]+sh[j]+sh[q]; w=2*np.arcsinh(np.sqrt(w2)/2); pair = mi!=(i,j,q)
        key=(round(w,10),pair); groups[key]=groups.get(key,0)+1
    lnZ=0; Uz=0; Vs=0
    for (w,pair),mult in groups.items():
        c=1/(2*w)* (2 if pair else 1)
        U,V,Z=single(w,c,nmax,b,s,l,pair)
        lnZ+=mult*np.log(Z); Uz+=mult*U/Z; Vs+=mult*V
    Z=np.exp(lnZ); Vl=None
    return Uz/Vs, lnZ, Vs
for P in [4,6,8,12,16]:
    r,lnZ,Vs=run(P,0.5,1.0,2.0,3.0)
    # R/V_s >= Z-1 roughly; U/(Z V_s) is the normalized ratio
    print(f"P={P}: lnZ(N)={lnZ:.3f}  Z-1={np.expm1(lnZ):.3e}  U/(Z V_s)={r:.4f}  V_s/P^3={Vs/P**3:.4e}")
