import sys,numpy as np
for f in sys.argv[1:]:
    rows=[l for l in open(f) if 'MO' in l]; L=12
    mo=np.array([float(l.split('MO')[1].split()[0]) for l in rows]); ts=np.array([[float(x) for x in l.split('MO')[1].split()[1:1+L]] for l in rows])
    pl=np.array([[float(x) for x in l.split()[3:3+L]] for l in rows])
    def C(a,b):
        a=a-a.mean(); b=b-b.mean(); return np.array([np.mean([np.mean(a[:,t]*b[:,(t+d)%L]) for t in range(L)]) for d in range(L//2+1)])
    cm=C(ts,ts); cx=C(ts,pl); cp=C(pl,pl)
    me=lambda c:[np.arccosh((c[t-1]+c[t+1])/(2*c[t])) if c[t]>0 and (c[t-1]+c[t+1])/(2*c[t])>1 else np.nan for t in range(1,4)]
    corr=cx[0]/np.sqrt(cm[0]*cp[0])
    print(f,'rho_mono=%.4f'%mo.mean(),'mono C(t)/C(0)',np.round(cm/cm[0],3),'m_eff',np.round(me(cm),3),'equal-time corr(mono,plaq)=%.3f'%corr)
