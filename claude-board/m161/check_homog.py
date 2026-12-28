# M161: test linear homogeneity F(theta u) <= theta F(u) of Dot's forward and backward binary-escort envelopes.
import math, random
def g(t,n,m): return m*math.log1p(t**n)-n*math.log1p(t**m)
def root(n,m,U):
    if not n*U < (m-n)*math.log(2): return None
    lo,hi=0.0,1.0
    for _ in range(200):
        mid=(lo+hi)/2
        if g(mid,n,m) >= n*U: hi=mid
        else: lo=mid
    return hi
def env(t,a,b): return (b/a)*math.log1p(t**a)-math.log1p(t**b)
random.seed(5); viol=0; n_t=0; worst=-1
for _ in range(60000):
    c=random.randint(1,40); a=c+random.randint(1,40); b=a+random.randint(1,60)
    kind=random.random()<0.5
    n,m=(c,a) if kind else (c,b)
    Umax=(m-n)*math.log(2)/n
    u=random.uniform(0,0.999)*Umax; th=random.random()
    t1=root(n,m,u); t2=root(n,m,th*u)
    if t1 is None or t2 is None: continue
    F1=env(t1,a,b); F2=env(t2,a,b); n_t+=1
    if F2 > th*F1*(1+1e-9)+1e-15: viol+=1
    if F1>0: worst=max(worst,F2/(th*F1) if th>0 else 0)
print("homogeneity tests",n_t,"violations",viol,"max F(th u)/(th F(u))",worst)
