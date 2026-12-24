import numpy as np
rng=np.random.default_rng(3)
sig=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
def E(v):
    th=np.linalg.norm(v); n=v/th; return np.cos(th/2)*np.eye(2)+1j*np.sin(th/2)*sum(n[i]*sig[i] for i in range(3))
sinc=lambda t: np.sin(t)/t
m1=0;m2=0
for _ in range(2000):
    X=rng.normal(size=3)*rng.uniform(0,3); Y=rng.normal(size=3)*rng.uniform(0,3)
    P=E(X)@E(Y)@np.linalg.inv(E(X))@np.linalg.inv(E(Y))
    lhs=1-np.real(np.trace(P))/2
    rhs=0.125*np.linalg.norm(np.cross(X,Y))**2*sinc(np.linalg.norm(X)/2)**2*sinc(np.linalg.norm(Y)/2)**2
    m1=max(m1,abs(lhs-rhs))
    # dexp singular values: numerical left-trivialized derivative of E at X
    h=1e-6; J=np.zeros((3,3))
    for i in range(3):
        d=np.zeros(3); d[i]=h; D=np.linalg.inv(E(X))@(E(X+d)-E(X))/h
        J[:,i]=[np.imag(np.trace(D@s))/1 for s in sig]   # i v.sigma/2 -> component = Im tr(D s)
    sv=np.sort(np.linalg.svd(J,compute_uv=False)); t=np.linalg.norm(X)
    pred=np.sort([1,abs(sinc(t/2)),abs(sinc(t/2))])
    m2=max(m2,np.max(np.abs(sv-pred)))
print('max |plaquette formula error|',m1,'  max |dexp singular value error|',m2)
