# B96 summary: per beta and channel, C(d)/C(0) for full and conditional (centred, fresh replica, window 4 = sweeps 750-1500; from-U bracket alongside)
import sys,numpy as np
exec(open('an3c.py').read().split("out={}")[0])
print("beta | channel | full C1/C0, C2/C0, C3/C0 | cond(fresh) C1/C0, C2/C0, C3/C0 | cond(from-U) C1/C0, C2/C0 | 2-sigma upper bound on cond C2/C0")
for b in sys.argv[1:]:
    n,M,A=load(f'runs3/b{b}.out'); wts=WL/WL.sum()
    mu=(M[:,0]*wts[None,:,None,None]).sum(1).mean((0,2)); M0=(M[:,0]*wts[None,:,None,None]).sum(1); A0=(A[:,0]*wts[None,:,None,None,None]).sum(1).mean(-2)
    for ob in range(NOB):
        full=lambda s:(A0[s,ob].mean(0)-cross(M0[s,ob].mean(0),M0[s,ob].mean(0)))
        f,fe,fj=jk(lambda s:full(s)/full(s)[0],n)
        res=[]
        for r in (2,1):
            m0c=M0[:,ob]-mu[ob]; mrc=M[:,r,4,ob]-mu[ob]; one=np.ones_like(m0c)
            A0c=A0[:,ob]-mu[ob]*(cross(M0[:,ob],one)+cross(one,M0[:,ob]))+mu[ob]**2
            cfun=lambda s:(A0c[s]-0.5*(cross(m0c[s],mrc[s])+cross(mrc[s],m0c[s]))).mean(0)
            c,ce,cj=jk(lambda s:cfun(s)/cfun(s)[0],n); res.append((c,ce))
        (c,ce),(u,ue)=res
        print(f"{b} | {names[ob][:4]:4s} | {f[1]:.3f}({fe[1]:.3f}) {f[2]:.3f}({fe[2]:.3f}) {f[3]:.3f}({fe[3]:.3f}) | {c[1]:.3f}({ce[1]:.3f}) {c[2]:.3f}({ce[2]:.3f}) {c[3]:.3f}({ce[3]:.3f}) | {u[1]:.3f}({ue[1]:.3f}) {u[2]:.3f}({ue[2]:.3f}) | {max(c[2],0)+2*ce[2]:.3f}  (nV {n})")
