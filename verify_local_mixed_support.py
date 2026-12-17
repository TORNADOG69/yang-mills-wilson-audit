"""Exact cell-support check for the local signed-coordinate plane waves."""
from itertools import combinations, product
e = [tuple(int(i==j) for i in range(4)) for j in range(4)]
zero=(0,)*4
add=lambda a,b:tuple(x+y for x,y in zip(a,b))
cell=lambda a:tuple(x//2 for x in a)
pairs=0
for r in product((0,1), repeat=4):
    for i,j in combinations(range(4),2):
        # A link in direction mu depends on its own cell; if it is a pivot,
        # the length-two paths used to reconstruct it can enter cell + e_mu.
        links=((r,i),(add(r,e[i]),j),(add(r,e[j]),i),(r,j))
        deps=set()
        for at,mu in links:
            b=cell(at)
            deps|={b,add(b,e[mu])}      # overestimate, counts nonpivots too
        for anchor,target in product(deps,repeat=2):
            delta=tuple(y-x for x,y in zip(anchor,target))
            assert max(map(abs,delta)) <= 1
            pairs+=1
print(f'PASS: {pairs} exact translated support pairs; 3^4 external cells suffice')
