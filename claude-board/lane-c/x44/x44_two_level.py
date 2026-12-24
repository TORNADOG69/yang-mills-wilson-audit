# X44: frustration under one block step, d=4 SU(2): f1 = frustration density of the scale-1 coarse field (pivot map), f2 of the scale-2 field (block again);
# compare f2 with the independent-sign rule (1-(1-2 f1)^4)/2 and with the conditional rule using the actual 2x2 groups; scale-2 two-point coherence.
import numpy as np, sys
src=open('/home/claude/lc/x40/x40_holes_d4.py').read(); src=src[:src.index("t0=time.time()")]
exec(src)
def block(W,Ln):
    Lc=Ln//2; V=np.zeros((d,)+(Lc,)*d+(4,))
    for mu in range(d):
        A=qmul(W[mu],np.roll(W[mu],-1,mu)); V[mu]=A[tuple(slice(0,Ln,2) for _ in range(d))]
    return V
def plaq(V):
    out={}
    for mu in range(d):
        for nu in range(mu+1,d):
            out[(mu,nu)]=qmul(qmul(qmul(V[mu],np.roll(V[nu],-1,mu)),np.roll(V[mu],-1,nu)*cj),V[nu]*cj)[...,0]
    return out
for s in range(150): sweep(U)
F1=[];F2=[];PRED=[];ODD=[];C2=[]
for n in range(20):
    for s in range(10): sweep(U)
    V1=block(U,L); V2=block(V1,L//2); P1=plaq(V1); P2=plaq(V2)
    f1=np.mean([np.mean(v<0) for v in P1.values()]); f2=np.mean([np.mean(v<0) for v in P2.values()])
    # parity rule on the actual groups: scale-2 plaquette at X is frustrated-by-parity if an odd number of the 4 scale-1 plaquettes inside (at 2X, 2X+mu, 2X+nu, 2X+mu+nu) are frustrated
    agree=[]
    for (mu,nu),v in P1.items():
        e=(v<0).astype(int); g=(e+np.roll(e,-1,mu)+np.roll(e,-1,nu)+np.roll(np.roll(e,-1,mu),-1,nu))%2
        g=g[tuple(slice(0,L//2,2) for _ in range(d))]
        agree.append(np.mean(g==(P2[(mu,nu)]<0)))
    F1.append(f1);F2.append(f2);PRED.append((1-(1-2*f1)**4)/2);ODD.append(np.mean(agree))
print(f"d=4 beta={beta} L={L}: f1 = {np.mean(F1):.3f}, f2 = {np.mean(F2):.3f}, independent-sign prediction (1-(1-2f1)^4)/2 = {np.mean(PRED):.3f}, "
      f"parity rule agreement with actual scale-2 frustration = {np.mean(ODD):.3f}")
