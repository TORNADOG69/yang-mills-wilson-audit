"""M175 checks on exact finite rings (random strictly positive symmetric PSD transfers, 3 states).
1 only the end slices of a window matter; 2 the subadditivity chain used for windows;
3 TrueMasks' window formula I(win;win) - I(X;Y) = 2[f(L-2)-f(L)-f(P-2)+f(P)]."""
import numpy as np, itertools
rng=np.random.default_rng(7); q=3
def H(p): p=p[p>1e-300]; return -(p*np.log(p)).sum()
def run(P):
    G=rng.random((q,q))+.05; T=G@G.T; T/=np.linalg.eigvalsh(T)[-1]; L=P//2
    j=np.ones((q,)*P)
    for i in range(P):
        s=[1]*P; a,b=i,(i+1)%P; M=T if a<b else T.T; s[a]=q; s[b]=q; j=j*M.reshape(s)
    Z=np.trace(np.linalg.matrix_power(T,P)); assert abs(j.sum()/Z-1)<1e-12; j/=Z
    def ent(S): 
        S=sorted({x%P for x in S}); return H(j.sum(tuple(i for i in range(P) if i not in S)).ravel())
    def I(A,B): return ent(A)+ent(B)-ent(list(A)+list(B))
    A=[-1,0,1]; B=[L-1,L,L+1]
    e1=abs(I(A,B)-I([-1,1],[L-1,L+1]))
    chain=sum(ent([x]) for x in(-1,1))-(ent([-1,1]+B)-ent([1]+B))-(ent([1]+B)-ent(B))
    def K(t): return np.linalg.matrix_power(T,t)
    mu=np.diag(K(P))/Z
    def f(t):   # E log K_t(X,X_t)/sqrt(mu mu) on the length-P ring
        pt=K(t)*K(P-t).T/Z if t<P else np.diag(np.diag(K(P)))/Z
        with np.errstate(divide='ignore',invalid='ignore'):
            v=np.where(pt>0,pt*np.log(K(t)/np.sqrt(np.outer(mu,mu))),0)
        return v.sum()
    e3=abs(I(A,B)-I([0],[L])-2*(f(L-2)-f(L)-f(P-2)+f(P)))
    return e1,chain-I(A,B),e3
for P in (6,8,10):
    r=np.array([run(P) for _ in range(6)]); print(f"P={P}: end-slice error {r[:,0].max():.1e}, chain slack min {r[:,1].min():.2e} (>=0), window formula error {r[:,2].max():.1e}")
