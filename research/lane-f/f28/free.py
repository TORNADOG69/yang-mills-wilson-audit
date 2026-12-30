# universal part: shift of beta from (1/2 logdet, both charged comps) logdet M - 2 logdet Lap for a plain wave theta_0(x1)=eps cos(q x1), q=2pi/n
import numpy as np,sys
def run(n,N,M1,eps=None):
    eps=eps or .04/n
    x=np.arange(n);th=eps*np.cos(2*np.pi*x/n);S=.5*(2*np.sin(np.pi/n))**2*eps**2/2*n  # sum over period of F^2/2
    F=th-np.roll(th,-1)  # plaquette(0,1) at x: th_0(x) - th_0(x+1)
    g=(np.arange(N//2)+.5)/N*2*np.pi;tot=0
    for a in range(M1//2):
        k1=2*np.pi*(a+.5)/M1/n
        for p0 in (np.arange(N)+.5)/N*2*np.pi:   # 0: not symmetric when theta != 0, keep all
            I,J=np.triu_indices(len(g));p2=g[I];p3=g[J];w=np.where(I==J,1,2);B=len(I)
            out=[]
            for T,f in((th,F),(0*th,0*F)):
                # covariant shifts as matrices on x1-circle: (S0 om)(x)=e^{2i th(x)} e^{ip0} om(x); S1 om(x)=e^{i k1} om(x+1)
                P=np.roll(np.eye(n),1,axis=1)*np.exp(1j*k1)  # P[x,x+1]
                S0=np.diag(np.exp(2j*T+1j*p0));one=np.eye(n)
                D=np.zeros((B,4*n,n),complex)
                D[:,0:n]=one-S0;D[:,n:2*n]=one-P
                D[:,2*n:3*n]=one[None]*(1-np.exp(1j*p2))[:,None,None];D[:,3*n:]=one[None]*(1-np.exp(1j*p3))[:,None,None]
                Lap=np.einsum('bij,bik->bjk',D.conj(),D)
                # plaquettes (m,k): links (m,x),(k,x+m),-(m,x+k),-(k,x), general code with shifts
                Sh=[S0,P]; H=np.zeros((B,4*n,4*n),complex)
                def sh(m): return [S0[None],P[None],one[None]*np.exp(1j*p2)[:,None,None],one[None]*np.exp(1j*p3)[:,None,None]][m]
                for m in range(4):
                    for k in range(m+1,4):
                        phi=f if (m,k)==(0,1) else 0*f
                        # xi = a_m(x) + U_m a_k(x+m) - [loop] ... : transported coefficients as n x n blocks
                        ep=np.diag(np.exp(2j*phi))
                        c=[(m,np.broadcast_to(one,(B,n,n))),(k,np.broadcast_to(sh(m),(B,n,n))),(m,np.broadcast_to(-ep@sh(k),(B,n,n))),(k,np.broadcast_to(-ep,(B,n,n)))]
                        Co=np.cos(phi);Si=np.sin(phi)
                        for i,(mi,ci) in enumerate(c):
                            for j,(mj,cj) in enumerate(c):
                                wt=Co+0j if i==j else Co+Si*(-1j if i<j else 1j)
                                H[:,mi*n:mi*n+n,mj*n:mj*n+n]+=np.einsum('bxi,x,bxj->bij',ci.conj(),wt,cj)
                M=H+np.einsum('bij,bkj->bik',D,D.conj())
                out.append(np.linalg.slogdet(M)[1]-2*np.linalg.slogdet(Lap)[1])
            tot+=(w*(out[0]-out[1])).sum()/len(g)**2/N/(M1//2)
    return tot/S
for a in sys.argv[1:]:
    n,N,M1=map(int,a.split(','));print(n,N,M1,run(n,N,M1),flush=True)
