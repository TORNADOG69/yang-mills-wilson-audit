"""E30 Proposition 1: X = (d_1)^n phi + sqrt(lam) xi, phi massless lattice scalar on 4D, xi white noise. Fourier check of the kernel's decay and of the bounds."""
import numpy as np
N=48; k=2*np.pi*np.fft.fftfreq(N); h=2-2*np.cos(k)
den=h[:,None,None,None]+h[None,:,None,None]+h[None,None,:,None]+h[None,None,None,:]; den[0,0,0,0]=1
for n in (2,4):
    S=h[None,:,None,None]**n/den; S[0,0,0,0]=0        # spectral density of (d_1)^n phi; axis 0 = time
    K=np.fft.ifftn(S).real; t=np.array([4,6,8,10,12])
    c=K[t,0,0,0]; print("n=%d max spectral density %.2f; time correlator exponents"%(n,S.max()),np.round(-np.diff(np.log(abs(c)))/np.diff(np.log(t)),2),"expected",2*n+2)
    x=np.minimum(np.arange(N),N-np.arange(N)); g=np.maximum(np.maximum.outer(np.maximum.outer(x,x),x),0); r=np.maximum(g[:,:,:,None],x)
    print("   sum over |x|_max>=d of |K|:",[(d,float("%.3g"%abs(K[r>=d]).sum())) for d in (1,2,4,8)])
