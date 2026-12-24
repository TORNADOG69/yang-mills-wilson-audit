# X14 checks: (1) SU(2) identity trA trB = tr(AB) + tr(AB^-1); (2) effective mass of a spectral correlator decreases to inf supp;
# (3) time-zero mean energy can sit far above inf supp (so a t=0 bound says nothing about the bottom).
import numpy as np
rng=np.random.default_rng(1)
def su2():
    q=rng.normal(size=4); q/=np.linalg.norm(q)
    a,b,c,d=q; return np.array([[a+1j*b, c+1j*d],[-c+1j*d, a-1j*b]])
ok=0;N=2000
for _ in range(N):
    A,B=su2(),su2()
    l=np.trace(A)*np.trace(B); r=np.trace(A@B)+np.trace(A@np.linalg.inv(B))
    ok+= abs(l-r)<1e-12
print("trace identity",ok,"/",N)
# spectral measure: weight eps at energy delta (light state), rest spread on [m, 5m]
m=1.0
for eps,delta in [(1e-3,0.05),(1e-2,0.02),(1e-4,0.0)]:
    E=np.concatenate([[delta],np.linspace(m,5*m,400)]); w=np.concatenate([[eps],np.full(400,(1-eps)/400)])
    C=lambda t: np.sum(w*np.exp(-t*E))
    meff=lambda t: np.sum(w*E*np.exp(-t*E))/C(t)
    ts=[0,1,5,10,20,50,100]; ms=[meff(t) for t in ts]
    mono=all(ms[i]>=ms[i+1]-1e-15 for i in range(len(ms)-1))
    print(f"eps={eps} delta={delta}: meff(0)={ms[0]:.3f} (>= m-0.01? {ms[0]>=m-0.01}), meff(100)={ms[-1]:.4f}, monotone={mono}")
