# z(2,beta) = integral of Delta(beta) = <S>_(4^4) - 2<S>_(2x4^3); histograms from dos.c in /tmp/t
import numpy as np,glob,re
def mean(f):
    a=np.fromfile(f); NP,bw,nB,nb=a[:4]; h=a[4:].reshape(int(nb),-1); E=-NP+bw*(np.arange(h.shape[1])+.5)  # E = sum Re U_p - ... sign: E=-S_W+..
    m=(h*E).sum(1)/h.sum(1); return m.mean(),m.std(ddof=1)/np.sqrt(len(m)),NP
for g,nm in ((2,'SU(2)'),(1,'U(1)')):
    bs=sorted(float(re.search('_s_(.*).bin',f).group(1)) for f in glob.glob(f'/tmp/t/{g}_s_*.bin')); z=0;ez=0; pb=0;pd=0;pe=0; print(nm)
    for b in bs:
        s,es,_=mean(f'/tmp/t/{g}_s_{b}.bin'); l,el,_=mean(f'/tmp/t/{g}_l_{b}.bin')
        # E is the sum of Re U_p (up to a constant that cancels?) -> d log Z/d beta = <E>
        D=2*s-l; e=np.hypot(2*es,el); z+=(D+pd)/2*(b-pb); ez=np.hypot(ez,np.hypot(e,pe)/2*(b-pb)); pb,pd,pe=b,D,e
        print(f'beta {b:5.2f}  dz/dbeta {D:7.3f}({e:.3f})  z {z:6.3f}({ez:.3f})')
