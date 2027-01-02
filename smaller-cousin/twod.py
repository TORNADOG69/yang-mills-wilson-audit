# Two dimensions, exact: box of area A, surface pinned. Z_A(x) = sum_n n l_n^A sin(nx)/sin(x), l_n = 2 I_n(b)/b.  K_A = (1/3) sum n^2(n^2-1) l_n^A / sum n^2 l_n^A.
# Tests: K_A <= b/A (proved in the note), 1/K_{A+B} >= 1/K_A + 1/K_B, and -Laplacian log Z_A largest at the identity.
from mpmath import mp, besseli, mpf
import numpy as np
mp.dps=30
worst=9; w2=9; lapbad=[]
for b in (.1,.3,.5,1,1.5,2,3,5,8,15,40):
    N=60 if b<20 else 110
    l=[2*besseli(n,mpf(b))/b for n in range(1,N)]; l=[x/l[0] for x in l]
    K={}
    for A in range(1,41):
        w=[n*n*l[n-1]**A for n in range(1,N)]; K[A]=sum((n*n-1)*x for n,x in zip(range(1,N),w))/sum(w)/3
        worst=min(worst,float(b/(A*K[A])))
    for A in range(1,21):
        for B in range(A,21): w2=min(w2,float((1/K[A+B])/(1/K[A]+1/K[B])))
    if b<=15:
        th=np.linspace(1e-3,np.pi-1e-3,400)
        for A in (1,2,3,5,9,16):
            c=np.array([float(n*l[n-1]**A) for n in range(1,N)]); n=np.arange(1,N)
            f=(c*np.sin(np.outer(th,n))).sum(1)/np.sin(th)
            ok=f>1e-11*f.max()
            g=np.log(np.where(ok,f,1)); d=np.gradient(g,th); dd=np.gradient(d,th); L=-(dd+2*d/np.tan(th))/3
            m=ok.copy(); m[:3]=m[-3:]=False; e=np.flatnonzero(~ok); 
            if len(e): m[max(0,e[0]-5):]=False
            if L[m].max()>float(K[A])*(1+1e-3): lapbad.append((b,A,L[m].max(),float(K[A])))
print('min of b/(A K_A):',worst,' min of superadditivity ratio:',w2,' places where -Lap log Z/3 exceeds its value at 1:',lapbad[:5])
