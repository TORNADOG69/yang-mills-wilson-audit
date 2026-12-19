"""M2: nearest-neighbour Ising ladder with a slow spectator (Gibbs form, closer to #230).
Per time slice: spectator y, two-track pair (x1,x2).  Slice weight exp(h1*y*x1 + h2*y*x2 + Jr*x1*x2)
(unary fields from 'frozen staples' = h_i*y, rung coupling), bond weight
exp(Jy*y*y' + Jt*(x1*x1' + x2*x2')).  Transfer T = D^1/2 (A_Jy x A_Jt x A_Jt) D^1/2, symmetric PSD,
hence reflection positive.  Source G = x1 - x2 (odd under the global flip; mean zero).
Spectrum via mpmath at 50 digits (error << effects shown)."""
import mpmath as mp, numpy as np, itertools, math
mp.mp.dps=120
H1,H2,JR,JT=1.0,0.6,0.5,0.5
h1,h2,Jr,Jt=mp.mpf(H1),mp.mpf(H2),mp.mpf(JR),mp.mpf(JT)
S=list(itertools.product((1,-1),repeat=3))  # (y,x1,x2)
def A(J): return mp.matrix([[mp.e**J,mp.e**-J],[mp.e**-J,mp.e**J]])
def kron(*Ms):
    out=mp.matrix([[1]])
    for M in Ms:
        R=mp.matrix(out.rows*M.rows,out.cols*M.cols)
        for i in range(out.rows):
            for j in range(out.cols):
                for k in range(M.rows):
                    for l in range(M.cols): R[i*M.rows+k,j*M.cols+l]=out[i,j]*M[k,l]
        out=R
    return out
def slice_w(y,x1,x2): return mp.e**(h1*y*x1+h2*y*x2+Jr*x1*x2)
def transfer(Jy):
    M=kron(A(Jy),A(Jt),A(Jt)); T=mp.matrix(8,8)
    for i,s in enumerate(S):
        for j,t in enumerate(S): T[i,j]=mp.sqrt(slice_w(*s))*M[i,j]*mp.sqrt(slice_w(*t))
    return T
G=[s[1]-s[2] for s in S]

def ordered_limit(Jy,b=1,ks=(1,5,10,20,40,80)):
    T=transfer(Jy); E,V=mp.eigsy(T)
    lam=[E[i] for i in range(8)]; assert min(lam)>0          # PSD (strictly)
    order=sorted(range(8),key=lambda i:-lam[i]); i0=order[0]
    v0=[V[r,i0] for r in range(8)]
    w=[];r=[]
    for j in order[1:]:
        vj=[V[rr,j] for rr in range(8)]
        w.append(mp.fsum(v0[a]*G[a]*vj[a] for a in range(8))**2); r.append(lam[j]/lam[i0])
    B=lambda n: mp.fsum(wi*ri**n for wi,ri in zip(w,r))
    F=lambda n: B(n-b)+B(n+b)-2*B(n)
    # slow pair = largest r with nonzero weight
    js=max((j for j in range(7) if w[j]>mp.mpf(10)**-90),key=lambda j:r[j])
    slowF=lambda n: w[js]*r[js]**(n-b)*(1-r[js]**b)**2
    rows=[(k,F(b+k*b+b)/F(b+k*b),slowF(b+k*b)/F(b+k*b)) for k in ks]
    # monotone ratio (log-convexity) on a grid
    rs=[F(n+b)/F(n) for n in range(b,b+200*b,b)]
    assert all(rs[i]<=rs[i+1]*(1+mp.mpf(10)**-90) for i in range(len(rs)-1))
    return r[js], w[js]/mp.fsum(w), slowF(b)/F(b), rows

def proj_diam(M):
    n=M.shape[0]; best=0.0
    for i in range(n):
        for j in range(n):
            for k in range(n):
                for l in range(n):
                    best=max(best,abs(math.log(M[i,k]*M[j,l]/(M[i,l]*M[j,k]))))
    return best
def cond_kernel(y,yp):
    hf=lambda y,x1,x2: math.exp(0.5*(H1*y*x1+H2*y*x2+JR*x1*x2))
    X=list(itertools.product((1,-1),repeat=2))
    return np.array([[hf(y,*u)*math.exp(JT*(u[0]*v[0]+u[1]*v[1]))*hf(yp,*v) for v in X] for u in X])

def cross_odds(lmax=11):
    Ks={(y,yp):cond_kernel(y,yp) for y in (1,-1) for yp in (1,-1)}
    out=[]
    for l in range(1,lmax+1):
        best=0.0
        for ys in itertools.product((1,-1),repeat=l+1):
            M=np.eye(4)
            for t in range(l): M=M@Ks[(ys[t],ys[t+1])]; M/=M.max()
            best=max(best,proj_diam(M))
        out.append(best)
    return out

def decomposition(Jy,T=14,t0=3,ns=(1,2,4,6,8)):
    """open chain of T slices; enumerate spectator paths; split Cov(G_t0,G_t0+n) into
    E Cov(.|y) and Cov(E[.|y],E[.|y])."""
    Ks={(y,yp):cond_kernel(y,yp) for y in (1,-1) for yp in (1,-1)}
    X=list(itertools.product((1,-1),repeat=2)); g=np.array([u[0]-u[1] for u in X],float)
    # include slice weights at ends: cond_kernel uses sqrt slice weights at both ends; add missing halves
    hf=lambda y: np.array([math.exp(0.5*(H1*y*u[0]+H2*y*u[1]+JR*u[0]*u[1])) for u in X])
    acc={n:[0.0,0.0,0.0] for n in ns}; Ztot=0.0
    for ys in itertools.product((1,-1),repeat=T):
        wy=math.exp(Jy*sum(ys[t]*ys[t+1] for t in range(T-1)))
        fw=[hf(ys[0])]
        for t in range(T-1): fw.append(fw[-1]@Ks[(ys[t],ys[t+1])])
        bw=[None]*T; bw[T-1]=hf(ys[T-1])
        for t in range(T-2,-1,-1): bw[t]=Ks[(ys[t],ys[t+1])]@bw[t+1]
        Zy=float(fw[t0]@bw[t0])
        m0=float((fw[t0]*g)@bw[t0])/Zy
        W=wy*Zy; Ztot+=W
        for n in ns:
            t1=t0+n
            mn=float((fw[t1]*g)@bw[t1])/Zy
            # joint: fw[t0]*g, propagate to t1
            v=fw[t0]*g
            for t in range(t0,t1): v=v@Ks[(ys[t],ys[t+1])]
            j=float((v*g)@bw[t1])/Zy
            acc[n][0]+=W*j; acc[n][1]+=W*m0*mn; acc[n][2]+=W*(j-m0*mn)
    return [(n,acc[n][0]/Ztot,acc[n][1]/Ztot,acc[n][2]/Ztot) for n in ns]

if __name__=="__main__":
    print("== M2 ordered limit, b=1 (G=x1-x2, h1=1.0, h2=0.6, Jr=Jt=0.5) ==")
    for Jy in ('1','2','3','4','5'):
        rs,wfrac,sl0,rows=ordered_limit(mp.mpf(Jy))
        print(f"Jy={Jy}: slow ratio r_s={mp.nstr(rs,8)} (lim q), slow weight in B(0)={mp.nstr(wfrac,3)}, slow frac at D0={mp.nstr(sl0,3)}")
        print("    "+" ".join(f"k={k}: q={mp.nstr(q,6)} sf={mp.nstr(f,4)}" for k,q,f in rows))
    print("== #230-style sup log cross-odds of l-step conditional ladder bridge, all spectator histories ==")
    co=cross_odds(11)
    print(" ".join(f"l={i+1}:{c:.3e}" for i,c in enumerate(co)))
    print("   ratios:"," ".join(f"{co[i+1]/co[i]:.3f}" for i in range(len(co)-1)))
    print("== Cov split, open chain T=14, Jy=2 ==")
    for n,tot,fo,cc in decomposition(2.0):
        print(f"n={n}: Cov={tot:.4e}  forecast={fo:.4e}  E Cov(.|E)={cc:.4e}  forecast share={fo/tot:.4f}")
    print("M2 DONE")
