"""Two SU(2) faces sharing an edge: floating-point Galerkin at fixed rotor coupling."""
import itertools as it
import numpy as np
from scipy.linalg import eigh, solve_triangular
from numpy.polynomial.legendre import leggauss

def rotor(degree, tau):
    # A and B are the two based SU(2) loops, oriented so the shared edge acts
    # by common left multiplication. x=Re A, y=Re B, z=Re(AB^{-1}).
    n=degree+4
    angles=np.pi*np.arange(1,n+1)/(n+1)
    x1=np.cos(angles)
    w1=2*np.sin(angles)**2/(n+1)
    t1,w2=leggauss(n)
    x,y,t=[a.ravel() for a in np.meshgrid(x1,x1,t1,indexing="ij")]
    w=(w1[:,None,None]*w1[None,:,None]*w2[None,None,:]/2).ravel()
    z=x*y+np.sqrt((1-x*x)*(1-y*y))*t
    pts=np.array([x,y,z])
    powers=np.array([p for p in it.product(range(degree+1),repeat=3) if sum(p)<=degree])
    mono=lambda p: np.prod(pts[:,:,None]**p.T[:,None,:],axis=0)
    raw=mono(powers)
    A=np.sqrt(w)[:,None]*raw
    basis,R=np.linalg.qr(A,mode='reduced')
    grads=[]
    for i in range(3):
        pp=powers.copy(); pp[:,i]=np.maximum(0,pp[:,i]-1)
        jac=np.sqrt(w)[:,None]*mono(pp)*powers[:,i]
        grads.append(solve_triangular(R.T,jac.T,lower=True).T)
    dx,dy,dz=grads
    def m(a,v,b): return a.T@(v[:,None]*b)
    def sym(a): return a+a.T
    h01=sym(m(dx,z-x*y,dy))
    h02=sym(m(dx,y-x*z,dz))
    h12=sym(m(dy,x-y*z,dz))
    h00=m(dx,1-x*x,dx); h11=m(dy,1-y*y,dy); h22=m(dz,1-z*z,dz)
    shared=(h00+h11+h01)/2
    kinetic=shared+1.5*(h00+h11+2*h22+h02+h12)
    potential=m(basis,x+y,basis)
    es,V=eigh(kinetic-tau*potential)
    gs=V[:,0]
    # Norm of shared-edge response applied to vacuum and projected to face band.
    g=np.linalg.norm(V[:,1:3].T@shared@gs)
    return es[1:5]-es[0],g
if __name__=="__main__":
    eg,g=rotor(5,0)
    assert np.allclose(eg[:2],6)
    assert eg[2]>8 and g<1e-12
    eg,g=rotor(5,1e-4)
    assert abs(g/1e-4 - np.sqrt(2)/8)<1e-7
    out=[]
    for deg in (3,5,7):
        eg,g=rotor(deg,.5)
        out.append(g)
        print(f"degree {deg}: E1,E2={eg[:2]}, two-face shared-link |g|={g:.12f}")
    assert abs(out[-2]-out[-1])<1e-8
    print("Shared-link first-order amplitude, relative to tau:",np.sqrt(2)/8)
    print("All results are finite-coupling, fixed-box numerical checks only.")
