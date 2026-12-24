# Extended (non-tangent) form: M_full(tau) - sum_e c_e |tau_e|^2 on all of H^E. Is lambda_max <= 4d ?
import torch, sys, math
sys.path.insert(0,'/home/claude/laned')
from h8_attack import qmul, qconj, lattice, plaq_sum, hessian
torch.set_default_dtype(torch.float64)
def ext_matrix(Q,P,E):
    M=torch.autograd.functional.hessian(lambda t: plaq_sum(Q+t.view(E,4),P), torch.zeros(4*E))
    a=qmul(Q[P[:,0]],Q[P[:,1]]); b=qmul(Q[P[:,3]],Q[P[:,2]]); cos=(a*b).sum(-1)
    c=torch.zeros(E).index_add(0,P.reshape(-1),cos.repeat_interleave(4))
    return 0.5*(M+M.T)-torch.diag(c.repeat_interleave(4))
if __name__=="__main__":
    L,d,n=map(int,sys.argv[1:4]); E,P=lattice(L,d)
    for k in range(n):
        torch.manual_seed(k)
        Q=torch.randn(E,4) if k%2==0 else torch.tensor([1.,0,0,0]).repeat(E,1)*torch.sign(torch.randn(E,1))+0.2*torch.randn(E,4)
        Q=Q/Q.norm(dim=-1,keepdim=True)
        X=ext_matrix(Q,P,E); H=hessian(Q,P,E)
        print(k,'ext %.4f tangent %.4f'%(torch.linalg.eigvalsh(X)[-1].item(), torch.linalg.eigvalsh(0.5*(H+H.T))[-1].item()))
