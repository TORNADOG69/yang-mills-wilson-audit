#!/usr/bin/env python3
"""Closed form of W(c) = E_q(c) - E_q(0) on the abelian valley (links exp(i c_mu sigma3/(2K))), K^3 lattice, box P = 1:
charged colors q = +-1 see lattice momenta p = k + q c/K; 2 transverse modes per (k,q) with omega = K*sqrt(sum 4 sin^2(p_mu/2));
the k = 0 charged modes are constant (slow) and excluded. W(c) = sum_{q=+-1} sum_{k != 0} [omega(k + q c/K) - omega(k)]."""
import numpy as np, itertools, sys
def W(c,K):
    ks=2*np.pi*np.arange(K)/K; Kx,Ky,Kz=np.meshgrid(ks,ks,ks,indexing='ij'); k=np.stack([Kx,Ky,Kz]).reshape(3,-1)[:,1:]
    om=lambda p: K*np.sqrt((4*np.sin(p/2)**2).sum(0))
    c=np.array(c,float)[:,None]/K
    return sum((om(k+q*c)-om(k)).sum() for q in (1,-1))   # 2 polarizations x 1/2 zero-point = 1 per (k,q)
if __name__=="__main__":
    for K in (4,6):
        print(K,[round(W((c,0,0),K),4) for c in (1.0,2.0,np.pi)])
