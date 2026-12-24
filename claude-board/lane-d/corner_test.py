# Split Hessian into diag / opposite / corner blocks; adversarially maximize lambda_max(corner part).
import torch, sys, math, itertools
sys.path.insert(0,'/home/claude/laned')
from h8_attack import lattice, hessian, dir2, jet, plaq_sum
torch.set_default_dtype(torch.float64)
def masks(L,d):
    shape=[L]*d; sites=list(itertools.product(*[range(n) for n in shape])); idx={s:i for i,s in enumerate(sites)}
    E=len(sites)*d; src=[0]*E; tgt=[0]*E
    for s in sites:
        for mu in range(d):
            t=list(s); t[mu]=(t[mu]+1)%L; e=idx[s]*d+mu; src[e]=idx[s]; tgt[e]=idx[tuple(t)]
    share=torch.zeros(E,E,dtype=torch.bool)
    for e in range(E):
        for f in range(E):
            if e!=f and len({src[e],tgt[e]}&{src[f],tgt[f]})>0: share[e,f]=True
    return share.repeat_interleave(3,0).repeat_interleave(3,1)
L,d,steps=map(int,sys.argv[1:4]); E,P=lattice(L,d); Mc=masks(L,d).double()
for init in ['haar','pi','id']:
    torch.manual_seed(0)
    Qraw={'haar':torch.randn(E,4),'pi':torch.tensor([1.,0,0,0]).repeat(E,1)*torch.sign(torch.randn(E,1))+0.3*torch.randn(E,4),'id':torch.tensor([1.,0,0,0]).repeat(E,1)+0.3*torch.randn(E,4)}[init]
    Qraw.requires_grad_(True); best=-1e9
    for it in range(steps):
        Q=(Qraw/Qraw.norm(dim=-1,keepdim=True)).detach()
        H=hessian(Q,P,E); H=0.5*(H+H.T); C=H*Mc
        w,V=torch.linalg.eigh(C); best=max(best,w[-1].item())
        v=V[:,-1]
        # gradient of v^T C(Q) v: corner part of directional 2nd derivative = full minus diag minus opposite; use autograd on full hessian quadratic restricted
        Qn=Qraw/Qraw.norm(dim=-1,keepdim=True)
        f=lambda x: plaq_sum(jet(Qn,x.view(E,3)),P)
        Hq=torch.autograd.functional.hessian(f,torch.zeros(3*E),create_graph=True)
        val=v@((Hq*Mc)@v)
        g,=torch.autograd.grad(val,Qraw)
        with torch.no_grad(): Qraw+=0.05*g/(g.norm()+1e-12)*math.sqrt(E)
    print(f"L={L} d={d} init={init}: max lam(corner part)={best:.4f}",flush=True)
