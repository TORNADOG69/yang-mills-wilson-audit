import sys; sys.path.insert(0,"<home>")
import numpy as np
import ident94 as I
from numpy.linalg import eigh,eigvalsh
def softchain(n,h):
    Lp=2*np.eye(n)-np.roll(np.eye(n),1,0)-np.roll(np.eye(n),-1,0)   # cycle Laplacian, Z2 reflection symmetric
    Lp+=np.diag(np.linspace(0,.3,n)+np.linspace(0,.3,n)[::-1])      # symmetric potential
    w,U=eigh(Lp); T=U@np.diag(np.exp(-h*(w-w[0])))@U.T; T=(T+T.T)/2
    w2,U2=eigh(T); Om=U2[:,-1]*np.sign(U2[:,-1].sum()); return T,Om,np.sort(w2)[::-1]
def rel(X,D):
    w,U=eigh(D); Dm=U@np.diag(w**-.5)@U.T; e=eigvalsh(Dm@X@Dm); return e.min(),e.max()
for (n,h) in [(6,0.15),(6,0.05)]:
    T,Om,sp=softchain(n,h); I.Om=Om
    J=np.eye(n)[::-1]; o=np.arange(n)-(n-1)/2.0      # odd under reflection
    o=o+0.3*np.sin(np.arange(n))-0.3*np.sin(np.arange(n))[::-1]
    print(f'n={n} h={h} lambda_1={sp[1]:.4f}')
    print('  H  P_A  delta     E_A/D(max)  Bnear/D(min..max)    Lfar/D(max)  Bfar/D(min..max)    (E_A-Bnear)/D(min..max)')
    for H in [6,10,16,24,40,64,100]:
        s,t0,N=1,2,2
        r=I.run(T,o,s,H,t0,N); D=r['D_A']
        b=rel(r['Bnear'],D); bf=rel(r['Bfar'],D); x=rel(r['E_A']-r['Bnear'],D)
        print(f"{H:4d} {2*(H-s):4d} {r['delta']:.2e}  {rel(r['E_A'],D)[1]:.3e}  {b[0]:+.2e}..{b[1]:+.2e}  {rel(r['Lfar'],D)[1]:.3e}  {bf[0]:+.2e}..{bf[1]:+.2e}  {x[0]:+.2e}..{x[1]:+.2e}")
