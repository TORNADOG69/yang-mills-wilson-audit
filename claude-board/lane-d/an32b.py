import numpy as np
sets={2.5:(['m_b2.5_L16.txt'],0.188),2.6:(['m_b2.6_L22.txt'],0.136),2.7:(['m_b2.7_L30_s1.txt','m_b2.7_L30_s2.txt'],0.100)}
grid=[0.6,0.7,0.8,0.9,1.0,1.1,1.2]
for b,(fs,a) in sets.items():
    S=[]
    for f in fs:
        for l in open('/home/claude/laned/d32/'+f):
            p=l[1:].split('|')
            if l.startswith('C') and len(p)>=3: S.append(list(map(float,p[0].split())))
    S=np.array(S); n=len(S); t=np.arange(S.shape[1])*a
    def est(X):
        m=X.mean(0); out=[]
        for g in grid: # log-linear interpolation of m(t)/m at 0.6 reference
            i=np.searchsorted(t,g)-1; 
            if i+1>=len(t) or m[i]<=0 or m[i+1]<=0: out.append(np.nan); continue
            lv=np.log(m[i])+(g-t[i])/(t[i+1]-t[i])*(np.log(m[i+1])-np.log(m[i])); out.append(lv)
        out=np.array(out); return np.concatenate([[m[0]],np.exp(out-out[0])])
    E=est(S); nb=10; bl=np.array_split(np.arange(n),nb)
    J=np.array([est(S[np.concatenate([x for k,x in enumerate(bl) if k!=i])]) for i in range(nb)]); e=np.sqrt((nb-1)*np.nanvar(J,0))
    m=S.mean(0)
    contact = m[0]/np.exp(np.log(m[np.searchsorted(t,0.6)-1]))  # crude
    print(f"beta {b} n={n} G(t)/G(0.6/sqrt sig) at t sqrt(sigma) "+" ".join(f"{g}:{E[k+1]:.3f}({e[k+1]:.3f})" for k,g in enumerate(grid))+f" | G(0)/G(0.6) = {1/np.exp(np.interp(0.6,t,np.log(np.maximum(m,1e-30))))*m[0]:.1f}")
    print("    raw G(t)/G(0): "+" ".join(f"{tt:.2f}:{v:.2e}" for tt,v in zip(t,m/m[0])))
