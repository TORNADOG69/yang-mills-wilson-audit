from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import prod

def matmul(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]

def chunk_replay():
    N=6
    R=[[F(1,3) if x==y else F((-1)**min(x,y),12) if (x-y)%N in (1,N-1) else F(0)
        for y in range(N)] for x in range(N)]
    count=0
    for A in range(1<<N):
        M=[[R[x][y] if not A&(1<<x|1<<y) else F(0) for y in range(N)] for x in range(N)]
        Ms=[[[F(x==y and not A&(1<<x)) for y in range(N)] for x in range(N)]]
        for ell in range(1,10):Ms.append(matmul(Ms[-1],M))
        # Rebuild each long power by grouping powers of actual masked blocks.
        for q in (2,3,4):
            for ell in range(q,10):
                j,s=divmod(ell,q)
                block=Ms[0]
                for h in [q]*(j-1)+[q+s]:block=matmul(block,Ms[h])
                assert block==Ms[ell]
                count+=1
    return count

def molecule_replay(N, supports, seed):
    labels=range(len(supports)); full=(1<<N)-1
    occ=[F((i+2)*(seed+1), (i+4)*(seed+11)) for i in range(N)]
    def submasks(mask):
        x=mask
        while True:
            yield x
            if not x:return
            x=(x-1)&mask
    @lru_cache(None)
    def term(A,L):
        out=F(0)
        active=[i for i in range(N) if A>>i&1]
        for vals in product((-1,1),repeat=len(active)):
            b=dict(zip(active,vals))
            u=F(1,2**len(active))
            for i in active:u*=occ[i]
            for j in labels:
                if not L>>j&1:continue
                U=A&supports[j]
                if not U:return F(0)
                # Deliberately depends on both the occupied subset and the
                # frozen site values, with exactly zero on the empty subset.
                u*=F((j+1)*U.bit_count()+sum(b[i] for i in active if U>>i&1),9+j+seed)
            out+=u
        return out
    direct=sum(term(A,L) for A in range(1<<N) for L in range(1<<len(supports)))
    by_support={}
    for A in range(1,1<<N):
        for L in range(1<<len(supports)):
            if any((L>>j&1) and not(A&U) for j,U in enumerate(supports)):continue
            # Canonical least-occupied-site assignment, then overlap of bundles.
            bundles={i:1<<i for i in range(N) if A>>i&1}
            for j,U in enumerate(supports):
                if L>>j&1:
                    P=A&U;i=(P&-P).bit_length()-1
                    bundles[i]|=U
            rem=list(bundles.values())
            V=rem.pop()
            while True:
                nxt=[q for q in rem if not q&V]
                if len(nxt)==len(rem):break
                for q in rem:
                    if q&V:V|=q
                rem=nxt
            if rem:continue
            by_support[V]=by_support.get(V,F(0))+term(A,L)
    @lru_cache(None)
    def poly(avail):
        if not avail:return F(1)
        bit=avail&-avail
        return poly(avail^bit)+sum(w*poly(avail^V) for V,w in by_support.items() if bit&V and V&avail==V)
    reconstructed=poly(full)
    assert reconstructed==direct, (seed,direct,reconstructed)
    return len(by_support)

if __name__=='__main__':
    print('Exact grouped powers:',chunk_replay())
    suites=[(4,[0b0011,0b0110,0b1100]),(4,[0b1001,0b1010,0b1100,0b0111]),
            (5,[0b00011,0b01110,0b11000,0b10001]),(5,[0b00111,0b11100,0b10101,0b10001,0b01010])]
    n=sum(molecule_replay(N,S,s) for N,S in suites for s in range(1,7))
    print('Exact independent-boundary molecule partitions: 24; total footprint counts:',n)
