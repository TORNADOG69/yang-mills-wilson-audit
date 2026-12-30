import numpy as np,sys
class R: pass
def minimize(f,x,args=(),method=0,options=0):
    g=np.random.default_rng(1);x=np.array(x,float);b=f(x,*args);s=.1
    for i in range(500):
        y=x+g.normal(size=x.size)*s;v=f(y,*args)
        if v<b: x,b=y,v;s*=1.3
        else: s=max(s*.96,1e-4)
    r=R();r.x=x;r.fun=b;return r
C=[];D=[];o=[]
for l in open(sys.argv[1]):
    t=l.split()
    if t[0]=='C': C.append(list(map(int,t[2:])))
    else: D.append(list(map(int,t[1:]))); o.append(len(C)-1)
C=np.array(C);D=np.array(D).reshape(-1,6,4);o=np.array(o);print(len(C),D.shape)
a1=float(sys.argv[2]);n=C[:,0]
def scores(th): return a1*np.exp(D@th).sum(1)
def worst(th,mn=0):
    s=scores(th);m=np.full(len(C),9e9);np.minimum.at(m,o,s);return m
def obj(th,sel): 
    m=worst(th)[sel]; return m.max()
for nm in(6,8,10):
    sel=n>=nm; best=None
    for r in range(5):
        rng=np.random.default_rng(r);x0=np.array([-.4,.05,-.1,0])+rng.normal(size=4)*.2
        q=minimize(obj,x0,args=(sel,),method='Nelder-Mead',options=dict(maxiter=600))
        if best is None or q.fun<best.fun: best=q
    m=worst(best.x); print('loops len>=',nm,'min max score %.4f'%best.fun,'params',best.x.round(3),'violators',(m[sel]>1).sum(),'of',sel.sum(),'worst feats',C[sel][np.argsort(-m[sel])[:4]].tolist())
