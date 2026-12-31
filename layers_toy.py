# Same toy (one particle on a ring), now with 2m EQUALLY SPACED layers: box n -> n+m, n divisible by m. No X, no layer coupling.
import numpy as np
def gen(n,m,th,g):
    seg=n//m; sp=([1.]*seg+[th])*(2*m); im=([1.]*seg+[1+g])*(2*m); a=np.array(sp); c=np.array(im); N=len(a)
    i=np.arange(N); k=(i+1)%N; K=np.zeros((N,N)); M=np.zeros(N)
    np.add.at(K,(i,i),c/a);np.add.at(K,(k,k),c/a);np.add.at(K,(i,k),-c/a);np.add.at(K,(k,i),-c/a);np.add.at(M,i,c*a/2);np.add.at(M,k,c*a/2)
    l,v=np.linalg.eigh(K/np.sqrt(np.outer(M,M))); l[0]=0; return np.sqrt(np.maximum(l,0)),v
def run(n,m,th,g0):
    g=lambda t:g0*t*(1-t); c=lambda t:1+g(t); S=lambda t:n+m*t*(c(t)+1/c(t))/2      # effective low-frequency length of a layer
    d=1e-5; s=S(th); ka=(S(th+d)-S(th-d))/(2*d)/s
    f=lambda t,x:(lambda w,v:(v*np.exp(-t*w))@v.T)(*gen(n,m,x,g(x)))
    w,v=gen(n,m,th,g(th)); ta=s/2; Tp=(f(1,th+d)-f(1,th-d))/(2*d); H=f((ta-1)/2,th); C=H@Tp@H-ka*(v*(w*np.exp(-ta*w)))@v.T
    C=v.T@C@v; return n**2*np.linalg.norm(C), n**2*np.linalg.norm(np.diag(C)), n**2*abs(np.trace(np.diag(np.exp(-(s-ta)*w))@C))
print('n^2 x ||C||, n^2 x diagonal part, n^2 x |trace|   (theta=.7)')
for g0 in (0.,1.2):
    for m in (1,2,3,4,6):
        print('g0',g0,'m',m,' '.join('n=%d: %.5f %.5f %.5f |'%((n,)+run(n,m,.7,g0)) for n in (24,48,96)))
