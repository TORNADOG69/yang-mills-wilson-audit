import numpy as np, itertools, math
rng=np.random.default_rng(11)
n=7
W=rng.random((n,n)); W=W+W.T            # reversible chain: P_ij = W_ij / sum_j W_ij, pi ~ row sums
P=W/W.sum(1,keepdims=True); pi=W.sum(1)/W.sum()
assert np.allclose(pi@P,pi)
D=np.diag(np.sqrt(pi)); Ssym=D@P@np.linalg.inv(D); ev=np.sort(np.abs(np.linalg.eigvalsh((Ssym+Ssym.T)/2)))[::-1]; lam=ev[1]
F=[rng.normal(size=n) for _ in range(6)]
def mom(idx,ts):
    v=pi*F[idx[0]]
    for a,b in zip(range(len(idx)-1),range(1,len(idx))):
        v=(v@np.linalg.matrix_power(P,ts[idx[b]]-ts[idx[a]]))*F[idx[b]]
    return v.sum()
def partitions(s):
    if not s: yield []; return
    f=s[0]
    for p in partitions(s[1:]):
        for i in range(len(p)): yield p[:i]+[[f]+p[i]]+p[i+1:]
        yield [[f]]+p
def cum(k,ts):
    tot=0
    for p in partitions(list(range(k))):
        b=len(p); tot+=(-1)**(b-1)*math.factorial(b-1)*np.prod([mom(sorted(B),ts) for B in p])
    return tot
print("lambda1",lam)
for k,gapsets in [(4,[(1,1,1),(2,2,2),(1,5,1),(5,1,5),(3,3,3),(1,8,1),(8,1,1)]),(5,[(1,1,1,1),(2,2,2,2),(1,4,1,4),(3,3,3,3)])]:
    for g in gapsets:
        ts=[0]+list(np.cumsum(g)); c=cum(k,ts); span=ts[-1]
        print(k,g,f"|k|={abs(c):.3e} lam^span={lam**span:.3e} ratio={abs(c)/lam**span:.3f}  lam^maxgap ratio={abs(c)/lam**max(g):.2e}")
