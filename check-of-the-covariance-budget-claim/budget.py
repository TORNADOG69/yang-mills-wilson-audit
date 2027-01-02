import numpy as np
from itertools import combinations
def brent(f,a,b):
    fa=f(a)
    for _ in range(200):
        c=(a+b)/2; fc=f(c)
        if (fc>0)==(fa>0): a,fa=c,fc
        else: b=c
    return (a+b)/2
# ---------- (a) free Maxwell, weight exp(-beta/2 sum F_p^2), v=-1/2 sum w_p F_p^2, beta=1
pl=list(combinations(range(4),2)) # axis 0 = time
def lat(m):
    L=2*m; k0=2*np.pi*np.arange(m)/m; tot=0; zero=0
    taus=[m//2-1,m//2,m//2+1]
    ph={t:np.exp(-1j*k0*t)/m for t in taus}
    ks=2*np.pi*np.arange(L)/L
    # use k1<=... no symmetry, slice by slice
    for a,k1 in enumerate(ks):
        K0,K2,K3=np.meshgrid(k0,ks,ks,indexing='ij')
        d=[np.exp(1j*K0)-1,np.full(K0.shape,np.exp(1j*k1)-1),np.exp(1j*K2)-1,np.exp(1j*K3)-1]
        k2=sum(abs(x)**2 for x in d); inv=np.where(k2>1e-12,1/np.where(k2>1e-12,k2,1),0)
        for i,(mu,nu) in enumerate(pl):
            for j,(r,s) in enumerate(pl):
                P=0
                # F_mn=d_m A_n-d_n A_m, <A_a A_b*>=delta/k2
                if nu==s:P=P+d[mu]*d[r].conj()
                if nu==r:P=P-d[mu]*d[s].conj()
                if mu==s:P=P-d[nu]*d[r].conj()
                if mu==r:P=P+d[nu]*d[s].conj()
                if np.isscalar(P):continue
                P=P*inv
                G={t:np.tensordot(ph[t],P,axes=(0,0)) for t in taus}
                # positions: temporal plaquette at 0 (w1); spatial at 0,1 (w 1/2 each)
                A=[(0,1.)] if mu==0 else [(0,.5),(1,.5)]
                B=[(0,1.)] if r==0 else [(0,.5),(1,.5)]
                for sa,wa in A:
                    for sb,wb in B:
                        g=abs(G[m//2+sb-sa])**2 # <F_p(sa) F_q(m/2+sb)*>, separation sa-sb-m/2
                        tot+=.5*wa*wb*g.sum()
                        if a==0: zero+=.5*wa*wb*g[0,0]
    return tot*m*m, zero*m*m
def cont(R=14):
    r=np.arange(-R,R+1); n=np.sqrt(sum(x.astype(float)**2 for x in np.meshgrid(r,r,r))); n=n[n>0]
    return 1.5+2*np.sum((np.pi*n)**2/(4*np.sinh(np.pi*n/2)**2))
if __name__=="__main__":
    c=cont(); print("c_Max",c,"3c",3*c,"beta thr",(c/.03)**.5,(3*c/.03)**.5)
    for m in (4,6,8,12,16,20):
        t,z=lat(m); print(m,"m2C lattice",round(t,4),"k=0 part",round(z,6),"beta thr",round((t/.03)**.5,2),"m^2(c-cMax)",round(m*m*(t-c),2),flush=True)
    r=np.arange(-12,13); n=np.sqrt(sum(x.astype(float)**2 for x in np.meshgrid(r,r,r))); n=n[n>0]
    print("Maxwell z, transverse modes, time m side 2m:",2*np.sum(np.log(1/np.tanh(np.pi*n/2))),"one osc",np.log(1/np.tanh(np.pi/2)))
    # ---------- (b)
    K=11/(3*np.pi**2); ds=1/86; A=lambda z:np.arccos(np.exp(-z/4))
    bud=2*(A(ds)-A(ds/2)); db=K*np.log(2); print("K",K,"dbeta",db,"budget",bud,"pointwise",(bud/db)**2)
    def two(x): # one level
        q=np.exp(-x); p=q/(1+q); return np.log((1+q)**2/(1+q*q)), p*(1-p)*x*x
    N=np.sqrt(sum(x.astype(float)**2 for x in np.meshgrid(*[np.arange(-8,9)]*3))).ravel()
    def gas(x): # free boson of mass M with all momenta pi n/m, all occupation numbers
        E=np.sqrt(x*x+(np.pi*N)**2); q=np.exp(-E)
        return np.sum(np.log((1-q*q)/(1-q)**2)), np.sum(q/(1-q)**2*(x*x/E)**2)
    def one(x): # vacuum + one-particle states with momenta, no multi-particle
        E=np.sqrt(x*x+(np.pi*N)**2); q=np.exp(-E); Z=1+q.sum()
        p=q/Z; g=x*x/E
        return 2*np.log(Z)-np.log(1+(q*q).sum()), np.sum(p*g*g)-np.sum(p*g)**2
    def I(f,x,n=4001):
        y=np.linspace(x,2*x,n); v=np.array([np.sqrt(f(t)[1])/t for t in y]); h=y[1]-y[0]
        return h/3*(v[0]+v[-1]+4*v[1:-1:2].sum()+2*v[2:-1:2].sum())
    for nm,f in (("one level",two),("one particle+momenta",one),("free gas",gas)):
        xs=brent(lambda x:f(x)[0]-ds,2,20); n=2001 if nm=="one level" else 201
        i=I(f,xs,n); z2=f(2*xs)[0]
        print(nm,"x*=",xs,"z(2x*)",z2,"I",i,"ratio",i/bud,"angle lower bound",2*(A(ds)-A(z2)),"V",f(xs)[1]/K**2,"ratio",f(xs)[1]/K**2/(bud/db)**2)
        xi=brent(lambda x:I(f,x,n)-bud,3,20); xp=brent(lambda x:f(x)[1]/K**2-.03,4,25); xp2=brent(lambda x:f(x)[1]/K**2-(bud/db)**2,4,25)
        print("   x needed integral",xi,"z there",f(xi)[0],"1/z",1/f(xi)[0],"; pointwise .0300",xp,xp2,"z",f(xp)[0]," I at 2x*:",I(f,2*xs,n),"V at 2x*",f(2*xs)[1]/K**2)
    print("spectrum-free: I=budget needs z_end <=",brent(lambda z:2*A(z)-bud,1e-6,.01),"if z(m,beta_j)=0")
    # raw term <0|v|G>: m^2C = r^2/32 x^5 e^{-x/2}, r=<0|g^2F^2|G>/M^3
    for r in (1.,3.1):
        h=lambda x:r*r/32*x**5*np.exp(-x/2)
        J=lambda x:K*np.mean([np.sqrt(h(t))/t for t in np.linspace(x,2*x,4001)])*x
        print("raw r",r,"V at 5.147",h(5.147),"x for .03",brent(lambda x:h(x)-.03,12,90),"x for integral",brent(lambda x:J(x)-bud,12,90))
    # independent route: each polarisation is a 1D ring oscillator with lattice frequency |khat|
    for m in (4,6,8,12,16,20,32):
        L=2*m; s=4*np.sin(np.pi*np.arange(L)/L)**2
        w2=(s[:,None,None]+s[None,:,None]+s[None,None,:]).ravel(); w2=w2[w2>1e-12]
        k=4*np.sin(np.pi*np.arange(m)/m)**2; t=2*np.pi*np.arange(m)/m
        g={a:(np.cos(t*a)[None,:]/(k[None,:]+w2[:,None])).mean(1) for a in range(m//2-2,m//2+3)}; h=m//2
        # a=(q1-q0), b=sqrt(w2) q_t ; covariances between slab 0 and slab h
        dd=2*g[h]-g[h-1]-g[h+1]
        tot=.5*dd**2
        for sa in (0,1):
            for sb in (0,1): tot=tot+.5*.25*(w2*g[h+sb-sa])**2
        for sb in (0,1): tot=tot+2*.5*.5*w2*(g[h+sb-1]-g[h+sb])**2
        print("1D-ring",m,round(1.5+2*m*m*tot.sum(),4),"beta thr",round(((1.5+2*m*m*tot.sum())/.03)**.5,2))
