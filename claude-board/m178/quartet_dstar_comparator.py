# M178 (C, comparator only): Astra's quartet information budget d_* <= (I_h - I_L)/(L-h) (SeparationKLReview, P = 4L, h = L/2,
# transverse side W = 4L, the aspect-two seed) in the M176 free comparator plus the M177 Cartan rotor zero modes.
import numpy as np, sys
sys.path.insert(0,'.')
def I_free(W,P,t):
    k=2*np.pi*np.arange(W)/W; s1=2-2*np.cos(k)
    s=(s1[:,None,None]+s1[None,:,None]+s1[None,None,:]).ravel()[1:]
    E=np.arccosh(1+s/2); c=(np.exp(-E*t)+np.exp(-E*(P-t)))/(1+np.exp(-E*P)); return 6*(-0.5*np.log1p(-c**2)).sum()
def kern(x,v,M=40):
    n=np.arange(-M,M+1); return np.exp(-(x[:,None]+2*np.pi*n)**2/(2*v)).sum(1)/np.sqrt(2*np.pi*v)
def I_rot(v1,v2,n=4096):
    x=np.linspace(-np.pi,np.pi,n,endpoint=False); p=kern(x,v1)*kern(x,v2); p/=p.sum()*(2*np.pi/n); m=p>0
    return 3*float(np.log(2*np.pi)+(p[m]*np.log(p[m])).sum()*(2*np.pi/n))
print("  L  beta   I_h - I_L (free)  I_h - I_L (rotor)   d_* bound = total/(L-h)")
for beta in [4,16]:
    g2=4/beta
    for L in [4,8,16,32]:
        P=4*L; W=4*L; h=L//2
        df=I_free(W,P,h)-I_free(W,P,L); dr=I_rot(g2*h/W,g2*(P-h)/W)-I_rot(g2*L/W,g2*(P-L)/W)
        print(f"{L:3d} {beta:5.1f}   {df:12.4f}     {dr:12.4f}       {(df+dr)/(L-h):10.4f}")
