"""Gaussian field in the time direction only: largest correlation between linear fields in two windows of
length a/A at distance 2a (reflected pairs), for a power-law weight and for a gapless weight that vanishes faster than any power."""
from mpmath import mp, mpf, exp, quad, matrix, cholesky, inverse, eigsy, linspace, inf, besselk, sqrt, gamma
mp.dps=60
def C_power(t): return 1/(1+t)**4                       # weight m^3 e^{-m}
def C_ess(t): return 2/sqrt(1+t)*besselk(1,2*sqrt(1+t))/(2*besselk(1,2))   # weight e^{-1/m-m}
def top(C,a,A,n):
    x=[a/A*mpf(i)/(n-1) for i in range(n)]
    S=matrix(n,n); X=matrix(n,n)
    for i in range(n):
        for j in range(n): S[i,j]=C(abs(x[i]-x[j])); X[i,j]=C(x[i]+x[j]+2*a)
    L=cholesky(S); Li=inverse(L); M=Li*X*Li.T; M=(M+M.T)/2
    return max(abs(e) for e in eigsy(M,eigvals_only=True))
for name,C in (("power",C_power),("essential zero",C_ess)):
    for a in (10,100,1000,10000):
        print(name,"a=%d"%a,[mp.nstr(top(C,mpf(a),4,n),4) for n in (4,8,12)])
