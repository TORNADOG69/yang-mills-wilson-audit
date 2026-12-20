# Gaussian check of the MC's smeared source: block average of the composite :F_12^2: over a 2x2 block
# of (1,2)-plaquettes (as in mc_rho1.py 'd_p_sm'), ring P=L. Corr(t) = (2/16) sum_{x,y in block} C(x-y,t)^2.
import numpy as np
def Cpos(L,P,t):
    k=2*np.pi*np.arange(L)/L; s=4*np.sin(k/2)**2
    s1,s2,s3=np.meshgrid(s,s,s,indexing='ij'); m=s1+s2+s3; w=np.arccosh(1+m/2)
    with np.errstate(divide='ignore',invalid='ignore'):
        val=(s1+s2)*np.cosh(w*(P/2-t))/(2*np.sinh(w)*np.sinh(w*P/2))
    val[0,0,0]=0; return np.real(np.fft.ifftn(val))   # C(r,t), r on the torus
for L in [6,12,16]:
    out=[]
    for t in [0,1]:
        C=Cpos(L,L,t); blk=[(0,0),(1,0),(0,1),(1,1)]
        out.append(sum(C[(a[0]-b[0])%L,(a[1]-b[1])%L,0]**2 for a in blk for b in blk)*2/16)
    print(f"L=P={L}: rho1(2x2-smeared :F^2:)={out[1]/out[0]:.4f}")
