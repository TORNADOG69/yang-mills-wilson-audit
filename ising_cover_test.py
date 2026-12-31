"""Test of the one-step cover estimate (H) in an interacting model, exact sums.
2D Ising, block spin with 2x2 blocks, kernel prod exp(h V sum s)/(2 cosh(h sum s)).
A = n x w coarse blocks (periodic), B = 2n x w. rho_A = exp(beta sum ss), g(V) = [T_B rho_B (V lifted)]^(1/2).
Prints relative L1 error, sup error of log(T_A rho_A/g), and the plain torus effect 2 log Z_A - log Z_B."""
import numpy as np, itertools, sys
def rows(k): return np.array(list(itertools.product((-1,1),repeat=k)))
def run(beta,h,w,nmax):
    k=2*w; R=rows(k); S=len(R)
    inrow=np.exp(beta*(R*np.roll(R,-1,1)).sum(1)); C=np.exp(beta*R@R.T)
    bs=R.reshape(S,w,2).sum(2)                                   # half-block sums
    M={}
    for V in rows(w):                                            # two fine rows with coarse row V
        s=bs[:,None,:]+bs[None,:,:]                              # block sums
        K=np.exp((h*V*s-np.log(2*np.cosh(h*s))).sum(-1))
        M[tuple(V)]=(inrow[:,None]*C*inrow[None,:]*K)@C          # row1,row2 -> next row1
    sc=max(m.max() for m in M.values()); 
    for v in M: M[v]=M[v]/sc
    out=[]
    Vs=list(M)
    for n in range(1,nmax+1):
        a=[];g=[]
        for c in itertools.product(Vs,repeat=n):
            P=np.eye(S)
            for v in c: P=P@M[v]
            a.append(np.trace(P)); g.append(np.sqrt(np.einsum('ij,ji->',P,P)))
        a=np.array(a);g=np.array(g); r=np.log(a/g)
        T=sum(M.values()); Tn=np.linalg.matrix_power(T,n)
        out.append((n,abs(a-g).sum()/g.sum(),abs(r).max(),2*np.log(np.trace(Tn))-np.log(np.trace(Tn@Tn))))
    return out
for beta in (.3,.4407,.6,.9):
    for h in (.5,2.):
        print(f'beta={beta} h={h}  '+'  '.join(f'n={n}: L1 {e:.1e} sup {s:.1e} z {z:.2e}' for n,e,s,z in run(beta,h,2,5)),flush=True)
print('w=3'); 
for beta in (.4407,.6): print(beta,'  '.join(f'n={n}: L1 {e:.1e} sup {s:.1e} z {z:.2e}' for n,e,s,z in run(beta,1.,3,3)),flush=True)
