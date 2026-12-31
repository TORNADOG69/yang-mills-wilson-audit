"""E52: does one bad ball of links spoil a coarse plaquette? SU(2), d = 4, blocks of side b.
Fine field: all links 1 (or small noise) except links with an end within distance rho of a chosen site, which are Haar random.
line: V = product of links along the line from the corner. frames: block Landau frames (truncated functional), then projected mean.
Prints the angle of the coarse plaquette in the 1,2 plane (0 = perfect), worst of several draws, for the ball at a corner y and at a block centre."""
import numpy as np,itertools,sys
rng=np.random.default_rng(1)
def mul(a,b):
    a0,a1,a2,a3=np.moveaxis(a,-1,0);b0,b1,b2,b3=np.moveaxis(b,-1,0)
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0],-1)
inv=lambda a:a*np.array([1,-1,-1,-1.])
nrm=lambda a:a/np.linalg.norm(a,axis=-1,keepdims=True)
def field(b,centre,rho,eps):
    s=(2*b,2*b,b,b); L=s   # region: 2x2 blocks in plane 12, one block thick; lines from a block stay inside for the plaquette (periodic wrap elsewhere is not used)
    L=(3*b,3*b,b,b)
    U=nrm(np.concatenate([np.ones(L+(4,1)),eps*rng.normal(size=L+(4,3))],-1))
    X=np.stack(np.meshgrid(*[np.arange(n) for n in L],indexing='ij'),-1)
    for m in range(4):
        e=np.eye(4,dtype=int)[m]
        bad=(abs(X-centre).max(-1)<=rho)|(abs(X+e-centre).max(-1)<=rho)
        U[...,m,:][bad]=nrm(rng.normal(size=(bad.sum(),4)))
    return U
def frame(U,b,o,sweeps=300,u0=.3):
    B=U[o[0]:o[0]+b,o[1]:o[1]+b,o[2]:o[2]+b,o[3]:o[3]+b]
    g=nrm(rng.normal(size=B.shape[:4]+(4,)))*0+np.array([1.,0,0,0]); par=np.indices((b,)*4).sum(0)%2
    best=None
    for start in range(3):
        g=np.tile(np.array([1.,0,0,0]),B.shape[:4]+(1,)) if start==0 else nrm(rng.normal(size=B.shape[:4]+(4,)))
        for t in range(sweeps):
            for c in(0,1):
                F=np.zeros_like(g)
                for m in range(4):
                    a=[slice(None)]*4;z=[slice(None)]*4;a[m]=slice(0,b-1);z[m]=slice(1,b);a=tuple(a);z=tuple(z)
                    u=B[a][...,m,:]; f=mul(g[z],inv(u)); w=1/(1+(2-2*(g[a]*f).sum(-1))/u0)**2 if t>30 else np.ones(g[a].shape[:-1]); F[a]+=w[...,None]*f
                    f=mul(g[a],u); w=1/(1+(2-2*(g[z]*f).sum(-1))/u0)**2 if t>30 else np.ones(g[a].shape[:-1]); F[z]+=w[...,None]*f
                k=par==c; g[k]=nrm(F[k]+1e-12)
        E=0
        for m in range(4):
            a=[slice(None)]*4;z=[slice(None)]*4;a[m]=slice(0,b-1);z[m]=slice(1,b)
            q=2-2*(mul(g[tuple(a)],B[tuple(a)][...,m,:])*g[tuple(z)]).sum(-1); E+=(q/(1+q/u0)).sum()
        if best is None or E<best[0]: best=(E,g)
    return best[1]
def lines(U,b,m,o):
    P=np.tile(np.array([1.,0,0,0]),(b,)*4+(1,))
    for t in range(b):
        sl=[slice(o[i]+(t if i==m else 0),o[i]+b+(t if i==m else 0)) for i in range(4)]; P=mul(P,U[tuple(sl)][...,m,:])
    return P
ang=lambda v:np.degrees(np.arccos(np.clip(v[0],-1,1)))
def plaq(U,b,kind):
    O=[(0,0,0,0),(b,0,0,0),(0,b,0,0),(b,b,0,0)]; V={}
    if kind=='frames': G={o:frame(U,b,o) for o in O}
    for o,m in((O[0],0),(O[1],1),(O[2],0),(O[0],1)):
        L=lines(U,b,m,o)
        if kind=='line': V[o,m]=L[0,0,0,0]
        else:
            o2=tuple(o[i]+(b if i==m else 0) for i in range(4)); g,h=G[o],G[o2]
            X=mul(mul(g,L),inv(h)).mean((0,1,2,3)); V[o,m]=mul(mul(inv(g[0,0,0,0]),nrm(X)),h[0,0,0,0])
    return ang(mul(mul(V[O[0],0],V[O[1],1]),mul(inv(V[O[2],0]),inv(V[O[0],1]))))
if __name__=="__main__":
    for rho in(0,1):
        for b in(3,4,6):
            for name,c in(('corner',(b,b,0,0)),('centre',(b//2,b//2,b//2,b//2))):
                r=[]
                for k in range(4):
                    U=field(b,np.array(c),rho,.0); r.append((plaq(U,b,'line'),plaq(U,b,'frames')))
                r=np.array(r); print(f"rho={rho} b={b} ball at {name:7s} worst angle: line {r[:,0].max():6.1f}  frames {r[:,1].max():6.1f} deg",flush=True)
