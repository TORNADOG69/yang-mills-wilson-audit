import numpy as np, math
rng=np.random.default_rng(5)
def D(y,p,q): return (q/p)*math.log1p((y**p).sum())-math.log1p((y**q).sum())
found=0; tested=0; worst=0; ex=None
for _ in range(200000):
    n=int(rng.integers(1,6)); a=n+int(rng.integers(1,8)); b=a+int(rng.integers(1,8)); p,q=a/n,b/n
    h=10**rng.uniform(-3,0)
    G=(p-1)/(q-1)>=(1+h)*h**(q-p); C=(p-1)-h**p>=(q-1)*(1+h**p)**2*h**(q-p)
    if not G: continue
    g=int(rng.integers(1,4)); w=h*rng.uniform(0,1)/g; e=h-g*w
    ts=np.linspace(0,e,201)
    vals=[D(np.array([t]+[w+(e-t)/g]*g),p,q) for t in ts]
    tested+=1
    exc=max(vals)-max(vals[0],vals[-1])
    if exc>1e-12*max(1,abs(max(vals))):
        found+=1
        if exc>worst: worst=exc; ex=(n,a,b,h,g,w,C,exc,int(np.argmax(vals)))
print("G-true cases",tested,"interior max beyond vertices",found,"worst",ex)
