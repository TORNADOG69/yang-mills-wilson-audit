from fractions import Fraction as F
from itertools import product

def determinant(a):
    a = [list(map(F, row)) for row in a]
    d = F(1)
    for p in range(len(a)):
        v = a[p][p]
        assert v > 0
        d *= v
        for i in range(p+1, len(a)):
            ratio = a[i][p]/v
            for j in range(p+1, len(a)):
                a[i][j] -= ratio*a[p][j]
    return d

def ring(s):
    n = len(s)
    return [[(3+F(s[i],10) if i==j else
              -1 if (i-j)%n in (1,n-1) else 0)
             for j in range(n)] for i in range(n)]

checks=0
for n in (4,5,6,7):
    # Replicate each Gaussian coordinate twice, so det(H)^(-1/2)=1/det(ring).
    d = {s:determinant(ring(s)) for s in product((0,1),repeat=n)}
    m,M = F(1),F(51,10)
    rho=1-m/M
    eps=F(1,10)
    q=2
    prior_odds = [F(i+2,i+1) for i in range(n)]
    for s in d:
        if s[0]: continue
        a=(1,)+s[1:]
        prob=lambda u,v: prior_odds[0]*d[u]/(d[v]+prior_odds[0]*d[u])
        for j in range(1,n):
            t=s[:j]+(1-s[j],)+s[j+1:]
            b=(1,)+t[1:]
            bound=F(q,2)*eps**2/m**2*rho**(2*min(j,n-j))
            assert abs(prob(s,a)-prob(t,b)) <= bound
            # Exact sufficient check for |log cross-ratio| <= bound:
            # log(r) <= r-1 when r>=1. This tests the mixed log odds.
            cr=d[s]*d[b]/(d[a]*d[t])
            assert max(cr,1/cr)-1 <= bound
            checks+=1
    w={s:F(1,1)/d[s] for s in d}
    for s in w:
        for j in range(n):
            if s[j]: w[s]*=prior_odds[j]
    z=sum(w.values())
    e=lambda f:sum(a*f(s) for s,a in w.items())/z
    for j in range(1,n):
        alpha_weight=F(11,10)
        theta=2*F(q,2)*eps**2/m**2*(rho**2*alpha_weight)/(1-rho**2*alpha_weight)
        cov=e(lambda s:s[0]*s[j])-e(lambda s:s[0])*e(lambda s:s[j])
        assert abs(cov) <= theta/(1-theta)/alpha_weight**min(j,n-j)
        checks+=1
print(f'PASS: {checks} exact rational influence and covariance checks')
