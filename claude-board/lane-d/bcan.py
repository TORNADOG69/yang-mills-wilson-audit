import numpy as np, glob
def rows(fn):
    out=[]
    for l in open(fn):
        parts=l.split('|'); out.append([list(map(float,p.split()[2:9])) for p in parts])
    return out
def conn(v):  # v: configs x 7 ; connected/variance for G1..G4
    m=v.mean(0); var=m[1]-m[0]**2
    return [(m[3+k]-m[0]**2)/var for k in range(4)], m[0]
asq={2.3:0.369,2.5:0.185}
for fn in sorted(glob.glob('bc_b*_L32.txt')):
    b=float(fn.split('_b')[1].split('_')[0]); R=rows(fn); n=len(R)
    for k in range(1,len(R[0])):
        v=np.array([r[k] for r in R]); c,p=conn(v)
        # jackknife
        reps=np.array([conn(np.delete(v,i,0))[0] for i in range(n)]); e=np.sqrt((n-1)*reps.var(0))
        print(f"{fn} k{k} l*sqrt(sig)={2**k*asq[b]:.2f} <c>={p:.4f}  G1(perp1) {c[0]:.4f}({e[0]:.4f}) G2(perp2) {c[1]:.4f}({e[1]:.4f}) G3(inplane,share link) {c[2]:.4f}({e[2]:.4f}) G4(orth,share link) {c[3]:.4f}({e[3]:.4f})")
for fn in sorted(glob.glob('wc_L*.txt')):
    R=rows(fn); v=np.array([r[0] for r in R]); n=len(v); c,p=conn(v)
    reps=np.array([conn(np.delete(v,slice(i*20,(i+1)*20),0))[0] for i in range(n//20)]); e=np.sqrt((n//20-1)*reps.var(0))
    print(f"{fn} Wilson <c>={p:.4f}  G1 {c[0]:.4f}({e[0]:.4f}) G2 {c[1]:.4f}({e[1]:.4f}) G3 {c[2]:.4f}({e[2]:.4f}) G4 {c[3]:.4f}({e[3]:.4f})")
