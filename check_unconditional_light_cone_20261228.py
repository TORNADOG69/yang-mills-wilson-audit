"""Independent checks for E6 (referee). (A) kernels J: reflection positivity on both torus
families, separation of K-orbits, l1 convergence. (B) enlarged gauge+phi model: conditional
reflection matrix across the diagonal plane, 3D patch, Z2 / Z3. (C) moments of phi."""
import numpy as np, itertools, time
rng=np.random.default_rng(1); t0=time.time()
def torus(L,diag):
    # half-lattice units; axis: (2L)^3 ; diagonal: <(2L,2L),(2L,-2L)> x 2L
    N=2*L
    if not diag:
        can=lambda y:(y[0]%N,y[1]%N,y[2]%N)
        S=[y for y in itertools.product(range(N),repeat=3)]
    else:
        def can(y):
            a,b=y[0]%(2*N),y[1]
            k=b//N; b-=k*N; a=(a-k*N)%(2*N)
            return (a,b,y[2]%N)
        S=[y for y in itertools.product(range(2*N),range(N),range(N))]
    return S,{y:i for i,y in enumerate(S)},can
def prop(S,ix,can,m2,k):
    n=len(S);A=np.zeros((n,n))
    for y in S:
        for mu,w in ((0,1),(1,1),(2,k)):
            for s in(1,-1):
                z=list(y);z[mu]+=s;A[ix[y],ix[can(z)]]+=w
    return np.linalg.inv((m2+2*(2+k))*np.eye(n)-A)
def rp(S,ix,can,J,th,side):
    P=[y for y in S if side(y)]
    M=J[np.ix_([ix[y] for y in P],[ix[can(th(y))] for y in P])]
    return np.linalg.eigvalsh((M+M.T)/2)[0],abs(M-M.T).max(),len(P)
print("(A) min eigenvalue of J(x-theta y) on the open half torus")
L=3
S,ix,can=torus(L,False);N=2*L
C1,C2=prop(S,ix,can,.3,.7),prop(S,ix,can,1.1,2.)
for nm,J in(("C1",C1),("C1*C2",C1*C2),("C1^2*C2",C1*C1*C2)):
    print(" axis torus",nm,"x0=0:",rp(S,ix,can,J,lambda y:(-y[0],y[1],y[2]),lambda y:0<y[0]<L)[:2],
      " x2=0:",rp(S,ix,can,J,lambda y:(y[0],y[1],-y[2]),lambda y:0<y[2]<L)[:2])
S,ix,can=torus(L,True)
C1,C2=prop(S,ix,can,.3,.7),prop(S,ix,can,1.1,2.)
for nm,J in(("C1",C1),("C1*C2",C1*C2),("C1^2*C2",C1*C1*C2)):
    print(" diag torus",nm,"x0=x1:",rp(S,ix,can,J,lambda y:(y[1],y[0],y[2]),lambda y:0<(y[0]-y[1])%(2*N)<N)[:2],
      " x0=-x1:",rp(S,ix,can,J,lambda y:(-y[1],-y[0],y[2]),lambda y:0<(y[0]+y[1])%(2*N)<N)[:2])
# separation, infinite-volume kernel by Fourier on a large torus
def cinf(m2,k,M=48):
    q=2*np.pi*np.arange(M)/M;a,b,c=np.meshgrid(q,q,q,indexing='ij')
    return np.fft.ifftn(1/(m2+2*(2+k)-2*np.cos(a)-2*np.cos(b)-2*k*np.cos(c))).real
R=4;reps=[(i,j,l) for i in range(R+1) for j in range(i+1) for l in range(R+1)]
Cs=[cinf(m,k) for m,k in((.3,.7),(1.1,2.),(5.,.5))]
V=np.array([[C[r] for C in Cs] for r in reps]);
d=min(np.max(abs(np.log(V[i])-np.log(V[j]))) for i in range(len(reps)) for j in range(i))
print(" separation: min over pairs of %d orbits of max |log ratio| ="%len(reps),d)
print("(B) enlarged model, diagonal plane x0=x1, patch {0,1}^3 (links, phi at the 6 plaquette centres)")
# half-unit centres: straddling (1,1,0),(1,1,2); right side of plane (x0>x1): (0,z) at (1,0,1) and (1,z) at (2,1,1)
P=[(1,1,0),(1,1,2)];Rr=[(1,0,1),(2,1,1)];th=lambda y:(y[1],y[0],y[2])
def J(x,y): return sum(w*C[tuple((np.array(x)-np.array(y))%48)] for w,C in zip((1.,.5,.7),(Cs[0],Cs[1]*Cs[0],Cs[2])))
def patch(q,beta,eps,delta,phis):
    O=lambda g:np.cos(2*np.pi*g/q)
    g=np.array(list(itertools.product(range(q),repeat=5)))  # a0,b0 (z=0 path), a1,b1 (z=1 path), v (z-link at (1,0))
    ph=np.array(list(itertools.product(phis,repeat=2)))
    G=np.repeat(g,len(ph),0);F=np.tile(ph,(len(g),1))
    A0=(G[:,0]+G[:,1])%q;A1=(G[:,2]+G[:,3])%q
    JLR=np.array([[J(x,th(y)) for y in Rr] for x in Rr]);JLL=np.array([[J(x,y) for y in Rr] for x in Rr])
    JLP=np.array([[J(x,y) for y in P] for x in Rr])
    worst=1e9
    for u,w in itertools.product(range(q),repeat=2):      # plane links at (0,0),(1,1)
      for f in itertools.product(phis,repeat=2):          # plane phi
        s1=O(G[:,0]+G[:,4]-G[:,2]-u); s2=O(G[:,1]+w-G[:,3]-G[:,4])
        one=(beta+eps*F[:,0])*s1+(beta+eps*F[:,1])*s2+delta*np.einsum('ij,jk,ik->i',F,JLL,F)+2*delta*F@(JLP@np.array(f))
        X=(beta+eps*f[0])*O(A0[:,None]-A0[None])+(beta+eps*f[1])*O(A1[:,None]-A1[None])+2*delta*F@JLR@F.T
        M=np.exp(X)*np.exp(one)[:,None]*np.exp(one)[None]
        ev=np.linalg.eigvalsh(M);worst=min(worst,ev[0]/ev[-1])
        if q==3 and (u,w)!=(0,0) and (u,w)!=(1,2): break
    return worst
print(" Z2 beta=.7 eps=.5 delta=.4 phi in{0,.5,1}: min/max eig",patch(2,.7,.5,.4,(0,.5,1)))
print(" Z3 beta=1  eps=.5 delta=.4 phi in{0,1}  :",patch(3,1.,.5,.4,(0,1)))
print(" Z3 beta=0  eps=.5 delta=.4              :",patch(3,0.,.5,.4,(0,1)))
print(" controls: delta=-.4 (Z2):",patch(2,.7,.5,-.4,(0,.5,1)),"  beta=-1 (Z3):",patch(3,-1.,.5,.4,(0,1)))
print("(C) E[phi|s], E[phi^2|s] against 1/2+s/12, 1/3+s/12+s^2/360")
x,wg=np.polynomial.legendre.leggauss(40);x=(x+1)/2
for s in(.2,.1,.05):
    r=wg*np.exp(s*x);r/=r.sum();print("  s",s,((r*x).sum()-.5-s/12)/s**3,"(-1/720=%.6f)"%(-1/720),((r*x*x).sum()-1/3-s/12-s*s/360)/s**3)
print("time %.1fs"%(time.time()-t0))
