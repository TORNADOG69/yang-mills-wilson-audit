import numpy as np, math, random
# (a) lemma on random nonneg spectra incl. degeneracies and s,t version
bad=0
for _ in range(20000):
    k=random.randint(1,40); l0=random.uniform(.1,5)
    x=np.array([1.0]*random.randint(1,4)+[random.random()**random.uniform(.1,6) for _ in range(k)])
    lam=l0*x; n=random.randint(1,25); m=random.randint(1,25)
    lz=lambda p: math.log(np.sum(lam**p)); G=lambda p: lz(p)-p*math.log(l0)
    D=2*lz(n)-lz(2*n); E=lz(n)+lz(m)-lz(n+m)
    if not (G(n)-1e-9<=D<=2*G(n)+1e-9 and G(n)-1e-9<=E<=G(n)+G(m)+1e-9 and D>=-1e-9): bad+=1
print("lemma violations",bad)
# (b) T not >=0: G can be negative / increasing
lam=np.array([1.0,-0.9]); print("indefinite T: Tr T^1 =",lam.sum()," G(1)=",math.log(lam.sum()))
# (c) zero-mode trap: Gaussian det' on 2D lattice torus Ns x n, massless scalar, zero mode removed
def logdetp(N1,N2):
    k1=2-2*np.cos(2*np.pi*np.arange(N1)/N1); k2=2-2*np.cos(2*np.pi*np.arange(N2)/N2)
    ev=(k1[:,None]+k2[None,:]).ravel(); ev=ev[ev>1e-12]; return np.sum(np.log(ev))
for N in [8,16,32,64,128,256]:
    lZ=lambda n: -0.5*logdetp(N,n)                 # zero mode dropped
    lZc=lambda n: -0.5*logdetp(N,n)+0.5*math.log(N*n)  # compact zero mode: sqrt(#sites) * fixed radius
    print(N,"D(dropped zm)=%.4f  D(compact zm)=%.4f"%(2*lZ(N)-lZ(2*N), 2*lZc(N)-lZc(2*N)))
