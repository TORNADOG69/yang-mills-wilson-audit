# Adversarial ascent of lambda_max(Hess + D_A D_A^*) where D_A^* = adjoint covariant divergence.
# Conjecture SOS-1: Hess(sum_p Re q_p) + D_A D_A^*  <=  4d  (quaternion metric). Implies H8.
import torch, sys, math, itertools
sys.path.insert(0,'/home/claude/laned')
from h8_attack import qmul, qconj, hessian, dir2
torch.set_default_dtype(torch.float64)

def build(L,d):
    shape=[L]*d; sites=list(itertools.product(*[range(n) for n in shape])); idx={s:i for i,s in enumerate(sites)}
    def lk(s,mu): return idx[s]*d+mu
    def sh(s,mu): s=list(s); s[mu]=(s[mu]+1)%L; return tuple(s)
    P=[]; src=[]; tgt=[]
    for s in sites:
        for mu in range(d):
            src.append(idx[s]); tgt.append(idx[sh(s,mu)])
            for nu in range(mu+1,d): P.append((lk(s,mu),lk(sh(s,mu),nu),lk(sh(s,nu),mu),lk(s,nu)))
    return len(sites), len(sites)*d, torch.tensor(P), torch.tensor(src), torch.tensor(tgt)

def adinv_apply(Q, x):  # Ad_{Q^{-1}} x = Qbar x Q
    x4=torch.cat([torch.zeros_like(x[:,:1]), x],-1)
    return qmul(qmul(qconj(Q), x4), Q)[:,1:]

def divnorm2(Qraw, x, V, src, tgt):
    Q=Qraw/Qraw.norm(dim=-1,keepdim=True)
    y=torch.zeros(V,3).index_add(0, src, x).index_add(0, tgt, -adinv_apply(Q,x))
    return (y*y).sum()

def full_matrix(Q, P, E, V, src, tgt):
    H=hessian(Q,P,E); H=0.5*(H+H.T)
    G=torch.autograd.functional.hessian(lambda z: divnorm2(Q, z.view(E,3), V, src, tgt), torch.zeros(3*E))
    return H, 0.5*(G+G.T)

def run(L,d,seed,steps,init):
    torch.manual_seed(seed)
    V,E,P,src,tgt=build(L,d)
    if init=='haar': Qraw=torch.randn(E,4)
    elif init=='id': Qraw=torch.tensor([1.,0,0,0]).repeat(E,1)+0.3*torch.randn(E,4)
    elif init=='pi':  # pi-flux-ish: random center signs + noise
        Qraw=torch.tensor([1.,0,0,0]).repeat(E,1)*torch.sign(torch.randn(E,1))+0.3*torch.randn(E,4)
    Qraw.requires_grad_(True); best=-1e9; bestH=-1e9
    for it in range(steps):
        Q=(Qraw/Qraw.norm(dim=-1,keepdim=True)).detach()
        H,G=full_matrix(Q,P,E,V,src,tgt)
        w,Vv=torch.linalg.eigh(H+G); lam=w[-1].item(); best=max(best,lam)
        bestH=max(bestH, torch.linalg.eigvalsh(H)[-1].item())
        v=Vv[:,-1].view(E,3)
        val=dir2(Qraw,P,v)+divnorm2(Qraw,v,V,src,tgt)
        g,=torch.autograd.grad(val,Qraw)
        with torch.no_grad(): Qraw+=0.05*g/(g.norm()+1e-12)*math.sqrt(E)
    return best,bestH

if __name__=='__main__':
    L,d,n,steps=map(int,sys.argv[1:5])
    for s in range(n):
        for init in ['haar','id','pi']:
            b,bh=run(L,d,s,steps,init)
            print(f"L={L} d={d} seed={s} init={init}: max lam(H+DD*)={b:.5f} (target <= {4*d}), max lam(H)={bh:.5f}",flush=True)
