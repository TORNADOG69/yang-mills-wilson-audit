import torch, sys, math
sys.path.insert(0,'/home/claude/laned')
from h8_attack import qmul, lattice, plaq_sum
from ext_test import ext_matrix
torch.set_default_dtype(torch.float64)
def val(Qraw,P,E,v):
    Q=Qraw/Qraw.norm(dim=-1,keepdim=True)
    s=torch.zeros((),requires_grad=True)
    f=plaq_sum(Q+s*v,P); g,=torch.autograd.grad(f,s,create_graph=True); h,=torch.autograd.grad(g,s,create_graph=True)
    a=qmul(Q[P[:,0]],Q[P[:,1]]); b=qmul(Q[P[:,3]],Q[P[:,2]]); cos=(a*b).sum(-1)
    c=torch.zeros(E).index_add(0,P.reshape(-1),cos.repeat_interleave(4))
    return h-(c*(v*v).sum(-1)).sum()
L,d,n,steps=map(int,sys.argv[1:5]); E,P=lattice(L,d)
for seed in range(n):
  for init in ['haar','pi']:
    torch.manual_seed(seed)
    Qraw=torch.randn(E,4) if init=='haar' else torch.tensor([1.,0,0,0]).repeat(E,1)*torch.sign(torch.randn(E,1))+0.3*torch.randn(E,4)
    Qraw.requires_grad_(True); best=-1e9
    for it in range(steps):
        Q=(Qraw/Qraw.norm(dim=-1,keepdim=True)).detach()
        w,V=torch.linalg.eigh(ext_matrix(Q,P,E)); best=max(best,w[-1].item())
        g,=torch.autograd.grad(val(Qraw,P,E,V[:,-1].view(E,4)),Qraw)
        with torch.no_grad(): Qraw+=0.05*g/(g.norm()+1e-12)*math.sqrt(E)
    print(f"L={L} d={d} seed={seed} init={init}: max ext lam={best:.5f} (4d={4*d})",flush=True)
