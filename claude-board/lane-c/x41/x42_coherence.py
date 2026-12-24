# X42: spatial coherence of the actual coarse frustration (d=4, pivot map): connected two-point function of eta_p = 1[1/2 tr V_p < 0] for same-plane plaquettes
# displaced along an axis, and the same for the SIGNED version s_p = 1/2 tr V_p (to see sign coherence). Random (D29) patterns have C(r>0)=0.
import numpy as np, sys
src=open('/home/claude/lc/x41/x41_coarse_frustration.py').read(); src=src[:src.index("for s in range(150)")]
exec(src)
for s in range(150): sweep(U)
acc={}; accs={}
for n in range(40):
    for s in range(10): sweep(U)
    Pc=plaq_c(coarse(U))
    for (mu,nu),v in Pc.items():
        e=(v<0).astype(float)
        for m in range(d):
            kind='in-plane' if m in (mu,nu) else 'transverse'
            for r in range(1,Lc//2+1):
                acc.setdefault((kind,r),[]).append(np.mean(e*np.roll(e,r,m))-np.mean(e)**2)
                accs.setdefault((kind,r),[]).append(np.mean(v*np.roll(v,r,m))-np.mean(v)**2)
f=np.mean([np.mean(v<0) for v in Pc.values()])
print(f"d=4 beta={beta} L={L}: frustration f={f:.3f}, var f(1-f)={f*(1-f):.3f}")
for k in sorted(acc):
    a=np.array(acc[k]); b=np.array(accs[k])
    print(f"  {k[0]:10s} r={k[1]}: C_eta = {a.mean():+.4f} ± {a.std()/np.sqrt(len(a)):.4f}  (normalised {a.mean()/(f*(1-f)):+.3f});  C_tr = {b.mean():+.4f} ± {b.std()/np.sqrt(len(b)):.4f}")
