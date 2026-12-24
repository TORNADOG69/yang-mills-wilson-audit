import numpy as np, glob
sets={2.3:(['l_b2.3_L8.txt'],0.369),2.4:(['l_b2.4_L12.txt'],0.268),2.5:(['l_b2.5_L16_s1.txt','l_b2.5_L16_s2.txt'],0.188)}
for b,(fs,a) in sets.items():
    S=[];Bq=[]
    for f in fs:
        for l in open('/home/claude/laned/d32/'+f):
            if not l.startswith('C'): continue
            p=l[1:].split('|'); 
            if len(p)<3: continue
            S.append(list(map(float,p[0].split()))); Bq.append(list(map(float,p[1].split())))
    S=np.array(S); Bq=np.array(Bq); n=len(S); nb=20; bl=np.array_split(np.arange(n),nb)
    def est(X): return X.mean(0)/X.mean(0)[0]
    E=est(S); J=np.array([est(S[np.concatenate([x for k,x in enumerate(bl) if k!=i])]) for i in range(nb)]); e=np.sqrt((nb-1)*J.var(0))
    Eb=est(Bq)
    print(f"beta {b} n={n}  smeared C(t)/C(0) at t sqrt(sigma)= "+"  ".join(f"{t*a:.2f}: {E[t]:.4f}({e[t]:.4f})" for t in range(len(E))))
    print(f"           bare     C(t)/C(0):                       "+"  ".join(f"{t*a:.2f}: {Eb[t]:.5f}" for t in range(len(Eb))))
