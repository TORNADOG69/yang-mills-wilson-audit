"""Certificate for the Lyapunov function V of Lemma GO (e), version VC (Dec 17).

V(k) = |g(k)| A(k) + (|g(k)|^2/4) B(k), with A, B combinations of the symmetrized cosine products
M_alpha(k) = average over the distinct permutations o of alpha of prod_i cos(o_i k_i), alpha in PARTS below.
T is the gauge Markov chain: k -> p_l = (k + 2 pi l)/2 with probability proportional to 1/|g(p_l)|^2.

Claim (Lemma VC): on the whole torus, V - T V >= 0.75 |g|, V >= 0 (in fact V/|g| >= 18) and V <= 83.
Method: T commutes with sign flips and permutations, so it suffices to cover 0 <= k_1 <= ... <= k_4 <= pi.
F = (V - T V)/|g| is written in a form with no 0/0 (see Fbox), evaluated in interval arithmetic with an
interval gradient (forward mode), outward rounding by one ulp per operation plus an absolute pad of
2e-15 on every cos/sin. Lower bound on a box: max(natural enclosure, mean-value form F(c) - sum_i |G_i| r_i).
Boxes containing k = 0 use the natural enclosure only. Branch and bound from a grid of pi/64 cells,
bisecting every failing box in all four directions.

Usage: python3 certify_fiber_lyapunov_v_20261217.py [fraction]   (default 1 = full run, about 8 min on 4 cores)
"""
import numpy as np, itertools, sys, time, os
os.environ.setdefault('OMP_NUM_THREADS', '1')
LS = np.array(list(itertools.product(range(2), repeat=4)))
COEF = np.array([25.6752, 0, 0, 6.3844, 2.1873, 7.0775, 0.8325,        # A on PARTS
                 3.2776, 21.7821, 16.9302, -1.8991, 0, -4.4811, -0.9048])  # B on PARTS
NI, PI = -np.inf, np.inf
def dn(x): return np.nextafter(x, NI)
def up(x): return np.nextafter(x, PI)
class I:
    """interval value [lo,hi] (shape N) with interval gradient [glo,ghi] (shape N,4) w.r.t. u"""
    __slots__=('lo','hi','glo','ghi')
    def __init__(s,lo,hi,glo,ghi): s.lo,s.hi,s.glo,s.ghi=lo,hi,glo,ghi
def _mul(al,ah,bl,bh):
    with np.errstate(invalid='ignore',over='ignore'):
        p=np.stack([al*bl,al*bh,ah*bl,ah*bh])
    bad=np.isnan(p).any(0)
    with np.errstate(invalid='ignore'):
        lo=np.where(bad,-np.inf,np.min(p,0));hi=np.where(bad,np.inf,np.max(p,0))
    return dn(lo),up(hi)
def add(a,b): return I(dn(a.lo+b.lo),up(a.hi+b.hi),dn(a.glo+b.glo),up(a.ghi+b.ghi))
def sub(a,b): return I(dn(a.lo-b.hi),up(a.hi-b.lo),dn(a.glo-b.ghi),up(a.ghi-b.glo))
def cmul(c,a):   # exact float constant
    if c>=0: return I(dn(c*a.lo),up(c*a.hi),dn(c*a.glo),up(c*a.ghi))
    return I(dn(c*a.hi),up(c*a.lo),dn(c*a.ghi),up(c*a.glo))
def cadd(c,a): return I(dn(c+a.lo),up(c+a.hi),a.glo,a.ghi)
def mul(a,b):
    lo,hi=_mul(a.lo,a.hi,b.lo,b.hi)
    g1l,g1h=_mul(a.lo[:,None],a.hi[:,None],b.glo,b.ghi);g2l,g2h=_mul(b.lo[:,None],b.hi[:,None],a.glo,a.ghi)
    return I(lo,hi,dn(g1l+g2l),up(g1h+g2h))
def recip(a):   # a > 0
    lo=dn(1/a.hi);hi=up(1/a.lo);v2l,v2h=_mul(lo,hi,lo,hi);v2l=np.maximum(v2l,0)
    gl,gh=_mul(-a.ghi,-a.glo,v2l[:,None],v2h[:,None]);return I(lo,hi,gl,gh)
def div(a,b): return mul(a,recip(b))
def sqrt(a):    # a >= 0; gradient valid only if a.lo > 0
    lo=dn(np.sqrt(np.maximum(a.lo,0)));hi=up(np.sqrt(a.hi))
    with np.errstate(divide='ignore',invalid='ignore'):
        r=recip(I(2*lo,2*hi,a.glo*0,a.ghi*0));gl,gh=_mul(a.glo,a.ghi,r.lo[:,None],r.hi[:,None])
    return I(np.maximum(lo,0),hi,gl,gh)
def var(ul,uh,i):
    N=len(ul);gl=np.zeros((N,4));gl[:,i]=1;return I(ul[:,i],uh[:,i],gl,gl.copy())
def const(c,N): z=np.zeros((N,4));return I(np.full(N,c),np.full(N,c),z,z.copy())
def ssum(xs):
    r=xs[0]
    for x in xs[1:]: r=add(r,x)
    return r

PAD=2e-15
def parts(D): return [a for a in itertools.product(range(D+1),repeat=4) if sum(a)<=D and list(a)==sorted(a,reverse=True)]
def orbit(a): return sorted(set(itertools.permutations(a)))
def _icos(a,b):   # cos over [a,b] (arrays), returns lo,hi (outward)
    ca,cb=np.cos(a),np.cos(b);lo=np.minimum(ca,cb);hi=np.maximum(ca,cb)
    m=np.ceil(a/(2*np.pi));hi=np.where(2*np.pi*m<=b,1.,hi)
    m=np.ceil((a-np.pi)/(2*np.pi));lo=np.where(np.pi+2*np.pi*m<=b,-1.,lo)
    return np.maximum(lo-PAD,-1.),np.minimum(hi+PAD,1.)
def trig(kl,kh,i,n,scale,sign):
    """sign * cos(n*scale*k_i) over the box, gradient only in coordinate i"""
    N=len(kl);a,b=n*scale*kl[:,i],n*scale*kh[:,i]
    lo,hi=_icos(a,b)
    sl,sh=_icos(a-np.pi/2,b-np.pi/2)          # sin(x) = cos(x - pi/2)
    gl=np.zeros((N,4));gh=np.zeros((N,4))
    d=-n*scale                                 # d/dk cos(n s k) = -n s sin(n s k)
    g1,g2=d*sl,d*sh;gl[:,i]=np.minimum(g1,g2)-PAD*abs(d);gh[:,i]=np.maximum(g1,g2)+PAD*abs(d)
    if sign<0: return I(-hi,-lo,-gh,-gl)
    return I(lo,hi,gl,gh)
def Msym(trigs,a):
    """trigs[i][n] = interval of cos(n * angle_i); average over the orbit of a"""
    O=orbit(a);terms=[]
    for o in O:
        p=None
        for i in range(4):
            if o[i]==0: continue
            p=trigs[i][o[i]] if p is None else mul(p,trigs[i][o[i]])
        if p is None:
            N=len(trigs[0][1].lo);z=np.zeros((N,4));p=I(np.ones(N),np.ones(N),z,z.copy())
        terms.append(p)
    return cmul(1/len(O),ssum(terms)) if len(O)>1 else terms[0]
def AB(trigs,AL,ca,cb):
    Ms=[Msym(trigs,a) for a in AL]
    A=ssum([cmul(ca[j],Ms[j]) for j in range(len(AL)) if ca[j]!=0])
    B=ssum([cmul(cb[j],Ms[j]) for j in range(len(AL)) if cb[j]!=0])
    return A,B
def Fbox(kl,kh,coef,D=3):
    """interval F = (V - TV)/|g| over the box; V(c_l)/|g| written as sqrt(rho) A + rho|g|B/4 (l = 0) and
    rho|g| (A/(2 sqrt S_l) + B/4) w_l-weights (l != 0), rho = S_0/sum s, with the weighted-average enclosure of rho"""
    AL=parts(D);na=len(AL);ca,cb=coef[:na],coef[na:]
    nmax=max(max(a) for a in AL)
    # top: angles k_i
    T0=[{n:trig(kl,kh,i,n,1.,1) for n in range(1,nmax+1)} for i in range(4)]
    As,Bs=AB(T0,AL,ca,cb)
    s=[cmul(.5,cadd(1.,cmul(-1.,T0[i][1]))) for i in range(4)]   # sin^2(k/2)
    Ps=ssum(s);q=cmul(2.,sqrt(Ps))
    H=[{n:trig(kl,kh,i,n,.5,1) for n in range(1,nmax+1)} for i in range(4)]   # cos(n k_i/2)
    t=[cmul(.5,cadd(1.,cmul(-1.,H[i][1]))) for i in range(4)];omt=[cmul(.5,cadd(1.,H[i][1])) for i in range(4)]
    S0=ssum(t)
    rho=div(S0,Ps)
    ml=np.min([x.lo for x in t],0);mh=np.max([x.hi for x in t],0);rl,rh=dn(1/(4*(1-ml))),up(1/(4*(1-mh)))
    with np.errstate(invalid='ignore'):
        rho.lo=np.where(np.isfinite(rho.lo),np.maximum(rho.lo,rl),rl);rho.hi=np.where(np.isfinite(rho.hi),np.minimum(rho.hi,rh),rh)
    rq=mul(rho,q);tot=None;Dsum=None
    Hneg=[{n:(H[i][n] if n%2==0 else I(-H[i][n].hi,-H[i][n].lo,-H[i][n].ghi,-H[i][n].glo)) for n in H[i]} for i in range(4)]
    for l in LS:
        Tc=[H[i] if l[i]==0 else Hneg[i] for i in range(4)];Ac,Bc=AB(Tc,AL,ca,cb)
        C=[t[i] if l[i]==0 else omt[i] for i in range(4)]
        if l.sum()==0: term=add(mul(sqrt(rho),Ac),mul(rq,cmul(.25,Bc)))
        else:
            Sl=ssum(C);term=mul(rq,add(cmul(.5,div(Ac,sqrt(Sl))),cmul(.25,Bc)));r=div(S0,Sl);Dsum=r if Dsum is None else add(Dsum,r)
        tot=term if tot is None else add(tot,term)
    Dn=cadd(1.,Dsum)
    return sub(add(As,mul(q,cmul(.25,Bs))),div(tot,Dn))
def lower(kl,kh,coef,D=3):
    Fn=Fbox(kl,kh,coef,D);c=(kl+kh)/2;r=(kh-kl)/2;Fc=Fbox(c,c,coef,D)
    G=np.maximum(np.abs(Fn.glo),np.abs(Fn.ghi));good=np.all(np.isfinite(G),1)&(np.min(kl,1)>-1)
    with np.errstate(invalid='ignore'):
        mv=dn(Fc.lo-up((G*r).sum(1)))
    lb=np.where(good&np.isfinite(mv),np.maximum(Fn.lo,mv),Fn.lo)
    return lb,Fn,Fc
def Vg_box(kl,kh,coef,D=3):
    """natural enclosure of V/|g| = A + |g| B/4 and of |g| over the box"""
    AL=parts(D);na=len(AL);ca,cb=coef[:na],coef[na:];nmax=max(max(a) for a in AL)
    T0=[{n:trig(kl,kh,i,n,1.,1) for n in range(1,nmax+1)} for i in range(4)]
    As,Bs=AB(T0,AL,ca,cb);s=[cmul(.5,cadd(1.,cmul(-1.,T0[i][1]))) for i in range(4)];q=cmul(2.,sqrt(ssum(s)))
    return add(As,mul(q,cmul(.25,Bs))),q

def sortable(kl, kh): return np.all(np.maximum.accumulate(kl, 1) <= kh, 1)
def _work(args):
    kl, kh, coef = args
    with np.errstate(all='ignore'):
        lb, _, _ = lower(kl, kh, coef); vg, q = Vg_box(kl, kh, coef)
    return lb, vg.lo, up(q.hi*vg.hi)
def certify(coef=COEF, TGT=0.75, M=64, MAXLEV=4, frac=1.0, seed=0, procs=4, verbose=True):
    """returns (all boxes passed, min certified lower bound, inf V/|g| lower bound, sup V upper bound, #boxes)"""
    from multiprocessing import Pool
    t0 = time.time(); h = np.pi/M
    idx = np.array(list(itertools.combinations_with_replacement(range(M), 4)))
    if frac < 1: idx = idx[np.random.default_rng(seed).random(len(idx)) < frac]
    kl = idx*h; kh = (idx + 1)*h; kh[idx == M - 1] = np.pi
    tot = 0; minlb = np.inf; minvg = np.inf; maxV = 0.; lev = 0; allok = True
    with Pool(procs) as P:
        while len(kl):
            n = len(kl); tot += n; CH = 20000
            res = P.map(_work, [(kl[i:i + CH], kh[i:i + CH], coef) for i in range(0, n, CH)])
            lb = np.concatenate([r[0] for r in res]); vg = np.concatenate([r[1] for r in res]); vmx = np.concatenate([r[2] for r in res])
            minvg = min(minvg, np.min(np.where(np.isnan(vg), -np.inf, vg))); maxV = max(maxV, np.max(np.where(np.isnan(vmx), np.inf, vmx)))
            ok = lb >= TGT
            if ok.any(): minlb = min(minlb, lb[ok].min())
            if verbose: print('level', lev, 'boxes', n, 'failed', int((~ok).sum()), 't %.0f s' % (time.time() - t0), flush=True)
            if ok.all(): break
            if lev >= MAXLEV: allok = False; break
            bl, bh = kl[~ok], kh[~ok]; mid = (bl + bh)/2; nl = []; nh = []
            for sg in itertools.product(range(2), repeat=4):
                s = np.array(sg); l = np.where(s == 0, bl, mid); u = np.where(s == 0, mid, bh); keep = sortable(l, u); nl.append(l[keep]); nh.append(u[keep])
            kl = np.vstack(nl); kh = np.vstack(nh); lev += 1
    return allok, minlb, minvg, maxV, tot
if __name__ == '__main__':
    frac = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
    t0 = time.time(); ok, mlb, mvg, mV, tot = certify(frac=frac)
    print('%s: %d boxes, (V - TV)/|g| >= %.4f (target 0.75), V/|g| >= %.3f, V <= %.3f, %.0f s'
          % ('CERTIFIED' if ok else 'NOT CERTIFIED', tot, mlb, mvg, mV, time.time() - t0))
