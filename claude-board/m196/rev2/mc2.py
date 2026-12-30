import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 7)
def haar(n):
    q=rng.normal(size=(n,4)); return q/np.linalg.norm(q,axis=1,keepdims=True)
def mul(p,q):
    a1,b1,c1,d1=p.T; a2,b2,c2,d2=q.T
    return np.stack([a1*a2-b1*b2-c1*c2-d1*d2, a1*b2+b1*a2+c1*d2-d1*c2, a1*c2-b1*d2+c1*a2+d1*b2, a1*d2+b1*c2-c1*b2+d1*a2],1)
def inv(p): return p*np.array([1,-1,-1,-1])
def add(x,d,s=1): y=list(x); y[d]+=s; return tuple(y)
def cube_plaqs(x,ds):
    out=[]
    for d in ds:
        a,b=[e for e in ds if e!=d]
        out.append((x,a,b)); out.append((add(x,d),a,b))
    return out
def hol(U,p):
    x,a,b=p
    return mul(mul(U[(x,a)],U[(add(x,a),b)]),mul(inv(U[(add(x,b),a)]),inv(U[(x,b)])))
def links(plist):
    s=set()
    for (x,a,b) in plist: s|={(x,a),(x,b),(add(x,a),b),(add(x,b),a)}
    return s
def est(spins,N=8_000_000,B=250_000,fixed=None):
    # spins: dict plaquette -> 2j (1 = fund, 2 = adjoint)
    Ls=links(spins.keys()); tot=0; tot2=0
    for _ in range(N//B):
        U={l:haar(B) for l in Ls}
        if fixed:
            for l,q in fixed.items(): U[l]=np.tile(q,(B,1))
        pr=np.ones(B)
        for p,s in spins.items():
            c=hol(U,p)[:,0]   # cos(theta)
            pr*= 2*c if s==1 else (4*c*c-1)   # chi_1/2 = 2cos, chi_1 = 4cos^2-1
        tot+=pr.sum(); tot2+=(pr*pr).sum()
    m=tot/N; return m, np.sqrt(tot2/N-m*m)/np.sqrt(N), len(Ls)
O=(0,0,0,0)
A=cube_plaqs(O,(0,1,2))
Bc=cube_plaqs((0,-1,0,0),(0,1,3))   # shares only link (O,0) with A
print("shared links A,B:", links(A)&links(Bc), "shared plaqs:", set(A)&set(Bc))
m,s,n=est({p:1 for p in A}); print(f"cube: {m:.5f} +- {s:.5f}  (1/16={1/16:.5f}) links {n}")
m,s,n=est({p:1 for p in A+Bc},N=24_000_000); print(f"two cubes, one link: {m:.6f} +- {s:.6f}  (1/256={1/256:.6f}) links {n}")
# gauge argument: fix the shared link to several elements, cube integral should stay 1/16
for q in [np.array([1,0,0,0.]),np.array([0,1,0,0.]),np.array([np.cos(1.),0,np.sin(1.),0])]:
    m,s,n=est({p:1 for p in A},fixed={(O,0):q}); print(f"cube with shared link fixed to {np.round(q,3)}: {m:.5f} +- {s:.5f}")
# two cubes sharing a face; shared face spin 1, other 10 faces spin 1/2  (claim: 1/256)
C2=cube_plaqs((0,0,0,-1),(0,1,2)) if False else cube_plaqs((0,0,0,0),(0,1,3))
sh=set(A)&set(C2); print("shared plaqs A,C2:",sh)
sp={p:1 for p in A+C2 if p not in sh}; sp.update({p:2 for p in sh})
m,s,n=est(sp,N=24_000_000); print(f"face-glued pair, shared face spin 1: {m:.6f} +- {s:.6f} (claim 1/256={1/256:.6f})")
sp={p:1 for p in A+C2 if p not in sh}
m,s,n=est(sp,N=8_000_000); print(f"area-10 sphere: {m:.6f} +- {s:.6f} (1/256)")
