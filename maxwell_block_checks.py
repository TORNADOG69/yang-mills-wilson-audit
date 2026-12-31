from maxwell_block_steps import *
rng=np.random.default_rng(1)
# check 1: matrix conventions: H hermitian, gauge invariance of the coarse symbol, positivity
for d in (2,3):
    p=rng.uniform(0,2*np.pi,(5,d)); w,C,H=step(p,bare,d,3,1.0)
    h=np.exp(1j*p)-1
    print(d,'herm',abs(H-np.conj(np.swapaxes(H,1,2))).max(),'min eig',np.linalg.eigvalsh(H).min(),
      'C h',abs(np.einsum('pmn,pn->pm',C,h)).max(),abs(np.einsum('pmn,pn->pm',C,np.conj(h))).max())
    w0,C0,H0=step(np.zeros((1,d)),bare,d,3,1.0); print('  p=0 min eig',np.linalg.eigvalsh(H0).min(),'C(0)',abs(C0).max())
# check 2: real space brute force on a small torus, d=2, b=3, coarse 2x2
d,b,a=2,3,1.0; S=(2,3); F=tuple(b*x for x in S)
sx=list(itertools.product(*[range(x) for x in F])); ix={s:i for i,s in enumerate(sx)}
sh=lambda s,m,k=1: tuple((s[i]+(k if i==m else 0))%F[i] for i in range(d))
nl=len(sx)*d; L=lambda s,m: ix[s]*d+m
K=np.zeros((nl,nl))
for s in sx:
    r=np.zeros(nl); r[L(s,0)]+=1; r[L(sh(s,0),1)]+=1; r[L(sh(s,1),0)]-=1; r[L(s,1)]-=1; K+=np.outer(r,r)
cs=list(itertools.product(*[range(x) for x in S])); Q=np.zeros((len(cs)*d,nl))
for ci,c in enumerate(cs):
    for m in range(d):
        for y in itertools.product(range(b),repeat=d):
            s=tuple(b*c[i]+y[i] for i in range(d))
            for j in range(b): Q[ci*d+m,L(sh(s,m,j),m)]+=b**-d
sites,links,keep=setup(d,b); ks=[]
for c in cs:
    for i in keep:
        s,m=links[i]; ks.append(L(tuple(b*c[k]+s[k] for k in range(d)),m))
H=(K+a*Q.T@Q)[np.ix_(ks,ks)]
print('brute',-0.5*np.linalg.slogdet(H)[1]+0.5*len(cs)*d*np.log(a),'fourier',step(grid(S),bare,d,b,a)[0].sum())
