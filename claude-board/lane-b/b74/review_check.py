import numpy as np
from scipy.integrate import quad
b=1.0;c=1.0;C=2.0
def chi(r):
    if r<=c: return 1.0
    if r>=C: return 0.0
    return np.cos((np.pi/2)*(r-c)/(C-c))
def G(T,m,filt,w):
    tot=0
    for a,wa in zip((1,3,5),w):
        if wa==0: continue
        g=lambda r: r**(a+1)*np.exp(-T*np.sqrt(m*m+r*r))*(1-np.exp(-b*np.sqrt(m*m+r*r)))**2/max(np.sqrt(m*m+r*r),1e-300)*filt(r)
        ks=[0,c,C,np.inf]
        tot+=wa*sum(quad(g,ks[i],ks[i+1],limit=400)[0] for i in range(3))
    return tot
W=lambda r: chi(r)**2
for m in [0.0,0.3]:
  for lab,w in [("model.py weights (1,2/3,4/45)",(1,2/3,4/45)),("Astra spin-2 (m^4,2m^2/3,4/45)",(m**4,2*m*m/3,4/45))]:
    print(m,lab)
    for T in [20,40,80,160,320]:
        R=G(T+b,m,W,w)/G(T,m,W,w); t=T+b
        print(f"  T={T} R_low={R:.5f}  ed425af (t/(t+b))^(29/4)={(t/(t+b))**7.25:.5f}  violates={R>(t/(t+b))**7.25}")
