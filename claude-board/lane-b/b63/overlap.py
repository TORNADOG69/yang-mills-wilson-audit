# B63: independent float recomputation of Dot's positive-overlap-moment bound on the whole simple tail block.
import math, sys
sys.path.insert(0,'.')
from mpmath import mp, mpf, binomial as mb, factorial, exp, log, diff, findroot
mp.dps=30
def Z(t): return sum(mb(6,j)**2*factorial(j)*t**j for j in range(7))
def logMk(k):
    f=lambda u:(mpf(16)/3)*log(Z(exp(u)))-k*u
    us=[mpf(x)/8 for x in range(-80,80)]; um=min(us,key=f)
    try: u=findroot(lambda u: diff(f,u),um); return float(min(f(u),f(um)))
    except Exception: return float(f(um))
def logN(L):
    k=L//2; a=logMk(k)+k/5*math.log(120)-math.log(2); b=math.log(64*6)+(L-2)*math.log(5)-math.log(2*L)
    return min(a,b)
LN={L:logN(L) for L in range(4,65,2)}
lb=lambda n,k: (math.lgamma(n+1)-math.lgamma(k+1)-math.lgamma(n-k+1)) if 0<=k<=n else -math.inf
def lse(xs):
    xs=[x for x in xs if x>-math.inf]
    if not xs: return -math.inf
    m=max(xs); return m+math.log(sum(math.exp(x-m) for x in xs))
def logC(j,L,M):
    if j==0: return LN[L]+LN[M]
    if j==min(L,M): return LN[L] if L==M else -math.inf
    if j>min(L,M): return -math.inf
    def one(L,M):
        terms=[]
        for c in range(1,min(j,L-j,M-j)+1):
            sub=math.log(L/c)+lb(j-1,c-1)+lb(L-j-1,c-1)
            bc=(c-1)*math.log(2)+math.lgamma(c)+lb(M-j-1,c-1)+(M-j-c)*math.log(5)
            inc=LN[M]+math.log(M/192)
            terms.append(sub+min(bc,inc))
        return LN[L]+lse(terms)
    return min(one(L,M),one(M,L))
rho,r=0.658048,0.576; r1=0.2402
V=lambda L:1+3*0.275**math.ceil(L/7)
def f(i,L,M):
    a=V(L)*V(M); b=16*rho**((L+M)/2-i)*(r/rho)**math.floor((min(L-i,11)+min(M-i,11))/2)
    return min(a,b)
def block(L,M):
    Cs=[logC(j,L,M) for j in range(min(L,M)+1)]
    tot=f(0,L,M)*math.exp(LN[L]+LN[M])
    for i in range(1,min(L,M)+1):
        tail=min(Cs[j]-lb(i,j) for j in range(i+1))
        tot+=(f(i,L,M)-f(i-1,L,M))*math.exp(tail)
    return tot*r1**(L+M)
for L0 in (52,54,56,58):
    s=sum(block(L,M) for L in range(L0,65,2) for M in range(L0,65,2))
    print("L,M>=%d HS2 %.6g"%(L0,s))
