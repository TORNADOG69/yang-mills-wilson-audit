from itertools import product
from fractions import Fraction as F

def occ(L,q,w):
    allw=mass=F(0)
    for s in product([0,1],repeat=L):
        b=sum(s); d=sum(s[i]*s[(i+1)%L] for i in range(L))
        z=6**b*q**b*w**d
        allw+=z
        mass+=s[0]*z
    return mass/allw

checks=0
for sites,q,w in product(range(3,10),[F(1,4),F(1,2),F(3,4)],[F(1,5),F(1,2),F(4,5)]):
    mean=occ(sites,q,w)
    odds_lo=6*q*w*w; odds_hi=6*q
    assert odds_lo/(1+odds_lo)<=mean<=odds_hi/(1+odds_hi)
    for k in [4,8,16]:
        a=F(1,k)
        c=mean/(3*sites)
        lower=c/(c+a**8)
        half=c/(c+(a/2)**8)
        assert 0<lower<half<1
        checks+=1

trace=0
for D,tau in product(range(1,7),range(1,5)):
    ev=[F(1),F(3,4),F(2,3),F(3,5)]
    A=[[F((i*j+i+j)%4,5) for j in range(4)] for i in range(4)]
    def Sm(n): return sum(sum(A[r][s]**2 for r in range(4))*ev[s]**(2*n) for s in range(4))
    for u in ev[1:]:
        picked=sum(sum(A[r][s]**2 for r in range(4))*ev[s]**(2*D) for s in range(4) if ev[s]<=u)
        assert (1-u**(2*tau))*picked<=Sm(D)-Sm(D+tau)
        trace+=1
print(f'PASS: {checks} local interacting Gibbs/ratio controls; {trace} exact sector trace-difference bounds')
