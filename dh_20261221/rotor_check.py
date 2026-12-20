# CHECK (not proof): U(1) rotor chain toy for derivative bounds of the two-cut forecast h=E[S|theta_0,theta_H].
# Transfer T(x,y)=exp(b cos(x-y) + (b a/2)(cos x+cos y)) dtheta on a grid; ring of period P=2H; cuts at 0 and H.
# Source S = centered cos(theta_r) at slice r in arc 1. Derivative X = d/dtheta_0 (unit generator).
import numpy as np, sys
def run(b,a,H,r,n):
    th=np.arange(n)*2*np.pi/n; dth=2*np.pi/n
    D=th[:,None]-th[None,:]
    E=b*(np.cos(D)-1)+(b*a/2)*(np.cos(th)[:,None]+np.cos(th)[None,:]-2)
    T=np.exp(E)*dth
    f=-b*np.sin(D)-(b*a/2)*np.sin(th)[:,None]        # d/dx0 log T(x0,x1)
    fp=-b*np.cos(D)-(b*a/2)*np.cos(th)[:,None]
    Tx=T*f; Txx=T*(f**2+fp)
    def mp(k):
        M=np.eye(n); B=T.copy(); kk=k
        while kk:
            if kk&1: M=M@B
            B=B@B; kk>>=1
            # renormalize
            s=np.abs(B).max(); B/=s; M/=1 if False else 1
        return M
    # use eigendecomposition (T symmetric) for powers with common scale
    w,V=np.linalg.eigh(T); w0=w.max(); w=w/w0
    pw=lambda k: (V*w**k)@V.T
    P=2*H
    Z=np.sum(w**P)
    # stationary slice marginal for centering
    marg=np.diag(pw(P)) ; marg=marg/marg.sum()
    s=np.cos(th)-np.sum(marg*np.cos(th))
    S=np.diag(s)
    K=pw(H); J=pw(r)@S@pw(H-r)
    Tn=T/w0                                            # one step, same scale
    K1=pw(H-1); J1=pw(r-1)@S@pw(H-r)
    mu=K*K.T/Z
    h=J/K
    h1=J1/K1                                           # h'(theta1,thetaH)
    # derivatives in theta0 (rows), exact via kernel
    Txn=Tx/w0; Txxn=Txx/w0
    N=Tn@J1; Dd=Tn@K1                                  # Dd == K
    Nx=Txn@J1; Dx=Txn@K1; Nxx=Txxn@J1; Dxx=Txxn@K1
    hx=(Nx-h*Dx)/Dd; hxx=(Nxx-2*hx*Dx-h*Dxx)/Dd
    nh=np.sum(mu*h**2); nhx=np.sum(mu*hx**2); nhxx=np.sum(mu*hxx**2)
    # triple law theta0,theta1,thetaH: Tn[0,1] K1[1,H] K[H,0] / Z
    W=Tn[:,:,None]*K1[None,:,:]*K.T[:,None,:]/Z        # indices (0,1,H)
    nh1=np.sum(W*h1[None,:,:]**2)
    inn=np.sum(W*(h1[None,:,:]-h[:,None,:])**2*np.sin(D)[:,:,None]**2)
    Mk=np.sum(W*h[:,None,:]**2*np.sin(D)[:,:,None]**2)  # marked deficit 1-t_p^2
    Mun=np.sum(W*np.sin(D)[:,:,None]**2)
    print(f"b={b:5.1f} a={a} H={H} r={r} n={n} | ||h||2={nh:.3e} eps1=(||h'||2-||h||2)/||h||2={nh1/nh-1:.4f}"
          f" | ||Xh||2/(b||h||2)={nhx/(b*nh):.4f} bound b^2*inn/(b||h||2)={b*inn/nh:.4f} b^2*eps1/b={b*(nh1/nh-1):.3f}"
          f" | ||X2h||2/(b^2||h||2)={nhxx/(b*b*nh):.4f} | b*M/||h||2={b*Mk/nh:.3f} b*E(1-t2)={b*Mun:.3f} b*inn/(eps1||h||2)={b*inn/(nh1-nh):.3f}")
    return dict(eps1=nh1/nh-1, gx=nhx/(b*nh), bound=b*inn/nh)
if __name__=="__main__":
    n=int(sys.argv[1]) if len(sys.argv)>1 else 400
    for a in [0.0,0.05]:
        for b in [4.,16.,64.]:
            for (H,r) in [(16,2),(16,8),(32,16)]:
                run(b,a,H,r,n)
