import numpy as np,sys
sys.path.insert(0,'lane-d/d42')
R='lane-d/d42-raw'
def bmeans(fn):
    f=open(fn,'rb'); h1=f.readline().split(); h2=f.readline().split(); h3=f.readline().split()
    ns=int(h1[1]); nb=int(h2[1]); per=int(h3[2]); K=3*nb
    pc=np.array([list(map(int,t.split(b','))) for t in h1[2:]]); raw=np.frombuffer(f.read(),dtype=np.float64); sz=2*ns+K+ns*K
    M=np.array([raw[b*sz:b*sz+ns]/per for b in range(len(raw)//sz)]); return pc,M
if __name__=="__main__":
 for n in (3,4):
     pc,Mc=bmeans(f'{R}/B_n{n}_cold.bin'); _,Mv=bmeans(f'{R}/B_n{n}_vortex.bin')
     ec=Mc.mean(0)[::4]; ev=Mv.mean(0)[::4]; sc=Mc.std(0,ddof=1)[::4]/np.sqrt(10); sv=Mv.std(0,ddof=1)[::4]/np.sqrt(10)
     lc=pc[::4]
     print(f"n={n}: line (transverse doubled coords, -1 = axis)  E_cold  E_vortex  (z of |E| difference)")
     for L in range(len(lc)):
         print("  ",lc[L], f"{ec[L]:+.4f}({sc[L]:.4f}) {ev[L]:+.4f}({sv[L]:.4f})  z|.|={(abs(ev[L])-abs(ec[L]))/np.hypot(sc[L],sv[L]):+.1f}")
