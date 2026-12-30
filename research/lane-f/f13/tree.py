# F13 §5: convergence factor e*lambda*G of the tree estimate, shortest loops only (optimistic). x = .03, T = .03 taken as typical.
from math import *
I=lambda n,b:sum((b/2)**(2*k+n)/(factorial(k)*factorial(k+n)) for k in range(40))
def F(b,x=.03):
    w=I(2,b)/I(1,b)*exp(2*x)*1.03**2;r=w/.2588;lam=6*((10*w**3+w**5)**4*w);rho=r**.25
    return w,r,lam,(e*lam*((1+rho)/(1-rho))**4 if rho<1 else inf)
for b in(.5,.54,.56,.58,.59,.6,.65,.7,.8,.9,1.0): print(b,'weight %.3f r %.3f lambda %.1e e*lambda*G %.3g'%F(b))
