import numpy as np, itertools
rng=np.random.default_rng(1)
def mul(a,b):
    return np.array([a[0]*b[0]-a[1:]@b[1:],*(a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:]))])
inv=lambda a:a*np.array([1,-1,-1,-1])
d,L,N=3,3,3;n=L*N;h=L//2
U=rng.normal(size=(n,)*d+(d,4));U/=np.linalg.norm(U,axis=-1,keepdims=True)
E=np.eye(d,dtype=int)
def tree(U,c,t):  # product from centre site c to t (unwrapped)
    p=np.array([1.,0,0,0]);s=np.array(c)
    for m in range(d):
        while s[m]!=t[m]:
            if t[m]>s[m]: p=mul(p,U[tuple(s%n)][m]);s=s+E[m]
            else: s=s-E[m];p=mul(p,inv(U[tuple(s%n)][m]))
    return p
def paths(U,x,m):
    c=np.array(x)*L+h;out=[]
    for w in itertools.product(range(-h,h+1),repeat=d-1):
        t=c.copy();t[[i for i in range(d) if i!=m]]+=w;t[m]+=h
        t2=t+E[m];out.append(mul(mul(tree(U,c,t),U[tuple(t%n)][m]),inv(tree(U,c+L*E[m],t2))))
    return np.array(out)
def plaq(U,s,m,k):
    s=np.array(s);g=lambda s,m:U[tuple(s%n)][m]
    return mul(mul(g(s,m),g(s+E[m],k)),mul(inv(g(s+E[k],m)),inv(g(s,k))))
T=rng.integers(0,2,size=(N,)*d+(d,))
F=U.copy()
for s in itertools.product(range(n),repeat=d):
    for m in range(d):
        if s[m]%L==L-1 and T[tuple(i//L for i in s)+(m,)]: F[s][m]*=-1
err=max(abs(paths(F,x,m)-(-1)**T[x+(m,)]*paths(U,x,m)).max() for x in itertools.product(range(N),repeat=d) for m in range(d))
bad=0;cnt={}
for s in itertools.product(range(n),repeat=d):
    for m in range(d):
        for k in range(m+1,d):
            x=np.array([i//L for i in s]);sg=1
            if s[m]%L==L-1 and s[k]%L==L-1:
                par=T[tuple(x)][m]+T[tuple((x+E[m])%N)][k]+T[tuple((x+E[k])%N)][m]+T[tuple(x)][k]
                sg=(-1)**par
                cnt[(tuple(x),m,k)]=cnt.get((tuple(x),m,k),0)+1
            bad=max(bad,abs(plaq(F,s,m,k)-sg*plaq(U,s,m,k)).max())
print("paths err",err,"plaq err",bad,"corners per coarse plaq",set(cnt.values()),"L^(d-2)=",L**(d-2))
