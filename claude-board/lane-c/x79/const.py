import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize
def vals(r,h):
    s=np.tanh(np.pi*r/(2*h)); a0=np.arcsin(s)
    X=(2/np.pi)*quad(lambda a:(2*h/np.pi)*np.arctanh(min(s/np.sin(a),1-1e-16)),a0,np.pi/2,limit=200)[0]
    edge=(2/np.pi)*a0
    return X,1-edge,X/(1-2*np.sqrt(.25-h*h)*edge)
print(vals(.33,.345))
f=lambda p: -vals(*p)[2] if 0<p[1]<.5 and p[0]>0 else 0
r=minimize(f,[.33,.345],method='Nelder-Mead',options={'xatol':1e-7,'fatol':1e-10}); print(r.x,-r.fun)
print('h->1/2',max(vals(rr,.4999999)[2] for rr in np.linspace(.05,.6,500)))
# independent Monte Carlo: Brownian motion with small steps in strip minus rays
rng=np.random.default_rng(7)
def mc(r,h,n=400000,dt=2e-5):
    x=np.zeros(n);y=np.zeros(n);alive=np.ones(n,bool);val=np.zeros(n);ray=np.zeros(n,bool)
    sd=np.sqrt(dt)
    while alive.any():
        i=np.nonzero(alive)[0]
        # walk-on-spheres with distance to boundary
        X=x[i];Y=y[i]
        dr=np.where(np.abs(X)>=r,np.abs(Y),np.hypot(np.abs(X)-r,Y)); de=h-np.abs(Y); d=np.minimum(dr,de)
        stop=d<1e-6
        j=i[stop]; alive[j]=False; ray[j]=dr[stop]<de[stop]; val[j]=np.where(ray[j],np.abs(X[stop]),0)
        k=i[~stop]; th=rng.uniform(0,2*np.pi,k.size); x[k]+=d[~stop]*np.cos(th); y[k]+=d[~stop]*np.sin(th)
    return val.mean(), ray.mean(), val.std()/np.sqrt(n)
X,w,e=mc(.33,.345); print('MC',X,w,e, X/(1-2*np.sqrt(.25-.345**2)*(1-w)))
