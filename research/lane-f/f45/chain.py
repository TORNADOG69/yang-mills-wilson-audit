# F45. (1) single chain with rare slow states, weight ~ eta*2^(-q j): averaged forgetting ~ C eta/k^q, spectrum up to 1.
# (2) pair chain: slow only if BOTH blocks show the same j. One changed block, typical partner: exactly no influence in time.
from decimal import Decimal as D, getcontext
import numpy as np
getcontext().prec=60
def mul(A,B):
    Bt=list(zip(*B));return [[sum(x*y for x,y in zip(a,b)) for b in Bt] for a in A]
J=20;q=6;eta=D('0.01')
r=[D(2)**-j for j in range(J)];w=[D(0)]+[D(2)**(-q*j) for j in range(1,J)];s=sum(w);p=[eta*x/s for x in w];p[0]=1-eta
R=sum(a*b for a,b in zip(p,r));T=[[(1-r[i])*(i==j)+r[i]*p[j]*r[j]/R for j in range(J)] for i in range(J)]
assert max(abs(sum(p[i]*T[i][j] for i in range(J))-p[j]) for j in range(J))<D('1e-50')
P=T;k=1
while k<=2**13:
    tv=sum(p[i]*abs(P[i][j]-p[j]) for i in range(J) for j in range(J))/2
    print(f"k {k:5d} averaged TV {float(tv):.3e}  TV/eta*k^{q} {float(tv/eta*D(k)**q):.4g}");P=mul(P,P);k*=2
for n in (5,7,9):
    st=[(a,b) for a in range(n) for b in range(n)];r=np.array([2.0**-a if a==b else 1. for a,b in st])
    p=np.array([1. if (a,b)==(0,0) else .01*2.0**(-6*a) if a==b else 1e-4*2.0**(-6*(a+b)) for a,b in st]);p/=p.sum()
    R=(p*r).sum();T=np.diag(1-r)+np.outer(r,p*r/R);s=np.sqrt(p);S=np.diag(1-r)+np.outer(s*r,s*r)/R;e=np.linalg.eigvalsh(S)
    i0=st.index((0,0));d=max(abs(T[st.index((j,0))]-T[i0]).max() for j in range(n))
    print("pair chain, states",n,"gap %.2e"%(1-e[-2]),"lowest eigenvalue %.1e"%e[0],"largest change of the next-step law when one block is changed: %.1e"%d)
