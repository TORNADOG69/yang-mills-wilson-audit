import sys,numpy as np
for f in sys.argv[1:]:
    rows=[l for l in open(f) if '|' in l]
    for k in range(1,2):
        mo=[];pl=[]
        for l in rows:
            seg=l.split('|')[k]
            if 'MO' not in seg: continue
            a=seg.split('MO')[1]; m=a.split('PL')[0].split(); p=a.split('PL')[1].split()
            mo.append([float(x) for x in m]); pl.append([float(x) for x in p])
        mo=np.array(mo); pl=np.array(pl); L=mo.shape[1]
        def C(a,b):
            a=a-a.mean(); b=b-b.mean(); return np.array([np.mean([np.mean(a[:,t]*b[:,(t+d)%L]) for t in range(L)]) for d in range(L//2+1)])
        cm=C(mo,mo); cx=C(mo,pl)[0]/np.sqrt(C(mo,mo)[0]*C(pl,pl)[0]); cp=C(pl,pl)
        print(f,'k%d L=%d n=%d rho=%.3f'%(k,L,len(mo),mo.mean()/L**3),'mono C/C0',np.round(cm/cm[0],3)[:5],'plaq C/C0',np.round(cp/cp[0],3)[:5],'corr %.2f'%cx)
