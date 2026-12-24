import numpy as np
from t3_freefield import modes
# free massive field, spatial torus side P, cutoff Lam (lattice stand-in)
for P in [8,12,16,24,32]:
    w,_=modes(P,6)
    lz=lambda T: -np.sum(np.log1p(-np.exp(-T*w)))
    print('P=%d  log Tr e^{-2H_P}=%.4g   Tr e^{-(P/2)H_P}-1=%.4g   nu(P)=%.4g  nu(P)e^{mP/2}=%.4g'%(P,lz(2.0),np.expm1(lz(P/2)),np.expm1(lz(P)),np.expm1(lz(P))*np.exp(P/2)))
