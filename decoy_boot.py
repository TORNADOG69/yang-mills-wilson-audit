import numpy as np,glob
r=np.random.default_rng(0)
for b,F,dF,A24,dA in (("2.2",4.32e-8,.68e-8,62.,10.),("2.4",3.614e-8,.272e-8,40.2,3.3)):
    A=np.loadtxt("../e26/out/F_%s.1"%b,ndmin=2); D=np.concatenate([np.loadtxt(f,ndmin=2)[:,0] for f in glob.glob("out/D_%s.*"%b)]); out=[]
    for _ in range(4000):
        c=A[r.integers(0,len(A),len(A))].mean(0); d=D[r.integers(0,len(D),len(D))].mean(); f=F+dF*r.normal(); a=min(c[2]**2/(c[0]*f),1); k=1-d/c[0]
        out.append((c[0],c[2],a,1-k,a+k,(max(np.sqrt(a*k)-np.sqrt((1-a)*(1-k)),0)**2 if a+k>1 else 0)))
    o=np.array(out); print(b,len(A),"A0 A2 a loss a+k gain:",*["%.3g(%.2g)"%(m,s) for m,s in zip(np.median(o,0),o.std(0))],"P(a+k<1)=",(o[:,4]<1).mean())
