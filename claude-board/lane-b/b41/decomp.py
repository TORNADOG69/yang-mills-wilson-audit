from maxwell import *
import numpy as np
def heat_bins(n,mu2=0.0,excl0=True,pols=2):
    jmax=int(np.ceil(np.log2(n)))+1
    edges=[1e-4]+[4**(j+0.5) for j in range(0,jmax)]
    pm=4*np.sin(np.pi/(2*n))**2+mu2
    edges.append(max(edges[-1]*4,120.0/pm))
    vals=z_heat(n,mu2,pols,excl0,bins=edges)
    return edges,vals
def shell_bins(n,mu2=0.0,excl0=True,pols=2):
    c,kk=z_modes(n,mu2,pols,excl0)
    with np.errstate(divide='ignore'):
        ell=1/kk
    out={}
    for cv,lv in zip(c.ravel(),ell.ravel()):
        if cv==0: continue
        j=int(np.floor(np.log2(lv)+0.5)); j=max(j,0)
        out[j]=out.get(j,0)+cv
    return out
if __name__=="__main__":
    for n in [4,8,16,32,64]:
        e,v=heat_bins(n)
        print(f"n={n} total z={sum(v):.6f}")
        for j,x in enumerate(v):
            nj=n/2**j; Vj=8*nj**4
            print(f"  heat j={j:2d} s in[{e[j]:.3g},{e[j+1]:.3g}) n_j={nj:6.3f} z_j={x:.4e} frac={x/sum(v):.4f} per-block delta_j={x/(2*Vj):.3e}")
        sb=shell_bins(n)
        print("  shells(ell=1/|p|~2^j):", {j:round(x,5) for j,x in sorted(sb.items())})
