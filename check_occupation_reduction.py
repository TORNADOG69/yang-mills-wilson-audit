import numpy as np
rng=np.random.default_rng(668)
tested=0
negative=0
for a in (.01,.03,.1,.3,1.0):
 for _ in range(100):
    n=7
    A=rng.lognormal(0,2,(n,n))
    C=A@A.T+.1*np.eye(n)
    lamc,Z=np.linalg.eigh(C)
    phi=np.abs(Z[:,-1])
    pi=phi**2
    S=C/lamc[-1]
    P=(S*phi[None,:])/phi[:,None]
    lam,D=np.linalg.eigh(S)
    H=(D*(-np.log(lam)/a))@D.T
    rho=np.exp(-a*1.2)
    G=a*np.linalg.inv(np.eye(n)-rho*P)
    # Symmetric pointwise nonnegative insertion, bounded by Rmax*P² kernel.
    r=rng.lognormal(0,2,(n,n));r=(r+r.T)/2
    M=(S@S)*r
    if np.linalg.eigvalsh(M)[0]<0: negative+=1
    V=(M@phi)/phi
    K=(G@V).max()
    J=1.2*np.eye(n)+H
    for B in (np.diag(V)-M,np.diag(V)+M,K*J-np.diag(V)):
      assert np.linalg.eigvalsh(B)[0] > -1e-8
    q=2;B=np.linalg.matrix_power(S,q)@M@np.linalg.matrix_power(S,q)
    assert np.max(np.abs(np.linalg.eigvalsh(B))) <= K*(1.2+1/(2*np.e*q*a))
    tested+=1
print(f'{tested} model checks passed; {negative} symmetric insertion kernels had negative eigenvalues.')
