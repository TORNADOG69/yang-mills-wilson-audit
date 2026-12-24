# Adversarial search for configurations with lambda_max(Hess Re-sum) > 16 (quaternion metric),
# i.e. Hess S > 8 beta in the matrix metric |X|^2=-Tr X^2 (H8). SU(2) Wilson, d-dim torus.
import torch, itertools, sys, math
torch.set_default_dtype(torch.float64)

def qmul(a, b):
    a0,a1,a2,a3 = a.unbind(-1); b0,b1,b2,b3 = b.unbind(-1)
    return torch.stack([a0*b0-a1*b1-a2*b2-a3*b3,
                        a0*b1+a1*b0+a2*b3-a3*b2,
                        a0*b2-a1*b3+a2*b0+a3*b1,
                        a0*b3+a1*b2-a2*b1+a3*b0], -1)
def qconj(a): return torch.cat([a[...,:1], -a[...,1:]], -1)

def lattice(L, d):
    shape = [L]*d if isinstance(L,int) else list(L)
    sites = list(itertools.product(*[range(n) for n in shape]))
    idx = {s:i for i,s in enumerate(sites)}
    nS = len(sites)
    def lk(s, mu): return idx[s]*d+mu
    def sh(s, mu): s=list(s); s[mu]=(s[mu]+1)%shape[mu]; return tuple(s)
    P = []
    for s in sites:
        for mu in range(d):
            for nu in range(mu+1, d):
                P.append((lk(s,mu), lk(sh(s,mu),nu), lk(sh(s,nu),mu), lk(s,nu)))
    return nS*d, torch.tensor(P)

def plaq_sum(Q, P):
    a = qmul(Q[P[:,0]], Q[P[:,1]]); b = qmul(Q[P[:,3]], Q[P[:,2]])
    return (a*b).sum()          # Re(a conj(b)) = <a,b>

def jet(Q, x):
    # 2-jet of exp(x)Q at x=0 (exact for Hessian at 0)
    x4 = torch.cat([torch.zeros_like(x[:, :1]), x], -1)
    e = torch.zeros_like(x4); e[:,0] = 1
    e = e + x4 - 0.5*torch.cat([(x*x).sum(-1, keepdim=True), torch.zeros_like(x)], -1)
    return qmul(e, Q)

def hessian(Q, P, E):
    f = lambda x: plaq_sum(jet(Q, x.view(E,3)), P)
    return torch.autograd.functional.hessian(f, torch.zeros(3*E))

def dir2(Qraw, P, v):
    # second derivative of plaquette sum along fixed tangent v, as differentiable function of Qraw
    Q = Qraw/Qraw.norm(dim=-1, keepdim=True)
    t = torch.zeros((), requires_grad=True)
    f = plaq_sum(jet(Q, t*v), P)
    g, = torch.autograd.grad(f, t, create_graph=True)
    h, = torch.autograd.grad(g, t, create_graph=True)
    return h

def run(L, d, seed, steps=300, lr=0.05, init='haar'):
    torch.manual_seed(seed)
    E, P = lattice(L, d)
    if init == 'haar': Qraw = torch.randn(E,4)
    elif init == 'id': Qraw = torch.tensor([1.,0,0,0]).repeat(E,1) + 0.3*torch.randn(E,4)
    Qraw.requires_grad_(True)
    best = -1e9
    for it in range(steps):
        Q = (Qraw/Qraw.norm(dim=-1,keepdim=True)).detach()
        H = hessian(Q, P, E); H = 0.5*(H+H.T)
        w, V = torch.linalg.eigh(H)
        lam = w[-1].item(); best = max(best, lam)
        v = V[:,-1].view(E,3)
        val = dir2(Qraw, P, v)
        g, = torch.autograd.grad(val, Qraw)
        with torch.no_grad():
            Qraw += lr*g/ (g.norm()+1e-12) * math.sqrt(E)
    return best

if __name__ == '__main__':
    L = int(sys.argv[1]); d = int(sys.argv[2]); n = int(sys.argv[3]); steps = int(sys.argv[4])
    for s in range(n):
        for init in ['haar','id']:
            b = run(L, d, s, steps=steps, init=init)
            print(f"L={L} d={d} seed={s} init={init} best lambda_max = {b:.6f}  (H8 bound 16 for d=4; pi-flux 4d)", flush=True)
