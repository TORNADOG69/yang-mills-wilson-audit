# Toy check of Lemma L sign and the missing E[d f] term. U(1) links th1,th2,th3; coarse V = th1+th2 (pivot th1).
# Fiber over V: th1 = V - th2. Lifting th1 -> th1+s moves V -> V+s, Jacobian 1.
import numpy as np
n=400; g=np.linspace(0,2*np.pi,n,endpoint=False)
T2,T3=np.meshgrid(g,g,indexing='ij')
def S(t1,t2,t3): return -1.3*np.cos(t1-t2+0.4)-0.8*np.cos(t1+t3)-0.6*np.cos(t2-t3)
def E(f,V):
    t1=V-T2; w=np.exp(-S(t1,T2,T3)); return (f(t1,T2,T3)*w).sum()/w.sum(), w/w.sum(), t1
for name,f,df in [("f indep of pivot",lambda a,b,c: np.cos(b+0.3)*np.sin(c+1),lambda a,b,c:0*a),
                  ("f uses pivot",lambda a,b,c: np.sin(a+c),lambda a,b,c: np.cos(a+c))]:
    V=0.7; h=1e-4
    num=(E(f,V+h)[0]-E(f,V-h)[0])/(2*h)
    _,w,t1=E(f,V)
    hS=(S(t1+h,T2,T3)-S(t1-h,T2,T3))/(2*h)
    fv=f(t1,T2,T3); cov=(w*fv*hS).sum()-(w*fv).sum()*(w*hS).sum()
    print(name, "numeric", num, " -Cov(f,h)", -cov, " E[df]-Cov", (w*df(t1,T2,T3)).sum()-cov)
