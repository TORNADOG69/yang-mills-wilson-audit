# Lemma F1 check (free part): lattice transverse (Coulomb-gauge) spectrum of non-constant adjoint modes in a constant abelian
# background C = c * T3 along direction 1 (box P = 1, K sites per side, lattice spacing 1/K).
# Charged components (charge +-1 under T3 adjoint) see momentum shift: k_1 -> k_1 +- c. Spatial lattice Laplacian eigen:
# sum_i (2K sin((k_i+-c delta_i1)/(2K)))^2 * K^0 ... frequencies omega = sqrt(lattice momentum^2) (transverse modes).
# Report min nonzero-mode frequency over the non-constant modes vs c, and compare with continuum min_n |2 pi n +- c|.
import numpy as np
for K in [4,8,16,32]:
    ks=2*np.pi*np.arange(K)
    out=[]
    for c in [0.0,0.5,1.0,2.0,np.pi,4.0,5.5,2*np.pi-0.2]:
        best=np.inf
        for q in (-1,0,1):   # adjoint charges
            for n1 in range(K):
                for n2 in range(K):
                    for n3 in range(K):
                        if n1==n2==n3==0: continue      # constant modes excluded (they are the valley)
                        kk=np.array([ks[n1]+q*c,ks[n2],ks[n3]])
                        lat=(2*K*np.sin(kk/(2*K)))**2
                        best=min(best,np.sqrt(lat.sum()))
        # charged constant modes (n=0, q=+-1) are NOT valley modes when c != 0: they are off-valley constant modes, frequency |c|
        out.append((c,best))
    print(f"K={K}: "+"  ".join(f"c={c:.2f}: {b:.3f}" for c,b in out))
print("continuum min over n!=0 and charges of |2pi n +- c|:",[round(min(abs(2*np.pi*n+q*c) for n in range(-2,3) for q in(-1,0,1) if n!=0 or q==0 and False or n!=0),3) for c in [0,0.5,1,2,np.pi,4,5.5,2*np.pi-0.2]])
