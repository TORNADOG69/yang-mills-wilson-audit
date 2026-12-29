# M188 (V, exact): 2D SU(2) Wilson model in a disc of N plaquettes with boundary holonomy fixed to g = +1 or -1 (a forced Z2 twist).
# Plaquettes are iid with density f(U) = sum_j d_j u_j chi_j(U), u_j = I_{2j+1}(beta)/I_1(beta); product over a central loop C of A plaquettes.
# Fraction of the full Z2 flip that C remembers: (E_+ - E_-)/(2 E_+), E_g = E[chi_1/2(prod_C)/2 | total = g].
import numpy as np
from scipy.special import iv
def ev(beta,N,A,g,J=60):
    u=lambda j: iv(2*j+1,beta)/iv(1,beta)           # j = 0, 1/2, 1, ...
    js=np.arange(0,J)/2; d=2*js+1; chi_g=lambda k: (d_of(k) if g>0 else d_of(k)*(-1)**int(2*k))
    d_of=lambda k:2*k+1
    num=0.0
    for j in js:
        for k in (j-0.5,j+0.5):
            if k<0: continue
            num+=d_of(j)*u(j)**A*u(k)**(N-A)*chi_g(k)
    den=sum(d_of(k)*u(k)**N*chi_g(k) for k in js)
    return num/den/2
print("beta  N(plaquettes)  A   fraction of full flip remembered by C   u_1/2^(N-A)")
for beta in [2.4,4.0]:
    for N in [36,64,100,144]:
        for A in [1,9]:
            Ep=ev(beta,N,A,+1); Em=ev(beta,N,A,-1)
            print(f"{beta:4.1f}  {N:5d}        {A:2d}   {(Ep-Em)/(2*Ep):.3e}      {(iv(2,beta)/iv(1,beta))**(N-A):.3e}")
