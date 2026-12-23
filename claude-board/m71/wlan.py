import sys,numpy as np
for f in sys.argv[1:]:
    D=np.array([[float(x) for x in l.split('WL')[1].split()[:16]] for l in open(f)])
    def chis(D):
        W=D.mean(0).reshape(4,4); c=lambda R,T: -np.log(W[R-1,T-1]*W[R-2,T-2]/(W[R-1,T-2]*W[R-2,T-1]))
        return np.array([c(2,2),c(3,3)])
    nb=10; idx=np.array_split(np.arange(len(D)),nb); jk=np.array([chis(np.delete(D,i,0)) for i in idx])
    e=np.sqrt((nb-1)*((jk-jk.mean(0))**2).mean(0)); c=chis(D); W=D.mean(0).reshape(4,4)
    print(f,'W11=%.4f W22=%.5f W33=%.6f chi22=%.3f(%.3f) chi33=%.3f(%.3f)'%(W[0,0],W[1,1],W[2,2],c[0],e[0],c[1],e[1]))
