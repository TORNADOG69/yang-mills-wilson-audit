"""E17: Dot's signed defect Delta = D - L on finite chains: identity, one-sided bound Delta <= M^2 sqrt(chi), sign for one-endpoint and PSD-square amplitudes; conditional correlation bound; Gaussian bridge factor r/L."""
import numpy as np
rng=np.random.default_rng(5); mp=np.linalg.matrix_power; bad=0; w1=w2=w3=-9; low=0
for k in range(1500):
    n=rng.integers(2,7); A=rng.random((n,n))**rng.integers(1,5)+1e-3; T=A@A.T; T/=np.linalg.eigvalsh(T)[-1]; H=int(rng.integers(2,9)); d=int(rng.integers(1,H)); P=2*H; Z=lambda m:np.trace(mp(T,m))
    Kp,Km=mp(T,H+d),mp(T,H-d); f=rng.normal(size=(n,n)); N=lambda R:(R**2*Kp*Kp).sum()/Z(P)-(R**2*Kp*Km).sum()/Z(P)       # Delta for amplitude r=R at the moved cut
    # identity from the source kernel M: r=(T^d M)/K_{H+d}
    M=f; r=mp(T,d)@M/Kp; F=(M**2).sum()/Z(P); D=F-(r**2*Kp*Km).sum()/Z(P); Ls=F-((mp(T,d)@M)**2).sum()/Z(P); bad=max(bad,abs((D-Ls-N(r))/F))
    chi=max(Z(P+2*d)*Z(P-2*d)/Z(P)**2-1,0); R=rng.uniform(-1,1,(n,n)); w1=max(w1,N(R)-np.sqrt(chi)*(R**2).max()); low=min(low,N(R))
    sg=rng.choice([-1,1],(n,n)); w2=max(w2,N(sg*rng.random(n)[:,None]),N(sg*rng.random(n)[None,:])); B=rng.normal(size=(n,n)); S=B@B.T; w3=max(w3,((S*Kp*Kp).sum()-(S*Kp*Km).sum())/Z(P)/abs(S).max())
print("identity error %.1e; max(Delta - M^2 sqrt chi) %.2e (<=0); one-endpoint |r|: max Delta %.1e (<=0); PSD r^2: max Delta %.1e (<=0); most negative Delta %.2f"%(bad,w1,w2,w3,low))
# conditional maximal correlation: E(f) <= G_I - |P_near f|^2 <= rho^2 (|P_{X,Z} f|^2-|P_X f|^2), circle X=0, Z=r, Y=L, period P
def rho2(T,r,L,P):
    n=len(T); out=0
    for x in range(n):
        J=mp(T,r)[x][:,None]*mp(T,L-r)*mp(T,P-L)[:,x][None,:]; J/=J.sum(); a,b=J.sum(1),J.sum(0); out=max(out,np.linalg.svd(J/np.sqrt(np.outer(a,b)))[1][1]**2)
    return out
A=rng.random((5,5)); T=A@A.T; T=.97*np.eye(5)+.03*T/np.linalg.eigvalsh(T)[-1]; T/=np.linalg.eigvalsh(T)[-1]
print("chain rho^2 for L=10,20,40,80,160 (r=4, P=2L):",["%.1e"%rho2(T,4,L,2*L) for L in (10,20,40,80,160)])
w=np.logspace(-6,1.5,400); s=np.sinh; worst=0
for P in (20.,40.,80.):
    for r in (1.,2.,5.):
        for L in (r+1,P/4,P/2,P-1):
            if L>r: ww=w[w*P<600]; worst=max(worst,(s(ww*r)*s(ww*(P-L))/(s(ww*(P-r))*s(ww*L))/(r/L)).max())
print("Gaussian bridge: max over frequencies of rho^2/(r/L) = %.4f (<=1)"%worst)
