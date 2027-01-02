import numpy as np
from scipy.interpolate import CubicSpline
from collections import defaultdict
D=defaultdict(dict)
for l in open('out.txt'):
    f=list(map(float,l.split())); D[(int(f[0]),int(f[1]))][f[2]]=f[3:]
def z(L):
    a,b=D[(L//2,L)],D[(L,L)]; bs=sorted(set(a)&set(b)); x=[0]+bs
    d=[0]+[2*a[t][0]-b[t][0] for t in bs]; e=np.array([0]+[np.hypot(2*a[t][1],b[t][1]) for t in bs])
    F=CubicSpline(x,d).antiderivative()
    err=np.sqrt(np.cumsum((e*.1)**2)); out={}
    for i,t in enumerate(x):
        if i==0: continue
        sa,sb=a[t][2],b[t][2]
        zp=F(t)+2*np.log(sa)-np.log(sb) if sa>0 and sb>0 else np.nan
        ep=np.hypot(err[i],np.hypot(2*a[t][3]/sa,b[t][3]/sb)) if sa>0 and sb>0 else 9
        out[t]=(float(F(t)),err[i],zp,ep,b[t][4]/L/L,b[t][5])
    return out
R={L:z(L) for L in (4,8,16,32,64) if (L,L) in D and (L//2,L) in D}
for t in np.round(np.arange(.1,2.15,.1),1):
    print(t,' | '.join('%d: %.3f(%.3f) pi %.3f(%.3f)'%((L,)+R[L][t][:4]) for L in R if t in R[L]))
