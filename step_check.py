import numpy as np
def E(n):
    k=2*np.pi*np.arange(2*n)/(2*n); s=4*np.sin(k/2)**2
    K=(s[:,None,None]+s[None,:,None]+s[None,None,:]).ravel(); K=K[K>1e-12]
    return 2*np.arcsinh(np.sqrt(K)/2),k
def z(n):
    e,_=E(n); lg=lambda T:-2*np.log1p(-np.exp(-T*e)).sum()
    return 2*lg(n)-lg(2*n)
# free Maxwell, non-constant modes, 2 polarisations
Z={n:z(n) for n in (2,3,4,6,8,12,16,24,32,48)}
inf=Z[48]+(Z[48]-Z[24])/3
print('Maxwell z(n), n^2(z-zinf), n^3|z(n+1)-z(n)|')
for n in Z: print(n,round(Z[n],6),round(n*n*(Z[n]-inf),3),round(n**3*abs(z(n+1)-Z[n]),3) if n<40 else '')
# first order toy: levels vacuum 1, vacuum 2 at energy 8 n^3 s (bc-b); a=.3715
a=.3715
for n in (4,8,16,32):
    s=.05; f=lambda n,x:2*np.log1p(np.exp(-8*n**4*s*x))-np.log1p(np.exp(-16*n**4*s*x))
    x=np.exp(np.linspace(np.log(1e-9),np.log(a),400000)); zz=f(n,x)
    # infinitesimal form only: local rate in beta times a/n
    d=(f(n+1,x*(1-1e-6))-f(n,x)); g=(f(n,x-1e-6*x)-f(n,x))/(1e-6*x)*a/n + (f(n+1,x)-f(n,x))
    bad=(zz<=.022)&(g>n**-3.)
    print('first order n',n,'seed and violated for x in',(x[bad].min(),x[bad].max()) if bad.any() else None,'z there',(zz[bad].min(),zz[bad].max()) if bad.any() else None)
