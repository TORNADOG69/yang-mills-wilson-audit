import numpy as np,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from rd import depth
R='lane-d/d42-raw'
def bmeans(fn):
    f=open(fn,'rb'); h1=f.readline().split(); h2=f.readline().split(); h3=f.readline().split()
    ns=int(h1[1]); nb=int(h2[1]); per=int(h3[2]); K=3*nb
    pc=np.array([list(map(int,t.split(b','))) for t in h1[2:]]); raw=np.frombuffer(f.read(),dtype=np.float64); sz=2*ns+K+ns*K
    M=np.array([raw[b*sz:b*sz+ns]/per for b in range(len(raw)//sz)]); return pc,M
n=4
for sel in (1,2):
    print("== sel",sel,"(1 = central-line plaquettes, 2 = boundary-attached lines: quaternion comps)")
    pc,M0=bmeans(f"{R}/C_n4_vortex_rot0_sel{sel}.bin")
    if sel==1: grp=depth(pc,n)
    else: grp=np.tile(np.arange(4),len(pc)//4)  # group by quaternion component (0 = real part)
    for nm in ["vortex_rot3.14159265","vortex_rot1.5707963","cold_rot3.14159265"]:
        ref="cold_rot0" if nm.startswith("cold") else "vortex_rot0"
        _,Ma=bmeans(f"{R}/C_n4_{ref}_sel{sel}.bin"); _,Mb=bmeans(f"{R}/C_n4_{nm}_sel{sel}.bin")
        d=Mb-Ma; mu=d.mean(0); er=d.std(0,ddof=1)/np.sqrt(len(d))
        out=[]
        for g in sorted(set(grp)):
            k=grp==g; z=mu[k]/er[k]
            out.append(f"{g}: max|d| {np.abs(mu[k]).max():.4f} rms z {np.sqrt((z**2).mean()):.2f} maxz {np.abs(z).max():.1f}")
        print(f"  {nm} vs {ref}: "+" | ".join(out))
