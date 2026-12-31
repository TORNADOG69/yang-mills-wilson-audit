"""(a) exact 2d Ising z(n,b)=2 log Z(n x 2n) - log Z(2n x 2n): not monotone. (b) SU(2) d=4 n=1: beta(<S>_B - 2<S>_A), leading value 3/2 (plus 1/log)."""
import numpy as np
def ising(L,T,b):
    s=1-2*((np.arange(2**L)[:,None]>>np.arange(L))&1); h=(s*np.roll(s,1,1)).sum(1)
    M=np.exp(b*(s@s.T)+b*(h[:,None]+h[None])/2); w=np.linalg.eigvalsh(M); return np.log((w**T).sum())
if __name__=='__main__' and len(__import__('sys').argv)<2:
  for n in(2,3,4,5): print('ising n',n,[round(2*ising(2*n,n,b)-ising(2*n,2*n,b),5) for b in(.3,.4,.44,.5,.55,.6,.7,.8,1.)],'log2 .69315',flush=True)
rng=np.random.default_rng(1)
def mul(a,b): 
    r=np.empty(np.broadcast(a,b).shape); r[...,0]=a[...,0]*b[...,0]-(a[...,1:]*b[...,1:]).sum(-1)
    r[...,1:]=a[...,:1]*b[...,1:]+b[...,:1]*a[...,1:]+np.cross(a[...,1:],b[...,1:]); return r
C=np.array([1,-1,-1,-1.])
def run(dims,b,R,nt,nm):
    import itertools
    sites=list(itertools.product(*map(range,dims)));ix={s:i for i,s in enumerate(sites)}
    sh=lambda s,m:ix[tuple((s[k]+(k==m))%dims[k] for k in range(4))]
    P=[(4*ix[s]+m,4*sh(s,m)+k,4*sh(s,k)+m,4*ix[s]+k) for s in sites for m in range(4) for k in range(m+1,4)]
    N=4*len(sites); by=[[p for p in P if l in p] for l in range(N)]
    U=np.zeros((N,R,4));U[...,0]=1
    if 1: # random centre and abelian start is reached by the moves
        pass
    act=lambda U,ps:sum(1-(mul(mul(U[a],U[c]),mul(U[e]*C,U[d]*C)))[:,0] for a,c,e,d in ps)
    # note: Tr(Ua Uc Ue^+ Ud^+)
    eps=1.2/np.sqrt(b*3); out=[]
    # global moves: multiply all links of direction m on one slice by a common element (toron move)
    for t in range(nt+nm):
        for l in range(N):
            for h in range(2):
                g=np.concatenate([np.ones((R,1)),eps*rng.normal(size=(R,3))],1); g/=np.linalg.norm(g,axis=1)[:,None]
                old=act(U,by[l]); keep=U[l].copy(); U[l]=mul(g,U[l]); d=act(U,by[l])-old
                rej=rng.random(R)>np.exp(-b*d); U[l][rej]=keep[rej]
        S=act(U,P)
        if t>=nt: out.append(S)
    o=np.array(out); m=o.mean(0); return o.mean(),m.std()/np.sqrt(R)
if __name__=='__main__':
  import sys
  if len(sys.argv)<2: sys.exit()
  b=float(sys.argv[1]); d=(1,2,2,2) if sys.argv[2]=='A' else (2,2,2,2); rng=np.random.default_rng(int(sys.argv[3]))
  m,e=run(d,b,int(sys.argv[4]),200,int(sys.argv[5])); print('SU2',sys.argv[2],'beta',b,'beta<S> %.3f +- %.3f'%(b*m,b*e),flush=True)
