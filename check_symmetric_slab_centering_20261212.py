"""Rational checks, not a simulation of four-dimensional Yang--Mills."""
from fractions import Fraction as F

def mv(p,f):
    return [sum(x*y for x,y in zip(row,f)) for row in p]

def norm2(f,pi):
    return sum(w*x*x for w,x in zip(pi,f))

def test(p,q):
    P=[[1-p,p],[q,1-q]]
    pi=[q/(p+q),p/(p+q)]
    b=[[F(2),F(-3)],[F(-3),F(1)]]
    h=[sum(P[i][j]*b[i][j] for j in range(2)) for i in range(2)]
    det=4-2*(p+q)
    u=[((2-q)*h[0]-p*h[1])/det,((2-p)*h[1]-q*h[0])/det]
    assert [x+y for x,y in zip(u,mv(P,u))]==h
    C=[[P[i][j]*(b[i][j]-u[i]-u[j]) for j in range(2)] for i in range(2)]
    assert list(map(sum,C))==[0,0]
    assert pi[0]*C[0][1]==pi[1]*C[1][0]
    for f in ([1,1],[1,-2],[-4,7],[0,3]):
        E=pi[0]*p*(f[0]-f[1])**2
        B=max(abs(b[i][j]-u[i]-u[j]) for i in range(2) for j in range(2))
        assert 0<=norm2(mv(C,f),pi)<=2*B*B*E
    u_m=[0,0]
    r=h[:]
    for m in range(1,13):
        u_m=[x+y/2 for x,y in zip(u_m,r)]
        r=[(x-y)/2 for x,y in zip(r,mv(P,r))]
        assert r==[h[i]-u_m[i]-mv(P,u_m)[i] for i in range(2)]
        assert norm2(r,pi)<=F(1,4)**m*norm2(h,pi)
        assert max(abs(b[i][j]-u_m[i]-u_m[j]) for i in range(2) for j in range(2)) <=3*(m+1)

if __name__=="__main__":
    params=[(F(i,16),F(j,16)) for i in range(1,16) for j in range(1,17-i)]
    for p,q in params:
        test(p,q)
    print(f"PASS: {len(params)} positive reversible chains, 12 filter orders each")
