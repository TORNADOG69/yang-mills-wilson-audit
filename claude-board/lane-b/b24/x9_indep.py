# Lane B independent check of X9's identities (own code): split U = V_s + V_l + R, anti-Hermitian D, refined ratio bound, sector mediant.
import numpy as np
rng=np.random.default_rng(3); worst=-1; bad=0
for trial in range(4000):
    n=rng.integers(3,9); E=np.sort(np.concatenate([[0],rng.uniform(0.05,3,n-1)])); Delta=E[1]
    A=rng.standard_normal((n,n))+1j*rng.standard_normal((n,n)); A=A+A.conj().T
    b=rng.uniform(0.1,2); Tb=np.diag(np.exp(-b*E)); D=Tb@A-A@Tb
    assert np.allclose(D.conj().T,-D)
    def U(l,s): return np.trace(np.diag(np.exp(-l*E))@D@np.diag(np.exp(-s*E))@D.conj().T).real
    def V(s): return sum(np.exp(-s*E[j])*abs(D[0,j])**2 for j in range(n))
    def R(l,s): return sum(np.exp(-l*E[k]-s*E[j])*abs(D[j,k])**2 for k in range(1,n) for j in range(1,n))
    s=rng.uniform(0,4); l=s+b+rng.uniform(0,6); l0=rng.uniform(0,l-b)
    assert abs(U(l,s)-(V(s)+V(l)+R(l,s)))<1e-9*max(1,U(l,s))
    ratio=U(l-b,s+b)/U(l,s)
    bound=np.exp(-b*Delta)+V(l-b)/V(s)+np.exp(-Delta*(l-b-l0))*R(l0,s)/V(s)
    worst=max(worst,ratio-bound); bad+= ratio>bound+1e-12
# sector mediant with absolute energies: two sectors with offsets
print("refined-bound violations:",bad,"max(ratio-bound)=",worst)
