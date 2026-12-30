"""E13 checks: moment statements, determinant ratio, finite-N obstruction, doubling lemma, Maxwell comparator (linear and bilinear sources)."""
import mpmath as mp, math
from gauss_circle_20261230 import run
mp.mp.dps=50
def hank(m,n,sh=0): return mp.matrix([[m[i+j+sh] for j in range(n)] for i in range(n)])
print("det(M-L)/det M for uniform measure times binom(2N+2,N+1):",[mp.nstr(mp.det(hank([mp.mpf(1)/(k+1) for k in range(2*N+3)],N+1)-hank([mp.mpf(1)/(k+1) for k in range(2*N+3)],N+1,1))/mp.det(hank([mp.mpf(1)/(k+1) for k in range(2*N+3)],N+1))*math.comb(2*N+2,N+1),8) for N in range(6)])
# finite-N obstruction with 2N+2 atoms below q, new atom at x*
N=2; q=mp.mpf('.6'); at=[q*(j+1)/(2*N+3) for j in range(2*N+2)]; xs=mp.mpf('.95'); V=mp.matrix([[a**k for a in at] for k in range(2*N+2)]); c=mp.lu_solve(V,mp.matrix([xs**k for k in range(2*N+2)]))
al=min(1/abs(v) for v in c)/2/len(at); w=[mp.mpf(1)/len(at)-al*v for v in c]
print("2N+2 atoms: weights positive",min(w)>0,"max moment change to degree 2N+1: %s"%mp.nstr(max(abs(sum(w[i]*at[i]**k for i in range(len(at)))+al*xs**k-sum(a**k for a in at)/len(at)) for k in range(2*N+2)),3),"(new mass %s at .95)"%mp.nstr(al,3))
# all-N versus late time: density E^7 (massless stress tensor type, S = t^-8) and gapped version
for m0 in (0,.5):
    S=lambda t:mp.exp(-m0*t)*mp.mpf(t)**-8
    out=[]
    for n in (1,2,3,5,8):
        mom=[S(4+k) for k in range(2*n+1)]; Lc=mp.cholesky(hank(mom,n)); X=Lc**-1; out.append(float(1-max(mp.eigsy(X*hank(mom,n,1)*X.T,eigvals_only=True))))
    print("mass edge",m0,"1-lambda_max(M^-1 L) for N+1 =1,2,3,5,8:",["%.3f"%v for v in out],"limit %.3f"%(1-math.exp(-m0)))
for mass in (0,1):
    for quad in (False,True):
        for P in (32,64): print("Maxwell-type" if mass==0 else "massive","bilinear" if quad else "linear","P",P,{k:float("%.3g"%v) for k,v in run(P,mass,4,N=1,kmax=4.,quad=quad).items()})
