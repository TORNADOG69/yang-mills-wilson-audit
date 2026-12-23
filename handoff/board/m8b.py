import numpy as np
exec(open('m8.py').read().split("rng=np.random")[0])
rng=np.random.default_rng(2)
def rand_lc():
    k=rng.integers(0,4)
    if k==0: inc=rng.uniform(0.02,3)*np.ones(J)                       # geometric (boundary of LC)
    elif k==1: inc=np.sort(rng.exponential(rng.uniform(0.01,2),J))
    elif k==2: inc=np.concatenate([np.full(rng.integers(1,6),rng.uniform(0.01,0.3)),np.full(J,rng.uniform(1,8))])[:J]
    else: inc=np.sort(rng.uniform(0,rng.uniform(0.05,5),J))
    a=np.exp(-np.concatenate([[0],np.cumsum(inc)[:-1]])); return a
# CG fusion on coefficient sequences: (rho*chi_A) coefficients
def fuse(a,A):
    out=np.zeros(J)
    for l in range(J):
        s=0
        for j in range(max(0,l-A),min(J,l+A+1)):
            if (j+A+l)%2==0 and abs(j-A)<=l<=j+A: s+=d[j]*a[j]
        out[l]=s/d[l]
    return out
mins={'1var':1,'sphere':1}; clos=0; n=0
for trial in range(4000):
    a=rand_lc(); rho=fromc(a)
    if rho.min()<=0: continue
    n+=1
    mins['1var']=min(mins['1var'],gks2(rho))
    if not lc_seq(coeffs(rho**4)): clos+=1
    # sphere of np plaquettes, two with insertions, others with weight b (also LC)
    b=rand_lc(); npl=rng.integers(2,7)
    for A in (1,2,3):
        for B in (1,2,3):
            fa=fuse(a,A); fb=fuse(b,B)
            rest=b**(npl-2)
            Z =(d**2*a*b*rest).sum()
            EA=(d**2*fa*b*rest).sum()/Z; EB=(d**2*a*fb*rest).sum()/Z; EAB=(d**2*fa*fb*rest).sum()/Z
            c=EAB-EA*EB; mins['sphere']=min(mins['sphere'],c/max(abs(EA*EB),1e-12) if abs(EA*EB)>1e-9 else 0)
print("LC-sequence class, members",n,": min 1-var normalized cov",round(mins['1var'],5),"; powering closure failures",clos,"; sphere min Cov/(E_A E_B)",round(mins['sphere'],5))
