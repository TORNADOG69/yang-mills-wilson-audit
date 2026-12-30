"""E13 comparator: free field on a p^3 x P torus (P = p), exactly solvable.
B_i = linear local source at time tau+i*delta. Computes Dot's D_N = G_I - G_C0, E_N = G_I - G_C', M_N = G_C', L_N = G_C0 (cuts I=(s,H), C0=(0,H), C'=(s,H+s), delta=2s)."""
import mpmath as mp, numpy as np, sys
from collections import Counter
mp.mp.dps=40
def shells(P,kmax):
    n=int(kmax*P/(2*np.pi)); r=np.arange(-n,n+1); a=(r[:,None,None]**2+r[None,:,None]**2+r[None,None,:]**2).ravel(); v,c=np.unique(a,return_counts=True); return [(int(x),int(y)) for x,y in zip(v,c) if 0<x<=n*n]
def run(P,mass,tau,s=.5,N=2,kmax=5.,quad=False):
    H=P/2; d=2*s; GI,GC0,GC1,hank=[mp.zeros(N+1) for _ in range(4)]
    for r2,mult in shells(P,kmax):
        k2=r2*(2*np.pi/P)**2; w=mp.sqrt(k2+mass**2); wt=mult*k2*mp.exp(-k2/2)/P**3
        c=lambda t:(lambda u:(mp.exp(-w*u)+mp.exp(-w*(P-u)))/(1-mp.exp(-w*P))/(2*w))(mp.mpf(t)%P)
        def gram(x,y,G):
            S=mp.matrix([[c(0),c(y-x)],[c(y-x),c(0)]]); Si=S**-1; U=[mp.matrix([c(tau+i*d-x),c(y-tau-i*d)]) for i in range(N+1)]
            for i in range(N+1):
                for j in range(N+1): G[i,j]+=wt*(U[i].T*Si*U[j])[0]
        gram(s,H,GI);gram(0,H,GC0);gram(s,H+s,GC1)
        for i in range(N+1):
            for j in range(N+1): hank[i,j]+=wt*c(2*tau+(i+j)*d)
    if quad: # bilinear source X1*X2 of two independent components: conditional expectations factorize, Grams multiply entrywise
        GI,GC0,GC1,hank=[mp.matrix(N+1,N+1)+mp.matrix([[G[i,j]**2 for j in range(N+1)] for i in range(N+1)]) for G in (GI,GC0,GC1,hank)]
    D=GI-GC0;E=GI-GC1
    def ev(A,B): # extreme eigenvalues of B^-1/2 A B^-1/2
        Lc=mp.cholesky(B); X=Lc**-1; e=mp.eigsy(X*A*X.T,eigvals_only=True); return min(e),max(e)
    return dict(chk=float(mp.norm(GC0-hank)/mp.norm(hank)),EoverD=float(ev(E,D)[1]),DoverM=float(ev(D,GC1)[0]),LoverM=float(ev(GC0,GC1)[1]),E00=float(E[0,0]/GC1[0,0]))
if __name__=="__main__":
    for mass in (0,1):
        for tau in (2,4,8):
            for N in (0,2):
                for P in (32,64,128):
                    if tau+N>P/4: continue
                    print("mass",mass,"tau",tau,"N",N,"P",P,{k:float("%.3g"%v) for k,v in run(P,mass,tau,N=N).items()})
