import numpy as np, math
rng=np.random.default_rng(3); N=9
H=rng.normal(size=N); A=rng.normal(size=N); B=rng.normal(size=N)
def E(f,b): w=np.exp(b*H); return (w*f).sum()/w.sum()
def cov(b): return E(A*B,b)-E(A,b)*E(B,b)
def partitions(s):
    if not s: yield []; return
    f=s[0]
    for p in partitions(s[1:]):
        for i in range(len(p)): yield p[:i]+[[f]+p[i]]+p[i+1:]
        yield [[f]]+p
def cum(fs,b):
    t=0
    for p in partitions(list(range(len(fs)))):
        k=len(p); t+=(-1)**(k-1)*math.factorial(k-1)*np.prod([E(np.prod([fs[i] for i in Bk],0),b) for Bk in p])
    return t
b=.3;h=1e-3
d2=(cov(b+h)-2*cov(b)+cov(b-h))/h**2
print(d2, cum([A,B,H,H],b))
