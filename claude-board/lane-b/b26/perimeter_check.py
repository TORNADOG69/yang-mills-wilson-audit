# Independent check of M93 (ii): beta*<Phi^2> for the flux through an L x L square loop, free (Gaussian) 4D U(1), Feynman gauge.
# <A_mu(x) A_nu(y)> = delta_{mu nu} G(x-y)/beta, G = inverse lattice Laplacian on an N^4 torus with the zero mode removed.
import numpy as np, sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 48
k=2*np.pi*np.fft.fftfreq(N)
s=np.zeros((N,)*4)
for ax in range(4):
    sh=[1,1,1,1]; sh[ax]=N; s=s+(2-2*np.cos(k)).reshape(sh)
s[0,0,0,0]=np.inf
G=np.real(np.fft.ifftn(1.0/s)); del s
def Gat(d): return G[tuple(int(x)%N for x in d)]
for L in [1,2,4,8,16]:
    # loop in plane (0,1): links along +0 at (i,0), +1 at (L,j), -0 at (i,L), -1 at (0,j)
    l0=[((i,0,0,0),+1) for i in range(L)]+[((i,L,0,0),-1) for i in range(L)]
    l1=[((L,j,0,0),+1) for j in range(L)]+[((0,j,0,0),-1) for j in range(L)]
    v=0.0
    for links in (l0,l1):   # Feynman gauge: only same-direction pairs couple
        for (x,a) in links:
            for (y,b) in links:
                v+=a*b*Gat(np.subtract(x,y))
    print(f"L={L:2d}  beta*<Phi^2> = {v:.3f}   ratio to L: {v/L:.3f}", flush=True)
