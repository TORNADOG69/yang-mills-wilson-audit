import numpy as np,sys
sys.path.insert(0,'lane-d/d42'); from rd import loadb, depth
R='lane-d/d42-raw'
def internal(l,n):
    return all((3<=v<=2*n-1) if v%2 else (2<=v<=2*n) for v in l)
def face_links(c):
    c=np.array(c); odd=[m for m in range(4) if c[m]%2]; L=[]
    for a,b in ((odd[0],odd[1]),(odd[1],odd[0])):
        for s in (-1,1):
            x=c.copy(); x[a]+=s; L.append(tuple(x))
    return set(L)
def link_plaqs_links(l):  # internal-or-not links of each plaquette containing l (excluding l)
    l=np.array(l); mu=[m for m in range(4) if l[m]%2][0]; out=[]
    for nu in range(4):
        if nu==mu: continue
        for s in (-1,1):
            P=set(); x=l.copy(); x[nu]+=2*s; P.add(tuple(x))
            for t in (-1,1):
                y=l.copy(); y[nu]+=s; y[mu]+=t; P.add(tuple(y))
            out.append(P)
    return out
def classify(pc,jc,n):
    A=np.zeros((len(pc),len(jc)),int)  # 1 = some plaquette of j shares an INTERNAL link with face p
    FL=[face_links(c) for c in pc]; JP=[link_plaqs_links(tuple(c)) for c in jc]
    for j in range(len(jc)):
        for P in JP[j]:
            for p in range(len(pc)):
                if any(internal(l,n) and l in FL[p] for l in P): A[p,j]=1
    return A
if __name__=='__main__':
    n=int(sys.argv[1])
    A=None
    for bc in sys.argv[2:]:
        pc,jc,C,E,mF,vF,nb=loadb(f'{R}/A_n{n}_{bc}.bin')
        if A is None: A=classify(pc,jc,n); r=depth(pc,n)
        M2=(C**2).sum(2); N2=(E**2).sum(2); M=np.sqrt(M2); N=np.sqrt(N2)
        for a in (1,0):
          for rr in sorted(set(r)):
            m=(A==a)&(r[:,None]==rr)
            if m.sum()==0: continue
            v=(M2[m]-N2[m]).mean()
            print(f"n{n} {bc:12s} adj={a} depth {rr} pairs {m.sum():6d} rms_corr {np.sign(v)*np.sqrt(abs(v)):.5f} max {M[m].max():.4f} frac z>3 {np.mean(M[m]/N[m]>3):.3f}")
        # column sums restricted to adjacent links (signal) vs rest
        colA=(M*A).sum(1); print(f"   adjacent-only column sum (raw |grad|): max {colA.max():.3f}; adjacent links per face max {A.sum(1).max()}")
