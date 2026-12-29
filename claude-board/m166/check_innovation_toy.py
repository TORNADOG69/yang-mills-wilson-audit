# M166: toy checks of Astra's SpatialInnovation subtraction formula and SpatialProduct's vector/sign-rounding bound.
# (1) Periodic chain of N steps with a symmetric positive transfer T on S states; near cut A = (x at slot 0, y at slot H), far pair
#     C = (z at slot N-d, w at slot H+d). Source f = sum of a site function phi over slots 1..H-1 (inside the first half).
#     Claim: h = E[f|A] = M/K_H, k = E[f|C] = (T^d M T^d)/K_{H+2d}, and P_A k = B/K_H with B = T^d (K_{H-2d} o k) T^d.
import numpy as np, itertools
rng=np.random.default_rng(4)
S=3; N=8; H=4; d=1
A=rng.random((S,S))+0.2; T=(A+A.T)/2; phi=rng.normal(size=S)
mp=np.linalg.matrix_power
K=lambda j: mp(T,j)
# marked kernel M(x,y) = sum over interior slot s of T^s diag(phi) T^(H-s)
M=sum(K(s)@np.diag(phi)@K(H-s) for s in range(1,H))
# brute force over all paths
Z=0.0; Eh={}; tot={}
paths=list(itertools.product(range(S),repeat=N))
w=lambda p: np.prod([T[p[i],p[(i+1)%N]] for i in range(N)])
num_A=np.zeros((S,S)); den_A=np.zeros((S,S)); num_C=np.zeros((S,S)); den_C=np.zeros((S,S)); num_Ak=np.zeros((S,S))
fs=[]; ws=[]
for p in paths:
    wt=w(p); f=sum(phi[p[s]] for s in range(1,H))
    x,y,z,ww=p[0],p[H],p[N-d],p[H+d]
    num_A[x,y]+=wt*f; den_A[x,y]+=wt; num_C[z,ww]+=wt*f; den_C[z,ww]+=wt
h_bf=num_A/den_A; k_bf=num_C/den_C
h_f=M/K(H); k_f=(K(d)@M@K(d))/K(H+2*d)
for p in paths:
    wt=w(p); x,y,z,ww=p[0],p[H],p[N-d],p[H+d]; num_Ak[x,y]+=wt*k_bf[z,ww]
PAk_bf=num_Ak/den_A
B=K(d)@(K(H-2*d)*k_f)@K(d); PAk_f=B/K(H)
print("h formula error",np.abs(h_bf-h_f).max(),"  k formula error",np.abs(k_bf-k_f).max(),"  P_A k = B/K_H error",np.abs(PAk_bf-PAk_f).max())
# screening identity <g,h> = F - ||k||^2 with g = h - P_A k (expectations under the chain law)
pA=den_A/den_A.sum(); pC=den_C/den_C.sum()
F=(pA*h_f**2).sum(); kk=(pC*k_f**2).sum(); g=h_f-PAk_f
print("<g,h> =",(pA*g*h_f).sum()," F - ||k||^2 =",F-kk)
# (2) SpatialProduct's vector bound: for S real matrix (signed amplitude), D >= 0 entrywise, b = S*D:
#     some sign product U(l)V(r) achieves sum b U V >= (2/pi) (sum|b|)^2 / (||D||_op * nu(S)), nu = nuclear norm.
viol=0
for t in range(300):
    m,n=rng.integers(2,7,size=2); Sm=rng.normal(size=(m,n)); Dm=rng.random((m,n)); b=Sm*Dm
    Uu,sv,Vt=np.linalg.svd(Sm,full_matrices=False); X=Uu*np.sqrt(sv); Y=(Vt.T)*np.sqrt(sv)
    u=np.linalg.norm(X,axis=1); v=np.linalg.norm(Y,axis=1)
    # exact expected value of Gaussian sign rounding
    Ev=(b*(2/np.pi)*np.arcsin(np.clip(Sm/np.outer(u,v),-1,1))).sum()
    bound=(2/np.pi)*np.abs(b).sum()**2/(np.linalg.norm(Dm,2)*sv.sum())
    if Ev < bound-1e-12: viol+=1
print("rounding bound violations over 300 random cases:",viol)
