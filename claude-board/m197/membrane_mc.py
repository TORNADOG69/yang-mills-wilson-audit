# M197: Monte Carlo of Haar integrals of products of SU(2) characters over plaquettes, to test whether a spin-1 "membrane" on an interior
# face of a 3-chain multiplies the activity by exactly 3u_1 (gamma = 1), in configurations beyond the two-cube case.
import numpy as np, itertools, sys
rng=np.random.default_rng(11)
def haar(n):
    q=rng.normal(size=(n,4)); return q/np.linalg.norm(q,axis=1,keepdims=True)
def qmul(a,b):
    a0,a1,a2,a3=a.T; b0,b1,b2,b3=b.T
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0],1)
def qinv(a): return a*np.array([1,-1,-1,-1])
def chi(j,c):  # c = cos(theta/2)... for unit quaternion, half-trace = q0 = cos(t); chi_j = sin((2j+1)t)/sin t
    t=np.arccos(np.clip(c,-1,1)); s=np.sin(t); s=np.where(np.abs(s)<1e-12,1e-12,s); return np.sin((2*j+1)*t)/s
D=4
def plaq_links(x,mu,nu):
    e=lambda y,d: (tuple(y),d)
    y1=list(x); y1[mu]+=1; y2=list(x); y2[nu]+=1
    return [(e(x,mu),1),(e(y1,nu),1),(e(y2,mu),-1),(e(x,nu),-1)]
def cube_faces(x,dirs):
    out=[]
    for d in dirs:
        a,b=[k for k in dirs if k!=d]; out.append((tuple(x),a,b)); y=list(x); y[d]+=1; out.append((tuple(y),a,b))
    return out
def integral(plaqs,N=400000,reps=8):
    links=sorted({l for (x,mu,nu,j) in plaqs for (l,s) in plaq_links(x,mu,nu)}); idx={l:i for i,l in enumerate(links)}
    vals=[]
    for r in range(reps):
        U=[haar(N) for _ in links]; prod=np.ones(N)
        for (x,mu,nu,j) in plaqs:
            q=None
            for (l,s) in plaq_links(x,mu,nu):
                v=U[idx[l]] if s>0 else qinv(U[idx[l]]); q=v if q is None else qmul(q,v)
            prod*=chi(j,q[:,0])
        vals.append(prod.mean())
    v=np.array(vals); return v.mean(), v.std()/np.sqrt(reps)
def boundary_with_membranes(cubes,membranes):
    cnt={}
    for (x,dirs) in cubes:
        for f in cube_faces(x,dirs): cnt[f]=cnt.get(f,0)^1
    pl=[(f[0],f[1],f[2],0.5) for f,v in cnt.items() if v]
    pl+= [(m[0],m[1],m[2],1.0) for m in membranes]
    return pl
O=(0,0,0,0)
cases={
 "two cubes, same 3D, membrane on shared face": ([(O,(0,1,2)),((0,0,1,0),(0,1,2))],[((0,0,1,0),0,1)], 2**-8),
 "two cubes, different 3D subspaces, membrane on shared face": ([(O,(0,1,2)),(O,(0,1,3))],[(O,0,1)], 2**-8),
 "three cubes in a row, two membranes": ([(O,(0,1,2)),((0,0,1,0),(0,1,2)),((0,0,2,0),(0,1,2))],[((0,0,1,0),0,1),((0,0,2,0),0,1)], 2**-12),
 "three cubes in a row, one membrane": ([(O,(0,1,2)),((0,0,1,0),(0,1,2)),((0,0,2,0),(0,1,2))],[((0,0,1,0),0,1)], None),
}
for name,(cubes,mem,pred) in cases.items():
    pl=boundary_with_membranes(cubes,mem); m,e=integral(pl)
    print(f"{name}: integral = {m:.6f} +- {e:.6f}" + (f"   (product-of-cubes prediction {pred:.6f})" if pred else ""))
