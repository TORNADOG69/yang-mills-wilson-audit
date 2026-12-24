# Independent check of Dot's continuum leading curvature kernel on the time axis: lattice Feynman-gauge free field, plaquette curvature
# F_{mu nu}; C(t) = <F(t e0) F(0)> (same orientation); predicted t^4 C * 4pi^2/4 -> -1 (orientation i0) and +1 (ij).
import numpy as np
N=48; k=2*np.pi*np.fft.fftfreq(N); K=np.meshgrid(k,k,k,k,indexing='ij')
kh2=sum(4*np.sin(x/2)**2 for x in K); kh2[0,0,0,0]=np.inf
def C(mu,nu):
    sym=(np.abs(np.exp(1j*K[mu])-1)**2+np.abs(np.exp(1j*K[nu])-1)**2)/kh2
    return np.real(np.fft.ifftn(sym))   # value at lattice separation x
c10=C(1,0); c12=C(1,2)
for t in (4,6,8,10,12):
    print(t, round(c10[t,0,0,0]*t**4*np.pi**2,3), round(c12[t,0,0,0]*t**4*np.pi**2,3))
