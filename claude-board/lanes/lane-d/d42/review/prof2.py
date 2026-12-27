import numpy as np,sys
sys.path.insert(0,'lane-d/d42'); from rd import loadb, depth
R='lane-d/d42-raw'
n=int(sys.argv[1])
for bc in sys.argv[2:]:
    pc,jc,C,E,mF,vF,nb=loadb(f'{R}/A_n{n}_{bc}.bin')
    M2=(C**2).sum(2); N2=(E**2).sum(2); M=np.sqrt(M2); N=np.sqrt(N2)
    dist=np.sqrt((((pc[:,None,:]-jc[None,:,:])/2.0)**2).sum(2)); dr=np.round(dist,3)
    print(f"== n{n} {bc}")
    for dv in sorted(set(dr.ravel())):
        m=dr==dv
        if m.sum()<1: continue
        v=(M2[m]-N2[m]).mean(); z=M[m]/N[m]
        # largest entry among significant
        print(f"  d={dv:5.3f} pairs {m.sum():6d} rms_corr {np.sign(v)*np.sqrt(abs(v)):.5f} max|grad| {M[m].max():.5f} (its noise {N[m][M[m].argmax()]:.5f}) frac z>3 {np.mean(z>3*1.0):.3f}")
    # author binning dbin=1
    b=np.floor(dist+1e-9).astype(int)
    print("  dbin=1:", " ".join(f"{k}:{np.sign((M2[b==k]-N2[b==k]).mean())*np.sqrt(abs((M2[b==k]-N2[b==k]).mean())):.5f}" for k in sorted(set(b.ravel()))))
