import mpmath as mp
from z2d import lams, z, wilson
mp.mp.dps=40
def W(L,A): return mp.log(1+mp.fsum(l**A for l in L[1:]))
def wrapbound(L,Lp,n):
    A1,A2=2*n*n,4*n*n
    return 2*mp.fsum(abs(a**A1-b**A1) for a,b in zip(L[1:],Lp[1:]))+mp.fsum(abs(a**A2-b**A2) for a,b in zip(L[1:],Lp[1:]))
base=4
L=lams(wilson(base))
cases=[('beta+0.1',wilson(base+0.1),0.1),('beta-0.1',wilson(base-0.1),0.1),('adjoint 0.1',wilson(base,0.1),2*0.1/3),('beta+0.5',wilson(base+0.5),0.5)]
print('base Wilson beta',base)
print('case          n   z(base)      z(pert)      |dz| exact   Dot 8cn^2   wrapping bound   ratio exact/Dot')
for name,S,c in cases:
    Lp=lams(S)
    for n in [2,3,4,6]:
        z0=z(L,n); z1=z(Lp,n); d=abs(z1-z0); dot=8*c*n*n; wb=wrapbound(L,Lp,n)
        assert d<=wb*(1+mp.mpf('1e-20'))
        print(f'{name:12s} {n:2d}  {mp.nstr(z0,4):11s}  {mp.nstr(z1,4):11s}  {mp.nstr(d,4):11s}  {mp.nstr(dot,4):9s}  {mp.nstr(wb,4):13s}  {mp.nstr(d/dot,3)}')
# identity check z = 2 log(1+X_n) - log(1+X_2n) (exact in 2D) and the sandwich log(1+X_n) <= z <= 2 log(1+X_n)
for n in [1,2,3,4]:
    X1=mp.fsum(l**(2*n*n) for l in L[1:]); X2=mp.fsum(l**(4*n*n) for l in L[1:])
    zz=z(L,n); print('n',n,'X_n',mp.nstr(X1,5),'z',mp.nstr(zz,5),'sandwich ok', mp.log(1+X1)<=zz<=2*mp.log(1+X1) if X1<=1 else 'X>1')
