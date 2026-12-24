import mpmath as mp
from z2d import lams, z, wilson
mp.mp.dps=40
L=lams(wilson(4))
for name,S in [('beta+0.1',wilson(4.1)),('adjoint 0.1',wilson(4,0.1)),('beta+0.5',wilson(4.5))]:
    Lp=lams(S); ds=-mp.log(L[1])+mp.log(Lp[1])   # sigma - sigma' for j=1/2
    for n in [2,3,4,6,8]:
        e1=mp.e**z(Lp,n)-1; e0=mp.e**z(L,n)-1
        print(f'{name:11s} n={n}  log[(e^z\'-1)/(e^z-1)] = {mp.nstr(mp.log(e1/e0),5):9s}  n*alpha_1 = 2n^2(sigma-sigma\') = {mp.nstr(2*n*n*ds,5)}')
