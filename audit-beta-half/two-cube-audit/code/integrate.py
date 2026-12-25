import json, mpmath as mp, glob
mp.mp.dps=30
nodes=json.load(open('nodes.json'))
res={}
for f in glob.glob('mcout/n*.json'):
    d=json.load(open(f)); res[d['seed']]=d
r1=lambda b: mp.besseli(2,b)/mp.besseli(1,b)
segs=[(0,8),(8,12),(12,15)]
logz=0; var=0; out=[]
for (a,b) in segs:
    for i in range(a,b):
        beta,w=nodes[i]; d=res[i+1]; assert abs(d['beta']-beta)<1e-12
        g=24*(mp.mpf(d['P'])-r1(mp.mpf(beta)))
        logz+=w*g; var+=(w*24*d['err'])**2
        print(f"beta={beta:.6f} <P>={d['P']:.6f}+-{d['err']:.1e} integrand={mp.nstr(g,6)}")
    out.append((nodes[b-1][0], logz, mp.sqrt(var)))
for upto,(lab) in zip(out,['1.0','1.2','1.24']):
    _,lz,e=upto
    print(f"beta'={lab}: log z3 = {mp.nstr(lz,6)} +- {mp.nstr(e,2)}  z3 = {mp.nstr(mp.e**lz,7)} +- {mp.nstr(mp.e**lz*e,2)}")
