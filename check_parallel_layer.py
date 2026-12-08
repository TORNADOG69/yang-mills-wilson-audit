from itertools import combinations, product
import numpy as np

for L in (4,8,12):
    n = (L,L,L,4)
    def shift(x,d):
        return tuple((t+(k==d))%n[k] for k,t in enumerate(x))
    def is_selected(e):
        x,d=e
        return d==0 and x[1]%2==x[2]%2==0 and x[3]==0
    count = 0
    for x in product(*(range(z) for z in n)):
        count += is_selected((x,0))
        for i,j in combinations(range(4),2):
            assert sum(is_selected(e) for e in
                       ((x,i),(x,j),(shift(x,i),j),(shift(x,j),i))) <= 1
    assert count == L**3//4

rng=np.random.default_rng(7)
for _ in range(100):
    U=rng.uniform(.05,1,(5,5))
    W=U+U.T+np.eye(5)*10 # symmetric strictly positive definite
    mass=W.sum(1); pi=mass/mass.sum(); P=W/mass[:,None]
    base=np.einsum('i,ij,jk->ijk',pi,P,P)
    B=rng.random((5,5,5)); B=(B+B.transpose(2,1,0))/2
    t=.20; D=np.expm1(t*B)/t
    K=np.einsum('ijk->ik',base*np.exp(t*B))/np.sqrt(pi[:,None]*pi[None,:])
    r=np.linalg.eigvalsh(K)[-1]
    for j in range(20):
        f=rng.normal(size=5)+1j*rng.normal(size=5)
        f/=np.sqrt(np.dot(pi,abs(f)**2))
        h=np.vdot(f,pi*(f-P@f)).real
        dq=2*D.max()*h
        db=2*B.max()*h
        q=(r-1+2*h)/t
        assert np.sum(base*D*abs(f[None,:,None])**2) <= 2*q+6*dq+1e-12
        assert np.sum(base*B*abs(f[:,None,None])*abs(f[None,None,:])) <= 4*q+12*dq+2*db+1e-12
print("3 periodic geometries and 2,000 complex trial vectors passed.")
