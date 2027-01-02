# exact twisted free box numbers d(s) = 2 log Z(s,2s) - log Z(2s,2s), slice W x W with one unit of flux; lattice and continuum
import numpy as np
def logZ(T,X,W):
    # minus sum over modes of log Laplacian (two real polarizations, gauge part removed)
    n=np.arange(2*W); a=4*np.sin(np.pi*n/(2*W))**0*np.sin(np.pi*n/(2*W))**2
    m2=(a[:,None]+a[None,:])[~((n[:,None]%2==0)&(n[None,:]%2==0))]
    q=4*np.sin(np.pi*np.arange(X)/X)**2
    M=(m2[:,None]+q[None,:]).ravel()          # mass^2 for the time direction
    w=2*np.arcsinh(np.sqrt(M)/2)
    return -(T*w+2*np.log1p(-np.exp(-T*w))).sum()
if __name__=="__main__":
    for W in (2,3,4,6,8):
        out=[]
        for s in range(W,5*W+1):
            d=2*logZ(s,2*s,W)-logZ(2*s,2*s,W); out.append((s,d))
        print(W,[(s,round(d,4)) for s,d in out if d<.6][:6], "first d<.15:",next((s for s,d in out if d<.15),None))
    phi=lambda d:(np.exp(d)-1)/(1+np.sqrt(1-(np.exp(d)-1)**2))
    for d in (.05,.1,.15,.16,.17,.2):
        f=phi(d); D=2*d+2*f*f; F=phi(D); print(d,f,D,F,"next d <=",2*F*F, "for t in[1,2], worst t d+t log(1+f^2)")
