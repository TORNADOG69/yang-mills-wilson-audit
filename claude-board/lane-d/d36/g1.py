# exact Gaussian retention models on a periodic 1D lattice (the separation direction), fine spacing 1
import numpy as np, sys
N=1024
def lap(naive=False,mu=0.02):
    Q=np.zeros((N,N))
    for x in range(N):
        if naive:   # (phi(x+1)-phi(x-1))^2/4 summed -> doubler at p = pi
            for d,w in [(0,0.5),(2,-0.25),(-2,-0.25)]: Q[x,(x+d)%N]+=w
        else:
            for d,w in [(0,2),(1,-1),(-1,-1)]: Q[x,(x+d)%N]+=w
        Q[x,x]+=mu**2
    return Q
def grad(naive=False):
    M=np.zeros((N,N))
    for x in range(N):
        if naive: M[x,(x+1)%N]+=0.5; M[x,(x-1)%N]-=0.5
        else: M[x,(x+1)%N]+=1; M[x,x]-=1
    return M
def bump(c,r):
    x=np.arange(N); d=((x-c+N/2)%N)-N/2; u=d/r; f=np.where(np.abs(u)<1,np.exp(-1/np.maximum(1-u*u,1e-12)),0); return f/f.sum()
def block(l):
    B=np.zeros((N//l,N))
    for k in range(N//l): B[k,k*l:(k+1)*l]=1.0/l
    return B
def run(naive,mu,s,r,ls,tilt=0.0,lab=""):
    Q=lap(naive,mu); M=grad(naive)
    A1=M.T@np.diag(bump(N//4,r))@M; A2=M.T@np.diag(bump(N//4+s,r))@M
    out=[]
    for l in ls:
        B=block(l); Qt=Q+tilt*B.T@B      # tilt exp(-tilt/2 |V|^2): only the coarse law changes
        C=np.linalg.inv(Qt); G=C-C@B.T@np.linalg.solve(B@C@B.T,B@C)   # fiber covariance (= inverse of Q on ker B, tilt-free)
        tot=2*np.trace(A1@C@A2@C); rem=2*np.trace(A1@G@A2@G)+4*np.trace(A1@G@A2@(C-G))
        out.append((l,tot,rem/tot))
    print(lab,"s",s,"r",r,"mu",mu,"tilt",tilt,"  ".join(f"l={l}: rem/tot={f:.2e}" for l,t,f in out),"  total",f"{out[0][1]:.3e}"); sys.stdout.flush()
ls=[2,4,8,16,32,64]
run(False,0.02,64,8,ls,lab="(1) averaging, massive")
run(False,0.002,64,8,ls,lab="(1b) averaging, ~massless")
run(False,0.02,32,8,ls,lab="(1c) averaging, s=32")
run(True,0.02,64,8,ls,lab="(3) naive derivative (doubler)")
run(False,0.02,64,8,[8,16],tilt=100.0,lab="(4) tilt k=100")
run(False,0.02,64,8,[8,16],tilt=1e4,lab="(4b) tilt k=1e4")
