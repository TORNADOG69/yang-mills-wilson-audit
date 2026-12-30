import numpy as np, itertools
def run(L,k,N=None,h=1/16):
    N=L*L if N is None else N
    d=4;k=np.array(k,float);R=np.zeros((4,4),complex)
    # A G A* per coarse momentum k ; also max ratio of coarse flux to fine action
    for n in itertools.product(range(L),repeat=4):
        p=(k+2*np.pi*np.array(n))/L; ph=np.exp(1j*p)-1; p2=(abs(ph)**2).sum()
        if p2<1e-14: continue
        T=np.eye(4)-np.outer(ph,ph.conj())/p2          # transverse projector, X_m = i a_m, gauge = ph_m
        ln=np.array([sum(np.exp(1j*p[m]*j) for j in range(L)) for m in range(4)])
        B=np.diag(ln)@T*(1-h*p2)**N
        R+=B@B.conj().T/p2/L**4                         # normalised: fine sites per coarse cell L^4
    K=np.exp(1j*k)-1; K2=(abs(K)**2).sum(); Pt=np.eye(4)-np.outer(K,K.conj())/K2
    M=Pt@R@Pt
    ev=np.linalg.eigvalsh(M)*K2  # = |curl v|^2/K_hard on transverse; must be <=1 if 'Jensen' holds
    return ev[-3:]
for L in (3,5,7):
    for k in ([.05,0,0,0],[.2,0,0,0],[.2,.2,.2,.2],[np.pi,0,0,0],[np.pi]*4):
        print(L,np.round(k,2),run(L,k))
# transverse concentration of weights mod L: L^2*max of folded 2d transverse weights
for L in (3,5,7,9):
    # 4d lazy walk marginal in 2 transverse coordinates mod L
    w=np.zeros((L,L));w[0,0]=1
    for _ in range(L*L):
        w=(1-4/16)*w+(np.roll(w,1,0)+np.roll(w,-1,0)+np.roll(w,1,1)+np.roll(w,-1,1))/16
    print("L^2 max folded weight",L,L*L*w.max())
