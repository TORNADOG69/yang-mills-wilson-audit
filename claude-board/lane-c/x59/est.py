# rough (N) estimate of nu = nu_0 + nu_flux on the seed torus: time n = L, spatial cube side l = 2L, units sqrt(sigma)=1
import numpy as np
def nu(Ls, mG=3.7, m2=5.5, kmax=6):
    l=2*Ls; n=Ls
    ks=np.arange(-kmax,kmax+1); K=np.array(np.meshgrid(ks,ks,ks)).reshape(3,-1).T
    p2=(2*np.pi/l)**2*(K**2).sum(1)
    nu0=np.exp(-n*np.sqrt(mG**2+p2)).sum()+5*np.exp(-n*np.sqrt(m2**2+p2)).sum()   # single-glueball states only
    # flux sectors e in Z2^3\0: torelon energy for flux along a lattice vector of length |e| l (Nambu-Goto ground state)
    fl=0
    for e in [(1,0,0)]*3+[(1,1,0)]*3+[(1,1,1)]:
        R=l*np.sqrt(sum(e)); E=np.sqrt(max((R)**2-np.pi/3,1e-9)) # sigma=1: NG ground E=sqrt(R^2 - pi/3)
        # transverse momentum states of the string ~ ignore; multiplicity of shortest windings for diagonal flux ~ count 2 (+-)
        mult=1 if sum(e)==1 else (2 if sum(e)==2 else 4)
        fl+=mult*np.exp(-n*E)
    return nu0, fl
for Ls in [1.6,1.8,2.0,2.2,2.4]:
    a,b=nu(Ls); print(f"L*sqrt(sigma)={Ls}: nu_0={a:.2e} nu_flux={b:.2e} total={a+b:.2e} z~2log(1+nu)={2*np.log1p(a+b):.3e}")
