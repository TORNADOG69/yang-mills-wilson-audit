# GKS-II sign test for 4D SU(2) Wilson: connected correlations C(r; mn, kl) = <P_mn(0) P_kl(r)>_c of plaquette traces
import sys, numpy as np
exec(open('mc_wl.py').read().split("Rs=[1,2,4]")[0].replace("grp, beta, L, sweeps, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])","grp='su2'; beta=float(sys.argv[1]); L=int(sys.argv[2]); sweeps=int(sys.argv[3]); seed=int(sys.argv[4])"))
planes=[(m,n) for m in range(4) for n in range(m+1,4)]
def plaqs():
    return np.array([mul(mul(U[m],S(U[n],m,1)),mul(cj(S(U[m],n,1)),cj(U[n])))[0] for m,n in planes])
for _ in range(200): sweep()
nb=10; per=sweeps//nb; blocks=[]
for b in range(nb):
    acc=np.zeros((6,6)+shape); mean=np.zeros(6)
    for _ in range(per):
        sweep(); P=plaqs(); F=np.fft.fftn(P,axes=(1,2,3,4))
        acc+=np.real(np.fft.ifftn(np.conj(F)[:,None]*F[None,:],axes=(2,3,4,5)))/P[0].size
        mean+=P.mean(axis=(1,2,3,4))
    blocks.append((acc/per, mean/per))
C=np.array([a-np.outer(m,m)[:,:,None,None,None,None] for a,m in blocks])
Cm=C.mean(0); Ce=C.std(0,ddof=1)/np.sqrt(nb)
z=Cm/np.maximum(Ce,1e-12)
i=np.unravel_index(np.argmin(z),z.shape)
print(f"beta={beta} L={L}: most negative connected plaquette correlation {Cm[i]:.2e} +- {Ce[i]:.1e} (z={z[i]:.1f}) at planes {planes[i[0]]},{planes[i[1]]} r={i[2:]}; # with z<-4: {(z<-4).sum()} of {z.size}")
# list the 5 most negative
for k in np.argsort(z,axis=None)[:5]:
    j=np.unravel_index(k,z.shape); print("  ",planes[j[0]],planes[j[1]],j[2:],f"{Cm[j]:.2e} z={z[j]:.1f}")
