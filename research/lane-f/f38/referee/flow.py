# Wilson flow of a thin sign wall in periodic box N^4 (exterior data only): S_s = action in cell of side s after flow time s^2/16, step 1/16
import numpy as np,sys
N=16
def mul(x,y):
    a,b,c,d=x;e,f,g,h=y
    return np.stack([a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e])
cj=lambda x:x*np.array([1,-1,-1,-1]).reshape(4,1,1,1,1)
sh=lambda x,m,s=-1:np.roll(x,s,axis=m+1)
def plaq(U):
    return {(m,n):mul(mul(U[m],sh(U[n],m)),cj(mul(U[n],sh(U[m],n)))) for m in range(4) for n in range(m+1,4)}
def S(U,s,n0):
    d=sum(1-p[0] for p in plaq(U).values())
    # sliding cell sums: max
    for ax in range(4): d=sum(np.roll(d,-k,axis=ax) for k in range(s))
    return d.max()
def step(U,e):
    new=[]
    for m in range(4):
        A=0
        for n in range(4):
            if n==m: continue
            up=mul(mul(sh(U[n],m),cj(sh(U[m],n))),cj(U[n]))
            Um=sh(U[m],n,1);Un=sh(U[n],n,1)
            dn=mul(mul(cj(sh(Un,m)),cj(Um)),Un)
            A=A+up+dn
        W=mul(U[m],A); v=-e*W[1:]
        th=np.sqrt((v**2).sum(0))+1e-300
        g=np.concatenate([np.cos(th)[None],v*np.sin(th)/th]); new.append(mul(g,U[m]))
    return new
rng=np.random.default_rng(1)
for pat in('dense','checker'):
  for noise in(0,1e-3,.05,.2):
    U=[]
    for m in range(4):
        x=noise*rng.normal(size=(4,N,N,N,N));x[0]+=1;x/=np.sqrt((x**2).sum(0));U.append(x)
    I=np.indices((N,N,N));
    neg=(I[1]%2==1)&(I[2]%2==1) if pat=='dense' else (I.sum(0)%2==1)
    # axes (x0,x1,x2,x3), wall at x1=8, frozen layer x0=0
    mask=np.zeros((N,)*4,bool); mask[0,8]=neg[0]
    U[1]=np.where(mask,-U[1],U[1])
    out=["s=2 plain %.1f"%S(U,2,0)]
    k=0
    for s in(4,8):
        while k<s*s: U=step(U,1/16);k+=1
        out.append("s=%d plain-cost->flowed S=%.2f"%(s,S(U,s,0)))
    print(pat,noise,out,flush=True)
