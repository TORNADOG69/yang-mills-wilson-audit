import numpy as np,sys
from collections import defaultdict
D=defaultdict(dict)
for l in open(sys.argv[1] if len(sys.argv)>1 else 'out.txt'):
    f=l.split(); D[(int(f[0]),int(f[4]))][float(f[3])]=(float(f[5]),float(f[6]))
bs=sorted(set.intersection(*[set(v) for v in D.values()])); db=.1
m=lambda T,k,i: np.array([D[(T,k)][b][i] for b in bs])
cum=lambda y: np.concatenate([[0],np.cumsum((y[1:]+y[:-1])/2*db)])
ce=lambda e: np.sqrt(np.cumsum((e*db)**2))
r6=cum(m(6,1,0)-m(6,0,0)); r12=cum(m(12,1,0)-m(12,0,0)); z0=cum(2*m(6,0,0)-m(12,0,0))
er=np.sqrt(ce(2*m(6,0,1))**2+ce(m(12,0,1))**2+ce(m(6,1,1))**2)
for i,b in enumerate(bs): print(b,'2logZ0(6)-logZ0(12) %.3f  log Z1/Z0: %.3f %.3f  d %.3f +- %.3f'%(z0[i],r6[i],r12[i],z0[i]+2*np.log((1+np.exp(r6[i]))/2)-np.log((1+np.exp(r12[i]))/2),er[i]))
