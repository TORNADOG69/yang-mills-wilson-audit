from itertools import product

def shift(v, i, delta):
    return tuple(x + (delta if a==i else 0) for a,x in enumerate(v))

def stars():
    x=(1,)*4
    for i in range(4):
        e=shift(x,i,1)
        for j in range(4):
            if j==i: continue
            for d in (-1,1):
                p=(x,e,shift(x,j,d),shift(e,j,d))
                assert all(0<=v<=4 for xyz in p for v in xyz)
                assert all(0<v<4 for xyz in (x,e) for v in xyz)
                yield p

for L in (8,16):
    owners={}
    for b in product(range(L//4),repeat=4):
        for p in stars():
            key=frozenset(tuple((4*t+(v if t%2==0 else 4-v))%L
                                for t,v in zip(b,xyz)) for xyz in p)
            assert len(key)==4
            assert owners.setdefault(key,b)==b
    print(f'L={L}: {len(owners)} distinct reflected star plaquettes, no cross-block overlap')
