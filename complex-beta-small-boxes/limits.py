# resolved region: for each x the largest y with |Z|>5 errors, min of |Z|/Gaussian, sup of |Ztw/Z| there. usage: limits.py pre blo,bhi x,x,...
import sys; import numpy as np
xs=[float(s) for s in sys.argv[3].split(',')]; sys.argv=[sys.argv[0],sys.argv[1],'1+0j',sys.argv[2]]
from final import *
S={}
for tw in (0,1):
    E,R=load(tw)
    if R: nb=R[0][1].shape[0]; S[tw]=(wham(E,[(b,h.sum(0)) for b,h in R]),[wham(E,[(b,h.sum(0)-h[k]) for b,h in R]) for k in range(nb)])
ys=np.arange(0,.3001,.005)
def cur(d,x,m0=None):
    e,lg=d; w=lg+x*e; l=logsumexp(w); p=np.exp(w-l); m=p@e; m0=m if m0 is None else m0; return np.exp(1j*np.outer(ys,e-m0))@p,l,m,p@e**2-m*m
for x in xs:
    c,l,m,v=cur(S[0][0],x); J=[cur(d,x,m) for d in S[0][1]]; K=len(J); er=lambda a:np.sqrt((K-1)/K*(np.abs(a-a.mean(0))**2).sum(0))
    e0=er(np.array([j[0] for j in J])); a=np.abs(c); b=np.where(a<5*e0+1e-12)[0]; b=b[b>0]; i=(b[0] if len(b) else len(ys))-1; s=''
    if 1 in S:
        t,lt,mt,_=cur(S[1][0],x,m); r=np.abs(t/c)*np.exp(lt-l); JT=[cur(d,x,m) for d in S[1][1]]; rr=er(np.array([np.abs(q[0]/j[0])*np.exp(q[1]-j[1]) for q,j in zip(JT,J)])); k=int(np.argmax(r[:i+1])); s=' real Ztw/Z %.5f  sup |Ztw/Z| %.3f(%.3f) at y=%.3f'%(r[0],r[k],rr[k],ys[k])
    print('x=%.3f Var %5.0f  resolved to y=%.3f  min |Z|/gauss there %.2f'%(x,v,ys[i],(a[:i+1]*np.exp(ys[:i+1]**2*v/2)).min()),s)
