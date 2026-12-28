# B75: cap for a T x L^3 reference under Dot's mixed-aspect chain (same step as b66/chain.py, float version for the search).
# Step (n,m,k), input u0: for each axis i (first step: u_1=(k/n)log(1+h), axes 1..3), pick smallest t in (0,1) with
#   g(t)=(m/n)log(1+t^n)-log(1+t^m) >= u_i  (guard u_i < (m/n-1)log2), a_i=(k/m)log(1+t^m)-log(1+t^k), u_{i+1}=(k/m)u_i+a_i; z(m,k)=a_3.
# Target: some (m,2m) with z(m,2m) <= 0.0232 (M123 threshold for Dot's dyadic theorem). Cap(T,L) = sup h for which a chain exists.
import math, sys, functools
TH=0.0232
def solve_t(n,m,u):
    if u >= (m/n-1)*math.log(2)*(1-1e-12): return None
    g=lambda t:(m/n)*math.log1p(t**n)-math.log1p(t**m)
    if g(1-1e-15) < u: return None
    lo,hi=0.0,1.0
    for _ in range(80):
        mid=(lo+hi)/2
        if g(mid)>=u: hi=mid
        else: lo=mid
    return hi
def step(n,m,k,u,first):
    if first:
        uu=(k/n)*math.log1p(u); start=1
    else:
        uu=u; start=0
    a=None
    for i in range(start,4):
        t=solve_t(n,m,uu)
        if t is None: return None
        a=(k/m)*math.log1p(t**m)-math.log1p(t**k); uu=(k/m)*uu+a
    return a
RAT=[1.25,1.3,1.35,1.4,1.45,1.5,1.55,1.6,1.7,1.8,1.9,2.0]
def feasible(T,L,h,maxlen=700,want_chain=False):
    best={}; par={}
    front=[]
    for r in RAT:
        k=max(L+1,round(L*r))
        if k>2*L: continue
        z=step(T,L,k,h,True)
        if z is None: continue
        if (L,k) not in best or z<best[(L,k)]:
            best[(L,k)]=z; par[(L,k)]=None
    order=sorted(best)
    i=0
    while i<len(order):
        (n,m)=order[i]; i+=1; z=best[(n,m)]
        if m==2*n and z<=TH:
            if want_chain:
                ch=[(n,m)]; p=par[(n,m)]
                while p: ch.append(p); p=par[p]
                return True, list(reversed(ch)), z
            return True
        if m>maxlen: continue
        for r in RAT:
            k=max(m+1,round(m*r))
            if k>2*m: continue
            z2=step(n,m,k,z,False)
            if z2 is None: continue
            if (m,k) not in best or z2<best[(m,k)]-1e-15:
                new=(m,k) not in best
                best[(m,k)]=z2; par[(m,k)]=(n,m)
                if new: order.append((m,k)); order.sort(key=lambda x:(x[0],x[1])) if False else None
    return (False,None,None) if want_chain else False
def cap(T,L):
    lo,hi=0.0,min(1.0,math.exp((L/T-1)*math.log(2))-1)
    if not feasible(T,L,1e-9): return 0.0,None
    for _ in range(30):
        mid=(lo+hi)/2
        if feasible(T,L,mid): lo=mid
        else: hi=mid
    ok,ch,z=feasible(T,L,lo,want_chain=True)
    return lo,(ch,z)
if __name__=="__main__":
    pairs=[tuple(map(int,a.split(','))) for a in sys.argv[1:]] or [(2,3),(2,4),(2,5)]
    for T,L in pairs:
        c,info=cap(T,L)
        print(f"T={T} L={L} (L/T={L/T:.3f}): cap h <= {c:.6f}", ("chain "+str([info[0][0][0]]+[p[1] for p in info[0]])+f" terminal z={info[1]:.5f}") if info and info[0] else "",flush=True)
