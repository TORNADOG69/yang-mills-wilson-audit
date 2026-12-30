# X91 geometry: vertex block X={0..L-1}^4, E'_X = links touching X (resampled, gauge freedom at all of X),
# dX = links not in E'_X sharing a plaquette with a link of E'_X. Checks |E'|=4L^3(L+1), |dX|=24L^2(L+1).
import itertools, sys
D=4
def links_touching(L):
    S=set()
    for v in itertools.product(range(-1,L+1),repeat=D):
        for mu in range(D):
            w=list(v); w[mu]+=1
            inX=lambda u: all(0<=c<L for c in u)
            if inX(v) or inX(w): S.add((v,mu))
    return S
def plaq_links(v,mu,nu):
    e=lambda m: tuple(1 if i==m else 0 for i in range(D))
    add=lambda a,b: tuple(x+y for x,y in zip(a,b))
    return [(v,mu),(add(v,e(mu)),nu),(add(v,e(nu)),mu),(v,nu)]
def boundary(L,Ep):
    B=set()
    for (v,mu) in Ep:
        for nu in range(D):
            if nu==mu: continue
            for s in (0,1):
                base=v if s==0 else tuple(c-(1 if i==nu else 0) for i,c in enumerate(v))
                for l in plaq_links(base,mu,nu):
                    if l not in Ep: B.add(l)
    return B
if __name__=='__main__':
    for L in range(1,6):
        Ep=links_touching(L); B=boundary(L,Ep)
        print("L=%d |E'|=%d (4L^3(L+1)=%d) |dX|=%d (24L^2(L+1)=%d) ratio |E'|/|dX|=%.3f (L/6=%.3f)"%(L,len(Ep),4*L**3*(L+1),len(B),24*L**2*(L+1),len(Ep)/len(B),L/6))
