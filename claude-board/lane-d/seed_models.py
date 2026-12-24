# D30 break tests: exact positive-transfer 4D models; check every step of Dot's chain on actual partition values.
import numpy as np, itertools
from mpmath import mp, mpf, log, exp
mp.dps=50
rng=np.random.default_rng(1)
def F(u): return -log(1-(exp(u)-1)**2/2)
def rec(x):
    a1=F(x); a2=F(2*x+a1); a3=F(4*x+2*a1+a2); a4=F(8*x+4*a1+2*a2+a3); return a4, 8*a1+4*a2+2*a3+a4
# Model A: independent 1D chains along each axis: log Z(n) = sum_i (prod_{j!=i} n_j) log Tr A_i^{n_i}
# Model B: layered 2D gauge planes (12) and (34) (Dot sec 8): log Z = n3 n4 log Z2(n1,n2;c) + n1 n2 log Z2(n3,n4;c'), Z2(n1,n2) = sum_d c_d^{n1 n2}
def mkA():
    specs=[np.sort(rng.random(rng.integers(2,6)))[::-1] for _ in range(4)]
    for s in specs: s/=s[0]; s[1:]*=rng.uniform(0.05,0.9)
    def B(n):
        return sum(mpf(int(np.prod([n[j] for j in range(4) if j!=i])))*log(sum(mpf(float(x))**n[i] for x in specs[i])) for i in range(4))
    gaps=[ -np.log(s[1]) for s in specs]
    return B,specs
def mkB():
    c=[np.sort(rng.random(4))[::-1] for _ in range(2)]
    for s in c: s/=s[0]; s[1:]*=rng.uniform(0.3,0.95)
    def Z2(a,b,s): return sum(mpf(float(x))**(a*b) for x in s)
    def B(n): return n[2]*n[3]*log(Z2(n[0],n[1],c[0])) + n[0]*n[1]*log(Z2(n[2],n[3],c[1]))
    return B,c
def d(B,n,i):
    m=list(n); m[i]*=2; return 2*B(n)-B(m)
def z(B,n):
    out=[]
    for i in range(4):
        s=[2*n]*4; s[i]=n; out.append(d(B,s,i))
    return max(out)
def Delta(B,n): return 16*B([n]*4)-B([2*n]*4)
viol=0; tests=0; worst=0
for trial in range(400):
    B,_=(mkA() if trial%2==0 else mkB())
    for n0 in (2,3,4,5):
        z0=z(B,n0)
        if z0>0.022 or z0<=0: continue
        z1=z(B,2*n0); D1=Delta(B,2*n0); a4,H=rec(z0)
        tests+=1
        if z1>a4*(1+mpf(10)**-30) or D1>H*(1+mpf(10)**-30): viol+=1
        worst=max(worst, float(z1/a4) if a4>0 else 0)
        # doubling and cross identity on random rectangular shapes
        for _ in range(3):
            n=[int(x) for x in rng.integers(2,6,4)]; i,j=rng.choice(4,2,replace=False)
            m=list(n); m[i]*=2
            lhs=d(B,m,i); rhs=F(d(B,n,i)) if d(B,n,i)<0.8 else None
            if rhs is not None and lhs>rhs*(1+mpf(10)**-30): viol+=1
            mj=list(n); mj[j]*=2; mi=list(n); mi[i]*=2
            ident=d(B,mj,i)-(2*d(B,n,i)+d(B,mi,j)-2*d(B,n,j))
            if abs(ident)>mpf(10)**-30: viol+=1
print("seed tests with z(n0) <= 0.022:",tests," violations:",viol," worst z(2n0)/D4(z(n0)) =",round(worst,4))
# gap check on model A: true direction-i gap = -log(s_i[1]) (one chain excited); claim: z(n0)<=0.022 => gap >= log(500/473)/n0 on slices >= 2n0
bad=0; nt=0; mn=1e9
for trial in range(600):
    B,specs=mkA()
    for n0 in (2,3,4,6,8):
        z0=z(B,n0)
        if z0>0.022: continue
        nt+=1
        g=min(-np.log(s[1]) for s in specs); bound=np.log(500/473)/n0
        mn=min(mn,g/bound)
        if g<bound: bad+=1
print("gap tests:",nt," failures:",bad," min true gap / claimed bound:",round(mn,2))
