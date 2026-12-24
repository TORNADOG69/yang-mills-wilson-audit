# Independent check of Lane D's D28: fraction of b = 2 blocks (2^4 sites, plaquettes based in the block) containing a negative plaquette, Wilson SU(2).
import numpy as np, sys
exec(open('../b25/influence_su2.py').read().split("def plaq_t(U):")[0].replace("L=int(sys.argv[1]); beta=float(sys.argv[2]); ntherm,nmeas,seed=map(int,sys.argv[3:6]); vmode=sys.argv[6]; out=sys.argv[7]","L=8; beta=float(sys.argv[1]); seed=1; vmode=\"full\"; out=None"))
U=np.zeros((D,4)+shape); U[:,0]=1.0
fr=[]; neg=[]
for n in range(300):
    for mu in range(D):
        for p in (0,1): hb(U,mu,(par==p),staple(U,mu))
    if n>=100 and n%10==0:
        bad=np.zeros((L//2,)*4,bool); cnt=0; tot=0
        for mu in range(D):
            for nu in range(mu+1,D):
                P=qm(qm(U[mu],sh(U[nu],mu,1)),qm(qc(sh(U[mu],nu,1)),qc(U[nu])))[0]
                b=(P<0).reshape(L//2,2,L//2,2,L//2,2,L//2,2).any(axis=(1,3,5,7)); bad|=b; cnt+=(P<0).sum(); tot+=P.size
        fr.append(bad.mean()); neg.append(cnt/tot)
print(f"beta={beta}: negative-plaquette fraction {np.mean(neg):.4f}; fraction of 2^4 blocks containing a negative plaquette {np.mean(fr):.4f}")
