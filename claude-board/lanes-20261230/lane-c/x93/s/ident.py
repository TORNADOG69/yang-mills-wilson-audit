# Exact finite-state re-derivation of Dot's original-period identities.
import numpy as np, itertools
rng=np.random.default_rng(1)
def mk(n):
    A=rng.random((n,n))+0.05; T=A@A.T; T=T/np.linalg.eigvalsh(T)[-1]
    ev,U=np.linalg.eigh(T); Om=U[:,-1]*np.sign(U[:,-1].sum()); return T,Om
mp=np.linalg.matrix_power
worst={}
def upd(k,v): worst[k]=max(worst.get(k,0),abs(v))
for trial in range(300):
    n=rng.integers(3,9); H=int(rng.integers(2,7)); d=int(rng.integers(1,H)); P=2*H
    T,Om=mk(n); pi=Om**2; Z=np.trace(mp(T,P))
    KH=mp(T,H); Kd=mp(T,d); Km=mp(T,H-d); Kp=mp(T,H+d)
    # realistic sources: insertion O_i (diag) at depth k in arm x->y ; also arbitrary M
    nsrc=3; Ms=[]
    for i in range(nsrc):
        if i<2:
            k=int(rng.integers(0,H+1)); O=np.diag(rng.normal(size=n)); Ms.append(mp(T,k)@O@mp(T,H-k))
        else: Ms.append(rng.normal(size=(n,n)))
    sq=np.sqrt(Z)
    w=KH/(sq*np.outer(Om,Om))                     # (x,y)
    a=Km/(sq*np.outer(Om,Om)); b=Kp/(sq*np.outer(Om,Om))  # (z,y)
    u=[M/(sq*np.outer(Om,Om)) for M in Ms]; v=[(Kd@M)/(sq*np.outer(Om,Om)) for M in Ms]
    # baseline triple measure (x,z,y): pi_x * Doob(x->z) * pi_y
    doob=Kd*Om[None,:]/Om[:,None]
    base=pi[:,None,None]*doob[:,:,None]*pi[None,None,:]
    orig=KH[:,None,:]*Kd[:,:,None]*Km[None,:,:]/Z
    upd('sum_orig-1',orig.sum()-1); upd('sum_base-1',base.sum()-1)
    upd('density=a*w',np.max(np.abs(orig/base-w[:,None,:]*a[None,:,:])))
    upd('old marg w^2',np.max(np.abs(orig.sum(1)/np.outer(pi,pi)-w**2)))
    upd('moved marg ab',np.max(np.abs(orig.sum(0)/np.outer(pi,pi)-a*b)))
    Ea_xy=(base*a[None,:,:]).sum(1)/base.sum(1); upd('E[a|x,y]=w',np.max(np.abs(Ea_xy-w)))
    Ew_zy=(base*w[:,None,:]).sum(0)/base.sum(0); upd('E[w|z,y]=b',np.max(np.abs(Ew_zy-b)))
    g=[M/KH for M in Ms]
    for i in range(nsrc):
        Eu=(base*u[i][:,None,:]).sum(0)/base.sum(0); upd('E[u|z,y]=v',np.max(np.abs(Eu-v[i])))
        r=(orig*g[i][:,None,:]).sum(0)/orig.sum(0); upd('r=v/b',np.max(np.abs(r-v[i]/b)))
    E=lambda f: (np.outer(pi,pi)*f).sum()
    F=np.array([[E(u[i]*u[j]) for j in range(nsrc)] for i in range(nsrc)])
    Dd=np.array([[ (orig.sum(1)*g[i]*g[j]).sum()-(orig.sum(0)*(v[i]/b)*(v[j]/b)).sum() for j in range(nsrc)] for i in range(nsrc)])
    D=np.array([[E(u[i]*u[j])-E(a/b*v[i]*v[j]) for j in range(nsrc)] for i in range(nsrc)])
    L=np.array([[np.trace(Ms[i].T@(np.eye(n)-mp(T,2*d))@Ms[j])/Z for j in range(nsrc)] for i in range(nsrc)])
    L2=np.array([[E(u[i]*u[j])-E(v[i]*v[j]) for j in range(nsrc)] for i in range(nsrc)])
    upd('D direct=formula',np.max(np.abs(Dd-D))); upd('L trace=L expect',np.max(np.abs(L-L2)))
    DL=np.array([[E((1-a/b)*v[i]*v[j]) for j in range(nsrc)] for i in range(nsrc)])
    upd('D-L=E[(1-a/b)vv]',np.max(np.abs(D-L-DL)))
    upd('minEig D (neg=bad)',min(0,np.linalg.eigvalsh(D).min())); upd('minEig L',min(0,np.linalg.eigvalsh(L).min()))
    # replica Schur form
    px_given_z=(Kd*Om[:,None]/Om[None,:])   # p(x|z)=Om_x T^d(x,z)/Om_z, indexed [x,z]
    Drep=np.zeros((nsrc,nsrc)); Dcs=np.zeros((nsrc,nsrc))
    for zi in range(n):
      for yi in range(n):
        p=px_given_z[:,zi]; wx=w[:,yi]; A_=a[zi,yi]; B_=b[zi,yi]; wt=pi[zi]*pi[yi]
        for i in range(nsrc):
          for j in range(nsrc):
            ui=u[i][:,yi]; uj=u[j][:,yi]
            Iij=(np.outer(wx,uj)-np.outer(ui,wx))*(np.outer(wx,ui)-np.outer(uj,wx)) # careful indices
            # integrand a/(2b) (w u'_i - w' u_i)(w u'_j - w' u_j)/(w w'), x=row, x'=col
            Ii=np.outer(wx,ui)-np.outer(ui,wx)   # [x,x'] = w_x u_i(x') - u_i(x) w_x'
            Ij=np.outer(wx,uj)-np.outer(uj,wx)
            val=(np.outer(p,p)*A_/(2*B_)*Ii*Ij/np.outer(wx,wx)).sum()
            Drep[i,j]+=wt*val
            gi=g[i][:,yi]; gj=g[j][:,yi]
            Dcs[i,j]+=wt*A_*((p*wx*gi*gj).sum()-(p*wx*gi).sum()*(p*wx*gj).sum()/B_)
    upd('replica=D',np.max(np.abs(Drep-D))); upd('Schur=D',np.max(np.abs(Dcs-D)))
    # auxiliary collar: tilt w^2, z by Doob from x
    m=(base*(w**2)[:,None,:]).sum(0)/base.sum(0)
    for i in range(nsrc):
        h=(base*(w*u[i])[:,None,:]).sum(0)/base.sum(0)/m
        Daux=E(u[i]**2)-E(m*h**2)
        Li=L[i,i]; sin=np.sqrt(np.clip(1-b**2/m,0,None))
        Eu2=(base*(u[i]**2)[:,None,:]).sum(0)/base.sum(0)
        upd('aux: |Daux-L|-E[sin E(u2|A)] (pos=bad)',max(0,abs(Daux-Li)-E(sin*Eu2)))
        J=E(v[i]**2*sin**2)
        upd('aux: |sqrtDaux-sqrtJ|-sqrtL (pos=bad)',max(0,abs(np.sqrt(Daux)-np.sqrt(J))-np.sqrt(Li)))
        # TV of u^2-marked orig vs aux
        mo=orig*g[i][:,None,:]**2; ma=base*(w**2*g[i]**2)[:,None,:]
        upd('marks equal mass',mo.sum()-ma.sum())
        TV=0.5*np.abs(mo-ma).sum()/F[i,i]
        TVf=0.5*(base*(u[i]**2)[:,None,:]*np.abs(a[None,:,:]/w[:,None,:]-1)).sum()/F[i,i]
        upd('TV formula',TV-TVf)
        Mg=np.abs(g[i]).max(); bound=Mg**2*np.sqrt(np.trace(mp(T,P-2*d))/Z-1)/(2*F[i,i])
        upd('TV bound (pos=bad)',max(0,TV-bound))
for k,v in worst.items(): print(f'{k:45s} {v:.2e}')
