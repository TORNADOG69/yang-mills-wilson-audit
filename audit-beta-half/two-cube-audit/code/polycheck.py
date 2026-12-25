# sanity: E_nu[chi_2(H)] for the length-2 winding cycle H=U_a U_b in the 2D 2x2 model at coupling 2*beta, vs bound 3 r_2(4 beta)^2
import numpy as np, sys, mpmath as mp
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import mc
beta=float(sys.argv[1]); b2=2*beta
rng=np.random.default_rng(7); lat=mc.Lat(2); ST=lat.staples(); R=20000
U=np.zeros((lat.nl,R,4)); U[...,0]=1
def get(l,c): return mc.qconj(U[l]) if c else U[l]
def sx(a):
    out=np.empty(a.shape[0]); todo=np.arange(a.shape[0])
    while todo.size:
        aa=a[todo]; u=rng.random(todo.size); x=1+np.log(u+(1-u)*np.exp(-2*aa))/aa
        acc=rng.random(todo.size)<np.sqrt(np.clip(1-x*x,0,None)); out[todo[acc]]=x[acc]; todo=todo[~acc]
    return out
la=lat.lid((0,0),0); lb=lat.lid((1,0),0)
acc=[]
for it in range(1100):
    for l in range(lat.nl):
        S=np.zeros((R,4))
        for (l1,c1,l2,c2,l3,c3) in ST[l]: S+=mc.qmul(mc.qmul(get(l1,c1),get(l2,c2)),get(l3,c3))
        k=np.sqrt((S*S).sum(-1)); V=S/k[:,None]; x0=sx(b2*k)
        v=rng.normal(size=(R,3)); v/=np.linalg.norm(v,axis=1)[:,None]
        U[l]=mc.qmul(np.concatenate([x0[:,None],np.sqrt(1-x0*x0)[:,None]*v],1),mc.qconj(V))
    if it>=100:
        H=mc.qmul(U[la],U[lb]); acc.append((4*H[:,0]**2-1).mean())
acc=np.array(acc)
r2=lambda x: mp.besseli(3,x)/mp.besseli(1,x)
print(f"beta'={beta}: E[chi2(H)] = {acc.mean():.5f} +- {acc.std()/np.sqrt(len(acc)):.1e} (rough);  bound 3 r2(4b)^2 = {mp.nstr(3*r2(4*beta)**2,6)}; single-link bound 3 r2(4b) = {mp.nstr(3*r2(4*beta),6)}")
