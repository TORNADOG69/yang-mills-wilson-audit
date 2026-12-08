from itertools import combinations

def neighbors(a):
    for i in range(3):
        for s in (-1,1):
            yield tuple(x+s*(j==i) for j,x in enumerate(a))

def edge(a,b):
    return frozenset((a,b))

def cycles(n):
    z=(0,0,0)
    found=set()
    def visit(path):
        if len(path)==n:
            if z in neighbors(path[-1]):
                found.add(frozenset(edge(a,b) for a,b in zip(path,path[1:]+[z])))
            return
        for b in neighbors(path[-1]):
            if b not in path:
                visit(path+[b])
    visit([z])
    return found

squares, hexes=cycles(4),cycles(6)
for sq in squares:
    v=set().union(*sq)
    for a,b in combinations(v,2):
        assert b not in neighbors(a) or edge(a,b) in sq
        for c in set(neighbors(a)) & set(neighbors(b)):
            assert edge(a,c) in sq or edge(b,c) in sq
nchords=0
for h in hexes:
    v=set().union(*h)
    for a,b in combinations(v,2):
        e=edge(a,b)
        if b not in neighbors(a) or e in h:
            continue
        nchords+=1
        # A square need not contain the origin. Check using local paths instead.
        middles=[(c,d) for c in neighbors(a) for d in neighbors(b)
                 if len({a,b,c,d})==4 and {edge(a,c),edge(c,d),edge(d,b)}<=h]
        assert len(middles)==2
        paths=[{edge(a,c),edge(c,d),edge(d,b)} for c,d in middles]
        assert not paths[0]&paths[1] and paths[0]|paths[1]==h
assert nchords>0
print(len(squares), 'rooted squares;', len(hexes), 'rooted hexagons;', nchords, 'hexagon/chord pairs verified.')
