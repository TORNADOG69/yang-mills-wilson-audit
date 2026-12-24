import torch, sys, math, itertools
sys.path.insert(0,'/home/claude/laned')
from h8_attack import qmul, qconj, hessian, dir2
torch.set_default_dtype(torch.float64)

def lattice2(L, d):
    shape=[L]*d
    sites=list(itertools.product(*[range(n) for n in shape])); idx={s:i for i,s in enumerate(sites)}
    def lk(s,mu): return idx[s]*d+mu
    def sh(s,mu,k=1): s=list(s); s[mu]=(s[mu]+k)%shape[mu]; return tuple(s)
    P=[]; DIV=[]  # DIV entries: (vertex, edge, sign, transported?)
    for s in sites:
        for mu in range(d):
            for nu in range(mu+1,d): P.append((lk(s,mu),lk(sh(s,mu),nu),lk(sh(s,nu),mu),lk(s,nu)))
    for s in sites:
        for mu in range(d):
            DIV.append((idx[s], lk(s,mu), +1, 0))           # outgoing edge, x lives at s
            DIV.append((idx[s], lk(sh(s,mu,-1),mu), -1, 1)) # incoming edge, transport by Ad(Q^-1)
    return len(sites), len(sites)*d, torch.tensor(P), DIV

def rot(Q):  # R(Q) x = Q x Qbar on imaginary parts, batched
    E=Q.shape[0]
    basis=torch.eye(4)[1:]  # imaginary units
    out=torch.stack([qmul(qmul(Q, basis[i].expand(E,4)), qconj(Q))[:,1:] for i in range(3)], -1)
    return out  # columns are images of basis

def divmat(Q, V, E, DIV, sgn_in=-1):
    R=rot(Q); D=torch.zeros(3*V,3*E)
    for (v,e,s,tr) in DIV:
        blk = torch.eye(3) if tr==0 else R[e].T
        ss = s if tr==0 else sgn_in
        D[3*v:3*v+3, 3*e:3*e+3] += ss*blk
    return D

def test(L,d,n=20,sgn_in=-1,seed=0):
    torch.manual_seed(seed)
    V,E,P,DIV=lattice2(L,d)
    worst=1e9
    for k in range(n):
        if k%3==0: Q=torch.randn(E,4)
        elif k%3==1: Q=torch.tensor([1.,0,0,0]).repeat(E,1)+0.5*torch.randn(E,4)
        else: Q=torch.tensor([1.,0,0,0]).repeat(E,1)+2*torch.randn(E,4)
        Q=Q/Q.norm(dim=-1,keepdim=True)
        H=hessian(Q,P,E); H=0.5*(H+H.T)
        D=divmat(Q,V,E,DIV,sgn_in)
        M=4*d*torch.eye(3*E)-H-D.T@D
        w=torch.linalg.eigvalsh(M)[0].item(); worst=min(worst,w)
        print(k, 'lam_max(H)=%.4f  min eig(4d-H-DD*)=%.4f'%(torch.linalg.eigvalsh(H)[-1].item(), w), flush=True)
    return worst

if __name__=='__main__':
    L,d,n,sg=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
    print('worst', test(L,d,n,sg))
