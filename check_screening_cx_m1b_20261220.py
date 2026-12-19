"""M1b (exact): slowness lives strictly OUTSIDE the shell.  z = exterior (R) slow 2-state chain,
y = shell label drawn fresh each step from pi(y|z) (fast given R), x = interior source drawn fresh
from pi(x|y) (instant conditional mixing given Y).  L indep R | Y exactly (eta = 0), yet every
separated reading and every filtered ratio is carried by the slow exterior mode."""
from fractions import Fraction as Fr
from itertools import product
def run(eps,rho,sig,P,b,c):
    S=list(product((1,-1),repeat=3))  # (x,y,z)
    px=lambda x,y:(1+rho*x*y)/2; py=lambda y,z:(1+sig*y*z)/2
    Q=lambda z,zp:(1-eps) if z==zp else eps
    K=[[Q(z,zp)*py(yp,zp)*px(xp,yp) for (xp,yp,zp) in S] for (x,y,z) in S]
    pi=[Fr(1,2)*py(y,z)*px(x,y) for (x,y,z) in S]; n=8
    assert all(sum(r)==1 for r in K)
    assert all(pi[i]*K[i][j]==pi[j]*K[j][i] for i in range(n) for j in range(n))
    # spectrum: z-functions {1, z} eigen {1, 1-2eps}; their L2(pi) complement is killed (eigen 0) -> PSD
    Z=[s[2] for s in S]
    assert [sum(K[i][j]*Z[j] for j in range(n)) for i in range(n)]==[(1-2*eps)*Z[i] for i in range(n)]
    for f in ([s[0]-rho*sig*s[2] for s in S],[s[1]-sig*s[2] for s in S]):
        assert all(sum(K[i][j]*f[j] for j in range(n))==0 for i in range(n))
    mm=lambda A,B:[[sum(A[i][l]*B[l][j] for l in range(n)) for j in range(n)] for i in range(n)]
    pw=[[[Fr(int(i==j)) for j in range(n)] for i in range(n)]]
    for t in range(P): pw.append(mm(pw[-1],K))
    X=[s[0] for s in S]; Zp=sum(pw[P][i][i] for i in range(n))
    B=lambda t: sum(pw[t][i][j]*X[j]*pw[P-t][j][i]*X[i] for i in range(n) for j in range(n))/Zp
    H=P//2; s=1-2*eps
    # readings at separation n+c (c>=1 = fixed physical offset, so D0=B(c) is a separated reading)
    R=lambda m: B(m+c)
    F=lambda u: R(u-b)+R(u+b)-2*R(u)
    out=[]
    for u in range(2*b,H-c-b+1,b):
        q=F(u+b)/F(u); out.append(q)
    # ordered limit: B(t)=rho^2 sig^2 s^t for t>=1 exactly; ratio = s^b exactly at every watchpoint
    return float(min(out)),float(max(out)),float(s**b)
if __name__=="__main__":
    for eps in (Fr(1,10),Fr(1,50)):
        mn,mx,lim=run(eps,Fr(1,2),Fr(1,2),P=60,b=1,c=2)
        print(f"eps={eps}: P=60 finite-period aligned pre-midpoint ratios in [{mn:.6f},{mx:.6f}], ordered limit s^b={lim:.6f}")
    print("M1b ASSERTIONS PASSED")
