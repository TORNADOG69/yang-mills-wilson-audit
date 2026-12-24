import numpy as np, glob
import sys
L=int(sys.argv[1]) if len(sys.argv)>1 else 12
def load(fn):
    R=[]
    for l in open(fn):
        a=l.split()
        if len(a)==1+2+6+8*L: R.append(list(map(float,a[1:])))
    return np.array(R)
def corr(S):
    a=S-S.mean(0) # S: n x 4 x L
    C=np.array([np.mean(a*np.roll(a,-t,axis=2)) for t in range(L//2+1)]); return C
def meas(R):
    W=R[:,2:8].mean(0); w={(1,1):W[0],(1,2):W[1],(1,3):W[2],(2,2):W[3],(2,3):W[4],(3,3):W[5]}
    chi22=-np.log(w[2,2]*w[1,1]/w[1,2]**2); chi33=-np.log(w[3,3]*w[2,2]/w[2,3]**2)
    S1=R[:,8:8+4*L].reshape(-1,4,L); S2=R[:,8+4*L:].reshape(-1,4,L)
    out=[chi22,chi33]
    for S in (S1,S2):
        C=corr(S); out+= [np.log(C[0]/C[1]), np.log(C[1]/C[2]) if C[2]>0 else np.nan]
    return np.array(out)
for fn in sorted(glob.glob(sys.argv[2] if len(sys.argv)>2 else 'm_f*_a*.txt'), key=lambda f:(float(f.split('_a')[1][:-4]), float(f.split('_f')[1].split('_')[0]))):
    R=load(fn)[100:]; n=len(R); E=meas(R); nb=10; bl=np.array_split(np.arange(n),nb)
    J=np.array([meas(R[np.concatenate([b for k,b in enumerate(bl) if k!=i])]) for i in range(nb)]); e=np.sqrt((nb-1)*np.nanvar(J,0))
    P=R[:,0].mean()
    print(f"{fn:22s} P {P:.4f} chi22 {E[0]:.4f}({e[0]:.4f}) chi33 {E[1]:.4f}({e[1]:.4f}) | plaq meff01 {E[2]:.3f}({e[2]:.3f}) 12 {E[3]:.3f}({e[3]:.3f}) | 2x2 meff01 {E[4]:.3f}({e[4]:.3f}) 12 {E[5]:.3f}({e[5]:.3f})")
